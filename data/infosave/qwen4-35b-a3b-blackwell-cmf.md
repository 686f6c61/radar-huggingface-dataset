# infosave/Qwen4-35B-A3B-Blackwell-cmf

## Resumen

Qwen4-35B-A3B-Blackwell-cmf es una cuantizacion en formato CMF (NVFP4) del modelo MoE Qwen4-35B-A3B de Qwen, publicada por el usuario infosave para tarjetas NVIDIA Blackwell (compute capability 12.0: RTX 50 y RTX PRO Blackwell). El archivo empaqueta los expertos en NVFP4 (formato de 4 bits que los tensor cores de Blackwell multiplican directamente), junto con dos drafters para decodificacion especulativa (DFlash 2 y la propia cabeza MTP del modelo) y el codificador de vision, de modo que el modelo puede procesar imagenes ademas de texto.

La propuesta practica es ejecutar un modelo MoE de 35B parametros totales en una GPU consumer Blackwell de 16 GB: los expertos que no caben en VRAM se paginan desde RAM (pico medido de 15,7 GB en GPU y 36 GB de RAM). Se ejecuta con `cortiq`, un motor de inferencia en Rust sin dependencias de Python, con servidor HTTP compatible con la API de OpenAI. Segun las mediciones del autor, alcanza 480 tok/s en conversacion y 1.130 tok/s en JSON en una RTX PRO 6000 Blackwell, y 435/1.009 tok/s con la misma tarjeta limitada a 16 GB.

La relevancia actual es doble: por un lado, demuestra inferencia NVFP4 real sobre Blackwell con decodificacion especulativa y vision en un unico archivo; por otro, ofrece un camino para servir modelos MoE grandes en hardware consumer con un stack nativo (Rust + CUDA) en lugar de las pilas habituales basadas en Python.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mixture of experts) con cabeza MTP y codificador de vision ViT de 27 bloques (f16) |
| Parametros totales | 35B (nombre del modelo; el reparto exacto no se detalla en la informacion disponible) |
| Parametros activos | A3B, es decir, aproximadamente 3B activos por token |
| Longitud de contexto | Hasta 131.072 tokens (ejemplo de servidor con `CMF_MAX_SEQ=131072`); memoria medida con prompts de hasta 33.000 tokens |
| Tipos de cuantizacion | NVFP4 (FP4) para los expertos; codificador de vision en f16; existe una variante `q4tp` del mismo autor |
| Idiomas soportados | Ingles (en), ruso (ru), chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | CMF (archivo `qwen4-35b-a3b-nvfp4.cmf`), con archivos auxiliares `qwen4-35b-a3b.vision.cmf`, drafters y perfil de enrutado; tamano del repo 34,8 GB |
| Motor de ejecucion | cortiq 0.9.47 o superior (0.9.48 para imagenes), compilado con `--features cuda` |
| Requisitos de GPU | NVIDIA Blackwell, compute capability 12.0; 16 GB de VRAM minimo (24-25 GB para mantener todos los expertos en tarjeta) |
| Requisitos de CUDA | Driver NVIDIA, NVRTC y cuBLAS de CUDA Toolkit 12.8+ (12.9+ para tensor cores FP4); en Windows, DLLs de toolkit 12.x |
| Memoria de sistema | Tabla de n-gramas de 11,4 GB en RAM; pico de 36 GB de RAM con tarjeta de 16 GB |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer con arquitectura de mezcla de expertos: 35.000 millones de parametros totales con unos 3.000 millones activos por token, lo que reduce el coste computacional por token frente a un modelo denso del mismo tamano. Incluye una cabeza MTP (multi-token prediction) que se reutiliza como drafter para decodificacion especulativa, y un codificador de vision ViT de 27 bloques en f16 que habilita la entrada de imagenes (pipeline image-text-to-text).

La cuantizacion CMF de infosave almacena los expertos en NVFP4, el formato de 4 bits que los tensor cores de Blackwell multiplican directamente, evitando el descompresion a punto flotante convencional en el camino critico. El paquete incorpora dos drafters (DFlash 2 y la cabeza MTP del propio modelo) para decodificacion especulativa, ademas de una tabla de n-gramas de 11,4 GB que reside en RAM y un perfil de enrutado de expertos que permite mantener en GPU solo los expertos mas usados y paginar el resto desde memoria del sistema. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto y conversacion multi-turno con modo de razonamiento configurable (`enable_thinking`, `reasoning_effort`, `--no-think`).
- Generacion de codigo: el autor muestra ejemplos de funciones Python y mediciones de perplejidad sobre codigo fuente (2,947 en wikitext-2 frente a 6,787 en wikitext-2, segun el orden indicado en la model card: perplejidad 6,787 en wikitext-2 y 2,947 en codigo).
- Razonamiento multi-paso con modo thinking, activable o desactivable por peticion.
- Vision: lectura de imagenes mediante el codificador ViT incluido (`--image`); sin el archivo de vision el modelo es solo texto. Ejemplo medido: imagen de 1600x1200 leida y respondida en 0,48 s (0,79 s en tarjeta de 16 GB).
- Decodificacion especulativa integrada con dos drafters (DFlash 2 y cabeza MTP).
- Servidor HTTP compatible con la API de OpenAI (`/v1/chat/completions`, `/v1/completions`, `/v1/models`, `/healthz`, streaming SSE).
- Multilingue en ingles, ruso y chino.
- No se menciona soporte explicito de tool calling ni de function calling en la informacion disponible.

## Casos de uso

- Asistente de codigo en estacion de trabajo local: con una RTX 50 de 16 GB y el servidor `cortiq serve`, el modelo atiende peticiones de generacion de funciones y explicaciones tecnicas a 435 tok/s en conversacion y 1.009 tok/s en JSON, sin depender de la nube ni de Python.
- Atencion al cliente automatizada multilingue: el modelo cubre ingles, ruso y chino con contexto configurable hasta 131.072 tokens, lo que permite mantener historiales largos de conversacion en una sola ventana.
- Analisis de documentos e imagenes: el codificador de vision integrado permite responder preguntas sobre capturas, diagramas o fotos (0,48 s por imagen de 1600x1200 en RTX PRO 6000), util en revision de tickets, extraccion de datos de formularios o soporte tecnico con capturas.
- Procesamiento por lotes de prompts largos: con 16.700 tokens de prompt en 0,84 s y 33.400 en 1,70 s, es adecuado para resumen y analisis de documentos extensos en pipelines offline.
- Backend de API interna compatible con OpenAI: cualquier cliente que use el SDK de OpenAI puede apuntar a `http://127.0.0.1:8080/v1` y consumir el modelo sin cambios de codigo, lo que facilita prototipado y pruebas de integracion.
- Razonamiento con control de coste: el modo thinking se activa o desactiva por peticion (`enable_thinking`, `reasoning_effort`), de modo que las tareas simples se resuelven sin gasto de razonamiento y las complejas lo activan.
- Despliegue en entornos sin Python: al ser un binario Rust con CUDA, encaja en imagenes de contenedor minimas y entornos donde instalar PyTorch no es viable.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. El autor proporciona mediciones de inferencia y perplejidad con cortiq 0.9.47 en una RTX PRO 6000 Blackwell (96 GB), una peticion a la vez:

| Metrica | RTX PRO 6000 (96 GB) | Misma tarjeta limitada a 16 GB |
|---|---|---|
| Decode en conversacion (greedy) | 480 tok/s | 435 tok/s |
| Decode en JSON | 1.130 tok/s | 1.009 tok/s |
| Decode en prosa | 371 tok/s | 339 tok/s |
| Prompt de 16.700 tokens | 0,84 s | 1,23 s |
| Prompt de 33.400 tokens | 1,70 s | 2,33 s |
| Pico de memoria de GPU | no disponible | 15,7 GB |
| Pico de memoria de sistema | no disponible | 36 GB |
| Perplejidad en wikitext-2 | 6,787 (frente a 6,818 de `q4tp`) | no disponible |
| Perplejidad en codigo fuente | 2,947 (frente a 2,960 de `q4tp`) | no disponible |
| Imagen 1600x1200 (cortiq 0.9.48) | 0,48 s | 0,79 s |
| Ejecucion sin CUDA (CPU) | no disponible | 8-13 tok/s |

## Requisitos de hardware

- VRAM: minimo 16 GB en GPU Blackwell; con 24-25 GB se mantienen todos los expertos en tarjeta para prompts de hasta 33.000 tokens. Por debajo de 26 GB, los expertos menos usados se paginan desde RAM.
- GPU recomendadas: RTX PRO 6000 Blackwell (unica medida por el autor, con 96 GB y limitada a 16 GB); cualquier RTX 50 o RTX PRO Blackwell con compute capability 12.0 y al menos 16 GB. No funciona en generaciones anteriores (Ampere, Ada) para el camino NVFP4.
- GPU consumer: si cabe en tarjetas RTX 50 de 16 GB, con pico medido de 15,7 GB de VRAM y 36 GB de RAM del sistema.
- Memoria de sistema: la tabla de n-gramas de 11,4 GB reside siempre en RAM; con tarjeta de 16 GB se recomienda al menos 36 GB de RAM.
- Software: driver NVIDIA, CUDA Toolkit 12.8+ (12.9+ para tensor cores FP4), cortiq 0.9.47+ compilado con `--features cuda` (0.9.48+ para imagenes). En Windows, DLLs `nvrtc64_120_0.dll` y `cublas64_12.dll` de un toolkit 12.x; cortiq 0.9.47 no carga las DLLs de 13.x.
- Despliegue: `cortiq run` para CLI y `cortiq serve` como servidor compatible con OpenAI. No se mencionan vLLM, llama.cpp, Ollama ni TGI para este formato CMF; para otras tarjetas, Mac o CPU el autor remite a los archivos de Qwen4-35B-A3B-cmf.
- Latencia y throughput: ver tabla de benchmarks; el primer arranque compila los kernels CUDA (algo mas de un minuto) y los cachea en `~/.cache/cortiq/cuda`.

## Comparativa con modelos similares

No se dispone de datos de benchmarks del modelo base Qwen4-35B-A3B ni de comparaciones con otros modelos en la informacion proporcionada. La unica comparacion interna disponible es frente a la variante `q4tp` del mismo autor:

| Modelo | Parametros | Contexto | Perplejidad wikitext-2 | Perplejidad codigo | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Qwen4-35B-A3B-Blackwell-cmf (NVFP4) | 35B totales / ~3B activos | hasta 131.072 tokens | 6,787 | 2,947 | Apache-2.0 | Hugging Face, formato CMF, solo Blackwell |
| Qwen4-35B-A3B-cmf (`q4tp`) | 35B totales / ~3B activos | no disponible | 6,818 | 2,960 | Apache-2.0 | Hugging Face, formato CMF, multiplataforma |
| Qwen4-35B-A3B (base) | 35B totales / ~3B activos | no disponible | no disponible | no disponible | Apache-2.0 | Hugging Face |

## Limitaciones y advertencias

- Restriccion de hardware severa: solo funciona con GPU NVIDIA Blackwell (compute capability 12.0) para el camino NVFP4; en otras tarjetas, Mac o CPU hay que usar los archivos de Qwen4-35B-A3B-cmf.
- En tarjetas de 16 GB, el rendimiento depende de la paginacion de expertos desde RAM; se requiere RAM del sistema abundante (pico medido de 36 GB) y el throughput cae frente a una tarjeta con todos los expertos en VRAM.
- El servidor `cortiq serve` no comprueba API key por defecto y escucha en todas las interfaces si no se pasa `--host 127.0.0.1`; hay que restringirlo explicitamente en produccion.
- En Windows, cortiq 0.9.47 no carga las DLLs de CUDA 13.x; hay que usar un toolkit 12.x.
- El primer arranque compila kernels CUDA (mas de un minuto); conviene precalentar en la imagen de despliegue.
- La model card no documenta sesgos conocidos, tasas de alucinacion ni evaluaciones de seguridad; al ser una cuantizacion de 4 bits, cabe esperar degradacion adicional frente al modelo base, aunque el autor reporta perplejidades ligeramente mejores que la variante `q4tp`.
- Idiomas cubiertos: ingles, ruso y chino; no se declara soporte de castellano.
- No se menciona soporte de tool calling ni function calling, lo que limita su uso en agentes que dependan de llamadas a herramientas.
- Licencia Apache-2.0: permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen4-35B-A3B antes de desplegar en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/infosave/Qwen4-35B-A3B-Blackwell-cmf
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante multiplataforma: https://huggingface.co/infosave/Qwen4-35B-A3B-cmf
- Repositorio CMF: https://github.com/infosave2007/cmf
- Pagina del autor en Hugging Face: https://huggingface.co/infosave
- Crate cortiq-core en crates.io: https://crates.io/crates/cortiq-core
