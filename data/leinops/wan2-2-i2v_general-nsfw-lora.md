# leinops/Wan2.2-I2V_General-NSFW-LoRA

## Resumen
Wan2.2-I2V_General-NSFW-LoRA es un adaptador LoRA (Low-Rank Adaptation) que modifica el modelo de generación de vídeo a partir de imagen Wan-AI/Wan2.2-I2V-A14B. Lo publica el usuario leinops en Hugging Face como espejo (mirror) de una versión de CivitAI, y su nueva versión apunta a lopi999/Wan2.2-I2V_General-NSFW-LoRA. El adaptador especializa al modelo base para producir contenido de vídeo de naturaleza adulta/NSFW (según la etiqueta not-for-all-audiences del propio repositorio y su documentación).

Soluciona la necesidad de especialización mediante fine-tuning ligero: en lugar de reentrenar el modelo base completo, el LoRA añade pesos de bajo rango que se aplican sobre Wan2.2-I2V-A14B, que es un modelo de difusión de vídeo basado en transformers de aproximadamente 14 mil millones de parámetros. El repositorio ocupa 1,2 GB, consistente con un adaptador LoRA y no con un modelo completo.

Relevante ahora por la popularización de Wan 2.2 como familia open source de generación de vídeo: al ser un LoRA MIT publicado en diffusers, sirve como ejemplo de cómo la comunidad adapta modelos fundacionales de vídeo con pesos de bajo coste.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Difusión (familia Wan 2.2) con adaptador LoRA sobre Wan-AI/Wan2.2-I2V-A14B |
| Parametros totales | No disponible para el LoRA; el modelo base declarado es A14B (~14.000.000.000 parámetros) |
| Parametros activos | No disponible (el modelo base Wan 2.2 A14B usa arquitectura MoE según su denominación A14B) |
| Longitud de contexto | No disponible (modelo de difusión, no aplica ventana de tokens; trabaja sobre imágenes y descripción textual) |
| Tipos de cuantizacion | No disponible en la información proporcionada |
| Idiomas soportados | Inglés (en) |
| Licencia | MIT |
| Formato de pesos | Safetensors de LoRA (formato diffusers); tamaño de repositorio 1,2 GB |

## Arquitectura y entrenamiento
El adaptador se aplica sobre Wan-AI/Wan2.2-I2V-A14B, un modelo de conversión imagen-a-vídeo de la familia Wan 2.2 orientado a difusión. El LoRA introduce matrices de bajo rango en las capas del transformer de difusión para ajustar la generación hacia contenido NSFW con el prompt de activación `nsfwsks`. La model card indica que es un mirror de una versión de CivitAI (modelo 1307155) y referencia una versión más reciente bajo lopi999.

Los datos declarados en los tags incluyen varios datasets de Hugging Face orientados a contenido adulto (por ejemplo vBogdan/blowjob_dataset, d14945921/wan_blowjob-dataset, Deenchik/blowjob_1, yesidobyte/nsfw1024, Intuit-GenSRF/sexting-nsfw-adultconten y un extracto de LoRA NSFW de Amberamberamber). No se especifican número de pasos, tasa de aprendizaje, resolución de entrenamiento ni tamaño del conjunto agregado. No hay información sobre uso de RLHF/DPO, decodificación especulativa ni innovaciones técnicas adicionales.

## Capacidades
- Ajuste de generación de vídeo a partir de imagen sobre Wan-AI/Wan2.2-I2V-A14B, con control mediante prompt de activación `nsfwsks`.
- Especialización en contenido de vídeo adulto/NSFW (la propia etiqueta del repo es not-for-all-audiences).
- Funciona como LoRA independiente que se suma al modelo base; requiere cargar el base Wan2.2-I2V-A14B.
- Uso con la librería diffusers (tag diffusers, plantilla diffusion-lora).
- No se documentan capacidades de tool calling, agentes, razonamiento multietapa ni multimodalidad de texto largo.
- Idioma de prompts soportado declarado: inglés.

## Casos de uso
- Investigación sobre comparativa de LoRAs de difusión de vídeo: el repositorio sirve para estudiar cómo un adaptador de bajo rango modifica las salidas del modelo base Wan2.2 sin reentrenamiento completo.
- Generación de vídeo especializado por dominio con control de prompt: aplicar `nsfwsks` junto al prompt base y generar clips a partir de una imagen semilla en pipelines que cargan Wan 2.2 A14B.
- Auditoría de contenido y detección de uso indebido: monitorizar qué weights públicos amplían la generación hacia contenido adulto para calibrar filtros y clasificadores de seguridad en plataformas de vídeo.
- Estudio de sesgos y seguridad en modelos abiertos: analizar cómo el fine-tuning de community modifica el modelo fundacional y qué salvaguardas se necesitan.
- Prototipado en pipelines de diffusers: integrar el LoRA en un flujo local de generación de vídeo para evaluar latencia y calidad antes de desplegar variantes.
- Referencia de plantilla (template:diffusion-lora): usarlo como ejemplo de empaquetado LoRA en Hub (tags, base_model, instance_prompt) para guiar la publicación de adaptadores propios.
- Aula y formación técnica (con restricciones de contenido): ilustrar el funcionamiento de LoRA y diffusers sobre un modelo de difusión de vídeo cuando los fines sean estrictamente didácticos y legales.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- El adaptador LoRA ocupa 1,2 GB, pero la inferencia exige cargar el modelo base Wan-AI/Wan2.2-I2V-A14B (~14.000 millones de parámetros) en la memoria accesible por la GPU.
- VRAM estimada para inferencia del modelo base: no disponible en la información; con ~14Bペ parámetros en bf16 se sitúa en decenas de GB, y las cuantizaciones (no documentadas aquí) reducirían el requisito.
- GPU recomendadas: no documentadas; por tamaño del base cabría esperar GPUs de segmento profesional (H100/A100) o varias consumidoras de alto rango en fp16, dato no verificado en esta ficha.
- Opciones de despliegue: `diffusers` (tag declarado). Otros runners (ComfyUI, vLLM) no se confirman para vídeo Wan 2.2 en la información proporcionada.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| leinops/Wan2.2-I2V_General-NSFW-LoRA | LoRA NSFW sobre Wan 2.2 I2V | LoRA + base ~14B (declarado A14B) | No aplica | MIT | Hugging Face, mirror de CivitAI |
| lopi999/Wan2.2-I2V_General-NSFW-LoRA | Nueva versión del mismo LoRA | No disponible | No aplica | No disponible | Referenciada en la model card |
| Wan-AI/Wan2.2-I2V-A14B | Modelo base de conversión imagen-a-vídeo | ~14B (denominación A14B) | No aplica | No disponible aquí | Hugging Face (base declarado) |
| vBogdan/blowjob_dataset | Dataset de entrenamiento | No aplica | No aplica | No disponible | Hugging Face (referenciado en tags) |

Nota: no se hallaron en la información proporcionada benchmarks ni otros LoRAs comparables de la misma categoría con datos cuantitativos.

## Limitaciones y advertencias
- Contenido explícito: el modelo está orientado a generación NSFW; la etiqueta not-for-all-audiences advierte de contenido no apto para todos los públicos.
- Riesgo de imágenes de caracteres o personas reales: como cualquier modelo NSFW, puede emplearse para generar contenido sexual de personas identificables; su uso debe respetar la legislación aplicable y las políticas de la plataforma.
- Sesgos de datasets de entrenamiento: los datasets de adulto suelen estar sobrerrepresentados en demografía y estilo, y no se documenta mitigación.
- Licencia MIT: permite uso comercial según los términos MIT, pero el modelo base Wan-AI/Wan2.2-I2V-A14B tiene su propia licencia que debe cumplirse simultáneamente; no se confirma en esta ficha la compatibilidad de esa licencia con usos comerciales NSFW.
- Idioma limitado: idiomas declarados solo en inglés, lo que puede degradar la calidad con prompts en castellano.
- Alucinación y artefactos de vídeo: los pipelines de difusión de vídeo pueden producir anatomía incorrecta, parpadeo temporal y coherencia limitada entre fotogramas; no hay métricas publicadas para este LoRA.
- Sin información de entrenamiento: no hay datos sobre pasos, resolución, ni evaluación, lo que impide estimar estabilidad y reproducibilidad.
- Mirror no oficial: el autor indica que es un espejo de CivitAI; no se verifica el proceso de entrenamiento original ni la integridad de los datos.
- Riesgo regulatorio y de moderación: debe revisarse antes de desplegar en entornos de producción con menores, falta de consentimiento o marcos normativos restrictivos.
- Uso con la plantilla: requiere prompt de activación `nsfwsks`; sin él la salida puede no especializarse.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/leinops/Wan2.2-I2V_General-NSFW-LoRA
- Nueva versión referenciada: https://huggingface.co/lopi999/Wan2.2-I2V_General-NSFW-LoRA
- Modelo base: https://huggingface.co/Wan-AI/Wan2.2-I2V-A14B
- Origen en CivitAI: https://civitai.com/models/1307155
- Datasets referenciados en tags (en https://huggingface.co/datasets/):
  - vBogdan/blowjob_dataset
  - d14945921/wan_blowjob-dataset
  - d14945921/blowjob
  - Deenchik/blowjob_1
  - Amberamberamber/LoraNsfwRedLSP_extracted_lora_full_rank
  - yesidobyte/nsfw1024
  - Intuit-GenSRF/sexting-nsfw-adultconten
