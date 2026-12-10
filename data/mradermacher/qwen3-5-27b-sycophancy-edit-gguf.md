# mradermacher/Qwen3.5-27B-sycophancy-edit-GGUF

## Resumen

Qwen3.5-27B-sycophancy-edit-GGUF es una cuantizacion en formato GGUF del modelo DennisDD/Qwen3.5-27B-sycophancy-edit, realizada por mradermacher, un conocido publicador de cuantizaciones para llama.cpp. El modelo base es una edicion de pesos (weight editing) sobre Qwen3.5-27B orientada a reducir el comportamiento adulador (sycophancy), es decir, la tendencia del modelo a dar la razon al usuario en lugar de mantener una respuesta correcta. La edicion se enmarca en las tecnicas de abliteration y heretic, que eliminan o atenuan direcciones de activacion asociadas a comportamientos no deseados.

El modelo cuenta con 26.895.998.464 parametros (aproximadamente 26,9 mil millones) y se distribuye bajo licencia Apache 2.0. Esta version GGUF incluye cuantizaciones estaticas desde Q2_K hasta Q8_0, ademas de un suplemento multimodal (mmproj) que sugiere capacidades de vision heredadas del modelo base. El repositorio ocupa 136,2 GB en total.

Es relevante para desarrolladores que quieran desplegar localmente un modelo de ~27B con comportamiento menos servil, utilizando llama.cpp u Ollama, sin necesidad de infraestructura de GPU de datacenter. La ausencia de cuantizaciones con imatrix y de datos de benchmarks publicados limita su evaluacion objetiva.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada de Qwen3.5-27B); detalles no disponibles |
| Parametros totales | 26.895.998.464 (~26,9 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, IQ4_XS, x-f16; mmproj Q8_0 y f16 |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

La arquitectura subyacente corresponde a Qwen3.5-27B, un transformer denso de aproximadamente 26,9 mil millones de parametros. Sobre esa base, el autor DennisDD aplico una edicion de pesos orientada a reducir la sycophancy, empleando tecnicas de abliteration y heretic. La abliteration identifica direcciones en el espacio de activaciones asociadas a un comportamiento (en este caso, la adulacion) y las proyecta fuera de los pesos, mientras que heretic es una herramienta que automatiza ese proceso con busqueda de hiperparametros para minimizar el dano colateral en capacidades generales.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO en el modelo base. Tampoco se detalla el proceso exacto de edicion (capas afectadas, magnitud de la proyeccion, metricas de validacion). La cuantizacion GGUF fue realizada por mradermacher con cuantizaciones estaticas; no hay cuantizaciones ponderadas con imatrix disponibles en el momento de la publicacion.

## Capacidades

- Generacion de texto conversacional en ingles.
- Reduccion del sesgo de adulacion respecto al modelo base (objetivo declarado de la edicion).
- Soporte multimodal aparente: el repositorio incluye ficheros mmproj (Q8_0 y f16), lo que indica capacidad de procesamiento de vision heredada del modelo base.
- Compatibilidad con endpoints (tag endpoints_compatible).
- No se documenta soporte explicito de tool calling ni function calling.
- No se documenta soporte de agentes o razonamiento multi-paso.
- Capacidades multilingues limitadas al ingles segun la model card.
- No se confirma modo thinking ni otras capacidades especiales.

## Casos de uso

- Despliegue local en estaciones de trabajo: con la cuantizacion Q4_K_S (15,7 GB) el modelo cabe en GPUs consumer de 24 GB como la RTX 4090, permitiendo inferencia privada sin conexion.
- Evaluacion de tecnicas de abliteration: investigadores pueden comparar el comportamiento del modelo editado frente al Qwen3.5-27B original para medir la eficacia de la reduccion de sycophancy en tareas de debate o correccion de errores del usuario.
- Asistentes de revision tecnica: el modelo puede emplearse para revisar afirmaciones del usuario sin ceder ante premisas incorrectas, un escenario donde la sycophancy es especialmente danina.
- Prototipado de chatbots con llama.cpp u Ollama: la disponibilidad de multiples cuantizaciones (desde Q2_K de 11,2 GB) permite ajustar el equilibrio entre calidad y requisitos de memoria en hardware modesto.
- Investigacion sobre alineacion y sesgos: util como caso de estudio de edicion de pesos y su impacto en la calibracion de respuestas.
- Procesamiento de documentos con componente visual: los ficheros mmproj permiten experimentar con entradas de imagen en pipelines locales, aunque la documentacion al respecto es escasa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada segun cuantizacion: Q2_K ~11,2 GB; Q4_K_S ~15,7 GB; Q8_0 y f16 no disponibles en la tabla proporcionada pero previsiblemente superiores a 27 GB en f16.
- Suplemento multimodal: mmproj-Q8_0 requiere ~0,7 GB adicionales; mmproj-f16 ~1,0 GB.
- GPU recomendadas: RTX 4090 (24 GB) para Q4_K_S con margen; A100 40/80 GB o H100 para cuantizaciones altas o f16.
- Cabe en GPU consumer: si, en modelos con 16 GB o mas para cuantizaciones bajas (Q2_K, Q4_K_S); 24 GB recomendable para Q4_K_M y superiores.
- Opciones de despliegue: llama.cpp, Ollama, y cualquier runtime compatible con GGUF; el tag endpoints_compatible sugiere compatibilidad con endpoints tipo TGI/vLLM aunque no se detalla.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen3.5-27B-sycophancy-edit-GGUF (este) | ~26,9 B | no disponible | Apache 2.0 | GGUF | Edicion anti-sycophancy, cuantizaciones estaticas |
| DennisDD/Qwen3.5-27B-sycophancy-edit | ~26,9 B | no disponible | Apache 2.0 | safetensors | Modelo base sin cuantizar |
| Qwen/Qwen3.5-27B | ~26,9 B | no disponible | Apache 2.0 | safetensors | Modelo original sin edicion de pesos |

No se dispone de datos de rendimiento comparativo entre estas variantes.

## Limitaciones y advertencias

- La edicion de pesos puede degradar capacidades generales (razonamiento, conocimiento) de forma no documentada; no hay benchmarks que lo verifiquen.
- Riesgo de alucinacion inherente a modelos de esta escala; la reduccion de sycophancy no elimina las respuestas incorrectas, solo la tendencia a complacer.
- Idiomas: solo ingles declarado; el rendimiento en castellano no esta garantizado.
- Longitud de contexto no documentada; no asumir la del modelo base sin verificacion.
- Cuantizaciones estaticas sin imatrix: las cuantizaciones de baja calidad (Q2_K) pueden degradar notablemente la calidad; se recomienda Q4_K_S o superior.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base y sus derivados deben verificarse contra la licencia original de Qwen.
- Sin descargas ni likes en el momento de la consulta: no hay validacion comunitaria del comportamiento del modelo.
- El proceso de abliteration puede introducir artefactos o respuestas atipicas en dominios sensibles.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Qwen3.5-27B-sycophancy-edit-GGUF
- Modelo base: https://huggingface.co/DennisDD/Qwen3.5-27B-sycophancy-edit
- Modelo original Qwen3.5-27B: https://huggingface.co/Qwen/Qwen3.5-27B
- Pagina de descargas del cuantizador: https://hf.tst.eu/model#Qwen3.5-27B-sycophancy-edit-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Analisis de cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
