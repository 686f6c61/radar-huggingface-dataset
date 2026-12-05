# MindIndigo/Indi1

## Resumen

Indi1 es un modelo de lenguaje de tipo base desarrollado por MindIndigo, un autor que lo presenta como su primer modelo publicado. Se trata de un transformer de aproximadamente 18 millones de parámetros (17.980.928 exactos según los pesos en safetensors) entrenado desde inicialización aleatoria sobre la obra completa de Shakespeare. No es un modelo ajustado por instrucciones ni un asistente conversacional: su propósito es la generación de texto por continuación (completion), al estilo de los modelos educativos tipo nanoGPT.

El modelo se distribuye en formato GGUF con tres cuantizaciones (Q4_K_M, Q8_0 y FP16), lo que lo hace ejecutable en cualquier equipo, incluidos portátiles modestos o incluso CPU, dado su reducidísimo tamaño (el repositorio completo ocupa unos 0,1 GB). Está etiquetado con el corpus `tinyshakespeare`, el conjunto de datos clásico utilizado en tutoriales de entrenamiento de transformers desde cero.

Su relevancia es fundamentalmente didáctica y de referencia: sirve como ejemplo mínimo reproducible de un pipeline completo de entrenamiento, exportación a GGUF y publicación en Hugging Face. No compite con modelos de propósito general y no debe evaluarse con los mismos criterios que un LLM moderno.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (detalles no disponibles) |
| Parametros totales | 17.980.928 (aprox. 18M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M, Q8_0, FP16 (GGUF); pesos originales en safetensors |
| Idiomas soportados | Ingles (segun model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors y GGUF |

## Arquitectura y entrenamiento

La información pública no detalla la arquitectura interna más allá de tratarse de un transformer decoder-only de unos 18M de parámetros, coherente con las configuraciones típicas de modelos didácticos tipo GPT pequeño (embedding de dimensión reducida, varias capas y cabezas de atención). El entrenamiento se realizó desde inicialización aleatoria sobre la obra completa de Shakespeare, presumiblemente el corpus `tinyshakespeare` citado en las etiquetas, y no se documenta el número exacto de tokens, la composición del dataset ni si hubo fases de ajuste fino supervisado o preferencias (RLHF/DPO).

No se mencionan innovaciones técnicas destacables (atención lineal, decodificación especulativa, mezcla de expertos, etc.). El valor técnico del modelo reside en su simplicidad: es un artefacto reproducible de extremo a extremo, desde el entrenamiento hasta la exportación a GGUF para inferencia local.

## Capacidades

- Generación de texto por continuación (completion) en inglés, con estilo y vocabulario propios del corpus de Shakespeare.
- No es un modelo de instrucciones: no sigue órdenes ni mantiene diálogos estructurados de forma fiable.
- No dispone de soporte documentado de tool calling ni function calling.
- No dispone de capacidades de agente ni de razonamiento multi-paso.
- Multilingüismo limitado al inglés (idioma declarado en la model card).
- Sin capacidades de visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Aprendizaje de pipelines de entrenamiento: sirve como ejemplo mínimo para entender cómo se entrena un transformer desde cero y se exporta a GGUF para su distribución.
- Pruebas de infraestructura de inferencia: al ocupar tan poco espacio, permite validar configuraciones de llama.cpp, Ollama u otros runners sin consumir recursos significativos.
- Demostraciones educativas de generación de texto: útil en clases o talleres para ilustrar cómo un modelo pequeño aprende a imitar el estilo de un corpus concreto.
- Experimentos de cuantización: comparar la calidad de salida entre Q4_K_M, Q8_0 y FP16 en un modelo de 18M es rápido y barato, lo que lo convierte en un banco de pruebas ideal.
- Generación de texto creativo de estilo isabelino: puede producir continuaciones con aire shakespeariano para prototipos o ejercicios literarios.
- Pruebas de integración en endpoints compatibles: la etiqueta `endpoints_compatible` sugiere su uso para validar despliegues HTTP ligeros en entornos de desarrollo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: inferior a 1 GB en todas las cuantizaciones; la versión FP16 ronda los 36 MB de pesos y Q4_K_M aproximadamente 10-12 MB.
- GPU recomendadas: cualquier GPU con al menos 1 GB de memoria; funciona también en CPU sin problemas.
- Cabe en cualquier GPU de consumo, incluidas integradas y placas muy antiguas.
- Opciones de despliegue: llama.cpp, Ollama y cualquier runtime compatible con GGUF; los pesos safetensors permiten su carga con bibliotecas de Python estándar.
- Latencia y throughput: no disponibles de forma oficial, pero por su tamaño la generación es prácticamente instantánea en hardware moderno.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Indi1 | ~18M | no disponible | Apache 2.0 | Hugging Face (safetensors + GGUF) |
| Modelos nanoGPT de referencia (p. ej. shakespeare_char) | ~10M | no disponible | MIT (segun implementación) | Repositorios de código, no siempre en HF |
| GPT-2 small | 124M | 1024 tokens | MIT | Hugging Face |

La comparación con GPT-2 small resulta ilustrativa por diferencia de escala: Indi1 es aproximadamente siete veces más pequeño y está especializado en un único corpus, mientras que GPT-2 small ofrece mayor generalidad y contexto documentado. Frente a otros modelos didácticos de nanoGPT, Indi1 destaca por publicar cuantizaciones GGUF listas para usar, algo poco habitual en este segmento.

## Limitaciones y advertencias

- Modelo base sin ajuste por instrucciones: no debe usarse como asistente ni en aplicaciones conversacionales sin un ajuste adicional.
- Fuerte riesgo de alucinación y de degradación del texto en continuaciones largas, típico de modelos de este tamaño.
- Vocabulario y estilo limitados al corpus de Shakespeare; el rendimiento fuera de ese dominio será muy pobre.
- Contexto máximo no documentado, lo que dificulta planificar su uso en produccion.
- Aunque la licencia Apache 2.0 permite uso comercial, la calidad y fiabilidad del modelo lo hacen inadecuado para entornos productivos reales.
- Sin información sobre sesgos, datos de entrenamiento exactos ni evaluaciones de seguridad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/MindIndigo/Indi1
- Cuantización Q4_K_M: https://huggingface.co/MindIndigo/Indi1/blob/main/Indi1-Q4_K_M.gguf
- Cuantización Q8_0: https://huggingface.co/MindIndigo/Indi1/blob/main/Indi1-Q8_0.gguf
- Cuantización FP16: https://huggingface.co/MindIndigo/Indi1/blob/main/Indi1-F16.gguf
