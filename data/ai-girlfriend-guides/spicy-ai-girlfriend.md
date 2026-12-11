# ai-girlfriend-guides/spicy-ai-girlfriend

## Resumen

El repositorio `ai-girlfriend-guides/spicy-ai-girlfriend` alojado en Hugging Face no contiene un modelo de inteligencia artificial en el sentido técnico del término. Se trata de una página de aterrizaje promocional (afiliada) publicada bajo la etiqueta de "guide" y "comparison", cuyo contenido es una reseña de cuatro aplicaciones de chat con personajes femeninos generados por IA: SpicyChat, Swipey, Lovescape y Secrets AI. El autor, `ai-girlfriend-guides`, no publica pesos, tokenizador, configuración ni código de inferencia.

El artefacto no incluye arquitectura, parámetros, ventana de contexto ni datos de entrenamiento, ya que no es un modelo entrenado sino un documento Markdown con enlaces de afiliado. La model card está redactada en inglés, está dirigida a un público adulto (18+) y su propósito es el marketing de servicios de terceros, no la distribución de un modelo abierto. Cualquier intento de cargarlo con `transformers`, `vLLM` o `llama.cpp` fallará porque no existen ficheros de pesos.

Por tanto, esta ficha se limita a documentar lo que el repositorio contiene realmente y advierte de que no debe confundirse con un modelo de lenguaje utilizable. Todos los campos técnicos se marcan como "no disponible" y se detalla el contenido real del README para que desarrolladores e investigadores puedan descartarlo rápidamente en sus evaluaciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (no es un modelo de IA; es una guía promocional en Markdown) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (según el campo `language` de la model card) |
| Licencia | no disponible |
| Formato de pesos | no disponible (no hay ficheros de pesos: solo README) |

## Arquitectura y entrenamiento

No existe arquitectura de red neuronal ni proceso de entrenamiento. El repositorio contiene únicamente un `README.md` con texto promocional, una tabla comparativa de cuatro aplicaciones de terceros y enlaces de afiliado con parámetros de seguimiento (`aff_sub`, `aff_sub2`, `aff_sub3`, `aff_sub5`). Los tags declarados (`guide`, `comparison`, `spicy-ai-girlfriend`) confirman que el artefacto es un documento de comparación, no un checkpoint.

No se ha publicado información sobre dataset, número de tokens, técnicas de alineación (RLHF, DPO) ni innovaciones de inferencia (decodificación especulativa, atención lineal). El contenido del README cita funcionalidades de las apps reseñadas (chat con personajes, feed tipo TikTok, generación de vídeo, "Reels"), pero esas capacidades pertenecen a los servicios de terceros, no a este repositorio.

## Capacidades

- No ofrece generación de texto, razonamiento, código ni matemáticas: no hay modelo subyacente.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingües más allá del texto en inglés del README.
- No incluye modo thinking, visión ni audio.
- La única "capacidad" del artefacto es servir como página de afiliación con enlaces a SpicyChat, Swipey, Lovescape y Secrets AI.

## Casos de uso

- Ninguno de los casos de uso habituales de un modelo de IA (generación, clasificación, RAG, agentes) es aplicable, porque no existen pesos ni API asociada al repositorio.
- Auditoría de repositorios sospechosos: un equipo de MLOps puede usar esta ficha como referencia para identificar artefactos de spam o marketing en Hugging Face y excluirlos de sus pipelines de descubrimiento de modelos.
- Filtrado en catálogos internos: si una organización indexa modelos de Hugging Face automáticamente, puede descartar este ID por su naturaleza no técnica y evitar contaminar métricas de evaluación.
- Formación sobre higiene de datos: sirve como ejemplo de repositorio con enlaces de afiliado y contenido para adultos que conviene marcar como no apto en entornos corporativos o educativos.
- Investigación sobre SEO y spam en plataformas de modelos: el patrón de tags (`guide`, `comparison`) y de enlaces con tracking es un caso de estudio de abuso de la plataforma.
- Documentación de cumplimiento: permite justificar ante un comité la decisión de bloquear el autor `ai-girlfriend-guides` en un proxy de descargas interno.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica; no hay pesos que cargar.
- GPU recomendadas: ninguna.
- Compatibilidad con GPU de consumo: no aplica.
- Opciones de despliegue (vLLM, llama.cpp, Ollama, TGI): no aplica; el repositorio solo contiene un README en Markdown.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Repositorio | Tipo de artefacto | Parametros | Contexto | Licencia | Pesos disponibles |
|---|---|---|---|---|---|
| ai-girlfriend-guides/spicy-ai-girlfriend | Guía promocional en Markdown | no disponible | no disponible | no disponible | No |
| Modelos de chat open source de propósito general (p. ej. familias tipo Llama, Mistral, Qwen) | Modelo de lenguaje | Miles de millones (variable) | Miles de tokens (variable) | Licencias abiertas o comunitarias | Sí |
| Repositorios de "guides" y "comparison" en Hugging Face | Documentos Markdown | no disponible | no disponible | Variable | No |

La comparación con modelos reales no es significativa porque este repositorio no comparte categoría técnica con ellos. Se incluye únicamente para dejar constancia de la ausencia de pesos y de la naturaleza documental del artefacto.

## Limitaciones y advertencias

- No es un modelo de IA: no se puede descargar, cargar ni ejecutar con herramientas estándar (`transformers`, `vLLM`, `llama.cpp`, `Ollama`).
- Contenido dirigido a adultos (18+) y con temática explícita según la propia model card.
- Presencia de enlaces de afiliado con parámetros de seguimiento; el contenido tiene finalidad comercial, no técnica.
- Ausencia total de licencia declarada, lo que impide determinar condiciones de uso comercial o redistribución.
- Riesgo de confusión en pipelines automatizados de descubrimiento de modelos: conviene bloquear el autor o los tags `guide` y `comparison` si se indexan repositorios por popularidad.
- Cero descargas y cero "likes" en el momento de la consulta, lo que sugiere un artefacto de reciente creación sin validación comunitaria.
- No hay información sobre sesgos, alucinación o limitaciones idiomáticas porque no existe modelo subyacente que evaluar.
- Fecha de creación declarada como 2026-12-11, posterior a la fecha habitual de consulta; conviene verificar la coherencia temporal si se usa como referencia.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/ai-girlfriend-guides/spicy-ai-girlfriend
- Página de afiliación de SpicyChat citada en el README: https://t.vlmai-5.com/422296/8372
- Página de afiliación de Swipey citada en el README: https://t.vlmai-5.com/422296/10100/0
- Página de afiliación de Lovescape citada en el README: https://t.vlmai-5.com/422296/7886
- Página de afiliación de Secrets AI citada en el README: https://t.vlmai-5.com/422296/10381/0
- Hub de comparación citado por el autor: https://nsfw-ai-chat-bot.pages.dev/
- Paper, blog técnico o repositorio de código: no disponible.
