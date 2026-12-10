# FINAL-Bench/POCKET-26B-GGUF

## Resumen

POCKET-26B-GGUF es una cuantización en formato GGUF del modelo google/gemma-4-26B-A4B-it, publicada por FINAL-Bench (equipo vinculado a VIDRAFT) para su ejecución local en dispositivos de gama consumer y edge. Se trata de un modelo de arquitectura Mixture of Experts (MoE) con 25.233.142.046 parámetros totales y aproximadamente 4.000 millones de parámetros activos por token, lo que permite un coste de cómputo por paso mucho menor que el de un transformer denso del mismo tamaño. El artefacto está pensado para ejecutarse con llama.cpp, Ollama y LM Studio, tanto en CPU como en GPU de consumo.

El modelo base pertenece a la familia Gemma 4 de Google y se distribuye con licencia Apache 2.0, lo que facilita su uso comercial sin las restricciones adicionales de otras versiones de Gemma. La model card indica además un ajuste orientado al coreano (etiquetas korean, korean-llm) y un enfoque multilingüe, con resúmenes en coreano, chino y japonés. El repositorio ocupa 27,9 GB y ofrece varias compilaciones cuantizadas, entre ellas una recomendada de aproximadamente 11 GB (Q2_K) y otra de unos 17 GB (Q4_K_M, 16,8 GB según la card).

Su relevancia actual reside en la combinación de tres factores: un MoE de 25B con solo 4B activos, una licencia permisiva y una cadena de herramientas de inferencia local madura. Esto lo sitúa como candidato para asistentes de texto en portátiles, mini-PC y estaciones de trabajo sin GPU dedicada de gran VRAM, aunque con las limitaciones de calidad propias de las cuantizaciones agresivas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE) derivada de Gemma 4; transformer con capas de expertos |
| Parametros totales | 25.233.142.046 (25,2B) |
| Parametros activos | Aproximadamente 4B por token (según nomenclatura A4B) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q2_K (unos 11 GB, mixta), Q4_K_M (16,8 GB), otras variantes GGUF en el repo; se menciona imatrix |
| Idiomas soportados | No disponible de forma explícita; la card indica ajuste coreano y etiqueta multilingual |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); modelo base original en safetensors |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura Mixture of Experts con 25,2B parámetros totales y aproximadamente 4B activos por token, lo que reduce el coste computacional y de memoria en inferencia frente a un denso equivalente. La nomenclatura A4B del checkpoint base confirma este esquema de activación dispersa. Al ser una cuantización del checkpoint google/gemma-4-26B-A4B-it, la arquitectura subyacente, los datos de preentrenamiento y las fases de alineación (instrucción, preferencias) corresponden al modelo original de Google, no a un entrenamiento propio de FINAL-Bench.

La aportación del publicador se limita al proceso de cuantización: generación de archivos GGUF con mezclas de precisión (Q2_K mixta, Q4_K_M) y uso de imatrix, una técnica que calibra la cuantización con estadísticas de activación para preservar mejor las capas sensibles. La model card no detalla el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO, por lo que esos datos deben consultarse en la documentación del modelo base. Tampoco se documentan innovaciones de decodificación especulativa ni mecanismos de atención lineal en esta ficha.

## Capacidades

- Generación de texto conversacional multi-turno, orientada a asistencia local.
- Razonamiento y respuesta a preguntas en formato instruct (sufijo -it del modelo base).
- Capacidades multilingües, con ajuste específico para coreano según las etiquetas de la card.
- Ejecución en CPU y en GPU de consumo mediante llama.cpp, Ollama y LM Studio.
- Compatibilidad con endpoints (etiqueta endpoints_compatible) para servir el modelo como API.
- Soporte de tool calling y function calling: no confirmado en la información disponible.
- Capacidades de agente y razonamiento multi-paso: no confirmadas en la información disponible.
- Modo thinking, visión o audio: no disponible en la información proporcionada.

## Casos de uso

- Asistencia de escritura en portátil sin GPU: con la compilación Q2_K de unos 11 GB, el modelo puede ejecutarse en CPU con llama.cpp u Ollama para redacción, resumen y corrección de textos, aprovechando que solo activa unos 4B parámetros por token.
- Chat local con privacidad de datos: al ejecutarse íntegramente en el dispositivo, es adecuado para conversaciones con información sensible que no debe salir de la máquina, por ejemplo en entornos sanitarios o jurídicos.
- Atención al cliente en coreano: el ajuste declarado para coreano lo hace candidato para asistentes de soporte en ese idioma, desplegado en servidores modestos o en el propio terminal del usuario.
- Prototipado rápido de aplicaciones LLM: la disponibilidad en Ollama y LM Studio permite integrar el modelo en demos y pruebas de concepto sin infraestructura GPU dedicada.
- Servicio de API ligero en edge: gracias a la etiqueta endpoints_compatible, puede exponerse como endpoint compatible con OpenAI en mini-PC o servidores de bajo consumo para tareas de generación de texto internas.
- Traducción y asistencia multilingüe en dispositivos: la combinación de etiqueta multilingual y ajuste coreano permite tareas de traducción y reescritura en movilidad, con la compilación Q4_K_M de 16,8 GB en equipos con 24 GB de memoria unificada o VRAM.
- Filtrado y clasificación de texto por lotes: su bajo número de parámetros activos facilita procesar grandes volúmenes de documentos en CPU para tareas de etiquetado, extracción o moderación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card incluye tablas de rendimiento de otros modelos de la familia (Darwin-180B-RSI-R3 en SuperCLUE y POCKET-27B-Pi en Terminal-Bench 2.1), pero no ofrece métricas propias de POCKET-26B-GGUF.

## Requisitos de hardware

- VRAM/memoria estimada: unos 11 GB para Q2_K y 16,8 GB para Q4_K_M, según la model card; el repo completo ocupa 27,9 GB.
- GPU recomendadas: no especificadas en la información disponible; por tamaño, encajan GPU de 16-24 GB de VRAM (por ejemplo, RTX 4080/4090 o A100 para servir varias instancias).
- GPU de consumo: sí cabe en tarjetas de 16 GB o más con Q2_K, y en tarjetas de 24 GB con Q4_K_M; también puede ejecutarse solo en CPU con memoria RAM suficiente.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y servidores compatibles con endpoints; vLLM y TGI no se mencionan en la información disponible.
- Latencia y throughput: no disponibles; al activar solo unos 4B parámetros por token, se espera un rendimiento superior al de un denso de 25B, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| POCKET-26B-GGUF | 25,2B | ~4B | No disponible | Apache 2.0 | GGUF | Cuantización de Gemma 4 26B-A4B-it, ajuste coreano |
| google/gemma-4-26B-A4B-it | 25,2B | ~4B | No disponible | Apache 2.0 | Safetensors | Modelo base original, sin cuantizar |
| POCKET-27B-GGUF (FINAL-Bench) | 27B (Qwen3.8-27B) | Denso | No disponible | No disponible | GGUF Q6_K (22,43 GB) | Alternativa del mismo publicador, mayor tamaño en disco |
| POCKET-27B-Pi-GGUF (FINAL-Bench) | 27B | Denso | No disponible | No disponible | GGUF (16,5 GB) | Especialista en código según la card |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- La cuantización Q2_K es agresiva y puede degradar la calidad de las respuestas frente al modelo base; para producción conviene evaluar Q4_K_M o superiores.
- No se documentan sesgos conocidos del modelo base ni del ajuste coreano; deben evaluarse antes de desplegar en dominios sensibles.
- Riesgo de alucinación inherente a los modelos de lenguaje; no hay datos específicos de mitigación en la card.
- La longitud de contexto no está indicada, lo que impide planificar casos de uso con documentos largos.
- El ajuste declarado para coreano puede reducir el rendimiento relativo en castellano u otros idiomas no cubiertos explícitamente.
- Aunque la licencia es Apache 2.0, conviene verificar las condiciones del modelo base de Google y de los datasets de ajuste antes de un uso comercial.
- El soporte de tool calling y de agentes no está confirmado, por lo que no debe asumirse en pipelines automatizados sin pruebas previas.
- La model card contiene material promocional de otros modelos de la familia; las cifras de terceros no deben atribuirse a este artefacto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/FINAL-Bench/POCKET-26B-GGUF
- Archivos del repositorio: https://huggingface.co/FINAL-Bench/POCKET-26B-GGUF/tree/main
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Guía de configuración: https://vidraft.net/p/pocket.html?model=pocket_26b
- POCKET-35B: https://huggingface.co/FINAL-Bench/POCKET-35B-GGUF
- POCKET-Darwin-180B: https://huggingface.co/FINAL-Bench/POCKET-Darwin-180B-GGUF
- POCKET-27B: https://huggingface.co/FINAL-Bench/POCKET-27B-GGUF
- POCKET-27B-Pi: https://huggingface.co/FINAL-Bench/POCKET-27B-Pi-GGUF
- Darwin-35B-ZTC-ColdWeight: https://huggingface.co/FINAL-Bench/Darwin-35B-ZTC-ColdWeight
- POCKET-Darwin-35B-ZTC-ColdWeight-GGUF: https://huggingface.co/FINAL-Bench/POCKET-Darwin-35B-ZTC-ColdWeight-GGUF
- Darwin-180B-RSI-R3: https://huggingface.co/FINAL-Bench/Darwin-180B-RSI-R3
- SuperCLUE (leaderboard): https://www.superclueai.com/homepage
