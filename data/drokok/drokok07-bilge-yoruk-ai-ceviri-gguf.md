# drokok/drokok07-bilge-yoruk-ai-ceviri-GGUF

## Resumen

`drokok07-bilge-yoruk-ai-ceviri-GGUF` es una cuantización en formato GGUF del modelo `BILGEM-AI/Bilge-gemma3-27b-translate`, un modelo de traducción basado en la arquitectura Gemma 3 de Google con aproximadamente 27.009 millones de parámetros. Lo publica el usuario `drokok` en Hugging Face y está orientado a tareas de traducción entre turco (`tr`) e inglés (`en`), con soporte adicional de entrada imagen-texto (pipeline `image-text-to-text`).

El modelo deriva de la familia Gemma 3, por lo que hereda su licencia `gemma` y su arquitectura transformer con capacidades de visión. La versión GGUF está pensada para su despliegue en `llama.cpp` y Ollama, lo que permite ejecutar un modelo de 27B en hardware local con cuantización. Es relevante para desarrolladores que necesitan traducción turco-inglés de calidad con posibilidad de ejecución offline y sin depender de APIs externas.

El repositorio es de acceso restringido (gated): requiere aceptar las condiciones en Hugging Face antes de descargar los pesos. El tamaño del repositorio es de 61,7 GB, coherente con múltiples variantes de cuantización de un modelo de 27B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Gemma 3), multimodal imagen-texto |
| Parametros totales | 27.009.346.304 (~27B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (variantes concretas no detalladas en la información disponible) |
| Idiomas soportados | turco (tr), inglés (en) |
| Licencia | gemma |
| Formato de pesos | GGUF |
| Modelo base | BILGEM-AI/Bilge-gemma3-27b-translate |
| Pipeline | image-text-to-text |
| Acceso | restringido (gated) |
| Tamano del repositorio | 61,7 GB |

## Arquitectura y entrenamiento

El modelo se basa en Gemma 3, la arquitectura transformer de Google con soporte multimodal (entrada de imagen y texto). El modelo base `BILGEM-AI/Bilge-gemma3-27b-translate` está especializado en traducción turco-inglés, presumiblemente mediante ajuste fino sobre Gemma 3 27B. La versión publicada por `drokok` es una cuantización GGUF de ese modelo base, orientada a inferencia eficiente con `llama.cpp` y Ollama.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF o DPO en el ajuste del modelo base. Tampoco se detallan innovaciones técnicas específicas más allá de las propias de la familia Gemma 3 (como la atención con ventana deslizante y el soporte multimodal). Los metadatos indican que el modelo es conversacional y compatible con endpoints.

## Capacidades

- Traducción entre turco e inglés, tarea principal del modelo.
- Generación de texto conversacional en turco e inglés.
- Procesamiento de entradas imagen-texto (pipeline `image-text-to-text`), heredado de Gemma 3.
- Soporte de conversación multi-turno (tag `conversational`).
- Compatibilidad con `llama.cpp` y Ollama para despliegue local.
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- No se dispone de información sobre soporte de tool calling, function calling, agentes o modo de razonamiento explícito.

## Casos de uso

- Traducción automática turco-inglés en producción: el modelo puede integrarse en pipelines de traducción de documentos, correos o contenido web entre ambos idiomas gracias a su especialización en la tarea.
- Atención al cliente bilingüe: puede gestionar conversaciones multi-turno en turco e inglés, traduciendo mensajes de usuarios y generando respuestas en el idioma adecuado.
- Localización de contenido: traducción de documentación técnica, fichas de producto o material de marketing del turco al inglés (y viceversa) en entornos con requisitos de privacidad que impiden usar APIs en la nube.
- Procesamiento de documentos con imágenes: al soportar entrada imagen-texto, puede extraer y traducir texto presente en capturas, formularios escaneados o carteles.
- Despliegue offline en hardware local: la versión GGUF permite ejecutar el modelo en estaciones de trabajo o servidores propios mediante `llama.cpp` u Ollama, sin conexión a internet.
- Investigación en traducción automática: útil como punto de partida para evaluar o ajustar modelos de traducción turco-inglés en entornos académicos.
- Integración en aplicaciones de escritorio o móviles con Ollama: el formato GGUF facilita su inclusión en herramientas locales de traducción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: un modelo de 27B en cuantización GGUF de 4 bits requiere aproximadamente 15-17 GB de VRAM; en 8 bits, alrededor de 28-30 GB; en FP16, unos 54 GB. Estas cifras son estimaciones basadas en el tamaño de parámetros, no datos publicados en la ficha.
- GPU recomendadas: para cuantizaciones de 4 bits, una RTX 4090 (24 GB) o RTX 3090 (24 GB) es suficiente; para 8 bits o FP16 se recomiendan A100 (40/80 GB), H100 (80 GB) o múltiples GPU consumer.
- Cabe en GPU consumer: sí, en cuantizaciones de 4 bits (por ejemplo, Q4_K_M) en GPUs con 24 GB de VRAM como la RTX 4090 o la RTX 3090.
- Opciones de despliegue: `llama.cpp`, Ollama (tags `llama.cpp` y `ollama`), y potencialmente servidores compatibles con GGUF. No se menciona soporte explícito de vLLM o TGI en la información disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato | Acceso |
|---|---|---|---|---|---|---|
| drokok07-bilge-yoruk-ai-ceviri-GGUF | ~27B | no disponible | tr, en | gemma | GGUF | restringido (gated) |
| BILGEM-AI/Bilge-gemma3-27b-translate | ~27B | no disponible | tr, en | gemma | safetensors (presumible) | no disponible |
| Gemma 3 27B (Google) | ~27B | no disponible | multilingue | gemma | safetensors, GGUF | abierto con licencia |

La comparativa se limita a las alternativas directamente relacionadas con el modelo base y la familia Gemma 3. No se dispone de datos de rendimiento comparativo en la información proporcionada.

## Limitaciones y advertencias

- El acceso al repositorio está restringido (gated): es necesario aceptar las condiciones en Hugging Face antes de descargar los pesos.
- La licencia `gemma` impone restricciones de uso comercial y requiere cumplir los términos de la licencia de Google; es necesario revisar las condiciones antes de usarlo en producción.
- El modelo está especializado en turco e inglés; su rendimiento en otros idiomas no está garantizado y probablemente sea limitado.
- No se dispone de información sobre sesgos conocidos, riesgo de alucinación ni evaluación de seguridad.
- Al ser una cuantización GGUF, puede haber una pérdida de calidad respecto al modelo base en precisión completa, dependiendo del nivel de cuantización elegido.
- No se detallan las variantes de cuantización incluidas en el repositorio, por lo que el usuario debe inspeccionar los archivos disponibles.
- La longitud de contexto no está especificada en la información disponible, lo que dificulta planificar casos de uso con documentos largos.
- El modelo tiene pocas descargas (6) y likes (1) en el momento de la consulta, por lo que su validación comunitaria es escasa.

## Enlaces

- Hugging Face: https://huggingface.co/drokok/drokok07-bilge-yoruk-ai-ceviri-GGUF
- Modelo base: https://huggingface.co/BILGEM-AI/Bilge-gemma3-27b-translate
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información proporcionada.
