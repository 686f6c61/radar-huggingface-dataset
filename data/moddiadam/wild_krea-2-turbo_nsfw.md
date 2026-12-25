# ModdiAdam/Wild_Krea-2-turbo_NSFW

## Resumen
Wild_Krea-2-turbo_NSFW es un modelo de difusion texto-a-imagen derivado de Comfy-Org/Krea-2, afinado por ModdiAdam para incrementar la adherencia a prompts adultos y NSFW manteniendo la calidad general de generacion. Se distribuye en formato GGUF cuantizado y esta pensado para ejecutarse en ComfyUI con loaders GGUF compatibles, junto con el VAE qwen_image_vae y el codificador de texto qwen3vl_4b_fp8_scaled del repositorio base.

El modelo conserva aproximadamente 12.820 millones de parametros en pesos completos segun los metadatos del Hub y un tamano de repositorio de 44,5 GB, con variantes GGUF de 14,6 GB (Q8_0) y 8,3 GB (Q4_K_M). Su relevancia actual radica en que permite desplegar generacion de imagen de alta calidad con cuantizacion local en GPUs de consumo, algo poco habitual en modelos de este tamano, a costa de una licencia restringida y de un uso explicitamente limitado a contenido para adultos.

Es un modelo solo en ingles, con una puerta de acceso que exige identificacion y aceptacion de no generar contenido ilegal o intimo no consentido. La evaluacion publicada por el autor es unicamente cualitativa; no hay cifras de FID ni CLIP-Score propias.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusion texto-a-imagen (familia Krea-2), no disponible el detalle interno exacto |
| Parametros totales | 12.820.073.036 (pesos completos, metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF Q8_0 y Q4_K_M |
| Idiomas soportados | Ingles (en) |
| Licencia | krea-2-license (other), con acceso restringido por puerta |
| Formato de pesos | GGUF; el modelo base se distribuye en safetensors (componentes VAE y text encoder en safetensors) |

## Arquitectura y entrenamiento
El modelo es un afinado del checkpoint base Comfy-Org/Krea-2 orientado a la generacion de imagenes con prompts maduros y NSFW. La model card no documenta la arquitectura interna ni los datos de entrenamiento: no se indica el numero de tokens, la composicion del dataset, ni si hubo tecnicas de alineacion como RLHF o DPO. Tampoco se detalla la tecnica de ajuste empleada (LoRA, full fine-tuning u otras).

Los unicos datos tecnicos publicados son los componentes recomendados para inferencia: el VAE qwen_image_vae.safetensors y el codificador de texto qwen3vl_4b_fp8_scaled.safetensors, ambos procedentes de Comfy-Org/Krea-2. El autor senala que las metricas estandar (FID y CLIP-Score) deberian situarse en linea con el modelo base, con posibles variaciones debidas al afinado y a la cuantizacion, pero no aporta mediciones.

## Capacidades
- Generacion de imagenes a partir de prompts de texto en ingles, con enfasis declarado en adherencia a prompts NSFW.
- Ejecucion local mediante cuantizacion GGUF (Q8_0 y Q4_K_M) para ajustar el consumo de memoria.
- Integracion con ComfyUI a traves de nodos de carga GGUF y de los componentes VAE y text encoder especificados.
- Compatibilidad con la libreria diffusers segun los metadatos del Hub (el autor indica soporte via loaders GGUF).
- No se documentan capacidades de edicion de imagen, inpainting, control estructural, salida de video ni tool calling.
- Multilingue: no; el modelo declara unicamente ingles.

## Casos de uso
- Generacion de ilustracion para adultos en estudio o produccion editorial: el modelo permite crear imagenes a partir de descripciones textuales detalladas, con el ajuste especifico para prompts NSFW que justifica el fork.
- Prototipado visual con presupuesto de VRAM limitado: la variante Q4_K_M (8,3 GB) permite ejecutar el modelo en GPUs de consumo, algo inviable con los pesos completos de 12,8 mil millones de parametros.
- Flujos de trabajo en ComfyUI con nodos personalizados: al usar el formato GGUF y los componentes del repositorio base, se puede encadenar con upscalers, VAE decode y postprocesado dentro de un grafo ya existente.
- Investigacion sobre cuantizacion en modelos de difusion: la disponibilidad de dos niveles de cuantizacion (Q8_0 y Q4_K_M) permite comparar degradacion de calidad frente a ahorro de memoria en el mismo modelo base.
- Generacion por lotes en entornos locales y offline: al no requerir API externa, resulta adecuado para pipelines que deben operar sin conexion y con control total sobre los datos.
- Evaluacion de adherencia a prompts restrictivos: equipos que analicen sesgos y comportamiento de modelos afinados pueden comparar las respuestas cualitativas del modelo frente al base Krea-2.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. El autor indica que la evaluacion ha sido cualitativa (adherencia a prompts NSFW y calidad de imagen) y que las metricas cuantitativas (FID, CLIP-Score) se anadiran en futuras actualizaciones.

## Requisitos de hardware
- VRAM estimada en pesos completos (12,8 mil millones de parametros): no disponible; el repo completo ocupa 44,5 GB y no se especifican requisitos de inferencia en precision nativa.
- Variante Q8_0 (14,6 GB): requiere al menos unos 15-16 GB de VRAM o el uso de offload a RAM/CPU; encaja en GPUs de 16 GB o superiores.
- Variante Q4_K_M (8,3 GB): puede ejecutarse en GPUs de 10-12 GB de VRAM, incluyendo modelos de consumo como la RTX 4080 o RTX 3090; en tarjetas de 8 GB sera necesario offload.
- Componentes adicionales: el VAE qwen_image_vae y el text encoder qwen3vl_4b_fp8_scaled anaden consumo de memoria no cuantificado en la model card.
- Despliegue: ComfyUI con nodos GGUF; no se dokumentan opciones para vLLM, TGI u Ollama (el modelo no es un LLM).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Formato | Licencia | Idiomas | Notas |
|---|---|---|---|---|---|
| Wild_Krea-2-turbo_NSFW | 12.820.073.036 | GGUF (Q8_0, Q4_K_M) | krea-2-license (other, con acceso restringido) | Ingles | Afinado NSFW de Krea-2; evaluacion solo cualitativa |
| Comfy-Org/Krea-2 (base) | no disponible | safetensors | krea-2-license | Ingles | Modelo base del que deriva; componentes VAE y text encoder recomendados |
| Otros afinados NSFW de modelos de difusion | no disponible | no disponible | no disponible | no disponible | No hay datos proporcionados para una comparacion cuantitativa |

## Limitaciones y advertencias
- Contenido para adultos: el modelo esta marcado como not-for-all-audiences y puede generar imagenes sexualmente explicitas; no es adecuado para entornos sin filtrado ni para uso con menores.
- La puerta de acceso exige aceptar explicitamente que no se usara para generar contenido ilegal ni imagenes intimas no consentidas; su incumplimiento queda fuera de los terminos de uso.
- Licencia restringida (krea-2-license): conviene revisar el enlace completo antes de cualquier uso comercial; no hay permisos claros documentados en la model card.
- Solo ingles: los prompts en castellano u otros idiomas no estan soportados oficialmente y pueden degradar la adherencia.
- Sin metricas cuantitativas publicadas: la calidad y la fidelidad al prompt solo estan validadas cualitativamente, lo que limita su comparacion objetiva y su idoneidad para produccion regulada.
- Riesgo de alucinacion visual y de sesgos: no hay informacion documentada sobre sesgos de generacion; el afinado NSFW puede desplazar la distribucion del modelo base hacia determinados tipos de contenido.
- Cuantizacion GGUF: pueden aparecer artefactos o perdidas de detalle frente a los pesos completos, no medidas en la model card.
- No es un modelo de lenguaje: no ofrece tool calling, agentes ni razonamiento multi-paso pese a la inclusion de un text encoder tipo Qwen3-VL.

## Enlaces
- Pagina del modelo en Hugging Face: https://huggingface.co/ModdiAdam/Wild_Krea-2-turbo_NSFW
- Repositorio del modelo base: https://huggingface.co/Comfy-Org/Krea-2
- Licencia krea-2-license: https://huggingface.co/Comfy-Org/Krea-2/blob/main/LICENSE.md
- VAE recomendado: https://huggingface.co/Comfy-Org/Krea-2/resolve/main/vae/qwen_image_vae.safetensors
- Text encoder recomendado: https://huggingface.co/Comfy-Org/Krea-2/resolve/main/text_encoders/qwen3vl_4b_fp8_scaled.safetensors
- Variante Q8_0: https://huggingface.co/ModdiAdam/Wild_Krea-2-turbo_NSFW/blob/main/Wild_Krea-2-turbo_NSFW-Q8_0.gguf
- Variante Q4_K_M: https://huggingface.co/ModdiAdam/Wild_Krea-2-turbo_NSFW/blob/main/Wild_Krea-2-turbo_NSFW-Q4_K_M.gguf
- Sitio del desarrollador original: https://krea.ai
- Perfil del autor del afinado: https://huggingface.co/ModdiAdam
