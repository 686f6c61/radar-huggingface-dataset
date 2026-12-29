# Elorenzojr/Tensor-Pascal-Image

## Resumen

Tensor Pascal Image es un conjunto de parches y kernels CUDA publicados por Tensor Games (bajo el identificador de build `pascal-image-v1.0`) para el proyecto stable-diffusion.cpp y su librería ggml. No es un modelo de IA en sentido estricto: no incluye pesos ni binarios, sino el código fuente y los parches necesarios para que modelos de generación de imágenes cuantizados en INT8 y W4A8 se ejecuten de forma eficiente en tarjetas NVIDIA Tesla P100, una GPU Pascal que carece de instrucciones nativas de producto punto entero y, por tanto, empeora el rendimiento de las cargas de 4 y 8 bits.

El problema que resuelve es concreto: el hardware P100 (arquitectura `sm_60`) no dispone de las instrucciones de dot product entero introducidas posteriormente en arquitecturas NVIDIA, de modo que los modelos cuantizados en 4 y 8 bits acaban recurriendo a emulación lenta. Tensor Pascal Image reimplementa esos productos en aritmética FP16 nativa de la tarjeta y añade la posibilidad de repartir el cálculo de una misma imagen entre dos P100, lo que reduce el tiempo por imagen de MiniMax-H3-Image (W4A8, 960x1216, 6 pasos) de 304 segundos con la versión estándar a 66,3 segundos con dos tarjetas y todas las optimizaciones activas.

La relevancia actual es de nicho pero muy marcada para quienes conservan infraestructura Pascal: permite seguir utilizando P100 (16 GB) en flujos de generación de imágenes modernos con un factor de aceleración aproximado de 4,6x respecto a la implementación estándar en el caso medido. La licencia es MIT, se soporta Linux x86-64 con CUDA 12.x (CUDA 13 eliminó el soporte de Pascal) y el alcance de los modelos tratados se limita a MiniMax-H3-Image y Qwen-Image 2.1 Turbo.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No aplica (proyecto de kernels CUDA y parches para stable-diffusion.cpp/ggml, no un modelo neuronal) |
| Parametros totales | No disponible |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | INT8, W4A8 (soportados mediante productos exactos en FP16 y kernels "fold") |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | No aplica: es una release de código fuente (`.tar.gz`, `.patch`), sin pesos; los modelos compatibles se cargan en `.safetensors` (p. ej. `minimax_h3_image_pruned_w4a8.safetensors`) |

## Arquitectura y entrenamiento

No es un modelo entrenado. Se trata de un fork/parche de stable-diffusion.cpp y ggml con kernels CUDA escritos a mano para `sm_60` (Pascal). Los componentes principales son: productos exactos INT8 calculados en FP16 con un guardia de exactitud en tiempo de ejecución y un modo de comprobación; una partición en dos tarjetas de una misma imagen; intercambio de filas K/V en 8 bits solapado con la computación; y la conexión de los kernels "fold" (procedentes de [Kmic-68/llama.cpp](https://github.com/Kmic-68/llama.cpp)) a pesos INT8 y W4A8.

La división de contribuciones distingue dos bloques: upstream (stable-diffusion.cpp y ggml) aportan modelos, samplers, formatos y backends; el fork Kmic-68/llama.cpp aporta el producto matricial "fold" en FP16, la atención "fold" y el código máquina de ambos, que constituyen la mayor parte de las líneas añadidas. Tensor Games adapta y conecta esos kernels en stable-diffusion.cpp y aporta el resto de piezas anteriores. No existen datos de entrenamiento, número de tokens, RLHF/DPO ni innovaciones de tipo decodificación especulativa o attention linear en la información proporcionada.

## Capacidades

- Ejecución de modelos de generación de imágenes (difusión) cuantizados en INT8 y W4A8 sobre GPU Tesla P100.
- Generación de una misma imagen repartida entre dos P100 (`--backend "diffusion=cuda0,te=cuda1,vae=cuda1"`).
- Atención "fold" acelerada para modelos con formas compatibles (`--diffusion-fa`).
- Productos exactos INT8 en FP16 con guardia de exactitud en runtime y modo de verificación de igualdad bit a bit.
- Solapamiento del intercambio de filas K/V en 8 bits con la computación.
- Proporciona tiempos medidos para MiniMax-H3-Image (W4A8, 960x1216, 6 pasos) y Qwen-Image 2.1 Turbo.
- No ofrece: generación de texto, razonamiento, tool calling, agentes ni capacidades multilingües (no aplica).

## Casos de uso

- Inferencia de generación de imágenes en parques de tarjetas P100: el modo de dos tarjetas permite reducir por debajo de 70 segundos la generación de imágenes de 960x1216 con MiniMax-H3-Image (W4A8) en hardware Pascal, frente a los 304 segundos del stable-diffusion.cpp estándar.
- Migración de pipelines existentes en CUDA 12.x: proyectos que ya operan con stable-diffusion.cpp y P100 pueden aplicar los parches sobre los commits upstream `da36a8e` y `9bad7ce` sin reescribir su stack de inferencia.
- Investigación en cuantización de modelos de difusión: el modo de comprobación de exactitud permite validar que los productos INT8 en FP16 son idénticos bit a bit y separar el efecto de cada optimización en las métricas de PSNR.
- Documentación de rendimiento comparativo en hardware antiguo: el directorio `docs/PERFORMANCE.md` y el `docs/CONTRIBUTIONS.md` sirven como referencia reproducible de tiempos y contribuciones por componente.
- Despliegue en infraestructura de bajo coste: tarjetas P100 de segunda mano con 16 GB pueden sostener cargas de imagen con Qwen-Image 2.1 Turbo (reducción de 157,8 a 139,5 segundos con el kernel de atención) sin migrar a GPU más recientes.
- Validación de calidad visual frente a velocidad: la documentación reporta PSNR de 36,5 a 39,1 dB cuando se activa el modo más rápido frente a las salidas idénticas bit a bit, lo que permite fijar niveles de calidad aceptables en producción.

## Benchmarks y rendimiento

Medidos en Tesla P100-PCIE-16GB con MiniMax-H3-Image (W4A8), 960x1216 píxeles y 6 pasos:

| Configuracion | Segundos por imagen | Nota de calidad |
|---|---|---|
| stable-diffusion.cpp estándar, una P100 | 304 | Salida de referencia |
| Productos FP16 exactos de Tensor Pascal Image, una P100 | 180,5 | Idéntica bit a bit a la referencia |
| Dos P100 cooperando en la misma imagen | 121,8 | Idéntica bit a bit a la referencia |
| Tensor Pascal Image completo, dos P100 | 66,3 | PSNR de 36,5 a 39,1 dB frente a las anteriores |

Otro dato reportado: Qwen-Image 2.1 Turbo pasa de 157,8 a 139,5 segundos con el kernel de atención. No se han publicado resultados de benchmarks en la información disponible para MMLU, HumanEval u otros (no aplican, al tratarse de un proyecto de kernels y no de un modelo de lenguaje).

## Requisitos de hardware

- GPU soportadas: dos Tesla P100-PCIE-16GB (`sm_60`), que es la configuración desarrollada, probada y usada; una P100 funciona pero es más lenta; Tesla P100 SXM2 y Quadro GP100 son de la misma arquitectura pero no están probadas; el resto de Pascal (GTX serie 10, P40, P4) no está soportado porque `sm_61` tiene FP16 lento.
- GPU recomendadas: Tesla P100 (PCIe o SXM2) para este proyecto; para GPU NVIDIA más recientes, AMD, Intel o Apple se recomienda usar el stable-diffusion.cpp estándar.
- VRAM: depende del modelo cargado, no se especifica una cifra fija; los modelos de ejemplo son MiniMax-H3-Image (W4A8) y Qwen-Image 2.1 Turbo con VAE FP16 y text encoder INT8.
- No cabe en GPU de consumo NVIDIA del rango soportado (las GTX 10 no son compatibles); no hay datos de consumo en Ampere/Ada RTX 4090 porque no aplica el proyecto.
- Requisitos de software: Linux x86-64, driver NVIDIA serie 580, CUDA 12.x (probado con 12.9); CUDA 13 eliminó el soporte de Pascal. Compilación con `cmake -DCMAKE_CUDA_ARCHITECTURES=60`.
- Despliegue: build con CMake y Ninja; ejecución mediante `sd-cli` con los flags `--diffusion-model`, `--vae`, `--llm`, `--backend`, `--params-backend`, `--diffusion-fa`, `--steps 6 --sampling-method euler --sigmas minimax-h3-image`.
- Latencia y throughput: aproximadamente 66,3 segundos por imagen en modo completo con dos P100 (MiniMax-H3-Image, W4A8, 960x1216, 6 pasos); el modo exacto bit a bit tarda 121,8 segundos con dos tarjetas.

## Comparativa con modelos similares

| Proyecto | Tipo | Hardware objetivo | Optimizaciones clave | Licencia |
|---|---|---|---|---|
| Tensor Pascal Image (`pascal-image-v1.0`) | Parches y kernels sobre stable-diffusion.cpp/ggml | Tesla P100 (`sm_60`) | Productos INT8 exactos en FP16, split de dos tarjetas, kernel de atención fold | MIT |
| stable-diffusion.cpp estándar | Implementación de inferencia de difusión | GPU NVIDIA variadas | Backend CUDA general, sin kernels específicos Pascal | MIT (según el proyecto upstream) |
| Kmic-68/llama.cpp | Fork con kernels Pascal | Tesla P100 (`sm_60`) | Producto matricial "fold" en FP16, atención "fold", código máquina a mano | No disponible en la información proporcionada |

No disponible en la información proporcionada: comparativas frente a otros frameworks como ComfyUI, Diffusers o TensorRT, ni frente a modelos generativos alternativos en términos de calidad.

## Limitaciones y advertencias

- La release no incluye pesos ni binarios: es solo código fuente (`.tar.gz` y parches), por lo que el usuario debe obtener los modelos aparte.
- El modo más rápido (66,3 s) no es bit a bit idéntico a la referencia: sacrifica exactitud a cambio de velocidad con PSNR de 36,5 a 39,1 dB. Solo las tres primeras filas de la tabla de resultados producen salidas idénticas bit a bit.
- Soporte de hardware muy restringido: solo dos P100-PCIE-16GB es la configuración probada; SXM2 y Quadro GP100 no están probados; otras Pascal no funcionan por su FP16 lento; GPU modernas, AMD, Intel y Apple no están soportadas por este fork (usar el upstream).
- Requiere CUDA 12.x: CUDA 13 eliminó el soporte de Pascal, por tanto no es viable con versiones posteriores.
- El modo de dos tarjetas solo aplica a MiniMax-H3-Image; los productos INT8 aplican a pesos INT8 y W4A8 en general; el kernel de atención aplica a modelos con formas apropiadas.
- Alcance de modelos validado limitado a MiniMax-H3-Image y Qwen-Image 2.1 Turbo.
- Es un fork independiente no afiliado ni respaldado por stable-diffusion.cpp, ggml, MiniMax, Qwen ni NVIDIA; los problemas deben reportarse a sus autores y no a esos proyectos.
- La ejecución de referencia del autor usa su propio programa, no `sd-cli`, por lo que el ejemplo con `sd-cli` no reproduce necesariamente los mismos tiempos.
- No hay datos sobre sesgos, porque no es un modelo. Riesgo de alucinación no aplica (no es un LLM).
- El número de descargas y likes del repositorio es 0 y el tamaño del repo es 0,0 GB, por lo que el proyecto no tiene aún tracción ni validación de la comunidad en el momento de redactar esta ficha.

## Enlaces

- Hugging Face: https://huggingface.co/Elorenzojr/Tensor-Pascal-Image
- Sitio de Tensor Games: https://arcade.tensorgames.org
- Repositorio upstream: https://github.com/leejet/stable-diffusion.cpp
- Fork de kernels Pascal: https://github.com/Kmic-68/llama.cpp
- Documentación de rendimiento: [docs/PERFORMANCE.md](https://huggingface.co/Elorenzojr/Tensor-Pascal-Image/blob/main/docs/PERFORMANCE.md)
- Documentación de contribuciones: [docs/CONTRIBUTIONS.md](https://huggingface.co/Elorenzojr/Tensor-Pascal-Image/blob/main/docs/CONTRIBUTIONS.md)
- Archivo de código fuente: https://huggingface.co/Elorenzojr/Tensor-Pascal-Image/resolve/main/pascal-image-v1.0-src.tar.gz
- Parche para stable-diffusion.cpp: https://huggingface.co/Elorenzojr/Tensor-Pascal-Image/resolve/main/patches/pascal-image-v1.0-stable-diffusion.cpp.patch
- Parche para ggml: https://huggingface.co/Elorenzojr/Tensor-Pascal-Image/resolve/main/patches/pascal-image-v1.0-ggml.patch
- Checksums: https://huggingface.co/Elorenzojr/Tensor-Pascal-Image/resolve/main/SHA256SUMS
