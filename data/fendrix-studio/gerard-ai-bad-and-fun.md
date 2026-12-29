# Fendrix-Studio/Gerard-AI-bad-and-fun

## Resumen

Gerard-AI-bad-and-fun, identificado por el propio autor como Fridge AI Version 1.0.6 (Very Bad Edition), es un modelo conversacional de aproximadamente 1,5 mil millones de parámetros publicado por Fendrix Studio en Hugging Face el 6 de diciembre de 2026 y actualizado el 27 de diciembre de 2026. Según la model card, se trata de una IA de broma creada «solo por diversión» por un equipo de personas menores de 17 años en Francia, con la intención explícita de ser «lo más inútil posible». No obstante, el autor remite a Stera AI como su alternativa «seria y fiable».

El repositorio se distribuye en formato GGUF, ocupa 3,9 GB y acumula 557 descargas y 2 «likes» en el momento de la consulta. Los metadatos del Hub registran 1.543.714.304 parámetros de pesos completos. La model card no documenta arquitectura, longitud de contexto, datos de entrenamiento, licencia ni idiomas soportados, por lo que la ficha refleja únicamente lo verificable.

Su relevancia es limitada desde el punto de vista técnico: sirve como ejemplo de publicación de un modelo de juguete con etiquetas de parodia y humor, y como caso de estudio sobre cómo un artefacto de ese tipo convive en el Hub con modelos de producción sin especificaciones verificables.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (la model card no la documenta) |
| Parametros totales | 1.543.714.304 (metadatos del Hub) |
| Parametros activos | No aplica (no se declara arquitectura MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF Q4 (la model card indica «1.5B chatbot (Q4)») |
| Idiomas soportados | No disponible (los tags no incluyen campo de idioma) |
| Licencia | No disponible |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

La model card no especifica la arquitectura subyacente ni detalles del entrenamiento: no se indica número de tokens, composición del dataset, ni si se aplicaron técnicas de alineamiento como RLHF o DPO. Lo único que se puede deducir de los metadatos es el recuento de parámetros (1.543.714.304) y el formato GGUF con cuantización Q4, lo que sugiere un modelo de tamaño clase 1,5B convertido a GGUF para inferencia local.

No se documenta ninguna innovación técnica. La model card incluye una tabla de «Totally Real Performance Benchmarks» con valores humorísticos (por ejemplo, 12 % en suma básica y 3 % en código que compila) que el propio autor califica de «científicamente poco fiables»; no deben interpretarse como resultados reales.

## Capacidades

- Generación de texto conversacional en el formato de chat, según el tag `conversational` y el ejemplo de uso con LM Studio.
- Respuestas erróneas o fuera de tema de forma intencionada, según la descripción del autor («disfruta de la respuesta incorrecta»).
- Compatibilidad con endpoints conversacionales, según el tag `endpoints_compatible`.
- Capacidades de razonamiento, código, matemáticas, visión, tool calling, agentes o multilingüismo: no disponibles o no documentadas.
- El propio autor desaconseja su uso para trabajo serio, tareas escolares, medicina o decisiones cotidianas.

## Casos de uso

- Pruebas de integración de pipelines de chat en LM Studio: sirve para validar la carga de un GGUF Q4 de ~1,5B parámetros y el flujo de conversación en local con un modelo deliberadamente poco fiable.
- Demostraciones y material de humor en charlas o talleres: el modelo está diseñado para producir respuestas incorrectas, lo que permite ilustrar de forma exagerada los riesgos de confiar en un modelo sin validación.
- Ejemplo educativo sobre publicación de modelos en Hugging Face: su model card, con etiquetas de parodia y licencia ausente, permite discutir buenas prácticas de documentación de artefactos en el Hub.
- Pruebas de interfaz de usuario con respuestas impredecibles: útil para comprobar cómo se comporta una UI de chat ante salidas incoherentes o fuera de tema.
- Evaluación de la gestión de modelos no licenciados en un catálogo interno: el repositorio carece de licencia declarada, por lo que sirve para probar políticas de admisión de modelos en registros corporativos.
- Benchmark de infraestructura con un modelo ligero: al tener un tamaño de repositorio de 3,9 GB y cuantización Q4, permite medir tiempos de carga y consumo de memoria en equipos modestos, siempre que se asuma que la calidad de sus respuestas no es representativa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks reales en la información disponible. La model card incluye una tabla cómica («Totally Real Performance Benchmarks») que el autor describe como «científicamente poco fiable» y que compara el modelo con un ornitorrinco (*Ornithorhynchus anatinus*) y un estuche; sus cifras no son mediciones y no deben utilizarse como referencia.

## Requisitos de hardware

- Inferencia en local con el archivo GGUF Q4 de aproximadamente 1,5B parámetros: se estima que cabe en tarjetas gráficas de consumo con al menos 4 GB de VRAM, aunque el autor no publica requisitos oficiales.
- GPU recomendadas: no disponibles. Por tamaño, debería ejecutarse sin problemas en GPU de gama media y baja (por ejemplo, tarjetas con 8 GB o más), así como en CPU mediante GGUF, pero esto no está verificado en la documentación.
- Opciones de despliegue mencionadas por el autor: LM Studio. La compatibilidad con llama.cpp, Ollama, vLLM o TGI no está documentada.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No hay datos suficientes para una comparativa técnica fiable, ya que este modelo carece de arquitectura, contexto, licencia y benchmarks declarados. La única comparación que el propio autor sugiere es con Stera AI, también de Fendrix Studio, presentado como la versión «seria y fiable», pero sin especificaciones publicadas en esta ficha.

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Gerard-AI-bad-and-fun (Fridge AI) | 1,54B (metadatos Hub) | No disponible | No disponible | Modelo de parodia/humor; GGUF Q4 |
| Stera AI (Fendrix-Studio) | No disponible | No disponible | No disponible | Alternativa «seria» sugerida por el autor |
| Otros modelos 1,5B de propósito general | No disponible en esta ficha | No disponible | No disponible | No se dispone de datos verificados para comparar |

## Limitaciones y advertencias

- El modelo se define como una broma y su autor advierte explícitamente de que no debe usarse para trabajo serio, tareas escolares ni medicina.
- Ausencia total de especificaciones: no se documentan arquitectura, contexto, datos de entrenamiento ni idiomas.
- Licencia no disponible: no se puede asumir permiso de uso comercial ni redistribución; cualquier uso en producción requiere aclaración previa con el autor.
- Riesgo elevado de respuestas incorrectas, incoherentes o fuera de tema por diseño.
- Riesgo de alucinación no evaluado, pero esperable dado el carácter de parodia del modelo.
- No hay evidencia de soporte multilingüe ni de capacidades de razonamiento o código.
- Publicado por un equipo que se describe como menor de edad y sin ánimo de lucro; no consta soporte, mantenimiento estructurado ni gobernanza de versiones más allá de la fecha de actualización.
- No se recomienda integrarlo en sistemas que tomen decisiones o atiendan a usuarios reales.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Fendrix-Studio/Gerard-AI-bad-and-fun
- Stera AI, alternativa «seria» del autor: https://huggingface.co/Fendrix-Studio/Stera-AI
- Aplicación Stera (próximamente, según la model card): https://stera-ai-fendrix-studio.netlify.app/
- LM Studio: https://lmstudio.ai/
- Vídeo de demostración de Stera OS citado en la model card: https://huggingface.co/Fendrix-Studio/Stera-AI/resolve/main/Stera%20OS.mp4
