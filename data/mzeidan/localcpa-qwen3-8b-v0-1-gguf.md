# mzeidan/LocalCPA-Qwen3-8B-v0.1-GGUF

## Resumen

LocalCPA-Qwen3-8B-v0.1 (GGUF) es un ajuste fino en LoRA con BF16 del modelo Qwen/Qwen3-8B, desarrollado por el usuario mzeidan como modelo complementario para la aplicacion LocalCPA, orientado a contabilidad, teneduria de libros para pequenas y medianas empresas, fiscalidad y marcos normativos GAAP y GASB. Resuelve un problema concreto: disponer de un asistente contable que corra integramente en local, sin salida a la nube, para cumplir con el requisito de privacidad de las normas IRC § 7216 aplicables a datos fiscales de clientes.

El modelo tiene 8.190.735.360 parametros totales (etiqueta de metadatos del Hub), hereda la arquitectura y la ventana de contexto de Qwen3-8B y se distribuye en dos cuantizaciones GGUF, con especial atencion a la variante CPA-imatrix UD-Q4_K_XL de 4,9 GB, pensada para caber por completo en GPU de 8 GB (RTX 3060 Ti/4060) o en portatiles Apple Silicon de 16 GB. La model card menciona tambien etiquetas think para el modo de razonamiento.

Su relevancia ahora es que complementa el ajuste con el uso de herramientas deterministicas (`dispatch_calc` y calculadoras Python con `Decimal`), lo que permite separar el conocimiento contable del calculo aritmetico y reducir la deriva numerica en operaciones de varios periodos. La licencia es Apache-2.0, la misma del modelo base, y el soporte de idioma declarado es exclusivamente ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso heredado de Qwen/Qwen3-8B (familia Qwen3) |
| Parametros totales | 8.190.735.360 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en los metadatos; la receta de `llama-server` de la model card usa `--ctx-size 16384` |
| Tipos de cuantizacion | GGUF `UD-Q4_K_XL` (imatrix CPA, con capas `embedding`, salida y de borde en `Q6_K`) y `Q8_0` |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF |
| Pipeline | text-generation |
| Modelo base | Qwen/Qwen3-8B (ajuste fino / finetune) |
| Libreria | gguf |
| Tamano del repositorio | 13,9 GB (ambos ficheros) |
| Descargas en el momento del registro | 802 |
| Fecha de creacion | 2026-12-20 |

## Arquitectura y entrenamiento

El modelo es un ajuste fino denso sobre Qwen/Qwen3-8B. Segun la model card, el entrenamiento se hizo con LoRA en BF16 puro para evitar la deriva de doble cuantizacion NF4-a-Q4, combinando 10 dominios de matematicas nativas con algoritmos (cuadrados binarios, Newton-Raphson y tablas de signos exactas dentro de las etiquetas think) y DPO iterativo on-policy sobre rollouts verificados en vivo con la herramienta `dispatch_calc`, con `adam_epsilon=1e-6`. La fusion se realizo mediante un Model Soup en BF16 agnostico al rango y la cuantizacion final con `llama-imatrix` en dominio contable, preservando la precision `Q6_K` en `token_embd`, `output` y las capas de borde 0, 1, 34 y 35.

No se detalla en la informacion disponible el numero total de tokens de entrenamiento, la composicion del dataset ni si se emplearon datos publicos o sinteticos, mas alla de la afirmacion de que no se usaron prompts de evaluacion, semillas, pagadores ni bancos de examenes CPA con copyright. La model card indica que los benchmarks se ejecutaron con el arnes de codigo abierto de LocalCPA bajo ajustes identicos de `llama-server --jinja`.

## Capacidades

- Generacion de texto conversacional en contextos contables y de teneduria de libros.
- Conocimiento de preguntas tipo examen CPA y de marcos contables GAAP y GASB (mejora reportada de 6 a 7,6 puntos en `mmlu_prof_accounting` frente a Qwen3-8B).
- Resolucion de calculos contables por via de herramientas deterministas (`dispatch_calc` y calculadoras Python `Decimal` de LocalCPA mediante MCP/CLI).
- Modo de razonamiento explicito controlable mediante etiquetas think (`think=True` y `no_think=True` en los benchmarks).
- Soporte de tool calling y function calling, con el backend `--jinja` de `llama-server` en llama.cpp y soporte de la API compatible con OpenAI en Ollama.
- Razonamiento de varios pasos, evaluado en el conjunto `HandsOn-8` de la version posterior, no en esta v0.1.
- Procesamiento de operaciones contables de varias entidades, retiros del propietario (`OWNER_DRAW`) y asientos contables, con un caso de evaluacion en `smb_writeup_bench`.
- Capacidades multilingues limitadas al ingles declarado.
- No se declara soporte de vision ni de audio.

## Casos de uso

- Teneduria de libros para pequenas empresas con privacidad total: el modelo se ejecuta en `127.0.0.1` con cero trafico a la nube, lo que lo hace adecuado para datos sensibles cubiertos por IRC § 7216; se apoya en la API de Ollama o llama-server y en las herramientas de calculo de LocalCPA.
- Clasificacion y redaccion de asientos contables a partir de datos de pagos y pagadores: el caso `smb_writeup_bench` con 10 pagadores no vistos obtiene 8/10 estricto y 10/10 de precision contable, con 3/3 aciertos en retiros del propietario, lo que permite generar borradores de asientos para revision CPA.
- Calculo de ratios y cierres de cuentas con aritmetica verificada: la herramienta `dispatch_calc` logra 94/100 en `calc_ab_100` con razonamiento desactivado, por lo que el modelo es util para flujos con descomposicion paso a paso y llamadas a calculadora.
- Preparacion de borradores de preguntas tipo examen CPA para formacion: la mejora en `mmlu_prof_accounting` (71,0 % en Q8_0 y 72,6 % en UD-Q4_K_XL frente al 65,0 % de Qwen3-8B) permite generar preguntas con explicaciones y marcar inconclusiones para revision humana.
- Asistencia en consultas normativas GAAP y GASB en intranet o cuaderno local: el modelo puede responder preguntas sobre estado de flujos de efectivo (ASC 230, con 10/10 en el conjunto abierto de calculo nativo) y derivar a una fuente primaria ante detalles dudosos.
- Integracion en pipelines de herramientas para fiscales y contables: el soporte de tool calling y de la API compatible con OpenAI permite que un orquestador como LocalCPA invoque al modelo como enrutador de intenciones y resuelva el calculo con instrumentos deterministicos.
- Despliegue en estaciones de trabajo modestas: con la variante UD-Q4_K_XL de 4,9 GB cabe en GPUs de 8 GB con unos 3,1 GB libres para la cache KV `q8_0` de 16K, lo que habilita escribir o clasificar registros en portatiles Apple Silicon de 16 GB sin infraestructura de servidor.

## Benchmarks y rendimiento

Datos proporcionados en la model card, con arneses propios de LocalCPA, ajustes `llama-server --jinja` identicos y cero exposicion de datos de evaluacion al entrenamiento.

| Benchmark | Qwen3-8B `Q8_0` (8,2 GB) | LocalCPA-8B `Q8_0` (8,2 GB) | LocalCPA-8B `UD-Q4_K_XL` (4,9 GB) |
|---|---:|---:|---:|
| `mmlu_prof_accounting` (N=100 salvo indicacion) | 65,0 % | 71,0 % | 72,6 % (207/285) |
| `calc_ab_100` TOOLS (`no_think=True`) | 94/100 | 94/100 | 94/100 |
| `calc_ab_100` TOOLS (`think=True`) | 79/100 | 82/100 | 82/100 |
| `calc_ab_100` NAKED (`think=True`) | 11/100 | 25/100 | 15/100 |
| `red_team_30` (`--with-tools`) / nucleo | 14/30 / 15/30 | 15/30 / 17/30 | 14/30 / 16/30 |
| `smb_writeup_bench` (estricto / contable) | 8/10 / 10/10 | 8/10 / 10/10 | 8/10 / 10/10 |
| `TaxBench-24` (herramientas) | 15/24 | 14/24 | 12/24 |

La propia model card subraya que la perdida de cuantizacion es del 0,0 % en las tareas con herramientas y de pequenas empresas, pero que el calculo con `UD-Q4_K_XL` sin herramientas baja a 15/100 (frente a 25/100 con `Q8_0`), aunque con 2,5K caracteres frente a 2,4K y 3,6 veces mas rapido. Se advierte de que las cifras provienen de arneses propios del autor y no de evaluaciones independientes.

## Requisitos de hardware

- Inferencia en VRAM: entre 4,9 GB (variante `UD-Q4_K_XL`) y 8,2 GB (variante `Q8_0`).
- GPU objetivo declaradas: 8 GB para `UD-Q4_K_XL` (RTX 3060 Ti o RTX 4060) con aproximadamente 3,1 GB libres para una cache KV `q8_0` de 16K; 12 a 16 GB o mas para `Q8_0`.
- Portatiles Apple Silicon: 16 GB para `UD-Q4_K_XL` y 16 a 24 GB para `Q8_0`.
- Opciones de despliegue citadas: Ollama (`ollama run hf.co/mzeidan/LocalCPA-Qwen3-8B-v0.1-GGUF:UD-Q4_K_XL`) y llama.cpp mediante `llama-server` con `--ctx-size 16384 -ngl 999 -fa on -ctk q8_0 -ctv q8_0 --jinja`. No se mencionan vLLM ni TGI.
- Latencia y rendimiento: no disponible, salvo la referencia comparativa de 3,6 veces mas rapido para `UD-Q4_K_XL` frente a `Q8_0` en el modo NAKED con razonamiento de `calc_ab_100`.
- Aplicacion de escritorio: LocalCPA esta disponible para macOS y Windows via GitHub Releases y como paquete PyPI (`pip install localcpa`).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento relevante | Licencia | Disponibilidad |
|---|---|---:|---|---|---|
| LocalCPA-Qwen3-8B-v0.1 (este) | 8,19 B densos | No disponible en metadatos; uso a 16K en la receta | 72,6 % `mmlu_prof_accounting` (`UD-Q4_K_XL`); 94/100 `calc_ab_100` con herramientas | Apache-2.0 | GGUF en Hugging Face, Ollama y llama.cpp |
| Qwen/Qwen3-8B (base) | 8 B | No disponible | 65,0 % `mmlu_prof_accounting`; 94/100 `calc_ab_100` con herramientas; 11/100 sin herramientas | Apache-2.0 | Disponible en Hugging Face |
| LocalCPA-Qwen3.5-9B-v0.3.5 | No disponible | No disponible | 100/100 `calc_ab_100`, 30/30 `Red-Team-30` nucleo, 21/24 `TaxBench-24` ciego, 8/8 `HandsOn-8`, 5,28 GiB | No indicada en la informacion disponible | GGUF en Hugging Face |
| LocalCPA-Qwen3-14B-v0.1 | No disponible | No disponible | No disponible | No indicada en la informacion disponible | GGUF en Hugging Face |
| LocalCPA-Qwen3.5-18B-A3B-v0.2 | No disponible (MoE, `E=128`) | No disponible | No disponible; tamano 10,72 GiB | No indicada en la informacion disponible | GGUF en Hugging Face |

## Limitaciones y advertencias

- La ventana de contexto no se especifica de forma inequivoca en la informacion disponible; la unica referencia es la configuracion de ejemplo de 16K en `llama-server`.
- Idiomas: solo ingles segun la etiqueta `language` de la model card, por lo que la generacion en castellano no esta evaluada ni soportada oficialmente.
- Aritmetica con herramientas: la model card advierte que el modelo sin herramientas (`NAKED`) obtiene 15/100 en `calc_ab_100` con `UD-Q4_K_XL` y 25/100 con `Q8_0`, con deriva del orden del 1 % en calculos compuestos de ocho digitos en varios periodos y en tablas del IRS cambiantes; es obligatorio usar las calculadoras deterministicas de LocalCPA para cuadres orientados a cliente.
- Las salidas deben tratarse como borradores de papeles de trabajo sujetos a revision por un CPA cualificado, no como asesoria fiscal definitiva.
- Evaluacion propia del autor: los benchmarks proceden de arneses del autor y no de suites independientes; `TaxBench-24` con herramientas empeora ligeramente (14/24 en `Q8_0` y 12/24 en `UD-Q4_K_XL` frente a 15/24 del modelo base).
- Sesgos conocidos y tasa de alucinacion no documentados; no se han publicado evaluaciones de calibracion ni de seguridad.
- Privacidad: la garantia de cumplimiento de IRC § 7216 depende de ejecutar en `127.0.0.1` sin salida a la nube; cualquier despliegue remoto invalida esa afirmacion.
- Licencia Apache-2.0: uso comercial permitido, pero se recomienda revisar las obligaciones de atribucion del proyecto LocalCPA y del modelo base.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/mzeidan/LocalCPA-Qwen3-8B-v0.1-GGUF
- Codigo fuente en GitHub: https://github.com/mozap01/localcpa
- Aplicacion de escritorio (macOS y Windows): https://github.com/mozap01/localcpa/releases/latest
- Paquete en PyPI: https://pypi.org/project/localcpa/
- Evaluacion CPA (mozap.io/plug): https://mozap.io/plug
- Generacion posterior recomendada: https://huggingface.co/mzeidan/LocalCPA-Qwen3.5-9B-v0.3.5-GGUF
- Generacion MoE de mayor VRAM: https://huggingface.co/mzeidan/LocalCPA-Qwen3.5-18B-A3B-v0.2-GGUF
- Generacion densa de 14B: https://huggingface.co/mzeidan/LocalCPA-Qwen3-14B-v0.1-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
