# infosave/Ling-3.3-flash-cmf

## Resumen

Ling-3.3-flash-cmf es una distribucion cuantizada del modelo multimodal y MoE Ling-3.3-flash de inclusionAI, publicada por el usuario infosave en formato CMF (un contenedor propio del motor cortiq). El modelo original tiene 560.000 millones de parametros totales con 25.000 millones activos por token, 72 capas (63 de ellas con delta attention, cuyo estado no crece con la longitud del texto), 512 expertos enrutados mas uno compartido, con 8 activos por token, y capacidad de proceso de imagenes y texto. Esta version cuantizada preserva esas capacidades y las empaqueta para un motor escrito en Rust sin dependencias de Python.

La relevancia practica es que permite ejecutar un MoE de 560 B con cuantizacion agresiva (q2tp, con puertas y up en 2 bits y down en 4 bits) sobre una unica GPU de 96 GB mas memoria de sistema (176 GB medidos), obteniendo 59,3 token/s con CUDA y 32,8 token/s con Vulkan. El repositorio pesa 501 GB porque incluye dos variantes (q2tp de 204,9 GB y q4tp de 296,1 GB) con los pesos y perfiles de enrutamiento.

El modelo base esta bajo licencia MIT, lo que facilita su uso comercial, y esta disponible en ingles, chino y ruso segun las etiquetas de la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con delta attention (63 de 72 capas) y expertos enrutados + compartido |
| Parametros totales | 560.000 millones (modelo base) |
| Parametros activos | 25.000 millones |
| Longitud de contexto | 32.768 por defecto; hasta 1.048.576 configurable (`CMF_MAX_SEQ` / `CMF_GLM_CTX`) |
| Tipos de cuantizacion | q2tp (gate/up 2 bits, down 4 bits) y q4tp (4 bits); basada en GPTQ |
| Idiomas soportados | Ingles, chino, ruso (segun etiquetas de la model card) |
| Licencia | MIT |
| Formato de pesos | CMF (contenedor propio de cortiq), con fichero `.profile` de enrutamiento adjunto |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura MoE con 72 capas, de las cuales 63 usan delta attention, una variante de atencion lineal cuyo estado es de tamano constante y no crece con la longitud del prompt. El bloque tiene 512 expertos enrutados mas un experto compartido, y el router activa 8 expertos por token, lo que da los 25.000 millones de parametros activos sobre los 560.000 millones totales. El modelo base (inclusionAI/Ling-3.3-flash) esta entrenado para tareas de texto e imagen (pipeline image-text-to-text) y su model card original no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron RLHF o DPO; esa informacion no esta disponible en los datos facilitados.

La contribucion de esta distribucion es de despliegue, no de entrenamiento: infosave convierte los pesos a su formato CMF y cuantiza con GPTQ en dos esquemas (q2tp y q4tp). El motor cortiq, escrito en Rust, coloca en la GPU mediante CUDA o Vulkan la atencion, la parte densa y un subconjunto de expertos (medidos 15.515 de 34.816 en una RTX PRO 6000 de 96 GB), mientras que la CPU calcula los expertos que no caben en la tarjeta, con un fichero `.profile` que registra la frecuencia con la que el router elige cada experto. Con 176 GB de RAM, el motor mantiene en memoria el resto de expertos y solo lee del disco los que no estan ni en tarjeta ni en RAM.

## Capacidades

- Generacion de texto y razonamiento de proposito general con un MoE de 560 B totales y 25 B activos.
- Procesamiento de imagenes junto con texto (pipeline image-text-to-text); las imagenes estan incluidas en ambos ficheros CMF.
- Generacion de codigo: en HumanEval resuelve 158 de 164 problemas con q2tp y 157 de 164 con q4tp en modo greedy sin razonamiento.
- Modo de razonamiento opcional, desactivable con `--no-think`.
- Contexto largo: lectura de prompts de 19.474 tokens a 1.915 token/s con CUDA.
- Multilinguee en ingles, chino y ruso segun las etiquetas de la model card.
- Soporte de concurrencia: 2 y 4 peticiones simultaneas con 87,1 y 115,1 token/s agregados en q2tp con CUDA.
- No se menciona soporte de tool calling, function calling ni modo agente en la informacion disponible.

## Casos de uso

- Asistente de codigo autohospedado: con 158 de 164 problemas de HumanEval resueltos y 59,3 token/s en q2tp sobre CUDA, el modelo puede servir como backend de autocompletado y explicacion de codigo en un entorno sin conexion, sin depender de APIs externas.
- Atencion al cliente con contexto largo: la ventana configurable hasta 1.048.576 posiciones en 9 capas fijas (y 32.768 por defecto) permite mantener conversaciones multi-turno con historiales extensos, y las tasas de lectura de prompt (1.915 token/s sobre 19.474 tokens) reducen el tiempo hasta la primera palabra.
- Analisis de documentos e imagenes: el pipeline image-text-to-text permite procesar capturas, diagramas o paginas escaneadas junto con texto, con un tiempo de primera palabra de 0,6 s ante una imagen.
- Razonamiento en idiomas distintos del ingles: las etiquetas de idioma (en, zh, ru) hacen al modelo apto para asistencia técnica en chino y ruso ademas de ingles.
- Investigacion en eficiencia de MoE: el par de ficheros q2tp y q4tp permite reproducir estudios sobre efecto de la cuantizacion de expertos, con datos de perplejidad publicados (4,48 en q4tp con expertos fuera de memoria frente a 3,56 en q2tp completo sobre 1.022 tokens de Wikipedia).
- Servidor de inferencia con `cortiq serve`: el binario expone un servidor HTTP (`--port 8080 --host 127.0.0.1`) util para integrar el modelo en un pipeline interno con concurrencia de 2 a 4 peticiones.
- Generacion offline de codigo sin Python: el motor Rust y el formato CMF permiten desplegar en entornos que no admiten toolchain de Python, con `CMF_GLM_KEEP=fit` para limitar el conjunto de expertos al que cabe en tarjeta y RAM.

## Benchmarks y rendimiento

| Metrica | q2tp, CUDA, RTX PRO 6000 96 GB, 176 GB RAM | q4tp, `CMF_GLM_KEEP=fit`, CUDA | q2tp, Vulkan |
|---|---:|---:|---:|
| Respuestas a preguntas de codigo (tok/s) | 59,3 | 46,2 | 32,8 |
| Respuestas a otras preguntas (tok/s) | 56,9 | 34,9 | no disponible |
| Greedy (tok/s) | 61,1 | no disponible | no disponible |
| Primera palabra, codigo (s) | 0,32 | 0,49 | no disponible |
| Primera palabra, imagen (s) | 0,6 | no disponible | no disponible |
| Lectura de prompt 1.488 / 5.746 / 19.474 tokens (tok/s) | 819 / 1.826 / 1.915 | 718 / 1.902 / 1.949 | no disponible |
| Concurrencia 2 / 4 peticiones (tok/s agregados) | 87,1 / 115,1 | 66,0 / 83,4 | no disponible |
| Primera palabra con 2 / 4 peticiones (s) | 0,4 / 0,5 | no disponible | no disponible |
| Expertos en tarjeta (de 34.816) | 15.515 | 26.504 (94 % de los habituales) | no disponible |
| HumanEval (greedy, sin razonamiento) | 158 de 164 | 157 de 164 | no disponible |
| Perplejidad en 1.022 tokens de Wikipedia | 3,56 (todos los expertos) | 4,48 (expertos fuera de memoria) | no disponible |

No se han publicado en la informacion disponible resultados de MMLU, GSM8K ni otros benchmarks mas alla de HumanEval y la perplejidad citada.

## Requisitos de hardware

- VRAM: 96 GB para `q2tp` (medido en RTX PRO 6000 Blackwell) y 96 GB para `q4tp` con `CMF_GLM_KEEP=fit`; para `q4tp` completo se recomienda memoria de sistema de unos 256 GB ademas de la tarjeta.
- RAM: 176 GB medidos para `q2tp` (136 GB de expertos en RAM); 136 GB minimo sobre el papel segun la model card.
- Disco: 204,9 GB para `q2tp` y 296,1 GB para `q4tp` en NVMe, porque cada arranque lee el fichero completo.
- GPU recomendadas: NVIDIA (RTX PRO 6000 Blackwell 96 GB medido) con el driver, `libnvrtc` y `libcublas` 12.x o 13.x; cualquier GPU con soporte Vulkan (NVIDIA, AMD, Intel) mediante compilacion sin `--features cuda`.
- No cabe en GPU de consumo: el modelo requiere al menos 96 GB de VRAM y cientos de GB de RAM.
- Despliegue: motor `cortiq` 0.9.71 o superior (`cargo install --locked cortiq-cli --features cuda` o sin el flag para Vulkan), con `cortiq run` y `cortiq serve`. No hay soporte publicado para vLLM, llama.cpp, Ollama ni TGI.
- Ajustes relevantes: `CMF_GPU=cuda|vulkan`, `CMF_GLM_CTX=N` (hasta 1.048.576), `CMF_GLM_PROFILE=<ruta>`, `CMF_GLM_ROWS=N`, `CMF_GLM_KEEP=fit`.
- Latencia y throughput: 0,32 s hasta la primera palabra y 59,3 token/s en `q2tp` con CUDA; 87,1 y 115,1 token/s agregados con 2 y 4 peticiones concurrentes.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ling-3.3-flash (inclusionAI) | 560 B totales / 25 B activos | no disponible en esta ficha | no disponible | no disponible en esta ficha | Hugging Face |
| Ling-3.3-flash-cmf q2tp | 560 B totales / 25 B activos | 32.768 por defecto, hasta 1.048.576 | HumanEval 158/164, 59,3 tok/s (CUDA) | MIT | Hugging Face |
| Ling-3.3-flash-cmf q4tp | 560 B totales / 25 B activos | 32.768 por defecto, hasta 1.048.576 | HumanEval 157/164, 46,2 tok/s (CUDA) | MIT | Hugging Face |

No se disponen de datos de modelos comparables de la misma categoria en la informacion proporcionada mas alla del propio modelo base.

## Limitaciones y advertencias

- Riesgo de alucinacion propio de un modelo de lenguaje; no se documentan evaluaciones de fidelidad en la informacion disponible.
- El proceso de cuantizacion degrada la calidad: en Wikipedia, q4tp con expertos fuera de memoria sube la perplejidad a 4,48 frente a 3,56 de q2tp con todos los expertos.
- El rendimiento depende fuertemente del enrutamiento: con `CMF_GLM_KEEP=fit`, las lecturas de prompt sobre temas cuyos expertos estan en disco caen a 307 / 881 / 1.235 token/s.
- Requiere descargar el fichero completo en cada arranque (204,9 GB en q2tp), lo que penaliza el tiempo de inicio y exige almacenamiento NVMe.
- Dependencia de un motor especifico (cortiq en Rust); no hay integraciones estandar con vLLM, llama.cpp, Ollama o TGI.
- La ventana de contexto efectiva esta limitada por `CMF_GLM_CTX` y por las capas que mantienen todas las posiciones (solo 9 de 72), por lo que el maximo de 1.048.576 no se aplica igual a toda la red.
- Idiomas documentados solo en, zh y ru; no se menciona castellano.
- La ficha del modelo no documenta sesgos, datos de entrenamiento ni evaluaciones de seguridad.
- Licencia MIT en el repositorio de cuantizacion; conviene verificar la licencia del modelo base inclusionAI/Ling-3.3-flash antes de uso comercial, ya que no se detalla en la informacion disponible.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/infosave/Ling-3.3-flash-cmf
- Modelo base: https://huggingface.co/inclusionAI/Ling-3.3-flash
- Repositorio del motor CMF: https://github.com/infosave2007/cmf
- Perfil de infosave en Hugging Face: https://huggingface.co/infosave
- Crate de Rust `cortiq-core`: https://crates.io/crates/cortiq-core
