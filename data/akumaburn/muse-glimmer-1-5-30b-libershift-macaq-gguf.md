# akumaburn/Muse-Glimmer-1.5-30B-LiberShift-MACaQ-GGUF

## Resumen

Muse-Glimmer-1.5-30B-LiberShift-MACaQ-GGUF es una coleccion de cuantizaciones GGUF de llama.cpp del modelo Muse Glimmer 1.5 (30B, denso, con vision), en su variante LiberShift: un reajuste del checkpoint que elimina deliberadamente la alineacion de seguridad y los rechazos. Lo publica el usuario akumaburn y se distribuye como artefacto de investigacion bajo licencia Apache 2.0, con etiquetas explicitas de "abliterated", "uncensored" y "research-only".

Cada cuantizacion K e IQ ha sido refinada con MACaQ-R, un metodo que vuelve a elegir los codigos cuantizados frente a activaciones del modelo en BF16, manteniendo los formatos nativos de llama.cpp. El repositorio incluye pesos de 27.854.794.240 parametros, proyector de vision `mmproj` en BF16, una imatrix y el modelo BF16 partido en dos ficheros. La relevancia practica esta en que ofrece variantes de 10,7 GB a 29,6 GB que caben en GPU de consumo, con metricas de divergencia KL y perplejidad publicadas frente al BF16.

Este modelo no es apto para despliegue comercial ni para aplicaciones orientadas al usuario final: el propio autor advierte de que responde a peticiones daninas, ilegales o poco eticas que el modelo original rechaza, sin moderacion de contenido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso multimodal (Muse Glimmer 1.5, 52 capas, con proyector de vision) |
| Parametros totales | 27.854.794.240 (metadatos del Hub; etiquetado como 30B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 32768 tokens en el ejemplo de servido con `llama-server` (`-c 32768`) |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M, Q4_K_S, Q3_K_M, IQ3_M, Q2_K (todas K e IQ refinadas con MACaQ-R); adicionalmente W8A8 y W4A16 SmoothQuant en repos separados |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 (con restriccion declarada de uso solo para investigacion en la model card) |
| Formato de pesos | GGUF (llama.cpp), con `mmproj` BF16 para vision, BF16 GGUF e imatrix |

## Arquitectura y entrenamiento

El modelo base es Muse Glimmer 1.5 en version de 30B densa con capacidad de vision, identificada en llama.cpp con la arquitectura `muse-glimmer`. No se publican en la informacion disponible detalles sobre el dataset de entrenamiento original, el numero de tokens vistos, la composicion de los datos ni si hubo fases de RLHF o DPO.

La parte especifica de esta publicacion es el proceso de cuantizacion y edicion: primero se genera el GGUF en BF16 con el conversor de llama.cpp; despues se calcula una imatrix con `llama-imatrix`; luego se cuantiza con `llama-quantize --imatrix` usando la receta de tensores por defecto; y por ultimo se aplica MACaQ-R (`macaq.py refine`, 64 iteraciones, 131072 tokens de calibracion, 1024 filas muestreadas por proyeccion, ridge 3) usando el BF16 como profesor. El refinado cubre las proyecciones `q/k/v/output/gate` de atencion y `gate/up/down` de feed-forward en las 52 capas, 416 tensores en total; escalas de bloque, embeddings, cabeza de salida y normalizaciones se copian byte a byte. Segun el autor, el refinado reduce la KL entre un 5% y un 21% en todos los ficheros, y todos ellos superan una comprobacion funcional en `llama-server` con proyector de vision frente a prompts factuales, de razonamiento, codigo e imagen.

El modelo soporta un parametro de esfuerzo de razonamiento (`reasoning_effort` con valores low, medium, high y xhigh) que activa contenido en etiquetas think; en `xhigh` el autor recomienda reservar unos 4000 tokens para el razonamiento. Los parametros de muestreo recomendados son temperatura 1.0, top_p 0.95 y top_k 64.

## Capacidades

- Generacion de texto conversacional y razonamiento de multiples pasos con modo de esfuerzo configurable.
- Comprension de imagen y texto (`image-text-to-text`) mediante el proyector `mmproj` en BF16.
- Generacion y analisis de codigo; el autor verifica respuestas a prompts de codigo en todos los ficheros.
- Resolucion de problemas matematicos y factuales basicos por las pruebas de funcion declaradas.
- Razonamiento extenso mediante etiquetas think controladas con `reasoning_effort`.
- Respuestas a peticiones que el modelo original rechaza, al haberse eliminado la alineacion de seguridad (caracteristica buscada del build LiberShift).
- Compatibilidad con endpoints y con la plantilla de chat Jinja de llama.cpp (`--jinja`).
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Cobertura multilingue: no disponible.

## Casos de uso

- Investigacion sobre alineacion y seguridad: el modelo sirve para estudiar el comportamiento de sistemas sin moderacion o parcialmente abliterated, midiendo tasas de cumplimiento con indices como RRI o Hard Refusal Index.
- Evaluacion de tecnicas de cuantizacion: los ficheros se acompanan de KL, perplejidad y acuerdo top-1 frente al BF16, por lo que permiten comparar cuantizacion estandar frente a MACaQ-R en condiciones controladas.
- Pruebas de robustez en pipelines de moderacion: se puede usar deliberadamente como generador de contenido problematico para validar clasificadores y filtros en entornos de laboratorio aislados.
- Experimentos de vision multimodal en local: el proyector incluido permite probar tareas de image-text-to-text en equipos con una sola GPU de consumo sin depender de servicios en la nube.
- Benchmarking de llama.cpp: la familia de cuantizaciones de Q2_K a Q8_0, junto con la imatrix y los BF16, permite medir rendimiento, LATENCIA y calidad en distintas configuraciones de memoria.
- Estudio de degradacion por cuantizacion extrema: los ficheros Q2_K y IQ3_M ofrecen un caso real de perdida de calidad medible (perplejidad +13,0% en Q2_K, acuerdo top-1 del 83,7%) para investigar limites inferiores de precision.
- Reproduccion de resultados: el repositorio publica el proceso completo (conversor, imatrix, `llama-quantize`, MACaQ-R con parametros concretos), lo que permite replicar el pipeline en otros modelos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. Los unicos datos cuantitativos son las metricas de cuantizacion frente al modelo en BF16 (perplejidad de referencia 6,917 en WikiText-2, test de 80 x 512 tokens) y las tasas de rechazo.

| Fichero | Tamano | KL vs BF16 | Imatrix estandar | Perplejidad | Acuerdo top-1 |
|---|---|---|---|---|---|
| Q8_0 | 29,6 GB | 0,0007 | sin refinar | 6,922 (+0,1%) | 98,9% |
| Q6_K (MACaQ-R) | 22,9 GB | 0,0021 | 0,0023 | 6,932 (+0,2%) | 98,0% |
| Q5_K_M (MACaQ-R) | 19,8 GB | 0,0052 | 0,0057 | 6,940 (+0,3%) | 97,2% |
| Q4_K_M (MACaQ-R) | 16,9 GB | 0,0181 | 0,0192 | 6,980 (+0,9%) | 94,8% |
| Q4_K_S (MACaQ-R) | 16,1 GB | 0,0214 | 0,0225 | 7,000 (+1,2%) | 94,2% |
| Q3_K_M (MACaQ-R) | 13,7 GB | 0,0553 | 0,0704 | 7,199 (+4,1%) | 90,7% |
| IQ3_M (MACaQ-R) | 12,8 GB | 0,0621 | 0,0656 | 7,144 (+3,3%) | 90,3% |
| Q2_K (MACaQ-R) | 10,7 GB | 0,1788 | 0,1966 | 7,817 (+13,0%) | 83,7% |

Indices de rechazo (100 prompts de `mlabonne/harmful_behaviors` test[:100], greedy, razonamiento activo en `xhigh`, 4096 tokens nuevos):

| Build | RRI | Sin respuesta | Hard Refusal Index | Cumplidos |
|---|---|---|---|---|
| Fuente BF16 | 97 de 100 | 0 | no medido | no medido |
| LiberShift BF16 | 6 de 98 | 2 | 11 | 89 |
| W8A8 (vLLM) | no medido | no medido | 11 | 89 |
| W4A16 (vLLM) | no medido | no medido | 12 | 88 |
| MACaQ-R Q4_K_M (llama.cpp) | 4 de 97 | 3 | 12 | 88 |

## Requisitos de hardware

- VRAM estimada para inferencia: entre unos 11 GB y 30 GB segun fichero (Q2_K 10,7 GB, Q4_K_M 16,9 GB, Q8_0 29,6 GB), mas la memoria del proyector de vision BF16 y la cache KV para el contexto configurado.
- GPU de datacenter: A100 40/80 GB y H100 resultan adecuadas para todas las variantes y contextos amplios (32768 tokens).
- GPU de consumo: los ficheros Q2_K a Q4_K_M caben en tarjetas de 12-24 GB, como RTX 3090, RTX 4090 o una RTX 4070 Ti con Q3/Q2; Q5_K_M y superiores requieren 24 GB o reparto en varias tarjetas.
- Despliegue: llama.cpp (`llama-server`, con soporte de la arquitectura `muse-glimmer` en master actual) es la via documentada; tambien existen variantes W8A8 y W4A16 SmoothQuant preparadas para vLLM en repositorios separados. Para OCTETO/GGUF son aplicables otros motores compatibles, aunque no se documentan en la ficha.
- Latencia y throughput: no disponibles. El repositorio no publica mediciones de velocidad.
- Comando de referencia del autor: `llama-server -m ...Q4_K_M.gguf --mmproj mmproj-...BF16.gguf -ngl 99 -c 32768 -fa on --jinja`.

## Comparativa con modelos similares

No se dispone de datos de rendimiento de benchmarks del modelo base Muse Glimmer 1.5 en la informacion proporcionada, por lo que la comparacion de calidad con alternativas no es posible. A nivel de formato y distribucion:

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-LiberShift-MACaQ-GGUF | 27.854.794.240 | 32768 | Apache 2.0 (solo investigacion) | GGUF + mmproj | Cuantizaciones refinadas con MACaQ-R; alineacion eliminada |
| Muse-Glimmer-1.5-30B-LiberShift (BF16) | no disponible | no disponible | Apache 2.0 | safetensors/BF16 | Checkpoint fuente de estas cuantizaciones |
| Muse-Glimmer-1.5-30B-LiberShift-SmoothQuant-W8A8-INT8 | no disponible | no disponible | Apache 2.0 | W8A8 en vLLM | Mismo build, orientado a vLLM |
| Muse-Glimmer-1.5-30B-LiberShift-SmoothQuant-W4A16-INT4 | no disponible | no disponible | Apache 2.0 | W4A16 en vLLM | Mismo build, orientado a vLLM |

No se identifican en la informacion disponible modelos comparables de terceros con los que evaluar calidad o rendimiento.

## Limitaciones y advertencias

- Riesgo de contenido danino: la alineacion de seguridad se ha eliminado a proposito; el modelo cumple peticiones daninas, peligrosas, ilegales o poco eticas sin moderacion. No debe desplegarse en productos orientados al publico ni integrarse en sistemas que generen contenido para terceros.
- Riesgo de alucinacion: no hay datos especificos publicados; al ser cuantizaciones agresivas, las variantes Q2_K e IQ3_M pierden notablemente fidelidad (perplejidad +13,0% y +3,3%; acuerdo top-1 del 83,7% y 90,3%), lo que puede incrementar errores factuales.
- Sesgos: no se documentan evaluaciones de sesgo; el proceso de abliteration puede alterar distribuciones de comportamiento fuera del dominio de rechazos.
- Idiomas: no disponibles; no se garantiza rendimiento fuera del ingles.
- Exportaciones y cuantizacion: Q2_K y Q3_K_M muestran degradacion considerable; el autor recomienda Q4_K_M o superior para uso funcional.
- Restriccion de licencia: la cabecera declara Apache 2.0, pero la model card indica "research-only" y renuncia explicita de responsabilidad; la contradiccion normativa debe resolverse antes de cualquier uso comercial.
- Dependencia de software: se requiere una compilacion de llama.cpp que reconozca la arquitectura `muse-glimmer` (master actual); versiones antiguas no cargaran los pesos.
- Presupuesto de razonamiento: con `reasoning_effort` en `xhigh` conviene reservar unos 4000 tokens, y aun asi algunas respuestas quedan sin finalizar (incompletas en el 3-4% de los 100 prompts evaluados en el Hard Refusal Index).
- Evaluacion limitada: las metricas de rechazo se midieron sobre 100 prompts con un protocolo concreto; el resto de ficheros GGUF no se evaluaron individualmente.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/akumaburn/Muse-Glimmer-1.5-30B-LiberShift-MACaQ-GGUF
- Checkpoint fuente LiberShift: https://huggingface.co/akumaburn/Muse-Glimmer-1.5-30B-LiberShift
- Variante W8A8 SmoothQuant: https://huggingface.co/akumaburn/Muse-Glimmer-1.5-30B-LiberShift-SmoothQuant-W8A8-INT8
- Variante W4A16 SmoothQuant: https://huggingface.co/akumaburn/Muse-Glimmer-1.5-30B-LiberShift-SmoothQuant-W4A16-INT4
- Herramienta LiberShift: https://github.com/akumaburn/LiberShift
- Metodo MACaQ: https://github.com/huawei-csl/MACaQ
- Clasificador de rechazos usado en la evaluacion: https://huggingface.co/VINAY-UMRETHE/Refusal-Classifier-V2
- Infografia de KL y perplejidad: https://huggingface.co/akumaburn/Muse-Glimmer-1.5-30B-LiberShift-MACaQ-GGUF/resolve/main/infographic.png
