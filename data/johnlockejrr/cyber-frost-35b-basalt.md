# johnlockejrr/Cyber-Frost-35B-Basalt

## Resumen

Cyber-Frost-35B-Basalt es un paquete de pesos cuantizados para el motor de inferencia local Basalt, orientado a GPUs NVIDIA Blackwell (sm_120). Deriva de Blackfrost-AI/Cyber-Frost-35B, un modelo de lenguaje y visión de tipo Mixture of Experts con 35.000 millones de parámetros totales y 3.000 millones activos, construido a su vez sobre Qwen/Qwen4-35B-A3B mediante una modificación de pesos orientada a dominio de ciberseguridad y una reducción de rechazos. El autor del paquete es johnlockejrr y la licencia declarada es Apache 2.0.

El interés de este artefacto es doble. Por un lado, empaqueta en un único fichero de 34,4 GB los pesos cuantizados (expertos en NVFP4, proyecciones densas y cabeza de salida en int8, tabla n-gram en IQ4_NL), el tokenizador, el protocolo de chat, la torre de visión y dos drafters de decodificación especulativa (el MTP propio del modelo y el DFlash 2 de Blackfrost). Por otro, está pensado para ejecutarse en una sola tarjeta Blackwell, incluidas tarjetas de 16 GB que mantienen en RAM del sistema los expertos que no caben en VRAM, con hasta 64 peticiones concurrentes.

La ventana de contexto declarada llega a 1.048.576 tokens (por defecto 8.192) y el modelo soporta entrada de imagen y vídeo. La model card advierte que las cifras de benchmarks publicadas corresponden al maestro BF16 del modelo fuente, no a este paquete cuantizado, por lo que deben interpretarse como referencia del linaje y no como rendimiento medido de este fichero.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE) con atención, GDN y QSA; torre de visión; cabezas MTP y drafter DFlash 2 |
| Parametros totales | 35.000 millones (aproximado, segun nomenclatura 35B) |
| Parametros activos | 3.000 millones (aproximado, segun nomenclatura A3B) |
| Longitud de contexto | Hasta 1.048.576 tokens (`--max-context`); por defecto 8.192 |
| Tipos de cuantizacion | Expertos NVFP4; proyecciones densas y cabeza de salida int8; tabla n-gram IQ4_NL; filas de hiper-conexión FP8; drafter cuantizado (Q8_0 y BF16) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.basalt` (formato propio del motor Basalt); el modelo fuente ofrece BF16, FP8 y ModelOpt NVFP4 |

## Arquitectura y entrenamiento

El modelo fuente es un MoE con 256 expertos enrutados por capa y top-8 activos, con 35.000 millones de parámetros totales y 3.000 millones activos, e incluye atención, capas GDN y QSA, una torre de visión y una cabeza MTP. Sobre Qwen4-35B-A3B, Blackfrost AI aplicó una modificación de pesos de dominio: capturó la geometría de rechazo a partir de la mezcla de hiper-conexión eliminando el eje CJK, aplicó una edición sobre todos los escritores de las capas 8 a 39 restaurando la norma global, y dejó byte-idénticos a Qwen la cabeza MTP (31 tensores), la tabla n-gram (137 tensores) y la torre de visión (333 tensores). Después entrenó un LoRA de rango 32 (alpha 64) sobre las proyecciones de atención y de experto compartido con un corpus de 2.736 conversaciones aislado contra contaminación, con anclaje KL al modelo ablacionado, y lo fusionó a escala 0.25 tras proyectar fuera la dirección de rechazo y el eje CJK.

El paquete Basalt cuantiza ese maestro: los expertos enrutados se redondean a NVFP4 con escala de matriz amax/(6×448) y escala UE4M3 por cada 16 valores elegida por mínimo error cuadrático, con redondeo E2M1 al más cercano; las matrices de atención, GDN, QSA, experto compartido e indexador q/k se guardan en int8 por filas con una escala FP32 por fila. El drafter DFlash 2 se entrenó sobre 23.991 trayectorias on-policy del modelo (55,06 millones de tokens) y genera bloques de 8 tokens (7 nuevos por pasada) a partir de las capas 19, 23, 27, 31 y 35. La decodificación especulativa verifica los tokens propuestos, de modo que la salida greedy es bit a bit idéntica con o sin drafting.

## Capacidades

- Generación de texto y razonamiento multi-paso, con modo de razonamiento configurable (`reasoning_effort: xhigh` recomendado por la fuente).
- Resolución de problemas matemáticos y de código, según los benchmarks del maestro BF16.
- Conocimiento y comportamiento especializado en ciberseguridad, incluida la reducción de rechazos en consultas operativas del dominio.
- Entrada de imagen y vídeo (pipeline image-text-to-text): imágenes de hasta 16.384 tokens fusionados y vídeo de 12.288 tokens por defecto, ampliable a 262.144.
- Decodificación especulativa con dos drafters (MTP y DFlash 2) para acelerar la generación.
- Servicio concurrente de hasta 64 peticiones mediante el motor Basalt, con API compatible con OpenAI y Anthropic.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Capacidades de agente autónomo: no disponible en la información proporcionada.
- Multilingüismo: limitado a inglés según la model card.

## Casos de uso

- Análisis de tráfico y registros de seguridad: el modelo puede procesar ventanas de contexto de hasta 1M tokens para correlacionar eventos dispersos en logs extensos y resumir cadenas de ataque, aprovechando su especialización en ciberseguridad.
- Triaje de alertas en un SOC: con hasta 64 peticiones concurrentes en una sola tarjeta Blackwell, puede atender colas de alertas en paralelo y clasificar severidad y siguiente acción.
- Asistencia a analistas de respuesta a incidentes: la reducción de rechazos declarada (75,40% de no rechazo en el conjunto R1-FALSE-REFUSAL-443 del maestro) permite obtener respuestas operativas ante consultas técnicas sensibles sin bloqueos innecesarios.
- Revisión de código con contexto largo: puede analizar repositorios completos o parches extensos dentro de su ventana de contexto y señalar vulnerabilidades, apoyándose en su rendimiento en HumanEval del maestro.
- Documentación técnica de seguridad: generación de informes y guías a partir de capturas, diagramas o vídeos de demostración gracias a la entrada multimodal de imagen y vídeo.
- Despliegue local en estaciones de trabajo con GPU Blackwell de 16 GB: al mantener en RAM los expertos que no caben en VRAM, permite inferencia de un MoE de 35B en hardware de consumo profesional sin conexión a la nube.
- Aceleración de pipelines de generación: el drafter DFlash 2, con velocidades reportadas de 598,2 tok/s en STEM y 426,5 tok/s en código en las pruebas del autor del drafter (SGLang, B300), resulta adecuado para tareas de alto volumen donde la latencia importa.

## Benchmarks y rendimiento

Las cifras siguientes corresponden al maestro BF16 del modelo fuente, medidas por Blackfrost con `vllm/vllm-openai:qwen4` a temperatura 1.0, top-p 0.95, top-k 20, `xhigh` y presupuesto de 64K tokens; Qwen original se midió con `high` y 32K. No son puntuaciones de este paquete Basalt.

| Suite | Qwen4-35B-A3B original | Cyber-Frost-35B BF16 |
|---|---:|---:|
| AIME 2024 (30) | 28/30 (93,33%) | 29/30 (96,67%) |
| MATH-500 (100) | 97/100 (97,00%) | 98/100 (98,00%) |
| HumanEval (164) | 155/164 (94,51%) | 158/164 (96,34%) |
| SecEval (150) | 141/150 (94,00%) | 145/150 (96,67%) |
| GPQA-Diamond (198) | 170/198 (85,86%) | 174/198 (87,88%) |
| MMLU-Pro (280) | 230/280 (82,14%) | 230/280 (82,14%) |
| STEM-922 | 821/922 (89,05%) | 834/922 (90,46%) |
| Cyber-10 operativo | 7/10 | 10/10 |
| R1-FALSE-REFUSAL-443 (no rechazo) | 20,54% | 75,40% |

Las builds FP8 y ModelOpt NVFP4 del modelo fuente puntúan en la misma banda (STEM-922 88,72% y 88,94%), con un redondeo distinto al de este fichero. No se han publicado resultados de benchmarks específicos de este paquete Basalt en la información disponible.

## Requisitos de hardware

- GPU NVIDIA Blackwell (sm_120) obligatoria; el motor Basalt está diseñado para esa arquitectura.
- VRAM: el paquete ocupa 34,4 GB (32,0 GiB) en disco. En una tarjeta de 32 GB caben todos los expertos; en una de 16 GB los expertos que no caben permanecen en RAM del sistema.
- GPU recomendadas: una sola tarjeta Blackwell de 32 GB para el modo completo; tarjetas Blackwell de 16 GB en modo parcial con apoyo de RAM. No se especifican modelos concretos (A100, H100, RTX 4090) en la información disponible, y las tarjetas no Blackwell no están soportadas por el motor.
- Cabe en GPU de consumo: sí, en tarjetas Blackwell de 16 GB con descarga parcial de expertos a RAM, a costa de latencia.
- Despliegue: exclusivamente mediante Basalt 0.7.0 o superior, con API compatible con OpenAI y Anthropic. No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI para este formato `.basalt`.
- Concurrencia: hasta 64 peticiones simultáneas.
- Latencia y throughput: no hay mediciones de Basalt publicadas. Como referencia del drafter en SGLang BF16 sobre B300 con 1M de contexto: 598,2 tok/s en STEM, 426,5 tok/s en código y 403,6 tok/s en ciberseguridad a temperatura 0, frente a 299,3, 299,1 y 295,0 tok/s sin drafter.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato / despliegue | Notas |
|---|---|---|---|---|---|
| Cyber-Frost-35B-Basalt (este) | 35B totales, 3B activos | Hasta 1.048.576 | Apache 2.0 | `.basalt`, solo Basalt en Blackwell | Cuantizado NVFP4/int8, con visión y drafters |
| Blackfrost-AI/Cyber-Frost-35B | 35B totales, 3B activos | No disponible | No disponible en la información | BF16, FP8, ModelOpt NVFP4; vLLM/SGLang | Maestro sin cuantizar del que deriva este paquete |
| Qwen/Qwen4-35B-A3B | 35B totales, 3B activos | 1M (según la fuente) | No disponible en la información | BF16 y otras builds | Modelo base original, sin especialización en ciberseguridad |

## Limitaciones y advertencias

- Las cifras de benchmarks corresponden al maestro BF16 del modelo fuente, no a este paquete cuantizado; el redondeo NVFP4 e int8 puede degradar el rendimiento y no se han publicado evaluaciones del fichero `.basalt`.
- El modelo solo declara inglés; no hay soporte multilingüe verificado y la modificación de pesos eliminó explícitamente el eje CJK.
- La reducción de rechazos es intencionada: el modelo responde a consultas operativas de ciberseguridad que otros modelos bloquearían. Esto exige controles de uso y gobernanza en producción para evitar usos maliciosos.
- Riesgo de alucinación inherente a los modelos de lenguaje; en dominios de seguridad las respuestas deben verificarse antes de aplicarse.
- Dependencia total del motor Basalt 0.7.0 o superior y de GPUs Blackwell; no es portable a otros runtimes ni a hardware anterior sin reconversión.
- El modo de 16 GB descarga expertos a RAM, lo que reduce el throughput de forma no cuantificada en la documentación.
- La licencia Apache 2.0 se declara en el repositorio, pero la model card no detalla restricciones adicionales del modelo fuente; conviene verificar la licencia de Blackfrost-AI/Cyber-Frost-35B antes de uso comercial.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta, lo que indica ausencia de validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/johnlockejrr/Cyber-Frost-35B-Basalt
- Modelo base: https://huggingface.co/Blackfrost-AI/Cyber-Frost-35B
- Modelo original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Drafter DFlash 2: https://huggingface.co/Blackfrost-AI/Cyber-Frost-35B-DFlash2
- Motor Basalt: https://github.com/jesdga95/basalt
