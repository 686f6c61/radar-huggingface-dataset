# GhostA1/Elf-1-1.7B-GGUF

## Resumen

Elf 1 (1.7B) es un modelo de generacion de texto y tool calling disenado por Ghost AI para ejecutarse en dispositivo (on-device), orientado a carteras de criptomonedas en la red Solana. Recibe una peticion corta del usuario junto a una lista de herramientas de cartera definidas como funciones, y responde con una llamada a herramienta nativa con los argumentos rellenados, una pregunta para completar un dato que falta, o un rechazo explicito.

El modelo tiene 1.728.801.600 parametros y se distribuye en esta ficha como compilacion cuantizada en formato GGUF para llama.cpp y llama.rn, con variantes Q4_K_M, UD-Q4_K_XL, Q6_K y Q8_0 (y BF16 sin testear), pensadas para telefonos y portatiles. Su relevancia radica en que resuelve una tarea acotada de seleccion de herramientas y extraccion de argumentos con un tamano y latencia compatibles con moviles: 1,02 GiB en disco en Q4_K_M, unos 1,28 GB de RAM de aplicacion estimada y una media de latencia por turno declarada de 1,88 s en p50 y 4,71 s en p95 sobre un iPhone 16 Pro.

La licencia declarada es `lfm1.0` (etiquetada como `other` en el Hub), el idioma soportado es ingles y la longitud de contexto no se especifica en la informacion disponible; el ejemplo de despliegue del autor usa `-c 4096`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base de 1,7B; no se describe el tipo de transformer en la informacion disponible) |
| Parametros totales | 1.728.801.600 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | No especificada en la model card; el ejemplo de llama.cpp usa 4096 y el test en servidor se hizo a 2.048 |
| Tipos de cuantizacion | Q4_K_M, UD-Q4_K_XL, Q6_K, Q8_0 y BF16 (imatrix para los de 4 y 6 bits) |
| Idiomas soportados | Ingles (en) |
| Licencia | lfm1.0 (declarada como `other` con `license_name: lfm1.0` y archivo `LICENSE`) |
| Formato de pesos | GGUF |

Tabla de compilaciones publicadas:

| Build | Tamano | RAM estimada de app | Precision en servidor | Intervalo de Wilson al 95% | p McNemar frente a Q4_K_M |
|---|---:|---:|---:|---:|---:|
| Q4_K_M | 1,02 GiB | 1,28 GB | 82,70% | 80,2 a 84,9% | referencia |
| UD-Q4_K_XL | 1,11 GiB | 1,39 GB | 82,39% | 79,9 a 84,7% | 0,58 |
| Q6_K | 1,33 GiB | 1,66 GB | 82,08% | 79,5 a 84,4% | 0,21 |
| Q8_0 | 1,72 GiB | 2,15 GB | 82,80% | 80,3 a 85,0% | 1,00 |
| BF16 | 3,23 GiB | 4,04 GB | no testeado | — | — |

Tamano exacto de los archivos en bytes: `elf-1-1.7b-q4_k_m.gguf` 1.099.627.808; `elf-1-1.7b-ud-q4_k_xl.gguf` 1.196.498.208; `elf-1-1.7b-q6_k.gguf` 1.427.638.304; `elf-1-1.7b-q8_0.gguf` 1.846.238.240; `elf-1-1.7b-bf16.gguf` 3.466.626.080.

## Arquitectura y entrenamiento

La informacion disponible no describe la arquitectura interna del modelo (si es un transformer denso con atencion estandar, la disposicion de capas o la dimension de cabeza). Los metadatos del Hub confirman 1.728.801.600 parametros totales y etiquetan el modelo como derivado y cuantizado de `GhostA1/Elf-1-1.7B`, por lo que esta ficha GGUF se genera a partir de un unico checkpoint final.

En cuanto al entrenamiento, las etiquetas del modelo citan GRPO y RLVR (aprendizaje por refuerzo con recompensa verificable), lo que indica un ajuste posterior supervisado complementado con refuerzo sobre tareas de llamada a herramientas. La model card principal referencia un informe con los detalles de entrenamiento y el analisis de errores, pero esos datos no aparecen en la informacion proporcionada. Si se detalla el proceso de cuantizacion: las compilaciones de 4 y 6 bits usan una importance matrix calculada sobre 300 conversaciones de cartera retenidas (held-out) en 32 chunks, y los pesos del archivo Q4_K_M son identicos bit a bit a los que el autor evaluo en el iPhone, con solo el nombre y los datos de licencia de la cabecera modificados despues.

## Capacidades

- Generacion de texto conversacional en ingles con plantilla de chat compatible con llama.cpp (`--jinja`).
- Tool calling y function calling nativo: devuelve la llamada a herramienta con argumentos rellenos segun un esquema JSON proporcionado; la model card cita 189 herramientas de cartera y 30 categorias en el conjunto de evaluacion.
- Gestion de campos obligatorios ausentes: puede pedir el dato que falta en lugar de invocar la herramienta.
- Politica de rechazo explicita: el modelo puede negarse a ejecutar una peticion en lugar de emitir una llamada invalida.
- Modo de razonamiento desactivable mediante `chat_template_kwargs: {"enable_thinking": false}`, lo que sugiere soporte de etiquetas think controlables por plantilla.
- Dispensado del proceso de confirmacion humana: en la aplicacion de Ghost AI, una llamada que mueve dinero espera confirmacion del usuario antes de ejecutarse (comportamiento del cliente, no del modelo).
- Cobertura de ambito Solana: depositos de SOL y tokens SPL, por ejemplo `umbra_deposit` sobre saldo privado de Umbra.
- Ejecucion on-device en moviles mediante llama.rn (version 0.13.0 o superior) y en servidor mediante llama-server exponiendo API compatible con OpenAI.
- No se declaran capacidades de vision, audio, codigo general ni matematicas fuera del ambito de la aplicacion.

## Casos de uso

- Asistente de cartera en aplicacion movil: integrar el GGUF Q4_K_M en una app iOS o Android con llama.rn y pasarle la lista de herramientas de la cartera en cada turno; con 1,28 GB de RAM estimada cabe dentro del limite de memoria de aplicacion del iPhone (el autor cifra el uso en el 29% del limite de la app en un iPhone 16 Pro).
- Flujos de privacidad en Solana: traducir peticiones como "go private with 0.1 sol" en llamadas a herramientas como `umbra_deposit` con los parametros `amount` y `token`, lo que encaja con operaciones de saldo privado que requieren confirmacion posterior del usuario.
- Seleccion de herramienta en catalogos grandes: con 189 herramientas declaradas, el modelo actua como enrutador que elige la funcion correcta y extrae argumentos, evitando que la logica de negocio tenga que ramificar por intencion.
- Asistentes conversacionales multirregistro: mantener el estado de una conversacion con contexto de 4096 tokens y pedir datos faltantes antes de invocar una operacion cuando el usuario no especifica cantidad o token.
- Automatizacion de operaciones de pago en movil: el modelo puede ser el primer paso de un pipeline en el que la llamada generada se valida por esquema JSON y se somete a confirmacion humana antes de firmar la transaccion.
- Despliegue en servidor de bajo coste para backoffice: servir el modelo con `llama-server --jinja -ngl 99 -c 4096` y exponerlo como endpoint compatible con OpenAI para que otros servicios consulten la intencion del usuario.
- Entorno de desarrollo y escritorio: los builds Q6_K y Q8_0 (1,33 y 1,72 GiB) permiten la misma integracion en portatiles con llama.cpp cuando no hay restriccion de memoria tan estricta.
- Evaluacion de politicas de rechazo: dado que el modelo puede negarse ante peticiones no ejecutables, puede usarse como capa previa de seguridad que filtra peticiones antes de llegar a la logica de firma.

## Benchmarks y rendimiento

Datos declarados por el autor en el `model-index` de la model card (no verificados de forma independiente):

| Tarea | Conjunto | Metrica | Valor |
|---|---|---|---:|
| Mobile Wallet Tool Calling (Ghost AI Production Tool Suite, n=971) | Ghost AI Production Tool Suite (Active Non-Agent, 30 categorias) | Precision extremo a extremo (iPhone 16 Pro, Q4_K_M) | 82,8 |
| Mobile Wallet Tool Calling (n=971) | Ghost AI Production Tool Suite | Precision con invocaciones LLM (iPhone 16 Pro, n=865) | 83,24 |
| Mobile Wallet Tool Calling (n=971) | Ghost AI Production Tool Suite | Release blockers confirmados (iPhone 16 Pro) | 0 |

Datos adicionales de la model card:

| Dato | Valor |
|---|---|
| Precision extremo a extremo en iPhone 16 Pro (971 conversaciones) | 82,80% (803 y 804 aciertos sobre 971 segun el build) |
| Comparacion con Gemma 4 E2B | 80,84% de precision; 5,49 s p50 y 18,79 s p95 |
| Mejora frente a su modelo base | +11,3 puntos porcentuales |
| Latencia por turno en iPhone 16 Pro | 1,88 s p50 y 4,71 s p95 |
| Prueba de estres termico | 971 conversaciones en una sola ejecucion de 37 minutos sin pausas |
| Fallos de seguridad y llamadas a herramienta mal formadas | 0 |
| Evaluacion en servidor | A100 con llama-server a 2.048 de contexto (no comparable con las cifras de iPhone) |

No hay otros benchmarks publicados (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. Las comparaciones de precision entre builds no muestran diferencias significativas segun el test de McNemar reportado (p de 0,21 a 1,00 frente a Q4_K_M).

## Requisitos de hardware

- VRAM o RAM estimada para inferencia: 1,28 GB de RAM de aplicacion con Q4_K_M; 1,39 GB con UD-Q4_K_XL; 1,66 GB con Q6_K; 2,15 GB con Q8_0; 4,04 GB con BF16.
- Tamano en disco: 1,02 GiB (Q4_K_M), 1,11 GiB (UD-Q4_K_XL), 1,33 GiB (Q6_K), 1,72 GiB (Q8_0), 3,23 GiB (BF16).
- Dispositivos de referencia: iPhone 16 Pro, donde el autor midio 1,88 s de latencia p50 y 4,71 s p95 por turno y ejecuto 971 conversaciones en 37 minutos sin pausas de refrigeracion.
- GPU de servidor: el autor evaluo en una A100 con llama-server a 2.048 de contexto; no se publican cifras de latencia ni throughput en esa configuracion.
- Consumo en GPU de consumo: no disponible como dato medido; por tamano, Q4_K_M (1,28 GB de estado) cabe sin problema en cualquier GPU con 4 GB o mas de VRAM, y Q8_0 en GPUs con 3 GB o mas. No se han publicado mediciones concretas en RTX 4090 u otras GPU de consumo.
- Opciones de despliegue: llama.cpp (`llama-server -m elf-1-1.7b-q4_k_m.gguf --jinja -ngl 99 -c 4096 --port 8080`), llama.rn 0.13.0 o superior para movil (`n_ctx: 4096`, `n_gpu_layers: 99`, `n_batch: 512`) y cualquier runtime compatible con GGUF y plantilla Jinja.
- Compatibilidad de API: expone `/v1/chat/completions` con formato OpenAI, incluida la clave `tools` de tipo `function`.
- Latencia y throughput: en iPhone 16 Pro, 1,88 s p50 y 4,71 s p95 por turno; en A100 con llama-server no se aportan cifras de throughput.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precision en la tarea de cartera | Latencia (iPhone 16 Pro) | Licencia | Disponibilidad |
|---|---:|---:|---:|---:|---|---|
| Elf 1 (1.7B) Q4_K_M | 1,73B | No especificado (ejemplos a 4096) | 82,80% (971 conversaciones) | 1,88 s p50 / 4,71 s p95 | lfm1.0 | GGUF en Hugging Face; pesos completos y GGUF |
| Gemma 4 E2B | no disponible | no disponible | 80,84% (mismo banco) | 5,49 s p50 / 18,79 s p95 | no disponible en la informacion | no disponible en la informacion |

El autor compara su modelo con Gemma 4 E2B, que obtiene 80,84% de precision y latencias de 5,49 s en p50 y 18,79 s en p95 en el mismo entorno iPhone 16 Pro. No se han aportado en la informacion disponible comparativas con otros modelos de tool calling del mismo rango de tamano (por ejemplo, familias de 1 a 2B orientadas a function calling) ni sus datos de parametros, contexto o licencia.

## Limitaciones y advertencias

- Ambito funcional muy acotado: el modelo esta entrenado para llamada a herramientas de cartera Solana; su uso fuera de ese dominio o con herramientas no relacionadas no esta evaluado.
- Idioma: solo ingles. La model card declara `language: en`; no hay soporte multilingue documentado, por lo que el castellano no esta garantizado.
- Longitud de contexto no declarada formalmente: los ejemplos usan 4096, pero no se especifica el contexto de entrenamiento ni su degradacion mas alla de ese valor.
- Riesgo de alucinacion en argumentos: aunque el autor reporta cero llamadas mal formadas y cero fallos de seguridad en 971 conversaciones, la precision no es del 100% (82,80% extremo a extremo); en operaciones financieras cualquier llamada erronea puede tener impacto economico, por lo que es imprescindible la confirmacion del usuario antes de firmar.
- Licencia `lfm1.0` con etiqueta `other`: es necesario revisar el archivo `LICENSE` del repositorio antes de uso comercial, ya que no se detallan en la informacion disponible las condiciones de redistribucion ni las restricciones de uso.
- Cifras no verificadas: los resultados del `model-index` estan marcados como `verified: false` y proceden del propio autor sobre un banco de evaluacion propietario (Ghost AI Production Tool Suite), no reproducible publicamente con los datos disponibles.
- Benchmarks generales ausentes: no hay datos publicados de MMLU, HumanEval, GSM8K ni de tareas de codigo, matematicas o razonamiento general, por lo que no puede asumirse un rendimiento competitivo fuera de la tarea de tool calling.
- Dependencia de plantilla de chat: el ejemplo de despliegue exige `--jinja` y `enable_thinking: false` para obtener el comportamiento medido; un cliente que no aplique la plantilla correctamente puede degradar el formato de las llamadas a herramienta.
- El modelo base de referencia es otro modelo del mismo autor (`GhostA1/Elf-1-1.7B`); no se documenta el origen de su corpus de entrenamiento en la informacion proporcionada.
- Estado de publicación incipiente: repositorio creado el 2026-12-18 y actualizado el 2026-12-23, con 1 descarga y 0 likes en el momento de la consulta, lo que sugiere poca validacion externa.

## Enlaces

- Repositorio GGUF: https://huggingface.co/GhostA1/Elf-1-1.7B-GGUF
- Pesos completos y modelo base: https://huggingface.co/GhostA1/Elf-1-1.7B
- Sitio de Ghost AI: https://ghostai.fi
- Imagen de cabecera: https://huggingface.co/GhostA1/Elf-1-1.7B-GGUF/resolve/main/figures/share.jpg
- Grafica de cuantizaciones: https://huggingface.co/GhostA1/Elf-1-1.7B-GGUF/resolve/main/figures/quant.webp
- Archivo de sumas SHA-256: https://huggingface.co/GhostA1/Elf-1-1.7B-GGUF/blob/main/SHA256SUMS.txt
- Licencia: https://huggingface.co/GhostA1/Elf-1-1.7B-GGUF/blob/main/LICENSE
