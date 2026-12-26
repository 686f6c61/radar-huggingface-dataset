# mradermacher/G4-MeroMero-26B-A4B-it-uncensored-noslop-i1-GGUF

## Resumen

G4-MeroMero-26B-A4B-it-uncensored-noslop-i1-GGUF es una cuantizacion en formato GGUF, generada con el metodo imatrix (i1), del modelo alazlam/G4-MeroMero-26B-A4B-it-uncensored-noslop. El modelo base es un ajuste de tipo "uncensored" y "no-slop" orientado a rol y escritura creativa, construido sobre una arquitectura Gemma 4 de tipo Mixture of Experts (MoE) con aproximadamente 25.233 millones de parametros totales y unos 4.000 millones de parametros activos, segun la nomenclatura A4B del identificador.

Esta ficha describe la variante cuantizada publicada por mradermacher el 25 de diciembre de 2026, que incluye un archivo imatrix y una coleccion amplia de cuantizaciones K-quant e IQ-quant (desde Q2_K hasta Q6_K, pasando por IQ1, IQ2, IQ3 y IQ4). Su relevancia es practica: permite ejecutar un modelo MoE de 26B en hardware de consumo mediante llama.cpp u Ollama, reduciendo el peso en memoria a costa de una perdida de calidad controlada, y ofrece una alternativa sin filtros de rechazo para generacion creativa y conversacional.

El repositorio ocupa 38,6 GB y esta publicado bajo licencia Apache 2.0, con idioma declarado ingles y pipeline de text-generation.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (Gemma 4 MoE, etiqueta gemma4/moe); detalles internos de capas y atencion no disponibles |
| Parametros totales | 25.233.142.046 (aproximadamente 25,2B) |
| Parametros activos | Aproximadamente 4B (según la nomenclatura A4B del nombre del modelo); cifra exacta no disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q2_K, Q2_K_S, Q3_K_S, Q3_K_M, Q3_K_L, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, IQ1_S, IQ1_M, IQ3_XXS, IQ3_XS, IQ3_S, IQ3_M, IQ3_XXS, IQ4_NL (small), IQ4_XS, Q4_0, Q4_1, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K; mas archivo imatrix |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizado con imatrix, version 2 de cuantizacion, tensor quantised) |

## Arquitectura y entrenamiento

El modelo base emplea una arquitectura Gemma 4 de tipo Mixture of Experts, con unos 25,2B de parametros totales y del orden de 4B activos por token, lo que reduce el coste computacional por paso de inferencia respecto a un modelo denso equivalente. La model card de la cuantizacion no detalla el numero de capas, expertos por capa, dimension de atencion ni mecanismos especificos como atencion lineal o decodificacion especulativa; dichos datos figuran como no disponibles.

El modelo ha recibido ajuste de instrucciones e incluye etiquetas de ajuste orientado a "heretic" (reduccion de rechazos), "no-slop" (limpieza de texto de baja calidad en entrenamiento) y "roleplay"/"creative-writing". No se publican datos sobre el volumen de tokens de entrenamiento, la composicion del dataset, ni el uso de RLHF o DPO. La cuantizacion imatrix aplicada por mradermacher usa una matriz de importancia (fichero .imatrix.gguf de 0,2 GB) para ponderar los tensores y minimizar la degradacion de calidad en cuantizaciones agresivas.

## Capacidades

- Generacion de texto conversacional multi-turno, optimizada para rol y escritura creativa.
- Razonamiento y generacion de codigo y matematicas: capacidades plausibles en un modelo Gemma 4, pero no documentadas en la informacion disponible.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: limitado al ingles segun los metadatos de idioma.
- Capacidad especial de vision: la model card de la cuantizacion indica que el proyecto es de tipo "vision model" y que los ficheros mmproj, si existen, se alojan en el repositorio de cuantizaciones estaticas, no en el de imatrix; los detalles de fecha y modelo de vision no estan disponibles.
- Comportamiento "uncensored": reduce los rechazos en temas sensibles, orientado a rol adulto y escritura creativa; sin detalles sobre el proceso de entrenamiento.

## Casos de uso

- Escritura creativa y novelas interactivas: el modelo puede continuar narrativas largas y mantener personajes coherentes gracias a su orientacion a rol y a la ausencia de filtros de rechazo, adecuado para autores que necesitan borradores sin restricciones.
- Juegos de rol en texto multi-turno: el ajuste "uncensored" y "no-slop" mantiene las conversaciones dentro del personaje sin saltos de rol ni respuestas de rechazo; su tamano MoE de 4B activos permite latencias bajas en GPU de consumo.
- Generacion de dialogos para guiones y ficcion: util para producir variaciones de dialogo con tono consistente, integrable en un pipeline de escritura asistida mediante llama.cpp o Ollama.
- Chat asistente sin filtros: para entornos controlados (investigacion, pruebas de robustez, contenido adulto) donde se requiere un asistente que no aplique rechazos por politica; la cuantizacion Q4_K_M permite ejecutarlo en una sola RTX 4090.
- Investigacion sobre alineacion y censura: el modelo permite comparar el comportamiento de un modelo sin filtros frente a variantes alineadas, usando los distintos niveles de cuantizacion para medir la sensibilidad de la calidad.
- Prototipado de agentes conversacionales en local: al ser un MoE de 4B activos con GGUF, sirve para pruebas rapidas de integracion de agentes en portatiles o estaciones con GPU consumer, sin depender de API externas.
- Generacion de datos sinteticos conversacionales: puede producir corpus de dialogos de rol para entrenamiento o evaluacion, con la ventaja de no rechazar temas ni recursos estilisticos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor no incluye cifras de MMLU, HumanEval, GSM8K ni de perplejidad en la informacion suministrada; tampoco hay comparativas frente al modelo base en cuantizacion o frente a otros modelos. El unico dato de rendimiento implicito es la disponibilidad de un grafico externo de ikawrakow que compara perplejidad de cuantizaciones de baja calidad, sin resultados numericos especificos de este modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: depende de la cuantizacion. En Q4_K_M el peso ronda los 15-16 GB (estimacion basada en 25,2B parametros a ~4,5 bits por peso); en Q3_K_M aproximadamente 12-13 GB; en Q2_K alrededor de 9-10 GB; en Q6_K aproximadamente 21-22 GB. Las cifras exactas por fichero no estan publicadas en la model card.
- GPU recomendadas: para cuantizaciones Q4_K_M o superiores, A100 40/80 GB, H100 80 GB o L40S 48 GB permiten ejecutar con contexto amplio; para Q3_K_M o Q2_K, una RTX 4090 (24 GB) o RTX 3090 (24 GB) suele ser suficiente; en cuantizaciones muy bajas (Q2_K, IQ2) puede caber en RTX 4070 Ti/4080 (16 GB) con contexto reducido.
- Cabe en GPU consumer: si, en cuantizaciones bajas y medias (Q2 a Q4) en tarjetas de 16-24 GB; las cuantizaciones Q5 y Q6 requieren 24 GB o mas.
- Opciones de despliegue: llama.cpp (formato GGUF nativo), Ollama, LM Studio, Jan y otros motores basados en GGUF; vLLM y TGI requieren los pesos originales en safetensors y no consumen GGUF, salvo conversion previa; el repositorio es compatible con endpoints.
- Latencia y throughput estimados: no disponibles. Al ser un MoE con ~4B activos, se espera un throughput superior al de un denso de 25B, pero no se publican mediciones.
- Ficheros multi-parte: los repositorios de cuantizaciones de mradermacher suelen dividir las cuantizaciones grandes en varios ficheros; la model card remite a README de TheBloke para concatenarlos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| G4-MeroMero-26B-A4B-it-uncensored-noslop-i1-GGUF | ~25,2B totales, ~4B activos (MoE) | No disponible | en | Apache 2.0 | GGUF | Cuantizacion imatrix; base Gemma 4 uncensored |
| alazlam/G4-MeroMero-26B-A4B-it-uncensored-noslop (modelo base) | ~25,2B totales, ~4B activos (MoE) | No disponible | en | Apache 2.0 | Safetensors (presumible) | Pesos completos sin cuantizar; mismo ajuste |
| mradermacher/G4-MeroMero-26B-A4B-it-uncensored-noslop-GGUF (cuantizaciones estaticas) | ~25,2B totales, ~4B activos (MoE) | No disponible | en | Apache 2.0 | GGUF | Cuantizaciones estaticas sin imatrix; incluye mmproj para vision |
| Gemma 3 27B (referencia de la misma familia) | ~27B densos | No disponible | multiidioma | Gemma Terms | Safetensors, GGUF | Referencia de tamano comparable, pero denso y no uncensored; datos no incluidos en la busqueda |

No se dispone de modelos comparables dentro de la informacion proporcionada con cifras de rendimiento medibles; la comparativa se limita a tamano, formato y licencia.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la informacion disponible; al ser un modelo de rol y "uncensored", puede reproducir estereotipos o contenido sensible sin aplicar rechazos.
- Riesgo de alucinacion: no se han publicado evaluaciones; el ajuste "no-slop" no garantiza exactitud factual, y el uso para tareas factuales o de codigo en produccion debe validarse con pruebas propias.
- Limitaciones de contexto e idioma: el modelo esta declarado solo en ingles; el contexto maximo no se especifica, lo que impide dimensionar ventanas de conversacion larga con seguridad.
- Restricciones de licencia: el repositorio declara Apache 2.0, pero el modelo base es un ajuste de Gemma 4 y conviene verificar que las condiciones de la licencia original de Gemma se respetan antes de uso comercial; la model card no aclara esta superposicion.
- Caveat de cuantizacion: las cuantizaciones IQ1 e IQ2 son de baja calidad y pueden degradar notablemente la coherencia; para produccion se recomienda Q4_K_M o superior.
- Vision: los ficheros mmproj no estan en este repositorio de imatrix sino en el de cuantizaciones estaticas; si se necesita capacidad de imagen hay que descargarlos alli.
- Fecha y estado del modelo: publicado el 25 de diciembre de 2026 con 0 descargas y 0 likes en el momento de la consulta, sin validacion comunitaria; conviene tratar el repositorio como reciente y sin auditar.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/G4-MeroMero-26B-A4B-it-uncensored-noslop-i1-GGUF
- Modelo base: https://huggingface.co/alazlam/G4-MeroMero-26B-A4B-it-uncensored-noslop
- Cuantizaciones estaticas: https://huggingface.co/mradermacher/G4-MeroMero-26B-A4B-it-uncensored-noslop-GGUF
- Pagina de resumen del autor: https://hf.tst.eu/model#G4-MeroMero-26B-A4B-it-uncensored-noslop-i1-GGUF
- Fichero imatrix: https://huggingface.co/mradermacher/G4-MeroMero-26B-A4B-it-uncensored-noslop-i1-GGUF/resolve/main/G4-MeroMero-26B-A4B-it-uncensored-noslop.imatrix.gguf
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Grafico de perplejidad de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- FAQ y peticiones de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Web del autor: https://www.nethype.de/
