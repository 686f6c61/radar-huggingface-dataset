# mradermacher/Qwen2.5-1.5B-abliterated-mobile-i1-GGUF

## Resumen

Qwen2.5-1.5B-abliterated-mobile-i1-GGUF es una cuantizacion en formato GGUF del modelo savealamb/Qwen2.5-1.5B-abliterated-mobile, publicada por mradermacher. Se trata de una variante "abliterated" del Qwen2.5-1.5B de Alibaba, es decir, un ajuste que elimina o atenua el mecanismo de rechazo (refusal) mediante tecnicas de abliteracion sobre las direcciones de activacion asociadas a comportamientos de negativa. El resultado es un modelo de 1.543.714.304 parametros (aproximadamente 1,5 mil millones) que responde a practicamente cualquier peticion sin las restricciones tipicas del modelo alineado original.

El modelo base Qwen2.5-1.5B pertenece a la familia Qwen2.5, con arquitectura transformer decoder-only, soporte nativo de ingles y chino, y una ventana de contexto amplia en su version original. Esta publicacion concreta es una cuantizacion con imatrix (i1) generada por mradermacher, que ofrece un abanico de niveles de cuantizacion desde IQ1_S (0,5 GB) hasta Q6_K (1,4 GB), lo que permite desplegar el modelo en hardware muy modesto, incluidos telefonos moviles y dispositivos de borde.

La relevancia de esta ficha radica en que combina tres factores poco habituales: un tamano muy reducido, una licencia permisiva (Apache 2.0) y la ausencia de rechazos. Esto lo hace atractivo para experimentacion con modelos sin censura en entornos con recursos limitados, aunque tambien conlleva riesgos importantes que se detallan en la seccion de limitaciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen2.5-1.5B) |
| Parametros totales | 1.543.714.304 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | i1-IQ1_S, i1-IQ1_M, i1-IQ2_XXS, i1-IQ2_XS, i1-IQ2_S, i1-IQ2_M, i1-Q2_K_S, i1-IQ3_XXS, i1-Q2_K, i1-IQ3_XS, i1-Q3_K_S, i1-IQ3_S, i1-IQ3_M, i1-Q3_K_M, i1-Q3_K_L, i1-IQ4_XS, i1-IQ4_NL, i1-Q4_0, i1-Q4_K_S, i1-Q4_K_M, i1-Q4_1, i1-Q5_K_S, i1-Q5_K_M, i1-Q6_K (mas fichero imatrix) |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (cuantizado); el modelo base en safetensors |
| Tamano del repo | 19,1 GB (incluye todas las cuantizaciones) |
| Rango de tamano por cuantizacion | 0,5 GB (IQ1_S) a 1,4 GB (Q6_K) |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen2.5-1.5B, un transformer decoder-only de la familia Qwen2.5 de Alibaba, con normalizacion RMSNorm, atencion con RoPE y sesgo en las proyecciones QKV (caracteristico de Qwen2). El modelo original fue preentrenado sobre un corpus multilingue con enfasis en ingles y chino, y posteriormente alineado mediante instrucciones y preferencias. Sobre esa base, savealamb aplico una tecnica de abliteracion que identifica y suprime direcciones de activacion responsables del comportamiento de rechazo, dando lugar a la variante "abliterated-mobile".

La publicacion de mradermacher no modifica los pesos en sentido funcional: solo los cuantiza. La cuantizacion i1 utiliza una matriz de importancia (imatrix) calculada sobre un corpus de calibracion, lo que mejora la calidad de las cuantizaciones de baja precision respecto a las estaticas. El autor indica que las cuantizaciones IQ suelen ser preferibles a las no-IQ de tamano similar. No se dispone de informacion sobre el numero exacto de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en la variante abliterated; estos datos no estan disponibles en la informacion proporcionada.

## Capacidades

- Generacion de texto conversacional en ingles y chino, heredada de Qwen2.5-1.5B.
- Respuesta sin rechazos: la abliteracion elimina el comportamiento de negativa ante peticiones que el modelo original rechazaria.
- Razonamiento basico y respuesta a instrucciones, limitado por el tamano de 1,5B parametros.
- Generacion de codigo y matematicas a nivel basico, inferior a modelos mayores de la misma familia.
- Soporte de conversacion multi-turno (formato chat de Qwen2.5).
- Capacidades de tool calling y function calling: no confirmadas en la informacion proporcionada para esta variante abliterated.
- Capacidades de agente y razonamiento multi-paso: no confirmadas; el tamano reducido limita su fiabilidad en tareas complejas.
- Capacidades multilingues limitadas a en y zh segun la model card; el castellano no esta oficialmente soportado.
- No dispone de vision, audio ni modo thinking.

## Casos de uso

- Experimentacion con modelos sin censura en hardware de gama baja: gracias a las cuantizaciones de 0,5-1,1 GB, se puede ejecutar en una Raspberry Pi, un movil Android o un portatil sin GPU dedicada para estudiar el efecto de la abliteracion en las respuestas.
- Generacion de texto creativo sin filtros: el modelo puede producir narrativa, dialogos o contenido que el Qwen2.5 original rechazaria, util para investigacion sobre alineacion y seguridad.
- Prototipado rapido de chatbots en ingles o chino: con llama.cpp u Ollama, se puede levantar un servicio de chat en minutos en un portatil, ideal para demos y pruebas de concepto.
- Evaluacion de tecnicas de cuantizacion: el repositorio ofrece 24 variantes i1 del mismo modelo, lo que permite comparar calidad frente a tamano en un caso controlado.
- Analisis de sesgos y robustez: al carecer de rechazos, es un sujeto de estudio para medir como la abliteracion afecta a la coherencia, la veracidad y la toxicidad en modelos pequenos.
- Despliegue en dispositivos de borde con requisitos de privacidad: al caber en menos de 1,5 GB, se puede ejecutar localmente sin conexion, manteniendo los datos del usuario en el dispositivo.
- Filtrado y clasificacion de texto en ingles/chino: tareas de etiquetado o extraccion de informacion donde la latencia importa mas que la profundidad de razonamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card de mradermacher no incluye metricas de MMLU, HumanEval, GSM8K ni comparaciones con otros modelos. El autor del modelo base (savealamb) tampoco aporta datos de evaluacion en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 0,5 GB (IQ1_S) y 1,5 GB (Q6_K) para los pesos, mas el overhead del contexto (KV cache), que depende de la longitud de contexto configurada.
- GPU recomendadas: cualquier GPU consumer con al menos 2 GB de VRAM (GTX 1050, RTX 3050, RTX 4060) puede ejecutar las cuantizaciones mayores; las cuantizaciones IQ2-IQ4 caben en 1-1,5 GB.
- Cabe en GPU consumer: si, en practicamente todas las GPU dedicadas de los ultimos 10 anos, y tambien en iGPU (Intel Iris Xe, AMD Vega) y en CPU.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, llama-cpp-python, y cualquier runtime compatible con GGUF. vLLM y TGI no soportan GGUF de forma nativa sin conversion.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; en un CPU moderno se espera un rendimiento de decodificacion de decenas de tokens por segundo para un modelo de 1,5B en Q4, pero no hay datos confirmados.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen2.5-1.5B-abliterated-mobile-i1-GGUF (este) | 1,54B | no disponible | Apache 2.0 | GGUF | Sin rechazos, 24 cuantizaciones i1 |
| Qwen2.5-1.5B-Instruct (original) | 1,54B | 32.768 tokens (segun documentacion de Qwen2.5) | Apache 2.0 | safetensors, GGUF | Alineado, con rechazos, mismos parametros |
| Llama-3.2-1B-Instruct | 1,24B | 128.000 tokens | Llama 3.2 Community License | safetensors, GGUF | Menor, contexto mayor, licencia restrictiva |
| Gemma-2-2B-it | 2,6B | 8.192 tokens | Gemma Terms of Use | safetensors, GGUF | Mayor, contexto menor, licencia restrictiva |

La comparativa se basa en caracteristicas publicas de los modelos; no se dispone de datos de rendimiento comparativo en la informacion proporcionada para esta variante abliterated.

## Limitaciones y advertencias

- La abliteracion elimina los rechazos, lo que implica que el modelo puede generar contenido danino, ilegal o eticamente problematico sin filtro. No es apto para aplicaciones de cara al publico sin moderacion adicional.
- Riesgo elevado de alucinacion: con 1,5B parametros, la coherencia factica es limitada y el modelo tiende a inventar datos, especialmente en tareas de conocimiento.
- Idiomas soportados solo en y zh; el castellano no esta oficialmente soportado y la calidad en espanol sera baja o inexistente.
- La longitud de contexto no esta confirmada en la informacion proporcionada; no se debe asumir la ventana de 32K del Qwen2.5 original sin verificacion.
- Licencia Apache 2.0 permite uso comercial, pero el usuario asume toda la responsabilidad legal sobre el contenido generado; la abliteracion no transfiere ninguna garantia.
- Las cuantizaciones IQ1 e IQ2 degradan notablemente la calidad; el autor recomienda IQ4_XS o Q4_K_M para un equilibrio razonable.
- El modelo base "abliterated-mobile" no incluye documentacion sobre el dataset de abliteracion ni sobre posibles efectos secundarios en la coherencia; se desconoce si la abliteracion introduce artefactos.
- No hay garantia de soporte de tool calling ni de formato de agente en esta variante; el Qwen2.5 original lo soporta, pero la abliteracion y la cuantizacion pueden degradarlo.
- El repositorio ocupa 19,1 GB por incluir todas las cuantizaciones; descargar solo el fichero GGUF deseado, no el repo completo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Qwen2.5-1.5B-abliterated-mobile-i1-GGUF
- Modelo base (abliterated): https://huggingface.co/savealamb/Qwen2.5-1.5B-abliterated-mobile
- Cuantizaciones estaticas del mismo modelo: https://huggingface.co/mradermacher/Qwen2.5-1.5B-abliterated-mobile-GGUF
- Pagina de overview del autor: https://hf.tst.eu/model#Qwen2.5-1.5B-abliterated-mobile-i1-GGUF
- README de referencia para uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Fichero imatrix: https://huggingface.co/mradermacher/Qwen2.5-1.5B-abliterated-mobile-i1-GGUF/resolve/main/Qwen2.5-1.5B-abliterated-mobile.imatrix.gguf
