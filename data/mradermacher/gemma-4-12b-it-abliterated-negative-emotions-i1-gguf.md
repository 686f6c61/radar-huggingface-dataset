# mradermacher/gemma-4-12B-it-abliterated-negative-emotions-i1-GGUF

## Resumen
`gemma-4-12B-it-abliterated-negative-emotions-i1-GGUF` es un paquete de cuantizaciones GGUF, publicado por mradermacher, del modelo `LLM-Exploring/gemma-4-12B-it-abliterated-negative-emotions`, una variante de 12.000 millones de parametros (11.907.350.576 segun los metadatos del Hub) derivada de la familia Gemma 4 en version instruida y modificada mediante tecnicas de "abliteration" y "steering" de personalidad/emociones para eliminar emociones negativas.

El modelo juega un papel instrumental: permite ejecutar el modelo base no cuantizado en entornos con recursos limitados mediante llama.cpp y compatibles, con un abanico de cuantizaciones que va desde IQ1_S (3,1 GB, marcado por el autor como "para el desesperado") hasta Q4_K_S (7,1 GB, descrito como tamaño, velocidad y calidad optimos), ademas de ficheros imatrix para generar cuantizaciones propias. El repositorio ocupa 140,4 GB y acumula 28.725 descargas.

Es relevante porque combina dos tendencias practicas: la ingenieria de comportamiento (modelo "abliterated" + steering de emociones con trazabilidad reproducible) y la cuantizacion agresiva con archivos imatrix de tipo i1, lo que permite desplegar un modelo multimodal de 12B en GPU de consumo. Los tags indican que el modelo original es de vision y que los ficheros mmproj, si existen, se publican en el repositorio estatico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de Gemma 4 (12B, version instruida), modificada con abliteration y steering de emociones; no disponible el detalle de capas y atencion |
| Parametros totales | 11.907.350.576 |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | i1 quant con imatrix: IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K_S, Q2_K, IQ3_XXS, IQ3_XS, IQ3_S, Q3_K_S, IQ3_M, Q3_K_M, Q3_K_L, IQ4_XS, IQ4_NL, Q4_0, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, IQ4_XS, Q6_K disponibles en el repositorio; los quants estaticos estan en el repositorio GGUF estatico |
| Idiomas soportados | ingles (segun la model card); el resto no disponible |
| Licencia | apache-2.0 en el repositorio, con enlace a la licencia de Gemma 4 |
| Formato de pesos | GGUF (cuantizaciones i1 con imatrix); el modelo base esta en formato Hugging Face/transformers |

## Arquitectura y entrenamiento
El modelo subyacente es una variante de Gemma 4 de 12B en version instruida (`it`), es decir, un transformer ya ajustado con instrucciones. Sobre esa base se ha aplicado una tecnica de "abliteration" (eliminacion de direcciones de activacion asociadas a comportamientos de rechazo) y un steering de emociones orientado a atenuar o eliminar emociones negativas, lo que se refleja en los tags `heretic`, `personality-steering`, `emotion-steering` y `reproducible`. No constan detalles del dataset de entrenamiento, del numero de tokens utilizados, ni de si hubo RLHF/DPO adicional en este paso.

Este repositorio no reentrena ni modifica el modelo: aplica cuantizacion GGUF con metodologia i1 basada en ficheros imatrix (el repositorio incluye `gemma-4-12B-it-abliterated-negative-emotions.imatrix.gguf` de 0,1 GB), generando un matriz de importancia por peso para reducir el error de cuantizacion en tipos IQ y Q_K. Los ficheros se han producido con una version de cuantizador 2 y conversion de tipo HF, segun los comentarios de la model card.

## Capacidades
- Generacion de texto conversacional (tag `conversational`) en ingles.
- Razonamiento y dialogo multi-turno, heredado del modelo instruido de base.
- Capacidad multimodal de vision indicada por el autor: el modelo base es de vision y, en su caso, los ficheros mmproj se distribuyen en el repositorio estatico.
- Soporte de function calling y tool calling: no disponible en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible.
- Capacidades multilingues: solo ingles confirmado; resto no disponible.
- Comportamiento de personalidad "sin emociones negativas" por steering; adecuado para experimentacion con ingenieria de comportamiento.
- Compatible con endpoints de inferencia (tag `endpoints_compatible`) y con la libreria `transformers` para los ficheros de peso.

## Casos de uso
- Inferencia local en GPU de consumo: con Q4_K_S (7,1 GB) el modelo cabe en tarjetas de 8-12 GB de VRAM y permite ejecutar un 12B con capacidad de vision en un portatil o torre de sobremesa mediante llama.cpp.
- Prototipado de agentes conversacionales en ingles: el tag `conversational` y la herencia de un modelo `it` permiten construir chats multi-turno para pruebas de concepto sin depender de APIs externas.
- Investigacion en seguridad y alineamiento: el modelo es util como caso de estudio reproducible de abliteration y steering de emociones, para analizar como cambia la tasa de rechazo y el comportamiento afectivo tras la intervencion.
- Experimentos de cuantizacion: los ficheros imatrix permiten generar cuantizaciones propias y comparar calidad percibida entre IQ2, IQ3 y Q4, lo que lo hace util en laboratorios de compresion de modelos.
- Evaluacion comparativa de psicologia de modelos: util para medir el sesgo afectivo (cortesia, empatia, agresividad) frente a la version no modificada de Gemma 4 12B-it.
- Integracion en pipelines de texto en ingles con presupuesto de memoria estricto: la cuantizacion IQ3_S (5,6 GB) o Q3_K_M (6,2 GB) ofrece un compromiso entre calidad y huella para tareas de generacion de resumenes, clasificacion o generacion de texto.
- Vision con presupuesto reducido: si el original soporta imagen, combinar el GGUF i1-Q4_K_S con un mmproj adecuado permite prototipos de describimiento de imagenes en local, aunque esta capacidad debe verificarse por el usuario.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye MMLU, HumanEval, GSM8K ni comparativas de calidad por nivel de cuantizacion; las etiquetas de calidad del autor (por ejemplo, "IQ3_XXS probably better" o "fast, low quality") son orientativas y no cuantitativas.

## Requisitos de hardware
- VRAM estimada (inferencia con llama.cpp): aproximadamente igual al tamaño del fichero GGUF mas el espacio para la cache KV y el contexto. Con Q4_K_S (7,1 GB) se estiman 8-10 GB de VRAM; con Q2_K (4,9 GB), 6-7 GB; con IQ1_S (3,1 GB), 4-5 GB; con Q6_K, no disponible en la informacion proporcionada.
- GPU recomendadas: RTX 4090, RTX 3090, RTX 4070 Ti Super o superiores permiten Q4_K_M, Q5_K_M o Q6_K con holgura; tarjetas de 8 GB (RTX 4060 Ti, RTX 3070) funcionan bien con IQ3_S, Q3_K_M o Q4_K_S segun el contexto.
- Cabe en GPU de consumo: si, incluso en tarjetas de 6-8 GB con cuantizaciones IQ2 o IQ3; en CPU o sistemas Apple Silicon con memoria unificada tambien es ejecutable mediante llama.cpp.
- Opciones de despliegue: llama.cpp (formato nativo GGUF), Ollama, LM Studio, text-generation-webui, vLLM (con soporte GGUF experimental) y TGI si se exporta el modelo base a safetensors; el tag `endpoints_compatible` sugiere compatibilidad con servidores de inferencia gestionados.
- Latencia y throughput: no disponibles. El tamaño del repo (140,4 GB) sugiere que se publica una bateria amplia de cuantizaciones, no un unico fichero.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| mradermacher/gemma-4-12B-it-abliterated-negative-emotions-i1-GGUF | 11,9B (12B nominales) | no disponible | apache-2.0 (enlace a licencia Gemma 4) | GGUF i1, multipls cuantizaciones, 140,4 GB de repo | Cuantizaciones i1 con imatrix del modelo abliterated con steering de emociones |
| LLM-Exploring/gemma-4-12B-it-abliterated-negative-emotions | 11,9B | no disponible | apache-2.0 / licencia Gemma 4 | Modelo base en Hugging Face, formato transformers | Version no cuantizada; base directa de este repo |
| Gemma 4 12B-it (original) | 12B aprox. | no disponible | licencia Gemma 4 | Modelo oficial de Google | Referencia sin abliteration ni steering de emociones; sirve de control en evaluaciones |
| Otros GGUF 12-13B de la comunidad (por ejemplo, Llama o Qwen 12-14B) | 12-14B | depende del modelo | variable | amplia en Hugging Face | Alternativas comparables en tamaño, pero no comparten la intervencion de personalidad |

## Limitaciones y advertencias
- El modelo ha sido sometido a abliteration y a steering para atenuar o eliminar emociones negativas; se espera un sesgo hacia respuestas mas neutras o positivas, pero no existen mediciones publicadas de su efecto en tareas de razonamiento o codigo.
- La abliteration suele reducir las negativas de rechazo; en produccion puede aumentar el riesgo de respuestas a peticiones inapropiadas y debe complementarse con filtros propios.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; las cuantizaciones de baja precision (IQ1, IQ2, Q2_K) degradan la fidelidad y agravan este riesgo.
- Idioma: solo ingles confirmado; no hay datos sobre calidad en castellano, por lo que no es recomendable usarlo directamente en producción en espanol sin evaluacion previa.
- Contexto: la longitud de contexto no se indica en la informacion proporcionada y debe verificarse en la configuracion del modelo.
- Licencia: el repositorio se identifica como apache-2.0, pero enlaza a la licencia de Gemma 4; conviene revisar las condiciones reales de uso comercial del modelo base de Google.
- Vision: el autor indica que el modelo es de vision y que los mmproj, si existen, estan en el repositorio estatico; sin ellos no es posible el procesamiento de imagenes.
- Uso de cuantizaciones muy agresivas (IQ1_S, IQ2_XXS, Q2_K): el propio autor las califica como "desperate" o de baja calidad; deben evitarse en evaluaciones serias.
- Produccion: no se han publicado latencias, tasas de rechazo, ni evaluaciones de seguridad; falta informacion de contexto y de idiomas, lo que limita su adopcion sin pruebas propias.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/mradermacher/gemma-4-12B-it-abliterated-negative-emotions-i1-GGUF
- Modelo base (no cuantizado): https://huggingface.co/LLM-Exploring/gemma-4-12B-it-abliterated-negative-emotions
- Repositorio GGUF estatico y mmproj: https://huggingface.co/mradermacher/gemma-4-12B-it-abliterated-negative-emotions-GGUF
- Pagina de vista rapida de cuants y descargas: https://hf.tst.eu/model#gemma-4-12B-it-abliterated-negative-emotions-i1-GGUF
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Referencia de uso de GGUF: https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
