# mradermacher/MamayLM-Gemma-3-4B-IT-v1.0-ukr-school-math-sft-i1-GGUF

## Resumen

MamayLM-Gemma-3-4B-IT-v1.0-ukr-school-math-sft-i1-GGUF es una cuantizacion estatica en formato GGUF del modelo MamayLM-Gemma-3-4B-IT-v1.0-ukr-school-math-sft, publicado por el usuario mradermacher en Hugging Face. El modelo base es un ajuste fino de Gemma 3 4B IT orientado a matematicas escolares en ucraniano, y esta version concreta consiste en una conversion a GGUF con cuantizaciones ponderadas e imatrix generadas con la herramienta de cuantizacion de llama.cpp. El repositorio no incluye model card propia mas alla de los metadatos de la conversion.

El interes de esta ficha es limitado y conviene ser transparente: se trata de un artefacto de cuantizacion derivado, no de un modelo original. Su relevancia practica depende enteramente del modelo base (luftboud/MamayLM-Gemma-3-4B-IT-v1.0-ukr-school-math-sft), del que no se proporcionan datos de entrenamiento, licencia ni evaluacion en la informacion disponible. El repo figura con 0 descargas y 0 likes en el momento de la consulta, lo que sugiere un uso muy marginal.

La informacion disponible es escasa: no hay pipeline declarado, no hay idiomas declarados, no hay licencia declarada y el tamano del repositorio aparece como 0.0 GB, lo que probablemente indica que los archivos aun no se han subido o que la metadata esta incompleta. Todo ello se refleja en las secciones siguientes con la etiqueta "no disponible" cuando corresponde.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Gemma 3 4B IT; no confirmado en la informacion disponible) |
| Parametros totales | 1.709.078 (dato real reportado en safetensors; no coincide con los ~4B nominales del nombre del modelo, posiblemente por contar solo un subconjunto de tensores o por un error de metadata) |
| Parametros activos | no disponible (no es un modelo MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, IQ3_M, Q4_K_S, IQ3_XXS, Q3_K_M, small-IQ4_NL, Q4_K_M, IQ2_M, Q6_K, IQ4_XS, Q2_K_S, IQ1_M, Q3_K_S, IQ2_XXS, Q3_K_L, IQ2_XS, Q5_K_S, IQ2_S, IQ1_S, Q5_K_M, Q4_0, IQ3_XS, Q4_1, IQ3_S |
| Idiomas soportados | no disponible (el nombre sugiere ucraniano para el ajuste de matematicas; no confirmado) |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizaciones ponderadas/imatrix) |

## Arquitectura y entrenamiento

La arquitectura subyacente corresponde a Gemma 3 4B IT, un transformer decoder-only de Google, segun se deduce del nombre del modelo base. Sin embargo, la informacion proporcionada no incluye detalles sobre la arquitectura exacta, el numero de capas, la dimension oculta ni el mecanismo de atencion. El ajuste fino "ukr-school-math-sft" sugiere un entrenamiento supervisado (SFT) sobre problemas de matematicas escolares en ucraniano, pero no se dispone de datos sobre el volumen de tokens, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

La innovacion tecnica de esta publicacion es exclusivamente la cuantizacion: el autor aplica cuantizaciones ponderadas e imatrix (weighted/imatrix quants) mediante la herramienta de llama.cpp, lo que en teoria mejora la calidad de las cuantizaciones de baja precision (IQ1, IQ2, IQ3) al calibrar con una matriz de importancia. No se documentan innovaciones arquitectonicas propias ni modificaciones sobre el modelo base.

## Capacidades

- Generacion de texto y resolucion de problemas matematicos de nivel escolar, presumiblemente en ucraniano (no confirmado en la informacion disponible).
- Razonamiento paso a paso en el dominio de matematicas, segun sugiere el sufijo "school-math-sft".
- Capacidades heredadas de Gemma 3 4B IT: comprension lectora, generacion de codigo basico y conversacion multi-turno (no verificado para este ajuste).
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible; el ajuste parece orientado al ucraniano.
- Capacidades especiales (vision, audio, modo thinking): no disponible.

## Casos de uso

- Tutoria de matematicas escolares en ucraniano: el ajuste SFT sobre problemas escolares sugiere su uso como asistente educativo para resolver ejercicios paso a paso, desplegado localmente con llama.cpp u Ollama en su cuantizacion Q4_K_M.
- Despliegue en hardware modesto: al ser un modelo de ~4B cuantizado a Q4 o inferior, puede ejecutarse en GPU de consumo con 4-8 GB de VRAM, lo que lo hace adecuado para prototipos en portatiles.
- Generacion de ejercicios y soluciones: util para crear bancos de problemas matematicos con solucionario en ucraniano, siempre que se valide la correccion de los resultados.
- Experimentacion con cuantizaciones de baja precision: el repositorio ofrece 24 variantes de cuantizacion, lo que permite comparar la degradacion de calidad entre IQ1_S e Q6_K en una tarea concreta de matematicas.
- Filtrado y clasificacion de contenido educativo: puede emplearse para etiquetar o reformular problemas matematicos en un pipeline de datos, aunque sin garantias de calidad por falta de evaluacion publicada.
- Base para ajustes adicionales: al ser GGUF no es ideal para fine-tuning, pero puede servir como referencia de inferencia para comparar con el modelo base en safetensors.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Como referencia orientativa para un modelo de ~4B en GGUF, una cuantizacion Q4_K_M ocuparia del orden de 2,5-3 GB, e IQ1_S alrededor de 1 GB, aunque estas cifras no estan confirmadas en la informacion proporcionada.
- GPU recomendadas: no disponible. Por tamano, cabria esperar funcionamiento en RTX 3060, RTX 4060, RTX 4090 y GPUs de datacenter (A100, H100), pero sin datos de throughput publicados.
- Compatibilidad con GPU de consumo: probable por el tamano nominal de 4B, no confirmado.
- Opciones de despliegue: llama.cpp y derivados (Ollama, LM Studio) son los entornos naturales para formato GGUF; vLLM y TGI no soportan GGUF de forma nativa en todas sus versiones.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| MamayLM-Gemma-3-4B-IT-v1.0-ukr-school-math-sft-i1-GGUF (este) | ~4B nominales (1.709.078 reportados) | no disponible | no disponible | GGUF | Hugging Face, 0 descargas |
| Gemma 3 4B IT (modelo base de Google) | ~4B | no disponible en esta ficha | Gemma Terms of Use | safetensors, GGUF | Amplia |
| MamayLM-Gemma-3-4B-IT-v1.0-ukr-school-math-sft (modelo base del ajuste) | ~4B | no disponible | no disponible | safetensors | Hugging Face (luftboud) |

No se dispone de datos de rendimiento comparativo entre estas alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- Ausencia total de evaluacion publicada: no hay benchmarks, ni datos de calidad del ajuste, ni comparaciones con el modelo base.
- Metadata inconsistente: el numero de parametros reportado (1.709.078) no concuerda con los ~4B del nombre, lo que puede indicar un error de conteo o un subconjunto de tensores; conviene verificar los archivos antes de usarlo en produccion.
- Licencia no declarada: no se puede confirmar si el uso comercial esta permitido; ademas, el modelo base Gemma 3 tiene sus propios terminos de uso que se heredan.
- Riesgo de alucinacion en matematicas: un ajuste SFT de 4B sobre problemas escolares puede producir soluciones plausibles pero incorrectas; requiere validacion automatica o humana.
- Sesgo linguistico: el ajuste parece centrado en ucraniano, por lo que el rendimiento en castellano u otros idiomas es incierto.
- Repositorio vacio o incompleto: el tamano de 0.0 GB y las 0 descargas sugieren que los archivos pueden no estar disponibles o que el repositorio es un artefacto de prueba.
- Cuantizaciones de muy baja precision (IQ1_S, IQ2_XXS): pueden degradar notablemente la calidad en tareas de razonamiento matematico; se recomienda Q4_K_M o superior para uso real.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/MamayLM-Gemma-3-4B-IT-v1.0-ukr-school-math-sft-i1-GGUF
- Modelo base del ajuste: https://huggingface.co/luftboud/MamayLM-Gemma-3-4B-IT-v1.0-ukr-school-math-sft
- Perfil del autor en Hugging Face: https://huggingface.co/mradermacher
- Repositorio de peticiones de modelos del autor: https://huggingface.co/mradermacher/model_requests
- Perfil de GitHub del autor: https://github.com/mradermacher
- Ejemplo de otra cuantizacion del autor: https://huggingface.co/mradermacher/Qwen3-30B-A3B-abliterated-GGUF
