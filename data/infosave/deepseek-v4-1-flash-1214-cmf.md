# infosave/DeepSeek-V4.1-Flash-1214-cmf

## Resumen

DeepSeek-V4.1-Flash-1214-cmf es una cuantización en formato CMF del modelo DeepSeek-V4.1-Flash-1214 de DeepSeek, publicada por el usuario infosave. Se trata de un modelo de arquitectura MoE (mixture of experts) con 384 expertos enrutados más uno compartido, de los que se activan 6 por token, y con memoria Engram de n-gramas. El modelo original es multimodal (pipeline image-text-to-text) y está orientado a tareas de código, razonamiento y agentes.

La relevancia de esta ficha radica en que el formato CMF permite ejecutar el modelo completo en GPU mediante el motor cortiq, escrito en Rust y sin dependencias de Python, con soporte para CUDA y Vulkan. El repositorio ofrece cuatro variantes de cuantización (q2tp y q4tp, con recortes específicos para código) que permiten desplegar el modelo en tarjetas de 96 GB (RTX PRO 6000 Blackwell) o incluso en A100 de 40 GB con penalización severa de velocidad.

El tamaño total del repositorio es de 1135,1 GB, con ficheros individuales que van desde 211,6 GB hasta 400,5 GB según la variante. La licencia es MIT y los idiomas declarados son inglés, chino y ruso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts) con 384 expertos enrutados y 1 compartido, 6 activos por token, memoria Engram de n-gramas |
| Parametros totales | no disponible |
| Parametros activos | 6 expertos por token (el numero de parametros activos no se indica) |
| Longitud de contexto | 32 768 posiciones por defecto (`CMF_MAX_SEQ`), configurable mediante `CMF_DSV41_CTX` |
| Tipos de cuantizacion | q2tp-v2 (2 bits por peso con ajuste) y q4tp (4 bits por peso), formato CMF; tambien se menciona GPTQ en las etiquetas |
| Idiomas soportados | en, zh, ru |
| Licencia | MIT |
| Formato de pesos | CMF (ficheros `.cmf` con perfil de enrutamiento `.profile` y checksum `.sha256`) |

## Arquitectura y entrenamiento

El modelo base DeepSeek-V4.1-Flash-1214 emplea una arquitectura de mezcla de expertos con 384 expertos enrutados y uno compartido, activando 6 expertos por token. Incorpora una memoria Engram de n-gramas cuyas tablas se leen desde el host (104 GB en el caso medido), lo que reduce la presión sobre la VRAM. El pipeline declarado es image-text-to-text, por lo que el modelo original es multimodal.

No se dispone en la información proporcionada de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. La cuantización CMF reduce los pesos a 2 o 4 bits por parámetro y añade un perfil de enrutamiento (`.profile`) que registra la frecuencia con la que el router selecciona cada experto; cortiq usa ese perfil para colocar primero en la GPU los expertos más calientes, después en RAM y, por último, leerlos del fichero. Las variantes `code` recortan el número de expertos por capa (192 o 128 de 384) seleccionados con una mezcla de prompts de código (35 % código, 30 % páginas web, 15 % razonamiento, 10 % trazas de agente, 10 % texto general).

## Capacidades

- Generación de texto y razonamiento multi-paso.
- Generación de código en Python, Rust, SQL y JSON; en la medición proporcionada resolvió 8 de 10 tareas de código con `code-q2tp` y 6 de 10 con `code-q4tp`.
- Capacidad multimodal de entrada (image-text-to-text según el pipeline declarado).
- Soporte multilingüe limitado a inglés, chino y ruso.
- Ejecución en GPU mediante CUDA o Vulkan a través del motor cortiq (Rust, sin Python).
- Decodificación especulativa DSpark mediante `CMF_DSV41_SPEC` (desactivada por defecto en tarjetas que no pueden alojar todos los expertos).
- Servidor de inferencia con `cortiq serve`.
- No se menciona soporte explícito de tool calling ni de function calling en la información disponible.

## Casos de uso

- Generación de código en producción: la variante `code-q2tp` está optimizada para prompts de código y resuelve 8 de 10 tareas verificadas (Python, Rust, SQL, JSON y corrección de bugs); puede integrarse en pipelines que requieran inferencia local sin Python.
- Asistencia de programación en estación de trabajo: con una RTX PRO 6000 Blackwell de 96 GB y 176 GB de RAM se obtienen 63,7 tok/s en CUDA sobre una respuesta de código de 256 tokens, suficiente para autocompletado interactivo.
- Despliegue en entornos sin Python: cortiq es un motor Rust con instalación mediante `cargo install --locked cortiq-cli --features cuda`, adecuado para entornos donde no se permite un stack Python.
- Procesamiento multimodal de documentos: el pipeline image-text-to-text permite extraer información de imágenes y texto combinados, con contexto de 32 768 tokens.
- Servicio de inferencia por lotes con `cortiq serve`: diez tareas cortas medidas a 15,7–51,2 tok/s en `code-q2tp`, apto para cargas moderadas de servidor.
- Evaluación de cuantizaciones en investigación: las cuatro variantes (q2tp/q4tp, con y sin recorte de expertos) permiten comparar el impacto de la cuantización en perplejidad (12,96 frente a 22,95 en wiki.test.raw) y en tareas resueltas.
- Ejecución en hardware no NVIDIA: el backend Vulkan permite ejecutar el modelo en GPU AMD o Intel, con 28,3 tok/s medidos en la RTX PRO 6000 frente a 63,7 tok/s en CUDA.

## Benchmarks y rendimiento

| Metrica | code-q2tp | code-q4tp |
|---|---:|---:|
| Decode, respuesta de codigo de 256 tokens (CUDA), tok/s | 63,7 | 60,7 |
| Decode con Vulkan, tok/s | 28,3 | no disponible |
| Arranque con fichero en cache de pagina, s | 10,9 | 9,3 |
| Decode via `cortiq serve`, 10 tareas cortas, tok/s | 15,7–51,2 | 17–52 |
| Perplejidad wiki.test.raw / code | 12,96 / 4,25 | 22,95 / 5,06 |
| Tareas resueltas de 10 | 8 | 6 |

Mediciones realizadas en una NVIDIA RTX PRO 6000 Blackwell (96 GB) con 176 GB de RAM, decodificación greedily y una petición a la vez. En una A100 de 40 GB con 83 GB de RAM, `code-q4tp` alcanzó 1,3 tok/s porque los expertos que no caben en GPU ni en RAM se leen del fichero en cada token. Las variantes completas (`dsv41-1214-q2tp.cmf` y `dsv41-1214-q4tp.cmf`) no se ejecutaron en el banco de pruebas por falta de hardware.

## Requisitos de hardware

- VRAM: la variante `code-q2tp` ocupa 98,8 GB en la RTX PRO 6000 Blackwell de 96 GB (el build usa casi toda la tarjeta); `code-q4tp` se midió también en A100 de 40 GB con 83 GB de RAM, a 1,3 tok/s.
- RAM del sistema: 176 GB medidos, con un nivel de RAM de unos 10 GB de expertos y la caché de página de las tablas Engram (104 GB).
- Disco: 214 GB para un fichero de código en NVMe; el primer arranque lee todo el fichero.
- GPU recomendadas: NVIDIA RTX PRO 6000 Blackwell (96 GB) para rendimiento medido; A100 40 GB funciona pero con degradación severa; Vulkan permite NVIDIA, AMD e Intel.
- Librerías CUDA: `libcuda`, `libnvrtc` y `libcublas` 12.x en el path; no requiere el CUDA toolkit para compilar.
- Despliegue: cortiq 0.9.46 o superior con `--features cuda`, o binarios de release con Vulkan; no hay soporte mencionado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 63,7 tok/s en CUDA y 28,3 tok/s en Vulkan sobre RTX PRO 6000; arranque de 9,3–10,9 s con el fichero en caché de página.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214-cmf (esta ficha) | MoE, 384+1 expertos, 6 activos | 32 768 | MIT | CMF (q2tp/q4tp) | Motor cortiq en Rust, CUDA/Vulkan |
| DeepSeek-V4.1-Flash-1214 (base) | MoE, 384+1 expertos, 6 activos | no disponible | no disponible | safetensors (presumible) | Modelo original de DeepSeek |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparativos en la informacion proporcionada |

No se dispone en la información proporcionada de benchmarks ni especificaciones de modelos alternativos comparables de la misma categoría.

## Limitaciones y advertencias

- Las variantes `code` recortan expertos: el corte de 192 expertos retiene el 87 % del peso de enrutamiento en código y el 73 % en texto general; el de 128 retiene el 74 % y el 55 %, y falla en nombres copiados y en idiomas distintos del inglés.
- Los idiomas soportados son únicamente inglés, chino y ruso; no se declara español.
- La variante `code-q2tp` tiene una perplejidad de 12,96 en wiki.test.raw frente a 22,95 de `code-q4tp`, pero resuelve más tareas (8 frente a 6); la elección implica un compromiso entre fidelidad y capacidad.
- En tarjetas con menos VRAM o RAM que el tamaño del modelo, los expertos se leen del fichero en cada token, con caídas de rendimiento drásticas (1,3 tok/s en A100 40 GB).
- La decodificación especulativa DSpark está desactivada por defecto en tarjetas que no pueden alojar todos los expertos; activada con `auto` dio 52,8 tok/s frente a 63,7 tok/s sin ella.
- Las variantes completas (309,7 GB y 400,5 GB) no se han ejecutado en el banco de pruebas, por lo que su rendimiento real no está verificado.
- El repositorio ocupa 1135,1 GB y un solo fichero de código requiere 214 GB de disco NVMe.
- Riesgo de alucinación y sesgos: no se documentan en la información disponible.
- La licencia MIT permite uso comercial, pero conviene verificar la licencia del modelo base DeepSeek-V4.1-Flash-1214, que no se indica en la información proporcionada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/infosave/DeepSeek-V4.1-Flash-1214-cmf
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Repositorio CMF: https://github.com/infosave2007/cmf
- Perfil del autor en Hugging Face: https://huggingface.co/infosave
- Crate cortiq-core: https://crates.io/crates/cortiq-core
