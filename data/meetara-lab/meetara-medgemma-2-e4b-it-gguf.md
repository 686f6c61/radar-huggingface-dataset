# meetara-lab/meetara-medgemma-2-e4b-it-gguf

## Resumen

meeTARA – Gemma-4B-Instruct (GGUF, Q4_K_M) es una cuantizacion GGUF del modelo google/medgemma-2-E4B-it, preparada por meetara-lab para su uso con llama.cpp y runtimes compatibles. El modelo se presenta como el nucleo instructivo del asistente empatico meeTARA, con un enfoque en inteligencia emocional y respuestas estructuradas.

La arquitectura subyacente es Gemma, con aproximadamente 7.518 millones de parametros segun los metadatos del Hub (etiquetado como "4B" en la model card), y se distribuye en un unico archivo Q4_K_M de unos 5,0 GB. La model card describe un sistema de "inteligencia integrada" de 20 capas implementado en la plantilla de chat del GGUF, que incluye deteccion de dominios, emociones, intencion y contexto sin necesidad de codigo backend.

Es relevante porque empaqueta un modelo medico-instructivo de Google en formato GGUF listo para inferencia local, con una licencia Apache 2.0 y compatibilidad con endpoints. No obstante, el repositorio tiene 0 descargas y 0 likes, y la model card contiene afirmaciones tecnicas no verificadas que conviene tratar con cautela.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Gemma (transformer, instruct-tuned) |
| Parametros totales | 7.518.069.290 (metadatos del Hub); etiquetado como 4B en la model card |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (disponible); Q5_K_M y Q8_0 mencionados como futuros |
| Idiomas soportados | no disponibles (la model card menciona deteccion de idioma no ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo base es google/medgemma-2-E4B-it, un modelo Gemma instructivo afinado para dominio medico. La arquitectura es un transformer de tipo Gemma con aproximadamente 7.518 millones de parametros segun los metadatos del Hub, aunque la model card lo describe como "4B parameters". No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO.

La contribucion de meetara-lab es el empaquetado GGUF con cuantizacion Q4_K_M y una plantilla de chat estilo Qwen (con etiquetas `im_start` e `im_end`) que, segun la model card, incorpora un sistema de deteccion de 20 capas: patrones de rechazo, patrones contextuales, n-gramas, clusters semanticos, patrones de entidad, senales de intencion, mezcla de emociones, deteccion de tono, tipo de pregunta, longitud de respuesta, puntuacion de dominio ponderada, seleccion por puntuacion, memoria conversacional, avisos de seguridad, saludos y cierres, respuestas estructuradas, calibracion de persona, deteccion de idioma, puntuacion de confianza y palabras clave negativas. Esta descripcion no viene acompanada de codigo, paper ni evaluacion reproducible, por lo que debe considerarse una afirmacion del autor no verificada.

## Capacidades

- Generacion de texto conversacional en modo instruct.
- Enfoque declarado en inteligencia emocional y respuestas empaticas.
- Respuestas estructuradas adaptadas al tipo de pregunta (si/no, how-to, comparacion).
- Deteccion de dominio, emocion, intencion y contexto mediante la plantilla de chat (segun la model card).
- Avisos de seguridad automaticos para ambitos sanitario, legal y de crisis (segun la model card).
- Deteccion de idioma no ingles y respuesta en el idioma del usuario (segun la model card).
- Memoria conversacional multi-turno y conciencia de cambio de dominio (segun la model card).
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento explicito.

## Casos de uso

- Asistente conversacional local de bienestar: el modelo puede gestionar conversaciones multi-turno con un system prompt empatico y responder con pasos practicos, aprovechando su empaquetado GGUF para ejecucion en CPU o GPU de consumo.
- Orientacion sanitaria de primer nivel: al derivar de un modelo medico instructivo, puede ofrecer informacion general sobre sueno, estres o habitos saludables, siempre con avisos de seguridad y sin sustituir consejo profesional.
- Despliegue en entornos sin conexion: el archivo Q4_K_M de unos 5,0 GB permite ejecutar el modelo en equipos locales con llama.cpp u Ollama, util en contextos con requisitos de privacidad o sin acceso a la nube.
- Prototipado de asistentes con respuestas estructuradas: la plantilla de chat con secciones adaptadas al tipo de pregunta facilita generar respuestas organizadas en aplicaciones de soporte.
- Evaluacion de tecnicas de prompting: el sistema de 20 capas descrito en la model card permite experimentar con deteccion de intencion, tono y dominio directamente desde la plantilla, sin codigo adicional.
- Integracion en pipelines compatibles con endpoints: la etiqueta endpoints_compatible indica que el modelo puede servirse mediante runtimes que exponen una API compatible, util para pruebas de integracion.
- Filtrado de peticiones daninas: los patrones de rechazo declarados en la capa 1 permiten un primer nivel de seguridad en aplicaciones conversacionales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 5,0 GB para el archivo Q4_K_M, mas overhead de contexto y runtime (estimacion habitual de 6-8 GB en total).
- GPU recomendadas: no disponible en la informacion proporcionada; por tamano, el modelo es apto para GPU de consumo con 8 GB o mas de VRAM.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas de VRAM (por ejemplo, RTX 3060 Ti, RTX 4060 Ti, RTX 4070); en GPUs con menos VRAM puede ejecutarse parcialmente en CPU.
- Opciones de despliegue: llama.cpp (llama-cli, llama-simple-chat), Ollama y runtimes compatibles con GGUF.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| meeTARA – Gemma-4B-Instruct (GGUF) | 7.518 M (metadatos) | no disponible | apache-2.0 | GGUF Q4_K_M | Cuantizacion de google/medgemma-2-E4B-it |
| google/medgemma-2-E4B-it | ~4B (segun model card) | no disponible | no disponible | safetensors (modelo base) | Modelo base medico de Google |
| Gemma 4B Instruct (familia Gemma) | ~4B | no disponible | no disponible | safetensors, GGUF | Alternativa generalista de la misma familia |

No se dispone de datos de rendimiento comparativo en la informacion proporcionada.

## Limitaciones y advertencias

- La model card afirma un sistema de "inteligencia integrada" de 20 capas sin codigo, paper ni evaluacion reproducible; conviene tratarlo como una afirmacion no verificada.
- Discrepancia entre el tamano declarado (4B) y los parametros de los metadatos del Hub (7.518 M); no esta claro si se trata de un error de etiquetado o de una variante distinta.
- El repositorio tiene 0 descargas y 0 likes, lo que sugiere que no ha sido validado por la comunidad.
- Riesgo de alucinacion inherente a los modelos de 4-7B, especialmente en ambito medico; no debe usarse como sustituto de diagnostico o consejo profesional.
- No se documentan sesgos conocidos ni composicion del dataset de entrenamiento.
- No se dispone de informacion sobre la longitud de contexto, lo que limita el diseno de aplicaciones con ventanas largas.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base google/medgemma-2-E4B-it puede tener condiciones adicionales no reflejadas en la model card; conviene verificar la licencia del modelo base antes de produccion.
- La plantilla de chat estilo Qwen con etiquetas `im_start`/`im_end` debe respetarse estrictamente; un formato incorrecto puede degradar la calidad de las respuestas.
- Los avisos de seguridad declarados en la plantilla no sustituyen controles de seguridad en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/meetara-lab/meetara-medgemma-2-e4b-it-gguf
- Modelo base: https://huggingface.co/google/medgemma-2-E4B-it
- llama.cpp: https://github.com/ggerganov/llama.cpp
- Ollama: https://ollama.com
