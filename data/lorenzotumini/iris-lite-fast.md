# lorenzotumini/iris-lite-fast

## Resumen

Iris Lite Fast v1 es una conversión comunitaria cuantizada a INT8 de un modelo de generación de texto a imagen de un solo paso. Se basa en el transformer RDM de EPFL VITA (`epfl-vita/flux2-klein-1step-rdm`) y reutiliza el encoder Qwen3, el tokenizador y el VAE de FLUX.2 Klein 4B de Black Forest Labs. El autor, lorenzotumini, lo publica como parte del proyecto Iris Lite, un runtime propio de inferencia para modelos de difusión.

El modelo repacka los pesos con la receta Quality v1 INT8 y aplica modificaciones específicas al transformer: proyecciones de atención de doble bloque divididas y el orden de modulación propio de Iris. Esto implica que no es un checkpoint estándar de `diffusers` al uso, sino que requiere el loader de Iris Lite con soporte Fast, aunque el repositorio declara compatibilidad con la librería `diffusers` y el pipeline `Flux2KleinPipeline`.

Su relevancia radica en ofrecer generación texto-imagen en un solo paso de difusión con un footprint de unos 6,87 GiB, pensado para GPUs de gama media o consumer. La evaluación publicada se centra en generación a 512×512 y el modelo está orientado a prompts cortos, no a escenas complejas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de difusión (RDM) con encoder de texto Qwen3 y VAE de FLUX.2 Klein 4B |
| Parametros totales | 3.876.496.897 (aprox. 3,88 mil millones) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (ventana de texto limitada a 48 posiciones, de las cuales 12 son tokens de plantilla de chat) |
| Tipos de cuantizacion | INT8 (receta Quality v1 de Iris Lite); pesos en 8 bits |
| Idiomas soportados | no disponibles (el encoder Qwen3 es multilingüe, pero no se documenta el soporte efectivo de prompts) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 7,4 GB; modelo de 6,87 GiB) |

## Arquitectura y entrenamiento

El modelo combina tres componentes: un transformer de difusión RDM procedente de EPFL VITA, un encoder de texto Qwen3 (con las primeras 27 capas repackadas y configuración actualizada) y el VAE de FLUX.2 Klein 4B. La generación es de un solo paso (one-step), lo que reduce drásticamente el coste de inferencia frente a modelos de difusión de 20-50 pasos. El transformer emplea proyecciones de atención de doble bloque divididas y el orden de modulación específico de Iris Lite.

No se documentan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO. Tampoco se detalla el proceso de cuantización más allá de la mención a la receta Quality v1 INT8 y a un repack de pesos. La evaluación publicada se centra en generación a 512×512 y en una GPU MX330, según los enlaces del proyecto.

## Capacidades

- Generación de imágenes a partir de texto (text-to-image) en un solo paso de difusión.
- Resolución evaluada de 512×512; no se documentan otras resoluciones.
- Soporte de prompts cortos: la ventana de texto es de 48 posiciones, incluyendo 12 tokens de plantilla de chat.
- Selección automática del decoder TAEF2 opcional si está instalado.
- Control mediante semilla (`--seed`) para reproducibilidad, aunque la composición puede variar entre ejecuciones en modo Quality.
- No se documenta soporte de tool calling, agentes, visión, audio ni modos de razonamiento.

## Casos de uso

- Generación rápida de ilustraciones y bocetos: el modelo produce una imagen en un solo paso, lo que permite iterar sobre prompts cortos con baja latencia en GPUs consumer.
- Prototipado de interfaces y maquetas: útil para generar fondos o ilustraciones de 512×512 en herramientas de diseño con requisitos de tiempo real.
- Creación de assets para videojuegos o aplicaciones: con prompts breves se pueden generar sprites o texturas simples, aunque la fiabilidad de geometría y conteo de objetos es limitada.
- Pruebas de pipelines de difusión: sirve como banco de pruebas para desarrolladores que quieran validar el runtime Iris Lite o el pipeline `Flux2KleinPipeline` con pesos INT8.
- Generación en entornos con VRAM limitada: al ocupar unos 6,87 GiB, puede ejecutarse en GPUs de gama media donde modelos de difusión más grandes no caben.
- Evaluación comparativa de cuantización: permite medir el impacto de INT8 frente al modelo base `epfl-vita/flux2-klein-1step-rdm` en calidad y velocidad.
- Generación de imágenes para documentación o demos: prompts cortos y descriptivos (por ejemplo, "acuarela de un tranvía amarillo cruzando una plaza nevada al atardecer") funcionan bien para material ilustrativo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card menciona una evaluación en GPU MX330 y comprobaciones de prompt y resolución, pero no incluye métricas numéricas (FID, CLIP score, etc.) ni comparativas cuantitativas.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 6,87 GiB para los pesos en INT8, más overhead del runtime y del VAE; se recomienda al menos 8 GB de VRAM.
- GPU recomendadas: no se especifican modelos concretos; la documentación menciona una evaluación en MX330 y soporte de `make cuda-offload` para GPUs NVIDIA antiguas con toolkit CUDA compatible.
- Cabe en GPU consumer: sí, previsiblemente en tarjetas con 8 GB o más de VRAM (por ejemplo, RTX 3060 8 GB, RTX 4060, RTX 4070), aunque no se confirma oficialmente.
- Opciones de despliegue: runtime Iris Lite (con `make blas` o `make cuda-offload`), librería `diffusers` con `Flux2KleinPipeline`. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de difusión).
- Latencia y throughput estimados: no disponibles. Al ser un modelo de un solo paso, la latencia debería ser baja, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto de texto | Pasos | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Iris Lite Fast v1 | 3,88 mil millones | 48 posiciones | 1 | Apache 2.0 | Hugging Face (repo comunitario, 0 descargas) |
| epfl-vita/flux2-klein-1step-rdm | no disponible | no disponible | 1 | no disponible | Hugging Face (modelo base) |
| FLUX.2 Klein 4B | aprox. 4 mil millones | no disponible | no disponible | no disponible | Hugging Face (Black Forest Labs) |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Ventana de texto muy corta: 48 posiciones, de las cuales 12 son tokens de plantilla de chat; los detalles al final del prompt pueden truncarse.
- Fiabilidad limitada en manos, texto rotulado, conteo de objetos y geometría.
- La composición puede variar entre ejecuciones con la misma semilla en modo Quality.
- Evaluación centrada únicamente en 512×512; no se garantiza calidad a otras resoluciones.
- Requiere el runtime Iris Lite con soporte Fast y un loader específico; no es un checkpoint estándar de `diffusers` sin adaptación.
- Repositorio comunitario con 0 descargas y 0 likes en el momento de la consulta; sin validación externa conocida.
- Licencia Apache 2.0 declarada por el autor de la conversión, pero el modelo base y los componentes de FLUX.2 Klein 4B tienen sus propias condiciones que deben verificarse antes de uso comercial.
- No se documentan sesgos conocidos ni cobertura idiomática efectiva.

## Enlaces

- Hugging Face: https://huggingface.co/lorenzotumini/iris-lite-fast
- Modelo base: https://huggingface.co/epfl-vita/flux2-klein-1step-rdm
- FLUX.2 Klein 4B: https://huggingface.co/black-forest-labs/FLUX.2-klein-4B
- Repositorio Iris Lite: https://github.com/lorenzotumini/iris-lite
- Receta de build Fast: https://github.com/lorenzotumini/iris-lite/blob/main/docs/fast.md
- Evaluación MX330: https://github.com/lorenzotumini/iris-lite/blob/main/docs/mx330-baseline-and-setup.md#rdm-prompt-and-resolution-checks
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
