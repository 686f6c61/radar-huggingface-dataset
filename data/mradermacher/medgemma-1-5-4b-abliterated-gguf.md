# mradermacher/medgemma-1.5-4b-abliterated-GGUF

## Resumen

medgemma-1.5-4b-abliterated-GGUF es una cuantizacion estatica en formato GGUF del modelo harshitsiwach/medgemma-1.5-4b-abliterated, publicada por el usuario mradermacher. Se trata de una variante "abliterated" (con las direcciones de rechazo eliminadas mediante tecnicas de edicion de pesos) de un modelo de la familia MedGemma, orientada a tareas del ambito medico. El repositorio contiene unicamente los pesos cuantizados en multiples precisiones, no el modelo original ni documentacion adicional sobre el proceso de abliteracion.

La relevancia de esta ficha es limitada: el repositorio no incluye model card descriptiva, no declara licencia, idiomas ni pipeline, y no cuenta con descargas ni valoraciones en el momento de la consulta. Ademas, existe una discrepancia notable entre el nombre del modelo (que sugiere 4B parametros) y el recuento real de parametros en safetensors (419.816.304, es decir, aproximadamente 420 millones), lo que debe tenerse en cuenta antes de cualquier evaluacion.

Por tanto, esta ficha se limita a documentar los datos verificables del repositorio y advierte explicitamente de las lagunas de informacion. Cualquier uso en produccion, especialmente en un dominio sensible como la medicina, requiere una validacion independiente del modelo base y del proceso de cuantizacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base presumiblemente tipo Gemma, sin confirmar) |
| Parametros totales | 419.816.304 (segun safetensors del repo); el nombre indica 4B, discrepancia sin resolver |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | x-f16, Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, IQ4_XS |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizaciones estaticas); el modelo original en safetensors |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura del modelo base en la documentacion proporcionada. El nombre sugiere que deriva de MedGemma 1.5 con 4B parametros, pero el recuento real de parametros en safetensors (419.816.304) no concuerda con esa denominacion, por lo que no es posible confirmar la arquitectura, el numero de capas, la dimension oculta ni el mecanismo de atencion.

Respecto al entrenamiento, la model card solo indica que se trata de cuantizaciones estaticas del modelo harshitsiwach/medgemma-1.5-4b-abliterated, generadas con un pipeline de conversion (convert_type: hf, quantize_version: 2, output_tensor_quantised: 1). No se documentan datos de entrenamiento, numero de tokens, composicion del dataset, ni si hubo RLHF, DPO o fine-tuning supervisado. Tampoco se detalla la tecnica concreta de abliteracion aplicada al modelo original.

## Capacidades

- Generacion de texto: el modelo base es presumiblemente un modelo de lenguaje, pero no se documentan capacidades especificas.
- Ambito medico: el nombre sugiere orientacion a tareas clinicas, sin especificar cuales (diagnostico asistido, resumen de historiales, respuesta a preguntas medicas, etc.).
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Capacidades especiales (vision, audio, modo thinking): no disponible.
- Efecto de la abliteracion: se espera una reduccion de las respuestas de rechazo, pero no se documenta su alcance ni sus efectos secundarios.

## Casos de uso

- Investigacion sobre abliteracion: el modelo permite estudiar como la eliminacion de direcciones de rechazo afecta al comportamiento en dominios sensibles, comparando las distintas cuantizaciones GGUF.
- Evaluacion de cuantizaciones: al ofrecer 12 variantes (desde Q2_K hasta f16), sirve para medir la degradacion de calidad segun la precision en tareas de lenguaje general.
- Despliegue local en hardware modesto: el tamano del repo (1.4 GB) y el recuento de parametros permiten ejecutarlo en CPU o GPU de gama baja mediante llama.cpp u Ollama, util para pruebas de concepto.
- Experimentacion con modelos medicos: como base para prototipos de respuesta a preguntas clinicas, siempre con supervision humana y sin uso clinico directo.
- Analisis de sesgos y seguridad: util para auditar que tipo de contenido genera un modelo medico sin salvaguardas de rechazo.
- Fine-tuning posterior: las cuantizaciones de mayor precision (f16, Q8_0) pueden servir como punto de partida para experimentos de ajuste, aunque se recomienda partir del modelo original en safetensors.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 0.3-0.4 GB en Q4_K_M para 420M parametros; en torno a 0.8-0.9 GB en f16. Si el modelo real fuese de 4B, las cifras serian aproximadamente 2.5-3 GB en Q4 y 8 GB en f16.
- GPU recomendadas: cualquier GPU consumer con 4 GB o mas (GTX 1650, RTX 3050, RTX 4060) es suficiente para las cuantizaciones bajas; para f16 se recomienda 8 GB o mas.
- Cabe en GPU consumer: si, practicamente en cualquier GPU moderna e incluso en CPU.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y cualquier runtime compatible con GGUF; vLLM y TGI no soportan GGUF de forma nativa sin conversion.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| medgemma-1.5-4b-abliterated-GGUF (este) | 419.816.304 (segun safetensors) | no disponible | no disponible | GGUF | Hugging Face |
| harshitsiwach/medgemma-1.5-4b-abliterated | no disponible | no disponible | no disponible | safetensors | Hugging Face |
| MedGemma 1.5 4B (modelo base presumible) | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes para una comparativa tecnica rigurosa con alternativas de la misma categoria.

## Limitaciones y advertencias

- Discrepancia de parametros: el nombre indica 4B pero safetensors reporta 419.816.304 parametros; verificar antes de asumir capacidades.
- Ausencia de model card: no hay informacion sobre licencia, idiomas, pipeline ni limitaciones declaradas por el autor.
- Riesgo en dominio medico: un modelo "abliterated" elimina los rechazos de seguridad, lo que en un contexto clinico puede producir recomendaciones medicas inseguras o incorrectas.
- Alucinacion: sin benchmarks ni evaluacion publicada, el riesgo de alucinacion es desconocido y potencialmente alto.
- Licencia incierta: no se declara licencia, por lo que el uso comercial no esta autorizado de forma explicita.
- Sin validacion ni adopcion: 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en produccion.
- Cuantizaciones agresivas: las variantes Q2_K y Q3_K pueden degradar notablemente la calidad; usar Q5_K_M o superiores para evaluaciones serias.
- No apto para uso clinico: cualquier aplicacion medica requiere validacion regulatoria y supervision profesional.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/medgemma-1.5-4b-abliterated-GGUF
- Modelo original: https://huggingface.co/harshitsiwach/medgemma-1.5-4b-abliterated
