# infosave/FLiTo-cmf

## Resumen

FLiTo-cmf es un empaquetado en formato CMF del modelo FLiTo de Apple, un generador de un solo paso (*one-step*) de imagen a 3D. A partir de una única fotografía de un objeto con el fondo recortado, el modelo predice los tokens latentes del tokenizador LiTo y los decodifica en gaussianas 3D con color dependiente de la vista. El repositorio está publicado por el usuario `infosave` y no por Apple: se trata de una redistribución cuantizada del modelo original `apple/FLiTo`, orientada al motor de inferencia `cortiq`, escrito en Rust y sin dependencias de Python ni de frameworks de ML.

La contribución práctica de este empaquetado es triple: reúne en un único archivo el generador de un paso, los decodificadores de vóxeles y de gaussianas del tokenizador LiTo, el codificador de imagen DINOv2 ViT-L/14 con *registers* y el decodificador de estructura dispersa de TRELLIS; reduce el peso a 2,50 GB en 16 bits o 1,50 GB con proyecciones de bloque de 8 bits; y ofrece backend CUDA, Metal y Vulkan. Según las mediciones del autor, en una NVIDIA RTX PRO 4000 Blackwell (24 GB) procesa una imagen en 0,593 s hasta obtener unas 570 000 gaussianas en memoria de host, mientras que en un MacBook Air M4 tarda 17,5 s con un pico de 5,9 GB de memoria.

Es relevante para desarrolladores que necesitan un pipeline de reconstrucción 3D monocular de baja latencia y sin stack Python, desplegable como binario nativo. La licencia heredada de Apple (Apple Machine Learning Research Model) restringe el uso a investigación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline híbrido de un paso: codificador de imagen DINOv2 ViT-L/14 con registers + generador one-step de tokens latentes LiTo + decodificador de vóxeles (tokenizador LiTo + decodificador de estructura dispersa de TRELLIS) + decodificador de gaussianas 3D con armónicos esféricos de tercer orden |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica: entrada de una imagen) |
| Tipos de cuantizacion | 16 bits (f16, por defecto) y proyecciones de bloque de 8 bits (q8_2f); en la variante de 8 bits, decodificadores, normas y embeddings permanecen en 16 bits |
| Idiomas soportados | no disponible (no es un modelo de lenguaje; la entrada es una imagen) |
| Licencia | apple-amlr (Apple Machine Learning Research Model License), uso exclusivo de investigación |
| Formato de pesos | CMF (archivo único propietario del motor cortiq); salida en PLY con gaussianas 3D y armónicos esféricos de tercer orden |

## Arquitectura y entrenamiento

El modelo no es un transformer de lenguaje, sino una cadena de módulos de visión y generación 3D. La entrada es una imagen PNG o WebP con transparencia que marca el objeto; DINOv2 ViT-L/14 con registers (licencia Apache-2.0) la codifica en parches y características. Sobre esas características, un generador de un solo paso produce los tokens latentes del tokenizador LiTo, evitando la difusión iterativa. Esos latentes se decodifican en dos ramas: una de vóxeles, que combina el decodificador de vóxeles de LiTo con el decodificador de estructura dispersa de TRELLIS (licencia MIT), y una de gaussianas, que produce las gaussianas 3D con color dependiente de la vista representadas mediante armónicos esféricos de tercer orden.

No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO; el repositorio es una cuantización del modelo original de Apple y no documenta el entrenamiento. La innovación destacable es la generación en un único paso y el empaquetado en un solo archivo CMF que integra todos los módulos. El autor reporta que el archivo f16 está más cerca del float32 de referencia que la propia demo bfloat16 del lanzamiento: 1,8 % de desviación del latente frente al 12,4 % de la demo, e IoU de celdas ocupadas de 1,000 frente a 0,958.

## Capacidades

- Reconstrucción 3D monocular en un solo paso: de una imagen con fondo recortado a unas 570 000 gaussianas 3D con armónicos esféricos de tercer orden.
- Generación de color dependiente de la vista, compatible con visores de 3D Gaussian Splatting estándar mediante salida en formato PLY.
- Inferencia en un único paso, sin bucle de difusión, con latencias de 0,593 s por imagen en CUDA (RTX PRO 4000 Blackwell) y 17,5 s en Metal (MacBook Air M4).
- Procesamiento por lotes: varios `--input` se ejecutan con una sola carga del modelo y escriben en un directorio de salida.
- Renderizado integrado de una tira de cuatro vistas del resultado (`--render`, `--views`, `--size`).
- Control de la semilla de ruido (`--seed`) para reproducibilidad.
- Backends de cómputo CUDA, Metal y Vulkan mediante el motor cortiq.
- No dispone de generación de texto, razonamiento, código, matemáticas, tool calling, capacidades de agente ni soporte multilingüe, por no ser un modelo de lenguaje.

## Casos de uso

- Prototipado de activos 3D para videojuegos y realidad aumentada: a partir de una captura del objeto con el fondo recortado, el modelo produce en menos de un segundo (CUDA) un PLY de gaussianas que se carga directamente en un visor de 3D Gaussian Splatting para evaluar la forma y el color.
- Catálogo de comercio electrónico con vistas 3D: procesar por lotes las fotografías de producto de un directorio con una sola carga del modelo y generar representaciones 3D navegables para fichas de producto, aprovechando la salida `--render` para obtener vistas previas.
- Escaneo 3D en dispositivos de borde: el backend Metal permite ejecutar la reconstrucción en un MacBook Air M4 con 5,9 GB de pico de memoria, útil para aplicaciones de escritorio en macOS sin GPU dedicada.
- Investigación en generación 3D: el repositorio sirve como referencia cuantizada para comparar fidelidad frente a float32 (1,8 % de desviación del latente) y estudiar el efecto de la cuantización de proyecciones de bloque a 8 bits.
- Integración en pipelines nativos sin Python: al ser un binario Rust (`cortiq-cli`) con backend CUDA, Metal o Vulkan, se puede invocar desde scripts de CI/CD o servicios de línea de comandos para convertir imágenes en activos 3D dentro de un flujo de build.
- Digitalización de patrimonio o piezas físicas: fotografiar un objeto aislado y obtener una malla de gaussianas para documentación o visualización interactiva, siempre en el marco de uso de investigación que impone la licencia.

## Benchmarks y rendimiento

El autor publica mediciones de fidelidad y de tiempos, no benchmarks académicos estándar (MMLU, HumanEval, GSM8K no aplican a este modelo). Los datos disponibles son:

| Metrica | f16 en CUDA | Demo bf16 |
|---|---:|---:|
| Desviacion del latente frente a float32 | 1,8 % | 12,4 % |
| IoU de celdas ocupadas | 1,000 | 0,958 |
| PSNR de vistas frente a float32 (dB) | 57,6–61,4 | no disponible |

De la imagen a las gaussianas en un solo paso, el archivo f16 en CUDA queda a 2,6 % del latente float32 y mantiene las celdas ocupadas con IoU 0,993. Sobre las 8 imágenes de ejemplo, las vistas del archivo f16 en Metal están a 36,6–57,6 dB de las de CUDA, y las del archivo q8_2f a 22,9–41,5 dB de las del f16.

Desglose de tiempos por etapa en NVIDIA RTX PRO 4000 Blackwell (24 GB, límite de 145 W), media de 8 imágenes con el modelo cargado:

| Etapa | Tiempo (s) |
|---|---:|
| Codificador de imagen (DINOv2 + parches) | 0,035 |
| Generador (un paso) | 0,394 |
| Voxeles (decodificador de voxeles + TRELLIS) | 0,056 |
| Gaussianas (decodificador de gaussianas) | 0,108 |
| Total | 0,593 (rango 0,572–0,618) |

La primera imagen de un proceso tarda 2,1 s porque se compilan los kernels para la tarjeta. La escritura del PLY (0,1–0,2 s) no está incluida. En MacBook Air M4 (GPU de 10 núcleos, Metal) el tiempo es de 17,5 s por imagen con 5,9 GB de pico de memoria.

## Requisitos de hardware

- VRAM estimada: no se publica una cifra de VRAM; el autor reporta 5,9 GB de pico de memoria en MacBook Air M4 con Metal. Los archivos pesan 2,50 GB (f16) y 1,50 GB (q8_2f), y la variante de 8 bits se ensancha a 16 bits al cargar, por lo que el consumo en GPU es el mismo.
- GPU recomendadas: NVIDIA RTX PRO 4000 Blackwell (24 GB) con backend CUDA, con 0,593 s por imagen; Apple M4 con GPU de 10 núcleos y backend Metal, con 17,5 s por imagen.
- GPU de consumo: el modelo cabe en un MacBook Air M4; no se dispone de mediciones en GPUs de consumo NVIDIA (RTX 4090, etc.).
- Opciones de despliegue: motor `cortiq` (Rust) mediante `cargo install --locked cortiq-cli` (versión 0.9.63 o superior), con `--features cuda` para el backend CUDA (`CMF_GPU=cuda`) y Metal integrado en macOS; hay binarios precompilados para Linux, macOS y Windows en la página de releases. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 0,593 s por imagen en CUDA (rango 0,572–0,618) y 17,5 s por imagen en Metal; la primera imagen de un proceso añade 2,1 s de compilación de kernels.

## Comparativa con modelos similares

| Modelo | Enfoque | Parametros | Licencia | Disponibilidad |
|---|---|---|---|---|
| FLiTo-cmf (infosave) | Imagen a 3D en un paso, empaquetado CMF para cortiq | no disponible | apple-amlr (solo investigación) | Hugging Face, 0 descargas |
| apple/FLiTo | Imagen a 3D en un paso, modelo original | no disponible | apple-amlr | Hugging Face (modelo base) |
| TRELLIS | Generación 3D con decodificador de estructura dispersa | no disponible | MIT (según el empaquetado) | usado como componente |
| LiTo | Tokenizador 3D con decodificadores de vóxeles y gaussianas | no disponible | no disponible | usado como componente |

No se dispone de datos de parámetros ni de benchmarks comparativos frente a otros modelos de imagen a 3D, por lo que la comparación se limita a enfoque, licencia y disponibilidad.

## Limitaciones y advertencias

- Licencia apple-amlr: uso exclusivo de investigación; no se permite uso comercial sin autorización de Apple.
- El repositorio es una cuantización de terceros (`infosave`), no una publicación oficial de Apple; la validez de los resultados depende de la fidelidad de la cuantización.
- La entrada debe ser una imagen con el fondo recortado mediante transparencia (PNG o WebP); no se documenta manejo de fondos complejos.
- La variante q8_2f conserva la forma de los objetos pero degrada los detalles finos: sus vistas quedan a 22,9–41,5 dB de las del f16.
- No hay datos sobre sesgos, idiomas ni alucinación porque el modelo no procesa texto; los riesgos se limitan a artefactos geométricos y de color en la reconstrucción 3D.
- El formato CMF es propietario del motor cortiq: no es portable a otros ecosistemas sin conversión.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin evidencia de uso en producción.
- La primera inferencia de cada proceso añade 2,1 s por compilación de kernels en CUDA.

## Enlaces

- Hugging Face: https://huggingface.co/infosave/FLiTo-cmf
- Modelo base: https://huggingface.co/apple/FLiTo
- Repositorio del motor CMF: https://github.com/infosave2007/cmf
- Releases de cortiq: https://github.com/infosave2007/cmf/releases
- Crate cortiq-core: https://crates.io/crates/cortiq-core
- Perfil del autor: https://huggingface.co/infosave
- Paper referenciado en los tags: arxiv:2612.29504 (no verificado en la información disponible)
