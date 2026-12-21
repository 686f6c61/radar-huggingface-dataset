# Mitroshenkov87/voxprint-mirror-z-image-turbo

## Resumen

`Mitroshenkov87/voxprint-mirror-z-image-turbo` es un espejo (mirror) de los componentes compartidos del modelo de generación de imagen a partir de texto **Tongyi-MAI/Z-Image-Turbo**, publicado por el usuario Mitroshenkov87 como fuente de descarga para su proyecto MEAIS Chat. No es un modelo nuevo ni un ajuste fino propio: replica ficheros byte a byte del repositorio original de Tongyi-MAI (Alibaba) en un commit concreto (`f332072aa78be7aecdf3ee76d5c247082da564a6`) y añade una conversión a FP8 en el subdirectorio `fp8/`.

El modelo subyacente es un pipeline de difusión text-to-image cargado con `diffusers` mediante la clase `ZImagePipeline`, con licencia Apache-2.0. El repositorio ocupa 67,7 GB e incluye el VAE en safetensors, el tokenizador, el text encoder y las configuraciones del transformer y del scheduler. Su relevancia es logística más que técnica: sirve como réplica verificable (con hashes SHA-256 por fichero) y como distribución en FP8 para entornos con memoria limitada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline de difusion text-to-image (`diffusers:ZImagePipeline`); transformer + text encoder + VAE |
| Parametros totales | no disponible (el recuento de parametros no esta verificado y no se infiere del tamano del repo) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP8 (build de almacenamiento en `fp8/`), BF16 (conversion en repo separado `meais-z-image-turbo-bf16`); el repo original incluia FP32 antes de su retirada el 2026-12-21 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (VAE: `vae/diffusion_pytorch_model.safetensors`); configuraciones en JSON; tokenizador BPE (`vocab.json`, `merges.txt`, `tokenizer.json`) |

## Arquitectura y entrenamiento

El pipeline sigue el esquema estándar de difusión latente para text-to-image: un text encoder procesa el prompt, un transformer denoisa en el espacio latente y un VAE decodifica la imagen final. El repositorio incluye `scheduler/scheduler_config.json`, `text_encoder/config.json`, `transformer/config.json` y `vae/config.json`, pero no detalla en la información disponible el número de capas, dimensión de atención ni el tipo exacto de bloque del transformer.

No se dispone de datos sobre el entrenamiento del modelo original (número de tokens, composición del dataset, uso de RLHF/DPO u otras técnicas de alineación). El mirror no aporta información adicional al respecto; únicamente documenta la procedencia de los ficheros y sus hashes SHA-256, y señala que las imágenes de ejemplo (`assets/`) y el README original no se replican.

## Capacidades

- Generación de imágenes a partir de texto (pipeline `text-to-image`).
- Carga mediante la librería `diffusers` con la clase `ZImagePipeline`.
- Distribución en precisión reducida FP8 para reducir huella de memoria.
- Verificación de integridad por fichero mediante sidecars `.sha256`.
- No se documentan capacidades de visión, audio, tool calling, agentes ni modo de razonamiento explícito.

## Casos de uso

- **Generación de imágenes en aplicaciones de escritorio o chat**: integrado en MEAIS Chat como backend de text-to-image; el modelo puede invocarse desde la interfaz para producir ilustraciones a partir de prompts del usuario.
- **Despliegue en entornos con VRAM limitada**: el build FP8 de `fp8/` permite cargar el transformer y el text encoder con menor consumo de memoria que la versión FP32, útil en GPUs de gama media.
- **Réplica verificable para auditoría de cadena de suministro**: los hashes SHA-256 por fichero permiten comprobar que los componentes coinciden con el commit original de Tongyi-MAI, útil en pipelines con requisitos de reproducibilidad.
- **Punto de descarga alternativo**: si el repositorio original no está accesible o se necesita una copia con estructura fija, este mirror actúa como fuente secundaria bajo la misma licencia Apache-2.0.
- **Prototipado de pipelines de difusión con `diffusers`**: al incluir todas las configuraciones (`model_index.json`, scheduler, tokenizer, VAE), se puede cargar directamente con `ZImagePipeline.from_pretrained` para experimentar con prompts y parámetros del scheduler.
- **Generación de recursos visuales para documentación o prototipos**: creación de ilustraciones de apoyo en flujos de diseño, siempre que se respete la licencia Apache-2.0 y se cite la autoría original de Tongyi-MAI.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; el tamaño del repo (67,7 GB) incluye múltiples precisiones y no equivale a la memoria necesaria en ejecución.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: `diffusers` con `ZImagePipeline`; el formato safetensors y las configuraciones JSON son compatibles con el ecosistema `diffusers`. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a un pipeline de difusión).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No se dispone de datos suficientes en la información proporcionada para comparar parámetros, contexto o rendimiento con alternativas de la misma categoría. Como referencia estructural, el único modelo relacionado documentado es el original **Tongyi-MAI/Z-Image-Turbo**, del que este repositorio es un mirror.

| Modelo | Relacion | Licencia | Formato | Notas |
|---|---|---|---|---|
| Tongyi-MAI/Z-Image-Turbo | Original (upstream) | Apache-2.0 | safetensors + configs | Repositorio fuente; commit `f332072aa78be7aecdf3ee76d5c247082da564a6` |
| Mitroshenkov87/voxprint-mirror-z-image-turbo | Mirror + build FP8 | Apache-2.0 | safetensors + configs + `fp8/` | Este repositorio; sin afiliación con Tongyi-MAI |
| Mitroshenkov87/meais-z-image-turbo-bf16 | Conversión BF16 del transformer | Apache-2.0 (según original) | safetensors | Repositorio separado del mismo autor |

## Limitaciones y advertencias

- **No es un modelo propio**: es un mirror de terceros; todos los derechos del modelo pertenecen a Tongyi-MAI / Alibaba y el autor declara no estar afiliado.
- **Riesgo de alucinación visual**: como todo modelo de difusión text-to-image, puede generar contenido incoherente o no fiel al prompt; no se documentan métricas de fidelidad.
- **Sesgos**: no se dispone de información sobre sesgos del modelo original ni sobre filtros de contenido.
- **Idiomas**: no disponibles; se desconoce el soporte multilingüe de los prompts.
- **Licencia**: Apache-2.0 permite uso comercial, pero conviene revisar las condiciones del repositorio original y mantener la atribución a Tongyi-MAI.
- **Retirada de pesos FP32**: el 2026-12-21 se eliminaron del mirror los pesos FP32 del transformer y del text encoder; quien necesite precisión completa debe acudir al repositorio original.
- **Ficheros no replicados**: las imágenes de ejemplo (`assets/`) y el README original no están en el mirror.
- **Recuento de parámetros no verificado**: la información de Hugging Face advierte explícitamente de que no se infiera tamaño de pesos ni VRAM a partir del recuento de parámetros.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Mitroshenkov87/voxprint-mirror-z-image-turbo
- Modelo original: https://huggingface.co/Tongyi-MAI/Z-Image-Turbo
- Conversión BF16 del transformer: https://huggingface.co/Mitroshenkov87/meais-z-image-turbo-bf16
- Proyecto MEAIS Chat: https://github.com/Mitroshenkov87/meais-chat
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
