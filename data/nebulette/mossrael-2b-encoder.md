# nebulette/mossrael-2b-encoder

## Resumen

mossrael-2b-encoder es un adaptador de proyección de características publicado por el usuario nebulette sobre el modelo base OpenMOSS-Team/MOSS-Image-Base. No se trata de un modelo de lenguaje generativo al uso, sino de un componente de codificación de prompts orientado a la generación de imágenes con estilos de artista, construido a partir de un backbone Qwen 2B (etiquetado como qwen3_5 en los tags). El repositorio ocupa 3,8 GB y contiene 1.907.009.344 parámetros en formato safetensors, lo que corresponde esencialmente al tamaño del encoder subyacente más la proyección.

El modelo se presenta como la cuarta iteración de la familia Moqs, continuación directa del finetune Moss:RAEL, e incorpora soporte de layouts en JSON (sin campo de texto), un catálogo de 400 géneros y técnicas artísticas, y nombres de referencia en formatos como "style of name" o "art by @name". Declara compatibilidad hacia atrás con MOSSad y está pensado para traducir descripciones en lenguaje natural y etiquetas tipo booru a representaciones de estilo utilizables por el pipeline de imagen.

Es relevante en el nicho de la generación de imágenes con control fino de estilo: permite ponderación de prompts mejorada, etiquetas de una sola palabra, bigramas de Danbooru e inglés, y referencias @name tanto en listas separadas por comas como en lenguaje natural. La licencia Apache 2.0 facilita su integración, aunque el idioma declarado es únicamente inglés y la documentación pública es muy escasa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder basado en Qwen 2B (tag qwen3_5) con proyección de características para MOSS-Image |
| Parametros totales | 1.907.009.344 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (librería diffusers) |

## Arquitectura y entrenamiento

La información disponible indica que se trata de un adaptador (base_model_relation: adapter) que proyecta características de un encoder Qwen 2B hacia el espacio del modelo MOSS-Image. El backbone es, por tanto, un transformer de la familia Qwen, y la innovación principal reside en la capa de proyección de características (feature-projection) que alinea las representaciones textuales con las necesidades del pipeline de difusión. No se detalla el número de tokens de entrenamiento ni la composición exacta del dataset.

Los datos de origen citados en la model card incluyen colores y verbos comunes, cientos de nombres de artistas, taxonomías y etiquetas de Danbooru (danbooru_tags_classified, danbooru_tag_taxonomy, danbooru2026_moe, danbooru_wiki_2606), 40.000 muestras de Gelbooru con etiquetas nuevas, openart_painterly_foundations, pexels_portrait, el conjunto saber (arXiv 2610.22602), sdxl_artists, spright_coco y z_image_ethnicity. No se especifica si hubo RLHF, DPO ni otras fases de alineamiento.

## Capacidades

- Codificación de prompts de estilo artístico: traduce descripciones y etiquetas a representaciones de estilo para el pipeline MOSS-Image.
- Soporte de layouts en JSON sin campo de texto, útil para definir composición y pose de forma estructurada.
- Catálogo de 400 géneros y técnicas artísticas reconocidas.
- Referencias de artista en formatos "style of name" y "art by @name", tanto en listas separadas por comas como en lenguaje natural.
- Ponderación de prompts mejorada respecto a versiones anteriores.
- Manejo de etiquetas de una sola palabra, nombres de personajes comunes (en mayúsculas o minúsculas), bigramas de Danbooru y bigramas en inglés.
- Compatibilidad hacia atrás con MOSSad.
- No se documentan capacidades de tool calling, agentes, visión ni audio; el modelo es un encoder, no un generador de texto conversacional.

## Casos de uso

- Generación de ilustración con estilo de artista concreto: el encoder traduce referencias del tipo "art by @nombre" a la representación que consume MOSS-Image, permitiendo reproducir estilos de forma consistente.
- Control de composición mediante layouts JSON: integrado con el editor de layouts de mossimage.org, se pueden fijar poses y distribución de elementos antes de la generación.
- Etiquetado automático de datasets de ilustración: su conocimiento de taxonomías Danbooru y Gelbooru permite normalizar etiquetas de estilo en corpus de imágenes.
- Herramientas de creación para artistas: un front-end podría aceptar descripciones en lenguaje natural con bigramas y ponderaciones y delegar en este encoder la traducción al pipeline de difusión.
- Experimentación en investigación sobre control de estilo: al ser un adaptador Apache 2.0 sobre un backbone Qwen 2B, sirve como punto de partida para estudiar proyecciones de características en modelos de imagen.
- Prototipado de generadores de fan-art: el soporte de nombres de personajes y etiquetas booru lo hace adecuado para pipelines orientados a comunidades de ilustración.
- Migración desde versiones previas: proyectos que ya usan MOSSad pueden actualizar manteniendo compatibilidad y ganando soporte de layouts JSON y ponderación mejorada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint ocupa 3,8 GB en safetensors; en FP16 serían aproximadamente 3,8 GB solo para los pesos, más el modelo base MOSS-Image que debe cargarse en paralelo.
- GPU recomendadas: no disponible en la documentación; por tamaño, una GPU con 16 GB o más (RTX 4080/4090, A100, H100) es un punto de partida razonable para el conjunto encoder más pipeline de imagen.
- Cabe en GPU de consumo: previsiblemente sí para el encoder aislado en GPUs de 8-12 GB, aunque el pipeline completo de difusión requiere más memoria; no confirmado por el autor.
- Opciones de despliegue: librería diffusers (declarada); no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI, que además no aplican a un encoder de este tipo.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| nebulette/mossrael-2b-encoder | 1.907 M | no disponible | Apache 2.0 | Encoder de estilo para MOSS-Image |
| OpenMOSS-Team/MOSS-Image-Base | no disponible | no disponible | no disponible | Modelo base de imagen sobre el que se aplica el adaptador |
| Qwen/Qwen3.5-2B | ~2.000 M | no disponible | no disponible | Backbone de lenguaje del encoder |

No se dispone de datos de rendimiento comparativo entre estas alternativas en la información proporcionada.

## Limitaciones y advertencias

- Solo soporta inglés; los prompts en otros idiomas pueden degradar la calidad de la codificación.
- Documentación muy escasa: no hay información sobre contexto máximo, cuantizaciones soportadas ni benchmarks, lo que dificulta evaluar su robustez en producción.
- Es un adaptador dependiente de MOSS-Image y de Qwen 2B; no funciona de forma autónoma y hereda las limitaciones de ambos.
- Riesgo de sesgo derivado de los datasets de origen (Danbooru, Gelbooru, pexels_portrait, z_image_ethnicity), que pueden sobrerrepresentar ciertos estilos, demografías y convenciones de la comunidad booru.
- Riesgo de alucinación de estilos o artistas: puede generar representaciones plausibles pero incorrectas para nombres poco frecuentes.
- Aunque la licencia es Apache 2.0, conviene verificar las licencias del modelo base y de los datasets de entrenamiento antes de un uso comercial.
- El repositorio tiene un número muy bajo de descargas (26) y likes (1), señal de escasa validación por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/nebulette/mossrael-2b-encoder
- Modelo base: https://huggingface.co/OpenMOSS-Team/MOSS-Image-Base
- Finetune previo Moss:RAEL: https://huggingface.co/sselpah/MossRAEL
- Backbone Qwen 2B: https://huggingface.co/Qwen/Qwen3.5-2B
- Editor de layouts: https://mossimage.org/layout/
- Dataset de conteo de imágenes de Moss:RAEL: https://huggingface.co/sselpah/MossRAEL/blob/main/dataset_image_counts.json
