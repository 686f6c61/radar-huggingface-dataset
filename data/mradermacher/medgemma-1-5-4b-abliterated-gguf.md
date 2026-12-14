# mradermacher/medgemma-1.5-4b-abliterated-GGUF

## Resumen
mradermacher/medgemma-1.5-4b-abliterated-GGUF es una coleccion de cuantizaciones GGUF estaticas del modelo harshitsiwach/medgemma-1.5-4b-abliterated, que a su vez deriva de la familia MedGemma de Google (Gemma 3 orientada a dominio medico). El autor de esta publicacion, mradermacher, no entrena el modelo: se limita a convertir los pesos a formato GGUF y generar variantes de cuantizacion para inferencia local eficiente con llama.cpp y derivados.

El modelo base tiene aproximadamente 3.880 millones de parametros (3,88B) y es de tipo multimodal, ya que el repositorio incluye ficheros mmproj (proyeccion multimodal) en Q8_0 y f16, lo que indica soporte de entrada de imagenes ademas de texto. La variante "abliterated" implica que se ha aplicado una tecnica de ablacion de direcciones de rechazo en el espacio de activaciones para reducir el comportamiento de negativa del modelo, etiquetandose como "uncensored" y "decensored".

Es relevante para desarrolladores que necesitan un modelo medico pequeno, ejecutable en hardware de consumo, con cuantizaciones que van de 1,8 GB (Q2_K) a 7,9 GB (f16). La publicacion ofrece una matriz completa de cuantizaciones K-quant e IQ, ademas de una variante con imatrix publicada en un repositorio separado. No obstante, la model card es puramente tecnica sobre el proceso de cuantizacion y no documenta el entrenamiento, los datos ni las capacidades del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal basada en Gemma 3 (familia MedGemma), segun los tags del repositorio; detalles no disponibles |
| Parametros totales | 3.880.263.168 (3,88B) |
| Parametros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16; mmproj en Q8_0 y f16 |
| Idiomas soportados | en (segun la model card) |
| Licencia | no disponible |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento
La arquitectura subyacente corresponde a la familia Gemma 3, segun el tag "gemma3" del repositorio, con un total de 3,88B de parametros y capacidad multimodal confirmada por la presencia de ficheros mmproj. El modelo base es harshitsiwach/medgemma-1.5-4b-abliterated, que a su vez parte de MedGemma 1.5 4B de Google, un modelo ajustado para tareas de salud y medicina sobre la base de Gemma 3.

La variante "abliterated" se ha generado mediante ablacion de direcciones de rechazo, una tecnica que identifica y elimina direcciones en el espacio de activaciones asociadas con respuestas de negativa, reduciendo la tasa de rechazos del modelo. Los tags "heretic", "uncensored" y "decensored" confirman este proceso. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo RLHF o DPO en el modelo original ni en la variante ablacionada. La model card de esta publicacion no documenta el entrenamiento: solo describe el proceso de cuantizacion estatica (quantize_version 2, output_tensor_quantised 1, convert_type hf).

## Capacidades
- Generacion de texto conversacional en ingles, con pipeline "conversational" declarado en los metadatos.
- Procesamiento multimodal de imagenes: los ficheros mmproj (Q8_0 y f16) permiten entrada de vision junto con texto.
- Dominio medico: el modelo base MedGemma esta orientado a tareas de salud, aunque esta publicacion no detalla que tareas concretas cubre.
- Comportamiento "uncensored": la ablacion reduce los rechazos del modelo, lo que cambia el perfil de respuestas en temas sensibles.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, modo thinking ni audio en la informacion disponible.
- Capacidades multilingues: solo se declara ingles ("en"); no hay evidencia de otros idiomas.

## Casos de uso
- Inferencia local de bajo coste en equipos de desarrollo: las cuantizaciones Q4_K_M (2,6 GB) y Q5_K_M (2,9 GB) caben en GPUs de consumo de 4-6 GB de VRAM, permitiendo probar un modelo medico sin infraestructura cloud.
- Prototipado de asistentes clinicos en ingles: el modelo puede generar respuestas conversacionales sobre temas de salud en entornos de investigacion, con la advertencia de que no sustituye criterio medico.
- Analisis de imagenes medicas en pruebas de concepto: gracias a los ficheros mmproj, se puede alimentar el modelo con imagenes junto a texto para experimentar con descripcion o interpretacion asistida, siempre en contexto de investigacion.
- Evaluacion de sesgos y robustez: la variante ablacionada es util para estudiar como la eliminacion de direcciones de rechazo afecta a la calidad y seguridad de las respuestas en dominio medico.
- Despliegue en entornos con requisitos de privacidad: al ejecutarse en local con llama.cpp u Ollama, los datos de pacientes no salen del equipo, lo que facilita el cumplimiento en pruebas internas.
- Investigacion sobre cuantizacion: la matriz de 12 cuantizaciones permite comparar la degradacion de calidad (perplejidad) entre tipos K-quant e IQ en un modelo multimodal pequeno.
- Generacion de documentacion clinica sintetica: para crear datasets de prueba en ingles en pipelines de NLP medico, con revision humana obligatoria.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: desde ~2 GB con Q2_K (1,8 GB de pesos) hasta ~8 GB con f16 (7,9 GB); Q4_K_M requiere aproximadamente 3-4 GB contando overhead de contexto.
- Los ficheros mmproj anaden 0,7 GB (Q8_0) o 1,0 GB (f16) si se usa la entrada multimodal.
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4090 para mayor throughput; A100/H100 no son necesarias para este tamano.
- Cabe en GPUs de consumo: si, en tarjetas con 4 GB o mas de VRAM para cuantizaciones Q4/Q5; en CPU con RAM suficiente tambien es viable.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, llama-cpp-python y servidores compatibles con GGUF; los tags indican "endpoints_compatible".
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Licencia | Formato |
|---|---|---|---|---|---|
| medgemma-1.5-4b-abliterated-GGUF (este) | 3,88B | no disponible | si (mmproj) | no disponible | GGUF |
| MedGemma 1.5 4B (original de Google) | ~4B | no disponible en esta ficha | si | no disponible en esta ficha | safetensors |
| Gemma 3 4B (base) | ~4B | no disponible en esta ficha | si | no disponible en esta ficha | safetensors, GGUF |
| Modelos medicos GGUF de ~4B (p. ej. variantes de Llama 3.2 3B) | ~3-4B | no disponible en esta ficha | no en la mayoria | variable | GGUF |

La comparativa se limita a la categoria por tamano y formato; no se dispone de datos de rendimiento comparativo en la informacion proporcionada.

## Limitaciones y advertencias
- La ablacion de rechazos puede degradar la calidad y la seguridad de las respuestas, especialmente en dominio medico, donde las negativas a dar consejo clinico son una salvaguarda.
- Riesgo elevado de alucinacion en contenido medico: el modelo no debe usarse para diagnostico, tratamiento ni decision clinica sin supervision profesional.
- Solo se declara soporte de ingles; el rendimiento en castellano no esta documentado y probablemente sea deficiente.
- La licencia no esta disponible en la informacion proporcionada: verificar los terminos del modelo base (MedGemma/Gemma) antes de cualquier uso comercial, ya que la licencia de Gemma impone restricciones especificas.
- La model card no documenta datos de entrenamiento, sesgos conocidos ni evaluaciones de seguridad.
- Es una cuantizacion estatica: las variantes Q2_K y Q3_K_M tienen perdida de calidad notable; se recomienda Q4_K_M o superior para uso real.
- El repositorio ocupa 37,4 GB por incluir todas las cuantizaciones; descargar solo el fichero necesario.
- No hay garantia de soporte de tool calling ni de agentes; no asumir capacidades no documentadas.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/mradermacher/medgemma-1.5-4b-abliterated-GGUF
- Modelo base: https://huggingface.co/harshitsiwach/medgemma-1.5-4b-abliterated
- Cuantizaciones con imatrix: https://huggingface.co/mradermacher/medgemma-1.5-4b-abliterated-i1-GGUF
- Pagina de descargas del autor: https://hf.tst.eu/model#medgemma-1.5-4b-abliterated-GGUF
- Guia de uso de GGUF (README de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafico de calidad de cuantizaciones de ikawrakow: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizacion: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Peticiones de modelos del autor: https://huggingface.co/mradermacher/model_requests
- Empresa del autor: https://www.nethype.de/
