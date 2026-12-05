# datGryphon/Bonsai-Image-Ternary-4B-GGUF

## Resumen

Bonsai Image Ternary 4B GGUF es una conversión del punto de control MLX de Bonsai Image Ternary 4B de Prism ML a formato GGUF para inferencia nativa con GGML. No se trata de un modelo de lenguaje, sino del transformer de difusión (diffusion transformer) de una pipeline de generación de imágenes de texto a imagen, concretamente la arquitectura FLUX.2 Klein 4B. El repositorio contiene únicamente el componente de difusión, no la pipeline completa: requiere un codificador de texto Qwen3-4B en GGUF y un decodificador FLUX.2 (TAEF2 en las pruebas del autor) que no se incluyen.

El interés de esta publicación reside en su enfoque de cuantización extrema: los módulos ternarios originales se reempaquetan en bloques Q2_0 estándar sin alterar los valores decodificados de los pesos, lo que permite ejecutar un modelo de difusión de 3.875 millones de parámetros en CPU convencional, incluso en un teléfono Android mediante Termux. El autor documenta una validación independiente que verifica los 369 tensores de origen y los 149 de salida con error absoluto cero en la reconstrucción de los módulos ternarios.

La relevancia actual es la demostración de que es viable llevar generación de imágenes por difusión a dispositivos de gama media sin GPU dedicada, a costa de tiempos de inferencia muy elevados (más de 20 minutos para 512×512 en un Snapdragon 855). La licencia Apache 2.0 facilita su uso comercial, aunque la calidad y la paridad numérica con la implementación MLX original no están establecidas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FLUX.2 Klein 4B (diffusion transformer) |
| Parametros totales | 3.875.544.576 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de difusion, no de texto) |
| Tipos de cuantizacion | Q2_0 (80 tensores) y BF16 (69 tensores) |
| Idiomas soportados | no disponible (generacion de imagenes) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (Q2_0 y BF16) |
| Tamano del repo | 1.4 GB |
| Tamano del archivo principal | 1.425.237.600 bytes (1.33 GiB) |
| Modulos ternarios de origen | 100 |
| Tensores de salida Q2_0 | 80 |
| Tensores de salida BF16 | 69 |
| Modelo base | prism-ml/bonsai-image-ternary-4B-mlx-2bit |
| SHA256 | d86afef2cdcd1e8da060072faad49f8daf5ed41274fa715805450af4d8e9e46a |

## Arquitectura y entrenamiento

El modelo subyacente es un diffusion transformer de la familia FLUX.2 Klein con 4B de parámetros, entrenado por Prism ML. La conversión de este repositorio no modifica los pesos entrenados: reempaqueta los 100 módulos ternarios del checkpoint MLX original en 80 tensores Q2_0, dividiendo cada grupo MLX de 128 pesos en dos bloques estándar Q2_0 de 64 pesos con escalas FP16 idénticas. La fusión QKV explica la reducción del número de tensores. Los 69 tensores que ya eran BF16 en el origen conservan sus bits originales, incluida una permutación de filas necesaria para la capa final de normalización adaptativa.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO, ya que la model card de esta conversión remite a la del modelo original de Prism ML y no detalla esos datos. La innovación técnica destacable es la preservación exacta de los valores decodificados de los pesos ternarios tras la conversión a Q2_0, verificada con un validador independiente que reporta error absoluto cero en la reconstrucción de cada módulo ternario. El mapeo de tensores BFL se adaptó del proyecto llmedge de Aatricks.

## Capacidades

- Generación de imágenes de texto a imagen mediante difusión, con 4 pasos de muestreo Euler en la configuración probada.
- Inferencia en CPU pura, sin necesidad de GPU, gracias al formato GGUF y al soporte de stable-diffusion.cpp con backend CPU.
- Ejecución en dispositivos móviles ARM64 (probado en OnePlus 7 Pro con Snapdragon 855 bajo Android/Termux) y en x86-64.
- Compatibilidad con decodificadores FLUX.2, como TAEF2, y con codificadores de texto Qwen3-4B en GGUF.
- Soporte de mmap y de vae-tiling para reducir el consumo de memoria.
- No incluye capacidades de texto, razonamiento, código, tool calling ni agentes: es exclusivamente un componente de difusión.
- No se documentan capacidades multilingües ni de otro tipo.

## Casos de uso

- Generación de imágenes en dispositivos móviles sin conexión: el modelo puede ejecutarse íntegramente en un teléfono Android de gama media mediante Termux y stable-diffusion.cpp, útil para aplicaciones de demostración o prototipos que no dependan de la nube.
- Prototipado de pipelines de difusión en CPU: desarrolladores que quieran experimentar con FLUX.2 Klein sin GPU pueden usar este GGUF para validar flujos de trabajo antes de escalar a hardware superior.
- Investigación sobre cuantización extrema: el repositorio sirve como referencia reproducible para estudiar el impacto del empaquetado ternario a Q2_0 en modelos de difusión, con validación tensor a tensor incluida.
- Educación y docencia: permite ilustrar el funcionamiento de un diffusion transformer y del formato GGUF en entornos con recursos limitados.
- Pruebas de integración con stable-diffusion.cpp: útil para verificar la compatibilidad de nuevos decodificadores o codificadores de texto con el backend GGML en CPU.
- Experimentación con generación de imágenes de baja resolución (256×256) en hardware modesto, donde los tiempos de inferencia son más asumibles (unos 10,5 minutos en el dispositivo probado).
- Evaluación de paridad numérica entre implementaciones MLX y GGML, aunque el autor advierte que esa paridad no se ha establecido.

## Benchmarks y rendimiento

El autor publica mediciones de inferencia en CPU sobre un OnePlus 7 Pro (Snapdragon 855, Android/Termux), con cuatro hilos, cuatro pasos Euler, condicionamiento Qwen3-4B Q4_K_S y decodificación TAEF2. Son mediciones de una sola ejecución y con prompts distintos en cada resolución, no una comparación controlada.

| Resolucion | Condicionamiento | Denoising | Decodificacion | Tiempo total |
|---|---:|---:|---:|---:|
| 256 × 256 | 60,04 s | 566,96 s | 3,86 s | 631,79 s |
| 512 × 512 | 60,10 s | 1146,14 s | 32,87 s | 1240 s |

La ejecución a 512×512 registró un pico de RSS de proceso de 1790,80 MiB (VmHWM) sin swap. El autor aclara que no es una medida de memoria total del sistema ni un requisito mínimo de hardware.

No se han publicado resultados de benchmarks de calidad de imagen (FID, CLIP score u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en el escenario probado (inferencia en CPU). El pico de memoria del proceso a 512×512 fue de 1790,80 MiB de RSS.
- GPU recomendadas: no disponibles; el autor no ha establecido rendimiento en GPU. Las pruebas documentadas son exclusivamente en CPU.
- Cabe en CPU de consumo: sí, probado en un Snapdragon 855 móvil y en x86-64. No se documenta su comportamiento en GPU de consumo como RTX 4090.
- Opciones de despliegue: stable-diffusion.cpp compilado con GGML upstream, con backend CPU, mmap, vae-tiling y flash-attn configurable. Requiere además un codificador Qwen3-4B GGUF y un decodificador FLUX.2 (TAEF2 en las pruebas).
- Latencia y throughput: aproximadamente 10,5 minutos para 256×256 y 20,7 minutos para 512×512 en el dispositivo probado, con cuatro hilos y cuatro pasos. No se dispone de datos de throughput en otros equipos.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. El modelo base prism-ml/bonsai-image-ternary-4B-mlx-2bit es la referencia directa, pero no se han publicado comparativas de rendimiento ni de calidad frente a otras alternativas de difusión en la información disponible.

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Bonsai Image Ternary 4B GGUF (este) | 3.875.544.576 | no disponible | Apache 2.0 | GGUF Q2_0/BF16 | Hugging Face |
| prism-ml/bonsai-image-ternary-4B-mlx-2bit | no disponible | no disponible | no disponible | MLX | Hugging Face |
| Otros modelos de difusion comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- No es una pipeline completa: requiere codificador de texto Qwen3-4B GGUF y decodificador FLUX.2 externos que no se incluyen en el repositorio.
- Los tiempos de inferencia son muy elevados en CPU móvil (más de 20 minutos para 512×512), lo que limita su uso interactivo.
- No se ha establecido la paridad numérica con la implementación MLX original ni el rendimiento en GPU.
- Las mediciones de rendimiento son de una sola ejecución, con prompts distintos por resolución, y no constituyen una comparación controlada.
- No se documentan sesgos, riesgos de alucinación visual ni limitaciones idiomáticas del modelo subyacente en esta model card; se remite a la del modelo original de Prism ML.
- La licencia Apache 2.0 permite uso comercial, pero el autor indica que la licencia y el NOTICE.md originales acompañan la distribución; conviene revisarlos antes de un despliegue en producción.
- El modelo base es un checkpoint ternario de 2 bits, lo que puede implicar pérdida de calidad frente a versiones en mayor precisión; no se aportan métricas de calidad que lo cuantifiquen.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación de la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/datGryphon/Bonsai-Image-Ternary-4B-GGUF
- Modelo base: https://huggingface.co/prism-ml/bonsai-image-ternary-4B-mlx-2bit
- Código de conversión e instrucciones de compilación: https://github.com/datGryphon/bonsai-image-ternary-gguf
- stable-diffusion.cpp: https://github.com/leejet/stable-diffusion.cpp
- Mapeo de tensores BFL adaptado de llmedge: https://github.com/Aatricks/llmedge/blob/83629b421da5a17517790a852ac53f594e3ea24a/scripts/convert_bonsai_flux2_to_bfl.py
