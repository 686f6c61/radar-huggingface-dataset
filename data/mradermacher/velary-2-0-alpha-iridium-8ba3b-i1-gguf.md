# mradermacher/Velary-2.0-alpha-Iridium-8BA3B-i1-GGUF

## Resumen

Velary-2.0-alpha-Iridium-8BA3B es un modelo de lenguaje de tipo mezcla de expertos (MoE) desarrollado por AuroraSystem, distribuido en formato GGUF por mradermacher. El nombre indica una arquitectura MoE con 8 mil millones de parametros totales y 3 mil millones de parametros activos (sufijo "8BA3B"), construida sobre la familia LFM2 de Liquid AI. El modelo esta disenado para conversacion y razonamiento bilingue en ingles y ruso, y se encuentra en fase alpha, lo que implica que su entrenamiento y ajuste aun no estan finalizados.

La relevancia de esta ficha radica en que se trata de una cuantizacion comunitaria (imatrix) de un modelo base poco documentado, lo que permite ejecutarlo en hardware de consumo. El repositorio ofrece un amplio abanico de cuantizaciones GGUF, desde IQ1_S (1,9 GB) hasta Q6_K (7,1 GB), lo que lo hace accesible para GPUs consumer con 4-8 GB de VRAM.

No obstante, la informacion publica disponible es muy limitada: la model card del cuantizador no incluye detalles sobre arquitectura interna, datos de entrenamiento, benchmarks ni capacidades especificas mas alla de las etiquetas. Esta ficha refleja unicamente los datos verificables y marca explicitamente como "no disponible" todo aquello que no se ha publicado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE basada en LFM2 (Liquid AI); detalles internos no disponibles |
| Parametros totales | 8.467.856.832 |
| Parametros activos | 3B (segun nomenclatura 8BA3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K_S, Q2_K, IQ3_XXS, IQ3_XS, IQ3_S, Q3_K_S, IQ3_M, Q3_K_M, Q3_K_L, IQ4_XS, IQ4_NL, Q4_0, Q4_K_S, Q4_K_M, Q4_1, Q5_K_S, Q5_K_M, Q6_K (formato i1/imatrix) |
| Idiomas soportados | Ingles (en), ruso (ru) |
| Licencia | lfm1.0 (other) |
| Formato de pesos | GGUF (cuantizaciones i1); pesos originales en safetensors en el modelo base |

## Arquitectura y entrenamiento

El modelo se etiqueta como MoE y hereda la arquitectura LFM2 de Liquid AI, segun los tags del repositorio (lfm2, liquid, moe). La nomenclatura 8BA3B indica 8 mil millones de parametros totales con 3 mil millones activos por token, lo que sugiere un enrutamiento disperso de expertos. Sin embargo, no se han publicado detalles sobre el numero de expertos, la estrategia de enrutamiento, la dimension de las capas ni el mecanismo de atencion.

Respecto al entrenamiento, la model card no aporta informacion sobre el volumen de tokens, la composicion del dataset, el uso de RLHF/DPO ni tecnicas de alineacion. El sufijo "alpha" y la etiqueta "reasoning" sugieren un ajuste orientado a razonamiento, pero no hay documentacion que lo confirme. Tampoco se documentan innovaciones tecnicas como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto conversacional en ingles y ruso.
- Razonamiento (etiqueta "reasoning" en el repositorio, sin detalles sobre modo thinking ni etiquetas think).
- Capacidades bilingues limitadas a en y ru; no se declara soporte de castellano.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multimodales (vision, audio): no disponible.
- Capacidad de contexto largo: no disponible.

## Casos de uso

- Asistente conversacional bilingue ingles-ruso: el modelo puede mantener dialogos multi-turno en ambos idiomas, adecuado para productos dirigidos a usuarios rusoparlantes o para traduccion asistida entre en y ru. La falta de datos de contexto impide garantizar ventanas largas.
- Despliegue en hardware de consumo: gracias a las cuantizaciones i1 desde 1,9 GB (IQ1_S) hasta 7,1 GB (Q6_K), puede ejecutarse en GPUs consumer modestas con llama.cpp u Ollama para prototipos y demos locales.
- Generacion de texto en entornos con recursos limitados: al ser un MoE con 3B parametros activos, el coste computacional por token es menor que el de un modelo denso de 8B, lo que lo hace util para inferencia en CPU o GPUs de gama baja.
- Experimentacion e investigacion: al estar en fase alpha, sirve como banco de pruebas para estudiar el comportamiento de un MoE bilingue pequeno y comparar cuantizaciones i1 frente a estaticas.
- Filtrado y clasificacion de texto en ruso: puede emplearse para tareas de moderacion o etiquetado en pipelines que requieran un modelo ligero y local, aunque la ausencia de benchmarks obliga a validar su calidad antes de produccion.
- Traduccion asistida en y ru: util como componente de un pipeline de traduccion en el que se combine con un modelo mayor para revisar o reformular, dado su bajo coste de inferencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2-3 GB con IQ1_S/IQ1_M, 3-4 GB con IQ2/IQ3, 5-6 GB con Q4_K_M, 7-8 GB con Q6_K (mas overhead de contexto).
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070/4080, A100/H100 para despliegues concurrentes; tambien viable en GPUs de 4-6 GB con cuantizaciones bajas.
- Cabe en GPU consumer: si, practicamente en cualquier GPU con 6 GB o mas usando cuantizaciones Q4 o inferiores; con 4 GB solo en IQ2/IQ3.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y servidores compatibles con GGUF; vLLM y TGI requeririan los pesos originales en safetensors del modelo base.
- Latencia y throughput: no disponibles; al ser MoE con 3B activos se espera un throughput superior al de un denso de 8B, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| Velary-2.0-alpha-Iridium-8BA3B (i1-GGUF) | 8,47B | 3B | no disponible | lfm1.0 | GGUF |
| LFM2.5-8B-A1B (Liquid AI) | ~8B | ~1B | no disponible | lfm1.0 | safetensors/GGUF |
| Qwen2.5-7B-Instruct | 7,6B | denso | 32K (128K con YaRN) | Apache 2.0 | safetensors/GGUF |
| Mistral-7B-Instruct-v0.3 | 7,2B | denso | 32K | Apache 2.0 | safetensors/GGUF |

La comparativa es orientativa: no hay benchmarks publicados para Velary que permitan contrastar calidad. Frente a Qwen2.5-7B y Mistral-7B, Velary ofrece menor coste por token (3B activos) pero carece de documentacion y de soporte de castellano. Frente a LFM2.5-8B-A1B, comparte familia y licencia, pero Velary anade especializacion bilingue en y ru y un ajuste orientado a razonamiento.

## Limitaciones y advertencias

- Modelo en fase alpha: el entrenamiento puede estar incompleto y el comportamiento no es estable para produccion.
- Ausencia total de benchmarks publicados: no es posible evaluar su calidad frente a alternativas.
- Soporte limitado a ingles y ruso; no se declara castellano ni otros idiomas.
- Longitud de contexto desconocida: no se puede garantizar el manejo de conversaciones o documentos largos.
- Licencia lfm1.0 (other): es necesario revisar los terminos del enlace de licencia de Liquid AI antes de cualquier uso comercial; puede incluir restricciones.
- Riesgo de alucinacion inherente a modelos de este tamano, agravado por la falta de datos de alineacion.
- Posibles sesgos derivados de un dataset de entrenamiento no documentado, especialmente en el dominio rusoparlante.
- Las cuantizaciones IQ1 e IQ2 degradan notablemente la calidad; se recomienda Q4_K_M o superior para uso real.
- El repositorio incluye unicamente GGUF; para fine-tuning o despliegue con vLLM/TGI hay que acudir al modelo base en safetensors.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Velary-2.0-alpha-Iridium-8BA3B-i1-GGUF
- Modelo base: https://huggingface.co/AuroraSystem/Velary-2.0-alpha-Iridium-8BA3B
- Cuantizaciones estaticas: https://huggingface.co/mradermacher/Velary-2.0-alpha-Iridium-8BA3B-GGUF
- Pagina de descargas del cuantizador: https://hf.tst.eu/model#Velary-2.0-alpha-Iridium-8BA3B-i1-GGUF
- Licencia LFM1.0: https://huggingface.co/LiquidAI/LFM2.5-8B-A1B/blob/main/LICENSE
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
