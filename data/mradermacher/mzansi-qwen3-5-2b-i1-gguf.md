# mradermacher/Mzansi-Qwen3.5-2B-i1-GGUF

## Resumen

Mzansi-Qwen3.5-2B-i1-GGUF es una cuantizacion en formato GGUF del modelo Mzansi-Qwen3.5-2B, publicada por el usuario mradermacher en Hugging Face. Se trata de un derivado de la familia Qwen3.5 de Alibaba, adaptado por mrDayz bajo la denominacion "Mzansi" (termino coloquial surafricano) y posteriormente convertido a multiples cuantizaciones GGUF para su uso en entornos de inferencia local con llama.cpp y herramientas compatibles.

El repositorio contiene unicamente los pesos cuantizados, generados mediante tecnicas de cuantizacion ponderada (weighted) y con matriz de importancia (imatrix), segun se desprende de las etiquetas internas de la model card. El identificador sugiere un modelo de aproximadamente 2 mil millones de parametros, aunque el dato de parametros reportado por Hugging Face (812.958) resulta incoherente con esa denominacion y probablemente refleje un error de metadatos o un recuento parcial.

La relevancia de esta ficha es limitada: el repositorio no incluye model card descriptiva, no declara licencia, no especifica idiomas ni pipeline, y registra cero descargas y cero likes en el momento de la consulta. La informacion disponible es insuficiente para evaluar el modelo con rigor; por tanto, muchos campos se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (presumiblemente transformer, derivado de Qwen3.5) |
| Parametros totales | 812.958 segun metadatos de Hugging Face (incoherente con la denominacion "2B"; no disponible con fiabilidad) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q2_K_S, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, IQ3_XXS, IQ3_XS, IQ3_S, IQ3_M, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_0, Q4_1, Q4_K_S, Q4_K_M, small-IQ4_NL, Q5_K_S, Q5_K_M, Q6_K, IQ1_S, IQ1_M |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna del modelo base Mzansi-Qwen3.5-2B. Por la nomenclatura cabe inferir que deriva de la familia Qwen3.5 de Alibaba, lo que implicaria una arquitectura transformer con atencion por grupos de consultas (GQA) y posiblemente mecanismos de razonamiento, pero este extremo no esta confirmado en la informacion proporcionada.

Respecto al proceso de cuantizacion, la model card indica que se emplearon cuantizaciones ponderadas ("weighted/imatrix quants") y que la conversion se realizo a partir del repositorio original de mrDayz. Se observa la etiqueta interna `skip_mmproj: 1`, lo que sugiere que el modelo podria incluir un proyector multimodal que fue omitido durante la conversion a GGUF; sin embargo, no hay confirmacion de capacidades de vision. No se dispone de datos sobre volumen de entrenamiento, composicion del dataset, ni tecnicas de alineacion (RLHF, DPO u otras).

## Capacidades

- Generacion de texto: capacidad esperable en un modelo de lenguaje, aunque no documentada en la model card.
- Razonamiento y matematicas: no disponible.
- Generacion de codigo: no disponible.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible; no se declaran idiomas.
- Capacidades especiales (modo thinking, vision, audio): no disponible; la etiqueta `skip_mmproj` sugiere un posible componente multimodal omitido, sin confirmacion.

## Casos de uso

- Inferencia local en equipos de bajos recursos: al tratarse de cuantizaciones GGUF de un modelo nominalmente de 2B, podria ejecutarse en CPU o en GPUs de gama de entrada mediante llama.cpp, aunque el rendimiento real no esta documentado.
- Experimentacion con cuantizaciones extremas: las variantes IQ1 e IQ2 permiten estudiar el impacto de la cuantizacion agresiva en la calidad de salida, util para investigacion sobre compresion de modelos.
- Pruebas de integracion con llama.cpp y Ollama: el formato GGUF es compatible con estos entornos, por lo que sirve para validar pipelines de despliegue local.
- Prototipado rapido sin requisitos de produccion: adecuado para demos internas donde la calidad no sea critica y el coste de infraestructura sea minimo.
- Evaluacion comparativa de derivados de Qwen: util para investigadores que quieran contrastar adaptaciones comunitarias frente al modelo base original.
- Fine-tuning posterior sobre GGUF: aunque el formato no es ideal para entrenamiento, puede servir como referencia de pesos cuantizados para tareas de evaluacion.

En todos los casos, la ausencia de documentacion sobre capacidades reales obliga a validar el comportamiento del modelo antes de cualquier uso serio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible con precision. Para un modelo de ~2B en cuantizacion Q4_K_M cabria esperar del orden de 1,5-2 GB, y en IQ1/IQ2 por debajo de 1 GB, pero son estimaciones basadas en el tamano nominal y no en datos confirmados del repositorio (que reporta 0.0 GB de tamano total, lo que sugiere que los archivos no estan efectivamente alojados o el recuento es erroneo).
- GPU recomendadas: no disponible. Para un modelo de este tamano serian suficientes GPUs consumer como RTX 3060, RTX 4060 o superiores, asi como ejecucion en CPU.
- Compatibilidad con GPU consumer: probable en teoria, no confirmada.
- Opciones de despliegue: llama.cpp, Ollama y otros runners compatibles con GGUF; vLLM y TGI no soportan GGUF de forma nativa sin conversion.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Mzansi-Qwen3.5-2B-i1-GGUF | no disponible (nominal ~2B) | no disponible | no disponible | GGUF | Hugging Face, 0 descargas |
| Qwen2.5-1.5B-Instruct (referencia de la familia) | 1,5B | 32.768 tokens | Apache 2.0 | safetensors, GGUF | Amplia, muy descargado |
| Llama 3.2 1B Instruct | 1,2B | 128.000 tokens | Llama 3.2 Community License | safetensors, GGUF | Amplia |
| Gemma 2 2B | 2,6B | 8.192 tokens | Gemma Terms of Use | safetensors, GGUF | Amplia |

La comparativa es orientativa: no se dispone de datos verificados del modelo evaluado mas alla de su denominacion. Los modelos de referencia se incluyen por similitud de tamano, no por equivalencia funcional confirmada.

## Limitaciones y advertencias

- Ausencia total de model card: no se documentan capacidades, limitaciones ni uso previsto.
- Licencia no declarada: no es posible determinar si el uso comercial esta permitido; se desaconseja su uso en produccion sin aclarar la licencia del modelo base.
- Metadatos incoherentes: el recuento de parametros (812.958) no concuerda con la denominacion "2B", y el tamano del repositorio figura como 0.0 GB, lo que sugiere que los archivos pueden no estar disponibles o que los metadatos son erroneos.
- Cero descargas y cero likes: no hay evidencia de validacion por parte de la comunidad.
- Riesgo de alucinacion: inherente a los modelos de lenguaje; no evaluado para este modelo.
- Sesgos: desconocidos, al no haber informacion sobre datos de entrenamiento.
- Idiomas: no declarados; el soporte multilingue es incierto.
- Cuantizaciones extremas (IQ1, IQ2): degradan la calidad de forma significativa; no recomendadas para tareas que requieran precision.
- Posible componente multimodal omitido (`skip_mmproj`): si el modelo base incluia vision, esta version no la conserva.
- Fecha de creacion futura (2026-12-05): inconsistente con la fecha actual, lo que anade incertidumbre sobre la trazabilidad del repositorio.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Mzansi-Qwen3.5-2B-i1-GGUF
- Modelo base referenciado en la model card: https://huggingface.co/mrDayz/Mzansi-Qwen3.5-2B
