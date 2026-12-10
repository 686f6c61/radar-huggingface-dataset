# FINAL-Bench/Darwin-398B-JGOS

## Resumen

Darwin-398B-JGOS es un modelo de lenguaje de tipo Mixture-of-Experts desarrollado por FINAL-Bench (VIDRAFT) y publicado en Hugging Face bajo licencia Apache 2.0. Se construye sobre el backbone Qwen 3.5 397B (A17B) y aplica la plataforma propietaria Darwin V9, que realiza un transplante de las capas FFN (expertos) de otros modelos de alto rendimiento sobre la base, dando como resultado un MoE de aproximadamente 397.000 millones de parametros con unos 17.000 millones activos por token. El checkpoint real en safetensors pesa 403.397.928.944 parametros y el repositorio ocupa 806,8 GB en BF16.

El modelo se posiciona como el miembro mas grande y con mayor puntuacion de la familia Darwin, orientado a razonamiento de nivel avanzado. Declara un 90,9 % de acierto en GPQA Diamond con decodificacion greedy pura, muestra unica y sin motor de test-time, ademas de un 88,08 % en MMLU-Pro con 5-shot CoT. Estos resultados, no verificados de forma independiente, lo situan por delante de otros modelos de la familia que si empleaban el motor Darwin-DELPHI en inferencia.

Su relevancia actual radica en dos factores: por un lado, demuestra que la recombinacion selectiva de expertos sobre un backbone MoE abierto puede elevar el rendimiento en razonamiento sin recurrir a tecnicas de test-time compute; por otro, mantiene una licencia permisiva (Apache 2.0) sobre un modelo de escala frontier, algo poco habitual en esta franja de tamano. Soporta texto e imagen-texto (pipeline image-text-to-text) y declara cobertura multilingue en ingles, coreano, chino y japones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) sobre backbone Qwen 3.5 397B, con transplante FFN de la plataforma Darwin V9 |
| Parametros totales | 403.397.928.944 (declarados como 397B en la model card) |
| Parametros activos | ~17B por token (A17B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (checkpoint publicado en BF16; no se documentan variantes GGUF/AWQ/GPTQ para este modelo) |
| Idiomas soportados | en, ko, zh, ja, multilingual |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16), libreria transformers |

## Arquitectura y entrenamiento

La arquitectura es un transformer de tipo Mixture-of-Experts heredado de Qwen 3.5 397B (configuracion A17B), es decir, aproximadamente 397.000 millones de parametros totales con unos 17.000 millones activos por token mediante enrutamiento disperso de expertos. Sobre ese backbone, la plataforma Darwin V9 aplica un proceso de transplante de las capas FFN (los expertos) procedentes de multiples modelos de alto rendimiento, combinado con un fusionado ponderado por confianza (trust-weighted merging). La model card describe este mecanismo como evolutivo y especifico de VIDRAFT.

No se publican detalles sobre el volumen de tokens de entrenamiento, la composicion del dataset, ni si hubo fases de RLHF, DPO o ajuste por preferencias; la receta completa del merge V9 (modelos fuente, ponderaciones y densidad) se declara secreto comercial y no se divulga. Tampoco se documentan innovaciones de inferencia como decodificacion especulativa o atencion lineal para este checkpoint concreto. El resultado declarado es un modelo que alcanza su puntuacion de GPQA sin emplear ningun motor de test-time, lo que sugiere que la mejora proviene del propio merge de expertos y no de tecnicas de muestreo multiple o razonamiento extendido en inferencia.

## Capacidades

- Generacion de texto conversacional y de proposito general, con pipeline declarado text-generation.
- Razonamiento de nivel avanzado, evidenciado por los resultados declarados en GPQA Diamond y MMLU-Pro.
- Procesamiento image-text-to-text: el tag de pipeline y la configuracion qwen3_5_moe indican soporte de entrada multimodal de imagen y texto.
- Razonamiento multi-paso y modo de razonamiento (reasoning) como eje central del modelo.
- Capacidades multilingues declaradas en ingles, coreano, chino y japones, con etiqueta multilingual adicional.
- Compatibilidad con endpoints (tag endpoints_compatible) para despliegue gestionado.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes: no disponible en la informacion proporcionada.

## Casos de uso

- Razonamiento cientifico y tecnico de alta exigencia: el modelo esta optimizado para preguntas de nivel graduate (GPQA Diamond 90,9 %), por lo que encaja en asistentes de investigacion que requieren respuestas razonadas en fisica, quimica y biologia avanzadas, sin depender de muestreo multiple.
- Evaluacion y generacion de examenes complejos: con un 88,08 % en MMLU-Pro bajo 5-shot CoT, puede emplearse para construir y validar bancos de preguntas de alta dificultad en dominios academicos.
- Analisis de documentos tecnicos con imagen y texto: gracias al pipeline image-text-to-text, permite extraer y razonar sobre figuras, tablas y diagramas junto al texto asociado en informes de ingenieria o papers.
- Asistencia multilingue en ingles, coreano, chino y japones: util para equipos distribuidos en Asia Oriental que necesiten un unico modelo para consultas tecnicas en esos idiomas, evitando mantener varios modelos por region.
- Prototipado de sistemas de razonamiento en produccion: al no requerir motor de test-time para alcanzar sus mejores cifras, simplifica la infraestructura de inferencia frente a alternativas que necesitan self-consistency o muestreo multiple.
- Investigacion sobre merging de expertos: sirve como referencia practica para estudiar el impacto del transplante FFN sobre un backbone MoE abierto, comparando su rendimiento con el Qwen 3.5 397B original.
- Despliegue en endpoints gestionados: la etiqueta endpoints_compatible facilita su integracion en plataformas de inferencia sin gestion manual de los 806,8 GB de pesos.

## Benchmarks y rendimiento

Resultados declarados por el autor del modelo (no verificados de forma independiente):

| Benchmark | Metrica | Valor | Condiciones |
|---|---|---|---|
| GPQA Diamond | Accuracy | 90,9 % | Greedy, muestra unica, sin motor de test-time |
| MMLU-Pro | Accuracy | 88,08 % | 5-shot CoT, greedy, muestra unica |

No se han publicado en la informacion disponible resultados de otros benchmarks como HumanEval, GSM8K, MATH o MMLU estandar, ni comparaciones directas con modelos de la competencia dentro de la model card.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: los 403.397.928.944 parametros a 2 bytes por parametro requieren aproximadamente 807 GB solo para pesos, mas overhead de activaciones y KV cache. En la practica exige multiples GPU de 80 GB (por ejemplo, 8x H100 80 GB o 8x A100 80 GB) o nodos con memoria unificada de gran capacidad.
- En cuantizacion de 8 bits, la huella de pesos rondaria los 400 GB; en 4 bits, unos 200 GB. No se publican checkpoints cuantizados oficiales para este modelo, por lo que estas cifras son estimaciones teoricas basadas en el numero de parametros.
- GPU recomendadas: H100 80 GB y A100 80 GB en configuracion multi-GPU; no cabe en GPU de consumo (RTX 4090, 24 GB) ni en configuraciones de 2 o 4 GPU de 24 GB.
- Opciones de despliegue: transformers (libreria declarada), endpoints gestionados (tag endpoints_compatible) y, potencialmente, vLLM o TGI si el soporte de qwen3_5_moe esta implementado en esas herramientas; no se confirma en la informacion disponible.
- Latencia y throughput estimados: no disponibles. Con ~17B parametros activos por token, el coste computacional por token es comparable al de un modelo denso de ese tamano, pero el requisito de memoria es el de un modelo de 400B.

## Comparativa con modelos similares

| Modelo | Parametros totales | Activos | Contexto | GPQA Diamond | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Darwin-398B-JGOS | ~397B (403,4B reales) | ~17B | no disponible | 90,9 % (greedy) | Apache 2.0 | Hugging Face |
| Qwen 3.5 397B (A17B) | ~397B | ~17B | no disponible | no disponible en esta informacion | segun publicacion original | Hugging Face |
| Darwin-28B-REASON | ~28B | no disponible | no disponible | 89,39 % (con motor DELPHI) | no disponible | Hugging Face (FINAL-Bench) |
| Darwin-36B-Opus | ~36B | no disponible | no disponible | 88,4 % | no disponible | Hugging Face (FINAL-Bench) |

La comparativa interna de la familia Darwin muestra que el modelo de 398B supera a variantes mucho mas pequenas que si empleaban el motor de test-time DELPHI, lo que refuerza el argumento del autor sobre la eficacia del transplante FFN. No se dispone de datos de benchmarks del Qwen 3.5 397B base en la informacion proporcionada para cuantificar la mejora atribuible al merge.

## Limitaciones y advertencias

- Los resultados de GPQA Diamond y MMLU-Pro estan marcados como no verificados (verified: false) en el model-index; deben tratarse como cifras declaradas por el autor, no replicadas de forma independiente.
- La receta del merge Darwin V9 (modelos fuente, ponderaciones y densidad) es propietaria y no se divulga, lo que dificulta la reproducibilidad y la auditoria del proceso.
- No se documentan sesgos conocidos, comportamiento en dominios sensibles ni evaluaciones de seguridad.
- Riesgo de alucinacion inherente a los modelos de lenguaje de gran escala; no se publican tasas de factualidad ni evaluaciones de calibracion.
- La longitud de contexto no esta disponible, lo que impide planificar aplicaciones con ventanas largas sin verificacion previa.
- El soporte de tool calling y de agentes no esta documentado; no debe asumirse su disponibilidad en produccion.
- El requisito de hardware (multiples GPU de 80 GB) limita su uso a entornos con infraestructura de centro de datos; no es viable en equipos de consumo.
- Aunque la licencia es Apache 2.0, conviene revisar las condiciones de la base Qwen 3.5 subyacente y de los modelos fuente del transplante, no detalladas en la model card.
- El modelo se actualizo por ultima vez en diciembre de 2026; verificar la version vigente antes de desplegar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/FINAL-Bench/Darwin-398B-JGOS
- Coleccion de la familia Darwin: https://huggingface.co/collections/FINAL-Bench/darwin-family
- Leaderboard FINAL Bench: https://huggingface.co/spaces/FINAL-Bench/Leaderboard
- Darwin-28B-REASON: https://huggingface.co/FINAL-Bench/Darwin-28B-REASON
- Darwin-28B-Opus: https://huggingface.co/FINAL-Bench/Darwin-28B-Opus
- Darwin-36B-Opus: https://huggingface.co/FINAL-Bench/Darwin-36B-Opus
- Darwin-35B-ZTC-ColdWeight: https://huggingface.co/FINAL-Bench/Darwin-35B-ZTC-ColdWeight
- POCKET-35B-GGUF: https://huggingface.co/FINAL-Bench/POCKET-35B-GGUF
- POCKET-KR-MLX: https://huggingface.co/FINAL-Bench/POCKET-KR-MLX
- POCKET-EN-GGUF: https://huggingface.co/FINAL-Bench/POCKET-EN-GGUF
- Demo CPU en vivo (POCKET): https://huggingface.co/spaces/FINAL-Bench/POCKET-35B-CPU
- Coleccion POCKET: https://huggingface.co/collections/FINAL-Bench/pocket-models-6a618ee5d23eafb7e185a5c6
- Dataset GPQA: https://huggingface.co/datasets/Idavidrein/gpqa
- Dataset MMLU-Pro: https://huggingface.co/datasets/TIGER-Lab/MMLU-Pro
