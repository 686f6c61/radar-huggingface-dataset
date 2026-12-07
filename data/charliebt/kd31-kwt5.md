# CharlieBT/kd31-kwt5

## Resumen

kd31-kwt5 es un modelo de la familia Gemma 4, publicado por el usuario CharlieBT en Hugging Face bajo licencia Apache 2.0. Se trata de un fine-tuning del modelo draven123/sn92-gen-r2-k6, que a su vez actúa como base, y está etiquetado en el Hub como modelo de clasificación de texto (pipeline `text-classification`) aunque sus tags incluyen también `image-text-to-text`, lo que sugiere capacidades multimodales heredadas de la arquitectura Gemma 4. Con 31.273.088.876 parámetros (aproximadamente 31,3 mil millones), se posiciona en la gama de modelos densos de gran tamano orientados a tareas de comprensión y clasificación.

El modelo es relevante por varios motivos: emplea la arquitectura Gemma 4 (sucesora de Gemma 1, 2 y 3 de Google DeepMind), está empaquetado en formato `safetensors` y es compatible con `transformers` y con endpoints compatibles. Sin embargo, el acceso está restringido (gated): es necesario aceptar las condiciones en Hugging Face antes de descargarlo. El repositorio ocupa 62,6 GB, coherente con pesos en precisión completa o bf16 de un modelo de ~31B.

La informacion publica disponible es muy limitada: no hay model card detallada, no se especifican idiomas, no se documentan benchmarks ni el proceso de entrenamiento. Esta ficha se limita, por tanto, a lo que puede inferirse de los metadatos del Hub y de la arquitectura declarada, indicando explicitamente cuando un dato no está disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Gemma 4, segun tag `gemma4`) |
| Parametros totales | 31.273.088.876 (~31,3B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (repo solo en safetensors; no se listan GGUF/AWQ/GPTQ) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Pipeline declarado | text-classification |
| Modalidades | texto e imagen-texto (tag `image-text-to-text`) |
| Modelo base | draven123/sn92-gen-r2-k6 (fine-tune) |
| Tamano del repo | 62,6 GB |
| Acceso | restringido (gated) |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura Gemma 4, segun el tag `gemma4` del Hub. Se trata de un transformer denso de aproximadamente 31,3 mil millones de parametros, sin indicios de que sea un modelo de mezcla de expertos (MoE), ya que no se declaran parametros activos distintos de los totales. La presencia conjunta de los tags `image-text-to-text` y `text-classification` sugiere que el modelo conserva la torre multimodal de la familia Gemma 4 y que el fine-tuning se ha orientado a una tarea de clasificacion, posiblemente sobre entradas multimodales o de texto.

No se dispone de informacion sobre el proceso de entrenamiento: no se documenta el numero de tokens, la composicion del dataset, ni si hubo fases de RLHF, DPO o instruction tuning. El modelo es un fine-tune de `draven123/sn92-gen-r2-k6`, pero no se detalla la receta de ajuste, el learning rate, el numero de pasos ni la naturaleza exacta de las etiquetas de clasificacion. Tampoco se documentan innovaciones tecnicas especificas (atencion lineal, decodificacion especulativa, etc.) mas alla de las que aporte la arquitectura Gemma 4 de base, que no se detallan en la informacion disponible.

## Capacidades

- Clasificacion de texto: el pipeline declarado es `text-classification`, por lo que el uso previsto principal es asignar etiquetas a entradas de texto.
- Procesamiento multimodal texto-imagen: el tag `image-text-to-text` indica soporte para entradas que combinan imagen y texto, heredado de la arquitectura Gemma 4.
- Generacion de texto: al ser un modelo de la familia Gemma, es probable que conserve capacidades generativas, aunque el fine-tune puede haberlas especializado hacia clasificacion.
- Razonamiento y comprension: no documentado especificamente para este fine-tune.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles (no se declaran idiomas).
- Capacidades especiales (thinking mode, vision, audio): vision probable por el tag multimodal; thinking mode y audio no disponibles.

## Casos de uso

- Clasificacion de contenido multimodal: el modelo puede etiquetar pares imagen-texto (por ejemplo, moderacion de publicaciones con imagen y pie de foto) aprovechando su naturaleza `image-text-to-text` y su cabeza de clasificacion.
- Moderacion de contenido textual a escala: con 31,3B parametros y licencia Apache 2.0, puede desplegarse en infraestructura propia para clasificar grandes volumenes de texto sin dependencia de APIs externas.
- Etiquetado de datasets para entrenamiento: util como anotador automatico de corpus, generando etiquetas que luego se revisan y se usan para entrenar modelos menores.
- Clasificacion de documentos tecnicos o legales: la ventana de contexto (no documentada) y el tamano del modelo permiten procesar documentos largos y asignar categorias o prioridades.
- Analisis de sentimiento o intencion en atencion al cliente: clasificacion de tickets y mensajes para enrutamiento automatico, con la ventaja de la licencia permisiva para uso comercial.
- Investigacion en fine-tuning multimodal: al ser un fine-tune publico de Gemma 4 con licencia Apache 2.0, sirve como punto de partida o referencia para experimentos de clasificacion sobre arquitecturas Gemma 4.
- Clasificacion de imagenes medicas o industriales con contexto textual: el tag multimodal permite combinar una imagen con una descripcion textual para tareas de clasificacion especializada, previa validacion del dominio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16/fp16: aproximadamente 62,6 GB solo para pesos, mas overhead de activaciones y cache KV; se recomienda al menos 80 GB de VRAM para inferencia comoda.
- VRAM estimada en cuantizacion 8 bits: en torno a 32-35 GB, viable en una A100 40GB o en dos RTX 4090.
- VRAM estimada en cuantizacion 4 bits: en torno a 16-18 GB, potencialmente viable en una RTX 4090 (24 GB) o RTX 3090, siempre que se genere una version GGUF/AWQ (no disponible en el repo).
- GPU recomendadas: A100 80GB, H100 80GB para precision completa; A100 40GB o 2x RTX 4090 para 8 bits; RTX 4090/3090 para 4 bits.
- Opciones de despliegue: `transformers` (soporte nativo declarado), endpoints compatibles; vLLM, TGI, llama.cpp u Ollama requeririan conversion a formatos compatibles, no disponibles en el repo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de rendimiento del modelo, por lo que la comparativa se limita a caracteristicas estructurales. Se comparan alternativas de tamano similar en la categoria de clasificacion/generacion de texto.

| Modelo | Parametros | Contexto | Licencia | Acceso | Notas |
|---|---|---|---|---|---|
| kd31-kwt5 | ~31,3B | no disponible | Apache 2.0 | Gated | Fine-tune de Gemma 4, pipeline text-classification, multimodal |
| Gemma 2 27B (Google) | 27B | 8K | Gemma license | Abierto | Referencia de la familia; contexto y benchmarks publicados |
| Qwen2.5 32B (Alibaba) | 32,5B | 128K | Apache 2.0 | Abierto | Alternativa densa de tamano similar con contexto largo |
| Mistral Small 24B | 24B | 32K | Apache 2.0 | Abierto | Alternativa europea con licencia permisiva |

La comparacion con Gemma 4 de base no es posible porque no se dispone de sus especificaciones en la informacion proporcionada.

## Limitaciones y advertencias

- Acceso restringido: el modelo es gated; es necesario aceptar condiciones en Hugging Face antes de descargarlo, lo que puede retrasar su adopcion en pipelines automatizados.
- Documentacion practicamente inexistente: no hay model card con detalles de entrenamiento, datos, idiomas ni evaluacion, lo que dificulta evaluar su idoneidad para produccion.
- Riesgo de alucinacion: no evaluado; al ser un fine-tune de clasificacion, el riesgo depende de la tarea y del dominio.
- Sesgos conocidos: no documentados; al heredar la base Gemma 4, puede arrastrar sesgos del modelo original, pero no se han publicado analisis.
- Limitaciones de contexto e idioma: no disponibles; no se declaran idiomas soportados ni longitud de contexto.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar que el modelo base `draven123/sn92-gen-r2-k6` no imponga restricciones adicionales (su licencia no se detalla en la informacion disponible).
- Caveat para produccion: sin benchmarks ni evaluacion independiente, no se recomienda su despliegue en produccion sin una validacion previa sobre el dominio objetivo.
- Fecha de creacion futura (2026-12-07) en los metadatos del Hub, lo que puede indicar un error de registro o un modelo de reciente publicacion; conviene verificar la integridad del repositorio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/CharlieBT/kd31-kwt5
- Modelo base: https://huggingface.co/draven123/sn92-gen-r2-k6
- Documentacion de Gemma (familia): https://ai.google.dev/gemma
- Repositorio de transformers: https://github.com/huggingface/transformers
