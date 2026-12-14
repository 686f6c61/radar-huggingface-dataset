# gravion-ux/gravion-omni

## Resumen

Gravion Omni es un modelo publicado por el desarrollador gravion-ux (Priyanshu Kumar Thakur) como parte de la plataforma modular Gravion AI, que según la model card agrupa 19 modelos propios. El modelo se presenta como una solución "todo en uno" orientada a ejecución local en CPU, sin necesidad de API key ni conexión de red, con una ventana de contexto declarada de 262.144 tokens.

A pesar de la etiqueta "Omni" y de la lista de capacidades anunciadas (chat, coder, música, imagen, vídeo, ciberseguridad, agéntico, traducción, etc.), la model card describe el artefacto real como un clasificador disperso de n-gramas con 45.967.737 parámetros contados a partir de pesos cuantizados almacenados. No se trata, por tanto, de un transformer generativo al uso, sino de un clasificador entrenado sobre un corpus semilla propio de 22.549 ejemplos y 1.830 clases de respuesta, con un mecanismo de respaldo determinista cuando no hay coincidencia formada con suficiente confianza.

La relevancia del modelo es limitada y debe evaluarse con cautela: no hay pipeline declarado, cero descargas y cero likes en el momento de la consulta, y la información técnica disponible es escasa. Esta ficha recoge lo que la model card afirma explícitamente y marca como "no disponible" todo aquello que no se puede verificar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Clasificador disperso de n-gramas (sparse n-gram classifier); no es un transformer generativo |
| Parametros totales | 45.967.737 (contados a partir de pesos cuantizados almacenados) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 262.144 tokens (según model card; sin verificación independiente) |
| Tipos de cuantizacion | Pesos almacenados en formato cuantizado (tipo concreto no disponible) |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | No disponible (la model card menciona "stored quantized weights" sin especificar formato) |

## Arquitectura y entrenamiento

La model card describe el modelo como un clasificador disperso de n-gramas, no como una red neuronal transformer. Los 45.967.737 parámetros corresponden al recuento de los pesos cuantizados almacenados. El entrenamiento se realizó exclusivamente con el corpus semilla propiedad de Gravion ("Gravion Omni seed corpus"), compuesto por 22.549 ejemplos distribuidos en 1.830 clases de respuesta. No se documenta el número de tokens de entrenamiento, la composición del dataset, ni si hubo fases de RLHF, DPO o ajuste supervisado convencional.

El modelo incorpora un mecanismo de respaldo determinista que se activa cuando no encuentra una coincidencia formada con suficiente confianza en las clases aprendidas. No se detalla en la información disponible qué innovaciones técnicas adicionales (decodificación especulativa, atención lineal, etc.) incorpora, ni cómo se concilia la ventana de contexto de 262.144 tokens con una arquitectura de clasificación por n-gramas.

## Capacidades

- Clasificación y enrutamiento de consultas hacia 1.830 clases de respuesta predefinidas.
- Capacidades anunciadas en la model card: chat, soporte, coder, website-builder, música, imagen, vídeo, ciberseguridad, agéntico, traducción, resumen, recuperación, análisis de datos y document-QA (sin verificación independiente de cada una).
- Ejecución local en CPU, offline, sin API key ni conexión de red.
- Respaldo determinista ante consultas sin coincidencia formada.
- No se documenta soporte de tool calling ni de function calling.
- No se documenta modo de razonamiento (thinking mode), visión ni audio reales pese a las etiquetas de capacidad.
- Capacidades multilingües: no disponibles.

## Casos de uso

- Enrutamiento de intenciones en local: usar el clasificador para dirigir consultas de usuario hacia módulos especializados dentro de la plataforma Gravion AI, aprovechando las 1.830 clases de respuesta.
- Clasificación de tickets de soporte offline: desplegar el modelo en entornos sin conectividad para categorizar incidencias según las clases aprendidas del corpus semilla.
- Filtrado previo en pipelines de document-QA: emplear el clasificador como primera etapa para decidir qué respuestas predefinidas aplicar antes de invocar un modelo generativo mayor.
- Demostraciones educativas de clasificación por n-gramas: ilustrar el funcionamiento de clasificadores dispersos y mecanismos de respaldo determinista en cursos o talleres.
- Prototipado rápido sin infraestructura GPU: al ejecutarse en CPU y sin red, sirve para validar flujos de integración antes de invertir en modelos mayores.
- Etiquetado asistido de datos: usar las clases de respuesta como taxonomía para preanotar ejemplos que luego se revisan manualmente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en el sentido habitual; el modelo está diseñado para ejecutarse en CPU.
- GPU recomendadas: no disponibles; el runtime declarado es CPU.
- ¿Cabe en GPU consumer? No se documenta soporte GPU; el diseño es para CPU offline.
- Opciones de despliegue: ejecución local offline sin API key; no se especifican integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de la misma categoría (clasificadores dispersos de n-gramas) ni datos de rendimiento que permitan una comparación rigurosa con alternativas.

## Limitaciones y advertencias

- El artefacto es un clasificador de n-gramas, no un modelo generativo: las capacidades anunciadas (imagen, vídeo, música, agéntico) no están respaldadas por la descripción técnica de la model card.
- El entrenamiento se limita a un corpus semilla propio de 22.549 ejemplos y 1.830 clases; la cobertura fuera de ese dominio es incierta.
- Riesgo elevado de respuestas incorrectas o irrelevantes cuando la consulta no encaja en una clase aprendida, activándose el respaldo determinista.
- No hay datos publicados de sesgos, evaluación de calidad ni benchmarks.
- La ventana de contexto de 262.144 tokens declarada no está justificada por la arquitectura descrita.
- Licencia MIT: permite uso comercial, pero conviene verificar las condiciones de la plataforma Gravion AI API para el acceso completo.
- Cero descargas y cero likes en el momento de la consulta: ausencia de validación por parte de la comunidad.
- No recomendado para producción crítica sin evaluación propia previa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/gravion-ux/gravion-omni
- Listado principal de la plataforma Gravion AI: https://huggingface.co/gravion-ux/gravion-ai
