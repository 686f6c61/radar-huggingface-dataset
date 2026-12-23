# lorenzotumini/iris-lite-fast

## Resumen

Iris Lite Fast es un modelo de generacion de imagenes a partir de texto (text-to-image) de un solo paso, publicado por el desarrollador independiente lorenzotumini. Se trata de una conversion comunitaria cuantizada a INT8 del transformer RDM de EPFL VITA (epfl-vita/flux2-klein-1step-rdm), que a su vez deriva de FLUX.2 Klein 4B de Black Forest Labs. El modelo combina el transformer RDM con el encoder Qwen3, el tokenizador y el VAE de FLUX.2 Klein 4B, y repaqueta los pesos con la receta Quality INT8 de Iris Lite.

La relevancia de este modelo radica en su enfoque de eficiencia: genera imagenes en un unico paso de difusion con un transformer de aproximadamente 3.880 millones de parametros y pesos en INT8, lo que reduce los requisitos de memoria frente a los modelos de difusion tradicionales de decenas de pasos. El repositorio ocupa 7,4 GB e incluye el VAE original. Su pipeline es Flux2KleinPipeline dentro de la libreria diffusers.

El modelo esta orientado a la generacion rapida de imagenes de 512x512 con prompts cortos, y se distribuye bajo licencia Apache 2.0. Su ecosistema de ejecucion es el proyecto propio Iris Lite (repositorio en GitHub), con soporte para BLAS en CPU y offload CUDA hibrido en GPUs NVIDIA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de difusion RDM (variante de FLUX.2 Klein), con encoder de texto Qwen3 y VAE de FLUX.2 Klein 4B |
| Parametros totales | 3.876.496.897 (metadatos del Hub) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible como contexto de lenguaje; el prompt se limita a 48 posiciones de texto (12 de ellas son tokens de plantilla de chat) |
| Tipos de cuantizacion | INT8 (receta Quality INT8 de Iris Lite) |
| Idiomas soportados | No disponible (la generacion es text-to-image; no se declaran idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria diffusers) |

## Arquitectura y entrenamiento

El modelo es una conversion comunitaria, no un entrenamiento desde cero. El componente principal es el transformer RDM de EPFL VITA, una variante de un solo paso del modelo FLUX.2 Klein 4B. Iris Lite repaqueta los pesos con su receta Quality INT8 y aplica dos modificaciones estructurales: proyecciones de atencion de doble bloque divididas (split double-block attention projections) y el orden de modulacion propio de Iris. El encoder de texto es Qwen3, del que se repaquetan las primeras 27 capas y se actualiza su configuracion; el tokenizador y el VAE provienen de FLUX.2 Klein 4B. Tambien se anade la variante RDM a la configuracion del transformer.

No se dispone de informacion sobre el conjunto de datos de entrenamiento, el numero de tokens de imagen o texto, ni sobre procesos de RLHF o DPO, ya que el autor no los documenta en la model card. La innovacion tecnica destacable es la generacion en un unico paso de difusion (one-step), que elimina la necesidad de iterar el sampler decenas de veces, junto con la cuantizacion INT8 que reduce el peso en memoria a 6,87 GiB incluyendo el VAE. El modelo selecciona automaticamente el decodificador opcional TAEF2 si esta instalado.

## Capacidades

- Generacion de imagenes a partir de texto (text-to-image) en un solo paso de difusion.
- Resolucion evaluada de 512x512; el script de ejemplo permite configurar ancho y alto (-W, -H) y semilla (--seed).
- Prompts cortos optimizados para 48 posiciones de texto, incluidas 12 tokens de plantilla de chat.
- Integracion con el loader de Iris Lite con soporte Fast, que selecciona un paso y 48 posiciones de texto automaticamente.
- Decodificacion con el VAE original de FLUX.2 Klein 4B o con el decodificador opcional TAEF2.
- No se documentan capacidades de tool calling, agentes, vision de entrada, audio ni modo de razonamiento, al ser un modelo puramente generativo de imagen.

## Casos de uso

- Generacion rapida de bocetos e ideas visuales: el modelo produce imagenes 512x512 en un solo paso, adecuado para iterar rapidamente sobre conceptos de diseno, paletas o composiciones antes de pasar a un modelo de mayor calidad.
- Prototipado en entornos con recursos limitados: gracias a la cuantizacion INT8 y a la ejecucion via BLAS en CPU o offload CUDA hibrido, puede ejecutarse en maquinas sin GPU de gama alta para validar prompts y pipelines.
- Generacion de ilustraciones simples para documentacion tecnica o blogs: con prompts cortos y descriptivos (por ejemplo, "Watercolor of a yellow tram crossing a snowy square at dusk"), sirve para crear imagenes de acompanamiento en contenidos.
- Pruebas de integracion de pipelines diffusers: al usar Flux2KleinPipeline y pesos safetensors, es util para desarrolladores que quieran validar flujos de carga, cuantizacion INT8 y decodificacion con TAEF2 o VAE.
- Generacion de fondos y texturas abstractas: los prompts cortos con estilos (acuarela, ilustracion) permiten obtener fondos para interfaces o presentaciones donde no se requiere precision geometrica.
- Experimentacion en investigacion sobre modelos de difusion de un paso: el modelo permite reproducir y comparar la variante RDM de EPFL VITA frente a alternativas multi-paso en condiciones de cuantizacion INT8.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona una evaluacion centrada en generacion text-to-image de 512x512 y enlaces a una evaluacion en MX330 (documentacion del repositorio), pero no se incluyen cifras numericas de metricas como FID, CLIP score ni comparativas cuantitativas.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo pesa 6,87 GiB en INT8 incluyendo el VAE; se necesita margen adicional para activaciones y el encoder de texto, por lo que se estima un minimo practico en torno a 8-10 GB de VRAM en GPU, o ejecucion en CPU via BLAS.
- GPU recomendadas: no se especifican modelos concretos; la documentacion menciona soporte para GPUs NVIDIA antiguas con un toolkit CUDA compatible mediante `make cuda-offload` (offload hibrido CUDA).
- Cabe en GPU de consumo: si, en principio en tarjetas con 8 GB o mas de VRAM en modo GPU, o en cualquier equipo con CPU y OpenBLAS mediante `make blas`.
- Opciones de despliegue: el proyecto Iris Lite (repositorio GitHub) con `make blas` o `make cuda-offload`; los pesos son compatibles con diffusers (Flux2KleinPipeline). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo de lenguaje.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; la generacion en un solo paso reduce el coste frente a samplers multi-paso, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto de prompt | Pasos de difusion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Iris Lite Fast (este modelo) | 3.876 M (INT8) | 48 posiciones de texto | 1 paso | Apache 2.0 | Hugging Face + Iris Lite |
| Iris Lite Quality | No disponible | No disponible | No disponible | No disponible | Hugging Face (lorenzotumini/iris-lite-quality) |
| FLUX.2 Klein 4B | Aproximadamente 4B | No disponible | No disponible | No disponible | Hugging Face (black-forest-labs/FLUX.2-klein-4B) |
| epfl-vita/flux2-klein-1step-rdm | No disponible | No disponible | 1 paso (RDM) | No disponible | Hugging Face (epfl-vita) |

La comparativa se limita a los modelos referenciados en la model card; no se dispone de datos de rendimiento ni de licencias de las alternativas mas alla de lo indicado.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos; al ser un modelo de generacion de imagen derivado de FLUX.2 Klein, hereda los sesgos del modelo base, que no se detallan.
- Riesgo de alucinacion: las manos, el texto rotulado (lettering), el conteo de objetos y la geometria pueden ser poco fiables, segun advierte el autor.
- Limitaciones de contexto: los prompts deben ser cortos; las 48 posiciones incluyen 12 tokens de plantilla de chat, por lo que los detalles tardios del prompt pueden truncarse.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base (epfl-vita/flux2-klein-1step-rdm) y FLUX.2 Klein 4B tienen sus propias condiciones que deben verificarse antes de uso en produccion.
- Caveats para produccion: la evaluacion se centra en 512x512; para edicion o sujetos complejos el autor recomienda Iris Lite Quality; la misma semilla puede producir composiciones distintas entre Fast y Quality. El flujo de instalacion requiere Linux o WSL con Git, Make, compilador C, OpenBLAS, curl y sha256sum.
- El modelo es una conversion comunitaria con 28 descargas y 0 likes en el momento de la consulta, sin validacion externa publicada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/lorenzotumini/iris-lite-fast
- Repositorio Iris Lite: https://github.com/lorenzotumini/iris-lite
- Documentacion de modelos y receta de construccion: https://github.com/lorenzotumini/iris-lite/blob/main/docs/models.md
- Evaluacion en MX330: https://github.com/lorenzotumini/iris-lite/blob/main/docs/mx330-baseline-and-setup.md#rdm-prompt-and-resolution-checks
- Modelo base RDM de EPFL VITA: https://huggingface.co/epfl-vita/flux2-klein-1step-rdm
- FLUX.2 Klein 4B: https://huggingface.co/black-forest-labs/FLUX.2-klein-4B
- Iris Lite Quality: https://huggingface.co/lorenzotumini/iris-lite-quality
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
