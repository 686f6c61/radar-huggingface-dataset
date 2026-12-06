# CruzJuan04/Llama-3.2-3B-OwnHelp-GGUF

## Resumen

Llama-3.2-3B-OwnHelp-GGUF es un ajuste fino mediante QLoRA de Llama 3.2 3B Instruct, desarrollado por CruzJuan04 como proyecto final de un programa formativo. El modelo está especializado en atención al cliente con recuperación aumentada (RAG): recibe fragmentos de documentos empresariales recuperados y una pregunta del cliente, y devuelve una respuesta estructurada en JSON que indica si debe responder o escalar a un humano. Es el motor detrás de OwnHelp, un asistente de soporte autoalojado y multiinquilino.

El modelo se distribuye exclusivamente en formato GGUF, cuantizado en Q8_0 y Q4_K_M, pensado para ejecutarse localmente con Ollama, Docker Model Runner o llama.cpp. Con 3.212.749.888 parámetros y una ventana de contexto configurada de 4.096 tokens, no es un asistente de propósito general: su comportamiento está acotado deliberadamente a responder a partir de documentos y a derivar a una persona cuando la documentación no cubre la consulta.

Su relevancia radica en el enfoque de evaluación: se midió sobre un negocio retenido (Saltbridge Ceramics) con 194 preguntas, comparando el ajuste fino contra el modelo base sin ajustar y un ajuste previo. El modelo logra 121 respuestas aprobadas con recuperación en vivo frente a 60 del modelo sin ajustar, una mejora estadísticamente significativa (p < 0,0001).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2), ajuste fino QLoRA 4-bit |
| Parametros totales | 3.212.749.888 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4.096 tokens (según configuración del Modelfile) |
| Tipos de cuantizacion | Q8_0 (3,4 GB) y Q4_K_M (2,0 GB) |
| Idiomas soportados | en (inglés) |
| Licencia | Llama 3.2 Community License |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo parte de `unsloth/Llama-3.2-3B-Instruct-bnb-4bit`, una versión cuantizada a 4 bits del Llama 3.2 3B Instruct de Meta, y se ajustó con QLoRA de rango 16 y alpha 16, tasa de aprendizaje 2e-4, batch efectivo de 8 y semilla 42. La arquitectura subyacente es la de Llama 3.2: un transformer decoder-only con atención por grupos (GQA) y RoPE, sin innovaciones adicionales en la arquitectura base.

El conjunto de entrenamiento consistió en 4.697 conversaciones de soporte sintéticas sobre negocios simulados, incluyendo 750 negativos duros (preguntas que los documentos no pueden responder). Un inquilino completo (`harbor_view`) se reservó fuera del entrenamiento para evaluar la generalización a negocios no vistos. Los datos de entrenamiento no se publican con el modelo. El objetivo del ajuste es que el modelo aprenda el formato de salida JSON (`action`, `answer`, `confidence`, `cited_sources`) y la política de escalado ante falta de evidencia documental.

## Capacidades

- Generación de texto conversacional en inglés orientada a soporte al cliente.
- Salida estructurada en JSON con campos `action` (answer/escalate), `answer`, `confidence` y `cited_sources`.
- Razonamiento fundamentado en contexto recuperado (RAG): responde solo a partir de los fragmentos de documentos proporcionados.
- Detección de falta de evidencia y escalado a humano mediante la acción `escalate`.
- Cumplimiento de una política de sistema inyectada en el prompt.
- Capacidad multilingüe limitada al inglés (idioma declarado: en).
- No dispone de soporte documentado de tool calling, function calling, visión ni audio.
- No se documenta un modo de razonamiento extendido (etiquetas think) en la información disponible.

## Casos de uso

- Asistente de soporte autoalojado: el modelo puede integrarse en un stack con recuperación sobre una base documental (por ejemplo, MongoDB Atlas) y devolver respuestas citadas, adecuado para empresas que requieren que los datos no salgan de su infraestructura.
- Widget de chat embebible en webs de negocio: con 4.096 tokens de contexto y salida JSON, encaja en integraciones ligeras que necesitan respuestas trazables y derivación a humano.
- Filtro de escalado en mesas de ayuda: la acción `escalate` permite enrutar automáticamente a agentes humanos las consultas que la documentación no cubre, reduciendo el volumen de tickets triviales.
- Despliegue en hardware modesto: los ficheros Q4_K_M (2,0 GB) y Q8_0 (3,4 GB) permiten ejecución local con Ollama o llama.cpp en equipos sin GPU dedicada de gama alta.
- Prototipado de sistemas RAG multiinquilino: el modelo demuestra un patrón de prompt con política de sistema y fragmentos recuperados reutilizable para otros dominios.
- Evaluación de pipelines de recuperación: al medirse con recuperación en vivo y con contexto de referencia, sirve para diagnosticar si los fallos provienen del recuperador o del generador.
- Soporte en entornos con requisitos de soberanía del dato: al ejecutarse completamente en local, evita el envío de conversaciones a APIs externas.

## Benchmarks y rendimiento

Evaluación sobre un conjunto de prueba congelado de un negocio no visto en entrenamiento (Saltbridge Ceramics, 194 preguntas: 90 respondibles y 104 que deberían escalarse), con recuperación en vivo y con contexto de referencia. Las respuestas fueron juzgadas por gpt-5.4-mini bajo una rúbrica estricta; el juez es una ayuda de evaluación, no verdad de referencia.

| Modelo | Aprobadas con recuperación en vivo (de 194) | Aprobadas con contexto de referencia (de 194) |
|---|---|---|
| Llama 3.2 3B Instruct sin ajustar | 60 | 95 |
| Ajuste previo (full01 q8) | 96 | 150 |
| **Este modelo (Q8_0)** | **121** | **160** |

Precisión de la acción para este modelo: 84,5% con recuperación en vivo y 96,4% con contexto de referencia. La mejora frente al modelo sin ajustar es significativa en ambos modos (prueba de signos emparejada, p < 0,0001). El fichero Q4_K_M obtuvo puntuaciones inferiores al Q8_0 (más preguntas respondibles escaladas), por lo que se recomienda Q8_0 salvo restricción de memoria.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,5-4 GB con Q4_K_M y 4-5 GB con Q8_0, incluyendo overhead de contexto.
- GPU recomendadas: cualquier GPU con al menos 6 GB de VRAM para Q8_0 (RTX 3060, RTX 4060, RTX 4090); A100/H100 no son necesarias para este tamaño.
- Cabe en GPU de consumo: sí, en RTX 3060/4060 y superiores; también puede ejecutarse en CPU con llama.cpp.
- Opciones de despliegue: Ollama (con el Modelfile incluido para replicar el comportamiento medido), Docker Model Runner, llama.cpp. No se documenta soporte para vLLM o TGI en la información disponible.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Llama-3.2-3B-OwnHelp-GGUF | 3,2 B | 4.096 | Ajuste QLoRA para soporte RAG con escalado | Llama 3.2 Community | GGUF en Hugging Face |
| Llama 3.2 3B Instruct (base) | 3,2 B | 128 K (nativo) | Asistente general | Llama 3.2 Community | Pesos originales y GGUF |
| Ajuste previo full01 q8 (mismo autor) | 3,2 B | no disponible | Soporte RAG, iteración anterior | Llama 3.2 Community | No disponible públicamente |

El modelo base ofrece mayor contexto nativo y versatilidad general, pero rinde peor en la tarea específica de soporte fundamentado (60 frente a 121 aprobadas con recuperación en vivo). El ajuste previo del mismo autor queda por debajo (96 aprobadas). No se dispone de comparación con otros ajustes de soporte al cliente de terceros en la información proporcionada.

## Limitaciones y advertencias

- Sobreescala: aproximadamente 1 de cada 8 preguntas respondibles (12 de 90 con recuperación en vivo) se deriva a humano en lugar de responderse; cerca de la mitad de esos casos no tenían pasaje de soporte recuperado.
- Cuando se recupera un pasaje relacionado pero que no responde a la pregunta, el modelo a veces responde a partir de él con alta confianza.
- Las respuestas aprobadas pueden contener afirmaciones menores no respaldadas por las fuentes.
- El modelo escribe `action` antes que `answer` y a veces se contradice; en la aplicación OwnHelp la acción se reconcilia con `confidence` (solo responde si la confianza es al menos 0,9).
- Solo inglés y contexto configurado de 4.096 tokens; evaluado sobre un único negocio retenido, por lo que los resultados pueden diferir en otros dominios.
- No apto para asesoramiento médico, legal, financiero ni de seguridad crítica; los casos escalados requieren revisión humana.
- Licencia Llama 3.2 Community: el uso comercial está sujeto a la licencia y a la Política de Uso Aceptable de Llama 3.2.
- Los datos de entrenamiento no se publican, lo que dificulta auditar sesgos o composición del dataset.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/CruzJuan04/Llama-3.2-3B-OwnHelp-GGUF
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Base cuantizada usada en entrenamiento: https://huggingface.co/unsloth/Llama-3.2-3B-Instruct-bnb-4bit
- Licencia Llama 3.2: https://www.llama.com/llama3_2/license/
- Política de Uso Aceptable de Llama 3.2: https://www.llama.com/llama3_2/use-policy/
