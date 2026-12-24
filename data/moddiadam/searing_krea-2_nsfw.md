# ModdiAdam/Searing_Krea-2_NSFW

## Resumen

Searing Krea-2 NSFW es un modelo de generacion de imagenes texto-a-imagen derivado de Krea-2, publicado por el usuario ModdiAdam en Hugging Face. Se trata de un ajuste orientado a prompts maduros y contenido NSFW, manteniendo la base arquitectonica del modelo original de Krea. El modelo se distribuye en formato GGUF en dos cuantizaciones (Q8_0 y Q4_K_M), lo que permite adaptarlo a distintos presupuestos de VRAM y RAM.

El peso completo del repositorio asciende a 22,9 GB y los metadatos del Hub indican 12.820.073.036 parametros totales. El modelo esta pensado para su uso en ComfyUI, donde requiere componentes externos del repositorio Comfy-Org/Krea-2: un VAE (`qwen_image_vae.safetensors`) y un codificador de texto (`qwen3vl_4b_fp8_scaled.safetensors`).

Es relevante ahora porque muestra la tendencia de publicar variantes especializadas de modelos de difusion de gran tamano en GGUF, con el objetivo de hacer viable su ejecucion en hardware de consumo. La licencia es la Krea-2 License, con restricciones de uso que deben revisarse antes de cualquier despliegue comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusion texto-a-imagen (base Krea-2), no disponible el detalle interno |
| Parametros totales | 12.820.073.036 |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF Q8_0 y Q4_K_M |
| Idiomas soportados | Ingles (segun la model card) |
| Licencia | Krea-2 License (license: other) |
| Formato de pesos | GGUF (diffusion_models), safetensors para VAE y text encoder |

Tamano de los ficheros GGUF:

| Fichero | Tamano |
|---|---:|
| `Searing_Krea-2_NSFW-Q8_0.gguf` | 14,6 GB |
| `Searing_Krea-2_NSFW-Q4_K_M.gguf` | 8,32 GB |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna del modelo base Krea-2 ni el proceso de entrenamiento o ajuste aplicado sobre el. Segun los metadatos, se trata de un pipeline `text-to-image` gestionado con la libreria `diffusers` y distribuido en GGUF, lo que sugiere un modelo de difusion con un codificador de texto separado de tipo Qwen3-VL de 4B (segun la recomendacion de `qwen3vl_4b_fp8_scaled.safetensors`) y un VAE especifico de Qwen Image.

No se dispone de informacion sobre el numero de tokens o imagenes empleados en el entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de ajuste como LoRA, fine-tuning completo o alineacion por preferencias. La model card solo menciona que el modelo ha sido evaluado cualitativamente para adherencia a prompts NSFW y calidad de imagen, sin datos cuantitativos.

## Capacidades

- Generacion de imagenes texto-a-imagen a partir de prompts en ingles.
- Enfasis en prompts maduros y contenido NSFW, segun la descripcion del autor.
- Compatibilidad con flujos de trabajo de ComfyUI mediante cargadores GGUF.
- Dos niveles de cuantizacion para adaptarse a distintos limites de memoria.
- Requiere componentes externos (VAE y text encoder) del repositorio Comfy-Org/Krea-2.
- No se documentan capacidades de edicion de imagen, inpainting, control de estructura ni tool calling.

## Casos de uso

- Generacion de ilustraciones para proyectos editoriales de ficcion adulta: el modelo puede generar escenas con prompts descriptivos en ingles, y su licencia y orientacion NSFW encajan con publicaciones dirigidas a un publico adulto verificado.
- Prototipado visual en estudios de arte digital: iteraciones rapidas de conceptos con un pipeline texto-a-imagen local, usando la cuantizacion Q4_K_M en equipos con VRAM limitada.
- Integracion en ComfyUI para pipelines creativos personalizados: el formato GGUF y la estructura de directorios recomendada permiten montar nodos encadenados con VAE y text encoder propios.
- Investigacion sobre adherencia a prompts en modelos ajustados: el modelo sirve como caso de estudio de como un fine-tuning especifico modifica el comportamiento de un modelo base de difusion.
- Generacion local en entornos sin conectividad a APIs externas: al ejecutarse en local con GGUF, es adecuado para talleres o estudios que requieren privacidad de los prompts.
- Evaluacion comparativa de cuantizaciones: permite medir el impacto de Q8_0 frente a Q4_K_M en calidad percibida y fidelidad al prompt en un mismo modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo indica que el modelo fue evaluado cualitativamente para adherencia a prompts NSFW y calidad de imagen, y que cualquier evaluacion cuantitativa podria anadirse en futuras actualizaciones.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Como referencia orientativa, el fichero Q4_K_M ocupa 8,32 GB y el Q8_0 14,6 GB, a lo que hay que sumar la memoria del VAE y del text encoder Qwen3-VL 4B (en fp8 escalado) y el overhead del runtime.
- GPU recomendadas: no disponibles. Por el tamano de los pesos, encajan en GPUs de 16-24 GB o superiores (por ejemplo, RTX 4090 o A100) si se usa la cuantizacion Q8_0 con margen para los componentes adicionales; la Q4_K_M es mas adecuada para GPUs de 12-16 GB.
- Cabe en GPU de consumo: si, previsiblemente en tarjetas de 12 GB o mas con Q4_K_M, y en 16-24 GB con Q8_0, segun el margen disponible para VAE y text encoder.
- Opciones de despliegue: ComfyUI con un cargador GGUF compatible; la model card indica que la libreria `diffusers` es compatible via cargadores GGUF. No se mencionan vLLM, Ollama, TGI ni llama.cpp para este tipo de modelo.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Searing Krea-2 NSFW (ModdiAdam) | 12.820.073.036 | No disponible | Sin benchmarks publicados | Krea-2 License | Hugging Face, GGUF (Q8_0, Q4_K_M) |
| Krea-2 (Krea, modelo base) | No disponible | No disponible | No disponible | Krea-2 License | Hugging Face (Comfy-Org/Krea-2 para componentes) |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

La unica comparativa solida que se puede establecer es frente al modelo base Krea-2 del que deriva: comparten arquitectura y licencia, pero Searing Krea-2 NSFW incorpora un ajuste especifico para contenido adulto y se distribuye en GGUF para reducir requisitos de memoria.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la documentacion proporcionada; al estar ajustado para contenido NSFW, puede heredar sesgos del modelo base y del dataset de ajuste.
- Riesgo de alucinacion visual: no evaluado cuantitativamente; la model card advierte de que la calidad y la adherencia al prompt pueden variar segun cuantizacion, hardware, configuracion del flujo de trabajo y ajustes de generacion.
- Limitaciones de idioma: la model card indica que el idioma es ingles, por lo que no hay garantia de comportamiento con prompts en otros idiomas.
- Restricciones de licencia: la Krea-2 License es una licencia "other" cuyos terminos deben consultarse antes de uso comercial; el autor no reproduce el texto completo en la model card.
- Contenido sensible: el modelo esta marcado como `not-for-all-audiences` y generara contenido adulto. La model card prohibe explicitamente generar contenido ilegal, imagenes intimas no consentidas o contenido sexual con menores.
- Dependencias externas: requiere descargar VAE y text encoder de Comfy-Org/Krea-2, con sus propias condiciones de uso.
- Madurez del modelo: creado en diciembre de 2026, con solo 250 descargas y sin resultados cuantitativos publicados, lo que limita su fiabilidad para produccion sin evaluacion propia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ModdiAdam/Searing_Krea-2_NSFW
- Componentes Krea-2 (Comfy-Org): https://huggingface.co/Comfy-Org/Krea-2/tree/main
- Repositorio root Comfy-Org/Krea-2: https://huggingface.co/Comfy-Org/Krea-2
