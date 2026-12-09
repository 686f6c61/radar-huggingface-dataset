# mradermacher/MiniCPM5-15B-A2.5B-Base-i1-GGUF

## Resumen

MiniCPM5-15B-A2.5B-Base es un modelo de lenguaje de tipo Mixture of Experts (MoE) desarrollado por OpenBMB, con 15.002.556.640 parámetros totales y aproximadamente 2.500 millones de parámetros activos por token. Está disenado para generación de texto de largo contexto y soporte de tool calling, con orientación explícita hacia despliegue en dispositivo (on-device) y entornos edge, según indican las etiquetas de su model card.

La versión aquí descrita es una cuantización GGUF realizada por mradermacher bajo el esquema i1 (imatrix), que ofrece un abanico de cuantizaciones desde IQ1_S (3,3 GB) hasta Q6_K (12,4 GB), pasando por opciones intermedias como Q4_K_M (9,2 GB) recomendada por el autor del quant. El modelo base está publicado por OpenBMB con licencia Apache 2.0, lo que permite uso comercial sin restricciones adicionales.

La relevancia de esta ficha radica en que combina una arquitectura MoE de 15B con solo 2,5B activos, lo que reduce el coste computacional de inferencia manteniendo una capacidad de parámetros totales elevada. Esto lo hace atractivo para escenarios donde el presupuesto de VRAM es limitado pero se requiere contexto largo y capacidades de agente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE), transformer; detalles de capas y expertos no disponibles |
| Parametros totales | 15.002.556.640 |
| Parametros activos | ~2.500 millones (según nomenclatura A2.5B) |
| Longitud de contexto | no disponible (etiqueta long-context, sin cifra concreta) |
| Tipos de cuantizacion | i1 (imatrix): IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K_S, Q2_K, IQ3_XXS, IQ3_XS, Q3_K_S, IQ3_S, IQ3_M, Q3_K_M, Q3_K_L, IQ4_XS, IQ4_NL, Q4_0, Q4_K_S, Q4_K_M, Q4_1, Q5_K_S, Q5_K_M, Q6_K; también disponibles quants estáticos en repo separado |
| Idiomas soportados | en, zh (según model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones i1); el modelo base en safetensors |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura Mixture of Experts con 15.000 millones de parámetros totales y aproximadamente 2.500 millones activos por token, lo que implica un enrutamiento disperso que activa solo una fracción de los expertos en cada paso. No se dispone en la información proporcionada del número exacto de expertos, el número de capas, la dimensión oculta ni el mecanismo de atención concreto (si es atención estándar, lineal o híbrida).

Los datos de entrenamiento, según los datasets listados en la model card, incluyen Ultra-FineWeb, UltraX-Preview, Ultra-FineWeb-L3, UltraData-Math, UltraData-Code, UltraData-SFT-2605, UltraData-SFT-Agent-2609 y UltraData-RL-2609. Esto sugiere un pipeline que abarca preentrenamiento con datos web y de código/matemáticas, seguido de fases de supervised fine-tuning (SFT) orientadas a agentes y una etapa de reinforcement learning (RL). No se especifica el número total de tokens de entrenamiento ni la composición porcentual del dataset.

## Capacidades

- Generación de texto en inglés y chino.
- Razonamiento y matemáticas, respaldado por los datasets UltraData-Math y UltraData-RL.
- Generación de código, con datos de UltraData-Code en el entrenamiento.
- Soporte de tool calling / function calling (etiqueta tool-calling en la model card).
- Capacidades orientadas a agentes y razonamiento multi-paso, con datasets SFT-Agent y RL específicos.
- Contexto largo (etiqueta long-context), aunque sin cifra concreta publicada.
- Orientación a despliegue on-device y edge (etiquetas on-device, edge-ai).
- No se mencionan capacidades de visión, audio ni modo thinking explícito en la información disponible.

## Casos de uso

- Asistente de código en local: con cuantizaciones Q4_K_M (9,2 GB) o Q5_K_M (10,8 GB) puede ejecutarse en GPUs de consumo de 12-16 GB, ofreciendo autocompletado y generación de código en inglés y chino sin depender de la nube.
- Agente de automatización con tool calling: su entrenamiento con UltraData-SFT-Agent y UltraData-RL lo hace adecuado para pipelines donde el modelo decide qué función invocar (APIs, bases de datos, shells) en flujos multi-paso.
- Procesamiento de documentos largos: la etiqueta long-context permite resumir o extraer información de contratos, informes o logs extensos, aunque la longitud exacta debe validarse empíricamente.
- Atención al cliente bilingüe (en/zh): útil para empresas con clientes en ambos idiomas, con conversaciones multi-turno y contexto acumulado.
- Despliegue en edge o dispositivos con recursos limitados: al tener solo ~2,5B parámetros activos, la latencia por token es menor que la de un denso de 15B, lo que facilita su uso en estaciones de trabajo modestas o servidores de gama baja.
- Generación aumentada por recuperación (RAG): combinado con un motor de búsqueda vectorial, puede responder preguntas sobre documentación interna en inglés o chino, con la ventaja de que el modelo corre en local y no expone datos a terceros.
- Investigación y experimentación: al ser Apache 2.0 y estar disponible en múltiples cuantizaciones GGUF, sirve como base para fine-tuning o para estudiar el comportamiento de arquitecturas MoE de 15B con activación de 2,5B.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (según cuantización GGUF):
  - IQ1_S (3,3 GB): ~4 GB de VRAM.
  - IQ2_M (5,1 GB): ~6 GB de VRAM.
  - Q3_K_M (7,3 GB): ~8 GB de VRAM.
  - Q4_K_M (9,2 GB): ~10-11 GB de VRAM.
  - Q5_K_M (10,8 GB): ~12 GB de VRAM.
  - Q6_K (12,4 GB): ~14 GB de VRAM.
  - Modelo base en safetensors (FP16/BF16): ~30 GB de VRAM.
- GPU recomendadas:
  - Consumer: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070 Ti Super 16 GB, RTX 4090 24 GB (para Q4-Q6 con contexto amplio).
  - Profesional/datacenter: A100 40/80 GB, H100 80 GB para el modelo sin cuantizar o para servir muchas peticiones concurrentes.
- Cabe en GPU de consumo: sí, con cuantizaciones Q4_K_M o inferiores en GPUs de 12 GB o más; las cuantizaciones IQ2/IQ3 caben en 6-8 GB.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui, vLLM (con soporte GGUF o safetensors), TGI (para el modelo base en safetensors). El repo indica compatibilidad con endpoints.
- Latencia y throughput estimados: no disponibles. Al tener ~2,5B parámetros activos, se espera un throughput superior al de un denso de 15B, pero no se aportan cifras medidas.

## Comparativa con modelos similares

| Modelo | Parámetros totales | Activos | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| MiniCPM5-15B-A2.5B-Base | 15,0B | ~2,5B | no disponible (long-context) | Apache 2.0 | safetensors, GGUF |
| Qwen2.5-14B | 14,7B | 14,7B (denso) | 32K (128K en variantes) | Apache 2.0 (mayoría) | safetensors, GGUF |
| Mixtral 8x7B | 46,7B | ~12,9B | 32K | Apache 2.0 | safetensors, GGUF |
| Phi-3-medium-14B | 14B | 14B (denso) | 128K | MIT | safetensors, GGUF |

La comparativa con Qwen2.5-14B y Phi-3-medium es la más directa por tamaño total, aunque ambos son densos y por tanto activan todos sus parámetros en cada token, lo que implica mayor coste de inferencia. Mixtral 8x7B es un MoE comparable en filosofía pero con muchos más parámetros totales y activos. No se dispone de datos de benchmarks para comparar rendimiento real.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la información disponible; al entrenarse con datos web (Ultra-FineWeb) es probable que herede sesgos presentes en esos corpus.
- Riesgo de alucinación: inherente a los modelos de lenguaje; no se aportan evaluaciones de fidelidad factual.
- Limitaciones de contexto o idioma: solo se declaran inglés y chino; el rendimiento en castellano no está garantizado. La longitud de contexto no se especifica, por lo que debe validarse antes de usarla en producción.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificación y redistribución, siempre que se conserve el aviso de licencia y se indiquen los cambios. No hay cláusulas de uso aceptable adicionales documentadas.
- Caveats para producción: las cuantizaciones IQ1 e IQ2 degradan notablemente la calidad (el propio autor las marca como "for the desperate" o "mostly desperate"); para uso serio se recomienda Q4_K_M o superior. Las cuantizaciones i1 requieren versiones recientes de llama.cpp compatibles con imatrix.
- El modelo es "Base", no "Chat": no incluye plantilla de conversación ni alineamiento conversacional por defecto, por lo que para diálogo habrá que aplicar formato o hacer fine-tuning.
- No se dispone de información sobre el número de tokens de entrenamiento, por lo que no se puede evaluar la cobertura del corpus.

## Enlaces

- Repositorio GGUF i1: https://huggingface.co/mradermacher/MiniCPM5-15B-A2.5B-Base-i1-GGUF
- Repositorio GGUF estático: https://huggingface.co/mradermacher/MiniCPM5-15B-A2.5B-Base-GGUF
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B-Base
- Página de descargas del autor: https://hf.tst.eu/model#MiniCPM5-15B-A2.5B-Base-i1-GGUF
- Referencia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Gráfica de calidad de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
