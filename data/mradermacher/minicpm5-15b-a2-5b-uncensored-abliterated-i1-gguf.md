# mradermacher/MiniCPM5-15B-A2.5B-Uncensored-Abliterated-i1-GGUF

## Resumen

MiniCPM5-15B-A2.5B-Uncensored-Abliterated-i1-GGUF es una recuantizacion en formato GGUF realizada por el usuario mradermacher a partir del modelo master-is-six/MiniCPM5-15B-A2.5B-Uncensored-Abliterated. El modelo base pertenece a la familia MiniCPM5, con una arquitectura de mezcla de expertos (MoE) que suma 15.002.556.640 parametros totales y, segun el nombre del modelo, activa aproximadamente 2.500 millones de parametros por token. Se trata de una variante "uncensored" y "abliterated", es decir, con los mecanismos de rechazo y alineacion de seguridad eliminados o atenuados mediante tecnicas de abliteracion.

La contribucion de este repositorio es exclusivamente la cuantizacion: mradermacher ha generado un conjunto amplio de variantes GGUF con cuantizacion ponderada mediante imatrix (matriz de importancia), lo que mejora la calidad de las cuantizaciones de baja precision respecto a una cuantizacion uniforme. El repositorio incluye desde IQ1_S e IQ2_XXS hasta Q6_K, cubriendo un rango de tamanos que permite ejecutar el modelo en hardware muy diverso, desde GPUs de consumo con poca VRAM hasta estaciones de trabajo.

La relevancia de esta ficha es doble: por un lado, documenta un artefacto de inferencia local listo para usar con llama.cpp y derivados; por otro, advierte de que la informacion disponible sobre el modelo base es muy limitada y de que la licencia y los idiomas no estan declarados en el repositorio, lo que condiciona su uso en produccion. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado el 12 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) tipo transformer, segun la nomenclatura del modelo base; detalles no disponibles |
| Parametros totales | 15.002.556.640 |
| Parametros activos | Aproximadamente 2.500 millones (segun el nombre del modelo; no confirmado en la model card) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q2_K, IQ3_M, Q4_K_S, IQ3_XXS, Q3_K_M, small-IQ4_NL, Q4_K_M, IQ2_M, Q6_K, IQ4_XS, Q2_K_S, IQ1_M, Q3_K_S, IQ2_XXS, Q3_K_L, IQ2_XS, Q5_K_S, IQ2_S, IQ1_S, Q5_K_M, Q4_0, IQ3_XS, Q4_1, IQ3_S |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | GGUF (cuantizaciones ponderadas con imatrix) |

## Arquitectura y entrenamiento

El modelo base es MiniCPM5-15B-A2.5B, una variante de la familia MiniCPM5 con arquitectura de mezcla de expertos. El nombre indica 15.000 millones de parametros totales y unos 2.500 millones activos por token, un patron habitual en modelos MoE de tipo sparsely activated que buscan reducir el coste computacional de inferencia manteniendo una capacidad de representacion cercana a la de un modelo denso de mayor tamano. No se dispone de informacion verificada sobre el numero de expertos, la dimension oculta, el numero de capas ni el mecanismo de enrutamiento.

Respecto al entrenamiento, la model card del repositorio no aporta datos sobre el numero de tokens, la composicion del dataset ni si hubo fases de RLHF o DPO. La variante "Uncensored-Abliterated" sugiere que se aplico una tecnica de abliteracion sobre el modelo original, que consiste en identificar y neutralizar la direccion del espacio de activaciones asociada al rechazo de peticiones, reduciendo la tendencia del modelo a negarse a responder. Esta tecnica no reentrena el modelo desde cero, sino que modifica pesos o activaciones, por lo que puede degradar capacidades generales si se aplica de forma agresiva.

La innovacion tecnica de este repositorio concreto es la cuantizacion con imatrix: mradermacher calcula una matriz de importancia a partir de estadisticas de activacion y la usa para ponderar el error de cuantizacion, lo que produce mejores resultados que la cuantizacion uniforme en los niveles bajos (IQ1, IQ2, IQ3). El repositorio incluye tambien cuantizaciones legacy Q4_0 y Q4_1, ademas de la familia K-quants e I-quants.

## Capacidades

- Generacion de texto conversacional: el tag "conversational" del repositorio indica que el modelo esta orientado a dialogos multi-turno.
- Razonamiento y generacion de codigo: capacidades esperables en un modelo de 15.000 millones de parametros totales, aunque no hay evaluaciones disponibles que lo confirmen.
- Modo "uncensored": el modelo ha sido modificado para reducir los rechazos ante peticiones que el modelo original declinaria.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles; el repositorio no declara idiomas.
- Capacidades especiales (modo thinking, vision, audio): no disponibles en la informacion proporcionada.

## Casos de uso

- Inferencia local en equipos de consumo: las cuantizaciones IQ2 e IQ3 permiten cargar el modelo en GPUs con 6-8 GB de VRAM, lo que facilita experimentar con un MoE de 15.000 millones de parametros en hardware asequible.
- Despliegue en servidores sin GPU dedicada: las variantes Q4_K_S y Q4_K_M pueden ejecutarse en CPU con llama.cpp, apropiado para prototipos y entornos de desarrollo donde no hay acelerador disponible.
- Generacion de texto creativo sin filtros: la naturaleza uncensored del modelo lo hace adecuado para experimentacion con ficcion, guiones o narrativa donde los filtros de seguridad del modelo original resultan limitantes.
- Investigacion sobre alineacion y abliteracion: util para estudiar como la eliminacion de la direccion de rechazo afecta al comportamiento del modelo en tareas de razonamiento y seguridad.
- Evaluacion comparativa de cuantizaciones: el amplio conjunto de variantes (desde IQ1_S hasta Q6_K) permite medir el impacto de la precision en la calidad de salida sobre un mismo modelo base.
- Chatbot de proposito general autoalojado: con contexto conversacional y despliegue via llama.cpp u Ollama, sirve para asistentes personales o internos donde la privacidad impide usar APIs externas.
- Fine-tuning ligero sobre la base cuantizada: aunque el GGUF no es el formato ideal para entrenar, las variantes de mayor precision (Q6_K) permiten experimentar con tecnicas de adaptacion en entornos con recursos limitados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: depende de la cuantizacion. Las variantes IQ1_S e IQ2_XXS ocupan aproximadamente 4-5 GB; IQ3 e IQ4 en torno a 6-9 GB; Q4_K_M alrededor de 9-10 GB; Q5_K_M y Q6_K entre 11 y 13 GB. El repo completo pesa 12,4 GB, pero cada archivo individual es menor.
- GPU recomendadas: RTX 3060 de 12 GB, RTX 4060 Ti de 16 GB, RTX 4070 Ti, RTX 4090 y GPUs de datacenter como A100 o H100 para las variantes de mayor precision y para servir multiples peticiones.
- Cabe en GPU de consumo: si, en la mayoria de cuantizaciones. Las variantes IQ2 e IQ3 caben en GPUs de 6-8 GB; las Q4 y Q5 requieren 8-12 GB; las Q6_K necesitan 12-16 GB.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, llama-cpp-python y servidores compatibles con la API de OpenAI a traves de llama.cpp. El tag "endpoints_compatible" del repositorio sugiere compatibilidad con endpoints de inferencia.
- Latencia y throughput estimados: no disponibles. Al ser un MoE con unos 2.500 millones de parametros activos, se espera un throughput superior al de un modelo denso de 15.000 millones, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros totales | Parametros activos | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| MiniCPM5-15B-A2.5B-Uncensored-Abliterated (este) | 15.000 M | ~2.500 M | No disponible | No disponible | GGUF |
| Qwen3-30B-A3B-abliterated (mradermacher) | 30.000 M | ~3.000 M | No disponible | No disponible | GGUF |
| Qwen3.8-9B-Distill-uncensored-heretic (mradermacher) | 9.000 M | Denso | No disponible | No disponible | GGUF |

La comparativa se limita a otros artefactos del mismo autor y de la misma categoria (modelos abliterated o uncensored cuantizados en GGUF), ya que no se dispone de datos verificados de modelos comparables de otros desarrolladores. El modelo de Qwen3-30B-A3B-abliterated duplica los parametros totales y tiene un regimen de activacion similar, mientras que el de 9B es denso y de menor tamano.

## Limitaciones y advertencias

- Licencia no declarada: el repositorio no especifica licencia, lo que impide determinar si el uso comercial esta permitido. Es imprescindible contactar con el autor o consultar el modelo base antes de usarlo en produccion.
- Idiomas no declarados: se desconoce que idiomas soporta el modelo y con que calidad.
- La abliteracion puede degradar capacidades: la eliminacion de la direccion de rechazo suele afectar negativamente a tareas de razonamiento, coherencia y seguridad, y puede aumentar la tasa de alucinacion.
- Riesgo de contenido danino: al ser uncensored, el modelo puede generar contenido ofensivo, ilegal o peligroso sin filtros, lo que exige moderacion externa en cualquier despliegue publico.
- Sin benchmarks publicados: no hay evaluaciones que permitan comparar su calidad con otros modelos, y el repositorio tiene 0 descargas y 0 likes, por lo que no hay evidencia de uso en la comunidad.
- Incertidumbre sobre el modelo base: no se dispone de informacion verificada sobre la longitud de contexto, el numero de expertos ni el entrenamiento del modelo original.
- Cuantizaciones de muy baja precision: las variantes IQ1 e IQ2 pueden producir degradacion notable en la calidad de salida, especialmente en tareas de razonamiento y codigo.
- El GGUF no es adecuado para fine-tuning completo: solo permite inferencia o adaptaciones ligeras.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/MiniCPM5-15B-A2.5B-Uncensored-Abliterated-i1-GGUF
- Modelo base: https://huggingface.co/master-is-six/MiniCPM5-15B-A2.5B-Uncensored-Abliterated
- Perfil de mradermacher en Hugging Face: https://huggingface.co/mradermacher
- Repositorio de peticiones de modelos de mradermacher: https://huggingface.co/mradermacher/model_requests
- Perfil de GitHub de mradermacher: https://github.com/mradermacher
- Ejemplo de otro modelo abliterated del mismo autor: https://huggingface.co/mradermacher/Qwen3-30B-A3B-abliterated-GGUF
- Directorio de modelos de mradermacher en aimodels.fyi: https://www.aimodels.fyi/creators/huggingFace/mradermacher
