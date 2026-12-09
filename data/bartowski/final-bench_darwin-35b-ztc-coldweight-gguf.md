# bartowski/FINAL-Bench_Darwin-35B-ZTC-ColdWeight-GGUF

## Resumen

Darwin-35B-ZTC-ColdWeight es un modelo de lenguage de razonamiento de tipo mixture-of-experts (MoE) desarrollado por FINAL-Bench, construido sobre la familia Qwen4 (concretamente Qwen4-35B-A3B) y cuyas capas de atencion han sido reconfiguradas mediante fusion evolutiva. El modelo esta disenado para preguntas cientificas de alta dificultad y para razonamiento en ingles y coreano con el modo de pensamiento activado. La variante aqui descrita es la cuantizacion GGUF publicada por bartowski.

El modelo incorpora el paradigma "zero-token-confidence" (ZTC), orientado a la estimacion de confianza y calibracion en la toma de decisiones, lo que lo hace relevante para pipelines de RAG y agentes que necesitan decidir cuando responder y cuando abstenerse. Ademas, soporta decodificacion especulativa mediante MTP (multi-token prediction) y entrada multimodal de texto e imagen con el fichero mmproj correspondiente.

Con 56.376.690.560 parametros reales en safetensors (etiquetado comercialmente como 35B-A3B), una ventana de contexto larga y licencia Apache 2.0, se posiciona como una opcion de pesos abiertos para cargas de trabajo cientificas y de razonamiento en produccion, con soporte para vLLM y text-generation-inference.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE disperso (sparse MoE) de la familia Qwen4, con capas de atencion reconfiguradas por fusion evolutiva |
| Parametros totales | 56.376.690.560 (fuente safetensors); etiquetado comercial 35B |
| Parametros activos | 3B (sufijo A3B) |
| Longitud de contexto | no disponible (la model card menciona "long-context" como tag, sin cifra) |
| Tipos de cuantizacion | bf16, Q8_0, Q6_K_L, Q6_K, Q6_K_S, Q5_K_M, Q4_K_L, Q4_K_M, Q4_1, IQ4_NL, IQ4_XS, Q4_0, Q3_K_L (imatrix) |
| Idiomas soportados | Ingles (en), coreano (ko) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones); safetensors en el modelo base |

## Arquitectura y entrenamiento

El modelo es un transformer de mezcla de expertos dispersa (sparse MoE) derivado de Qwen4-35B-A3B, con 3B parametros activos por token sobre un total de aproximadamente 56.400 millones. La innovacion principal es la reconfiguracion de las capas de atencion mediante "evolutionary merging", un proceso de fusion evolutiva de modelos que da lugar a la familia Darwin. El checkpoint incorpora decodificacion especulativa por MTP (multi-token prediction) para acelerar la inferencia.

La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron fases de RLHF o DPO. El tag "ZTC" (zero-token-confidence) sugiere un entrenamiento orientado a la calibracion y la estimacion de incertidumbre, y el sufijo "ColdWeight" hace referencia a una variante concreta de pesos dentro de la familia. No se dispone de informacion adicional sobre el proceso de entrenamiento en la documentacion proporcionada.

## Capacidades

- Generacion de texto y razonamiento con cadena de pensamiento (modo thinking con etiquetas think).
- Razonamiento cientifico y STEM de alta dificultad (orientado a GPQA y GPQA-Diamond).
- Matematicas y resolucion de problemas cuantitativos.
- Capacidad multimodal de entrada texto e imagen (requiere fichero mmproj).
- Estimacion de confianza e incertidumbre (zero-token-confidence) y calibracion para decision-making.
- Auto-consistencia y votacion por mayoria (self-consistency, majority-voting).
- Computo adaptativo y escalado en tiempo de test (adaptive-compute, test-time scaling).
- Soporte para RAG y grounding de conocimiento (mencion explicita a Wikipedia en coreano).
- Capacidades de agente y conversacion multi-turno (agent, chat, instruct).
- Bilinguismo ingles-coreano.

## Casos de uso

- Resolucion de preguntas cientificas de nivel experto: el modelo esta afinado para GPQA y GPQA-Diamond, por lo que resulta adecuado para asistentes de investigacion que responden cuestiones de fisica, quimica o biologia con razonamiento explicito en modo thinking.
- RAG con control de confianza: gracias al paradigma ZTC y la estimacion de incertidumbre, puede integrarse en pipelines de recuperacion aumentada donde el sistema deba decidir si la evidencia recuperada es suficiente antes de responder.
- Atencion al cliente bilingue ingles-coreano: su soporte nativo de ambos idiomas permite desplegar un unico modelo para conversaciones multi-turno en mercados angloparlantes y coreanos.
- Agentes multi-paso con tool calling: su naturaleza de agente y el razonamiento encadenado lo hacen apto para orquestar flujos con varias llamadas a herramientas y verificacion intermedia.
- Analisis de documentos cientificos con imagenes: la entrada multimodal texto-imagen (con mmproj) permite extraer y razonar sobre figuras, graficos y tablas de articulos.
- Generacion asistida en entornos de investigacion con computo adaptativo: el escalado en tiempo de test y la auto-consistencia permiten ajustar el esfuerzo de computo segun la dificultad de la consulta.
- Despliegue en infraestructura de gama alta: con soporte para vLLM y TGI y decodificacion especulativa MTP, encaja en servidores H200 o DGX Spark para inferencia de baja latencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona GPQA y GPQA-Diamond como objetivos de entrenamiento y evaluacion, pero no incluye cifras numericas.

## Requisitos de hardware

- VRAM estimada para inferencia segun cuantizacion: Q8_0 ~60 GB; Q6_K ~53 GB; Q5_K_M ~41 GB; Q4_K_M ~36 GB; IQ4_XS ~32 GB; Q3_K_L ~30 GB; bf16 ~113 GB.
- GPU recomendadas: H200 o A100 80 GB para bf16 y Q8_0; DGX Spark mencionado en los tags del modelo; GPU de 48 GB (p. ej. RTX 6000 Ada) para Q6_K y Q5_K_M.
- Cabe en GPU de consumo: Q4_K_M (36 GB) e IQ4_XS (32 GB) pueden ejecutarse en configuraciones con 48 GB de VRAM o mediante descarga parcial a RAM/CPU; no cabe integramente en GPUs de 24 GB sin offloading.
- Opciones de despliegue: llama.cpp (cuantizaciones GGUF generadas con b13119), vLLM y text-generation-inference (soportados segun tags), Ollama para las variantes GGUF.
- Latencia y throughput: no disponibles. La decodificacion especulativa MTP puede mejorar el throughput respecto a decodificacion autoregresiva estandar, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Darwin-35B-ZTC-ColdWeight | ~56,4B / 3B (MoE) | no disponible | Apache 2.0 | Pesos abiertos (HF) |
| Qwen4-35B-A3B (base) | ~35B / 3B (MoE) | no disponible | no disponible | Pesos abiertos (HF) |
| Alternativas MoE de ~30-40B | no disponible | no disponible | no disponible | no disponible |

La model card no proporciona comparaciones con otros modelos. Como referencia estructural, el modelo base Qwen4-35B-A3B comparte la arquitectura MoE de 3B activos, mientras que Darwin introduce la fusion evolutiva de atencion y el enfoque ZTC.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la model card; al estar entrenado principalmente en ingles y coreano, el rendimiento en otros idiomas puede degradarse.
- Riesgo de alucinacion: no cuantificado; como modelo generativo de razonamiento cientifico, puede producir afirmaciones plausibles pero incorrectas, especialmente fuera de su dominio de entrenamiento.
- Limitaciones de contexto e idioma: la longitud de contexto no se especifica; el soporte multilingue se limita a en y ko.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen4 y de los pesos originales de FINAL-Bench.
- Caveat para produccion: la model card indica que no se encontro formato de prompt ("No prompt format found"), por lo que es necesario consultar la pagina del modelo original para el formato correcto de chat y thinking.
- La cuantizacion GGUF puede introducir perdida de calidad frente a bf16, especialmente en cuantizaciones de 3-4 bits.
- El modelo es reciente (creado en diciembre de 2026) y cuenta con 0 descargas y 0 likes, sin validacion externa de la comunidad.

## Enlaces

- Repositorio GGUF: https://huggingface.co/bartowski/FINAL-Bench_Darwin-35B-ZTC-ColdWeight-GGUF
- Modelo base: https://huggingface.co/FINAL-Bench/Darwin-35B-ZTC-ColdWeight
- Repositorio llama.cpp: https://github.com/ggml-org/llama.cpp/
- Release de llama.cpp b13119: https://github.com/ggml-org/llama.cpp/releases/tag/b13119
- Cuantizacion recomendada Q4_K_M: https://huggingface.co/bartowski/FINAL-Bench_Darwin-35B-ZTC-ColdWeight-GGUF/blob/main/FINAL-Bench_Darwin-35B-ZTC-ColdWeight-Q4_K_M.gguf
