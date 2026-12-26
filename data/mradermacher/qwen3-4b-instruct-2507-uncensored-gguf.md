# mradermacher/Qwen3-4B-Instruct-2507-Uncensored-GGUF

## Resumen

Qwen3-4B-Instruct-2507-Uncensored-GGUF es una coleccion de cuantizaciones GGUF publicadas por mradermacher a partir del modelo hletrd/Qwen3-4B-Instruct-2507-Uncensored, una variante "abliterated" (sin alineamiento de rechazo) del Qwen3-4B-Instruct de la serie 2507 de Alibaba. El modelo base tiene 4.022.468.096 parametros en precision completa y esta orientado a generacion conversacional en ingles con un filtro de seguridad reducido respecto al original.

La relevancia de esta publicacion es practica: mradermacher ofrece 12 ficheros GGUF estaticos que van desde Q2_K (1,8 GB) hasta f16 (8,2 GB), lo que permite ejecutar un modelo de 4.000 millones de parametros en GPU de consumo, CPU o portatiles mediante llama.cpp, Ollama o LM Studio. La ausencia de cuantizaciones ponderadas o imatrix en el momento de la publicacion se indica explicitamente en la model card.

Se trata de un derivado de terceros, no de un modelo oficial de Qwen, con licencia Apache 2.0 heredada del base y etiquetado solo para ingles. Para produccion conviene evaluar de forma independiente el efecto de la eliminacion del alineamiento sobre la fiabilidad y la seguridad de las respuestas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (herencia de Qwen3-4B-Instruct-2507; detalles de capas y atencion no disponibles en la informacion proporcionada) |
| Parametros totales | 4.022.468.096 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | Ingles (etiqueta `en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones estaticas; el modelo base se distribuye en formato transformers/safetensors) |

## Arquitectura y entrenamiento

El modelo es una cuantizacion estatica del checkpoint hletrd/Qwen3-4B-Instruct-2507-Uncensored, que a su vez deriva de Qwen3-4B-Instruct-2507. La arquitectura subyacente es la de un transformer decoder-only de 4,02 mil millones de parametros, sin mezcla de expertos, por lo que todos los parametros participan en cada token generado. El modelo base ha sido modificado mediante tecnicas de "abliteration" para reducir la tendencia a rechazar peticiones, lo que implica una intervencion sobre los pesos orientada a eliminar la direccion de rechazo aprendida durante el alineamiento.

No se dispone en la informacion proporcionada de datos sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF o DPO, ni detalles de innovaciones tecnicas como decodificacion especulativa o atencion lineal. Las cuantizaciones publicadas son estaticas (marcadas como `output_tensor_quantised: 1` en la model card) y no hay cuantizaciones ponderadas/imatrix disponibles por parte de este autor en el momento de la publicacion.

## Capacidades

- Generacion de texto y conversacion multi-turno en ingles, con formato de chat instruido.
- Razonamiento y respuesta a instrucciones generales heredadas de Qwen3-4B-Instruct-2507.
- Generacion de codigo y matematicas basicas a nivel de modelo de 4B (sin datos de benchmarks publicados en la informacion disponible).
- Comportamiento con filtro de seguridad reducido (variante "uncensored"/"abliterated"): tiende a responder a peticiones que el modelo original rechazaria.
- Compatibilidad con endpoints de inferencia (`endpoints_compatible`) y con vLLM segun las etiquetas del repositorio.
- Capacidades de tool calling, agentes, vision o audio: no disponibles en la informacion proporcionada.
- Modo "thinking" con etiquetas think: no disponible en la informacion proporcionada.

## Casos de uso

- Prototipado de chat local en GPU de consumo: con las cuantizaciones Q4_K_S o Q4_K_M (2,5-2,6 GB) el modelo cabe en tarjetas de 4 GB o 6 GB y permite iterar sobre prompts conversacionales sin depender de APIs externas.
- Investigacion sobre alineamiento y seguridad: el modelo sirve como sujeto de estudio para comparar el comportamiento de un checkpoint abliterated frente al Qwen3-4B-Instruct original en tareas de rechazo, sesgo y utilidad.
- Generacion de texto creativo sin restricciones editoriales: autores y guionistas pueden usarlo para borradores de ficcion con tematicas sensibles donde el modelo oficial aplicaria filtros, siempre asumiendo la responsabilidad de revision humana.
- Evaluacion de cuantizaciones: la disponibilidad de 12 niveles (de Q2_K a f16) permite medir el impacto de la cuantizacion en perplejidad y calidad de respuesta con un mismo modelo y hardware.
- Despliegue en entornos con recursos limitados: la version Q2_K (1,8 GB) o Q3_K_S (2,0 GB) es viable en CPU con llama.cpp para tareas de generacion de texto de baja latencia en portatiles sin GPU.
- Integracion en pipelines de prueba de red teaming: al ser un modelo pequeno y autoalojable, se puede usar para generar conjuntos de prompts adversarios o estudiar respuestas a entradas que los modelos alineados rechazan.
- Sustitucion de modelos de 7B-8B en entornos con VRAM escasa: con f16 (8,2 GB) o Q8_0 (4,4 GB) se obtiene una calidad cercana al original en menos memoria que un modelo de 7B en f16.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (pesos + overhead de contexto): aproximadamente 2-3 GB con Q4_K_S/Q4_K_M, 4-5 GB con Q8_0 y 8-9 GB con f16.
- GPU recomendadas: cualquier GPU consumer con 6 GB o mas (RTX 3060, RTX 4060, RTX 4070, RTX 4090) para cuantizaciones Q4-Q8; A100, H100 o L40S para despliegues con vLLM y mayor concurrencia.
- Cabe en consumer GPU: si, en tarjetas de 4 GB o superiores con cuantizaciones Q2_K a Q4_K_M; en 8 GB o mas con Q8_0; f16 requiere 8-10 GB.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, vLLM (etiqueta `vllm` en el repo) y servidores compatibles con GGUF.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| mradermacher/Qwen3-4B-Instruct-2507-Uncensored-GGUF | 4,02 B | No disponible | Apache 2.0 | GGUF (12 cuantizaciones) | Derivado abliterated, solo ingles |
| Qwen3-4B-Instruct-2507 (original) | 4 B | No disponible en la informacion proporcionada | Apache 2.0 | safetensors/GGUF | Modelo oficial con alineamiento completo |
| hletrd/Qwen3-4B-Instruct-2507-Uncensored | 4,02 B | No disponible | Apache 2.0 | transformers | Checkpoint fuente sin cuantizar |
| Otras variantes abliterated de Qwen3-4B | No disponible | No disponible | Apache 2.0 habitual | safetensors/GGUF | No se dispone de datos comparativos en la informacion proporcionada |

## Limitaciones y advertencias

- Riesgo de alucinacion: es un modelo de 4B con cuantizacion, lo que agrava los errores factuales; no debe usarse como fuente de verdad sin verificacion.
- Ausencia de alineamiento de rechazo: la variante uncensored puede producir contenido sensible, ofensivo o danino; requiere politicas de uso y filtros propios en produccion.
- Idioma: etiquetado solo para ingles; el rendimiento en castellano no esta garantizado ni documentado.
- Longitud de contexto: no disponible en la informacion proporcionada, lo que impide planificar tareas de contexto largo sin verificacion previa.
- Calidad de cuantizaciones bajas: Q2_K y Q3_K pueden degradar notablemente la coherencia; la model card recomienda Q4_K_S, Q4_K_M y Q8_0.
- Licencia: Apache 2.0 permite uso comercial, pero la responsabilidad legal por el contenido generado recae en el desplegador; conviene revisar tambien las condiciones del modelo base original de Qwen.
- No es un modelo oficial: es un derivado de terceros sin validacion de Alibaba ni de Qwen, con cero descargas y cero likes en el momento de la ficha, lo que implica ausencia de comunidad de soporte.
- Sin cuantizaciones ponderadas/imatrix publicadas por el autor en el momento de la publicacion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Qwen3-4B-Instruct-2507-Uncensored-GGUF
- Modelo base sin cuantizar: https://huggingface.co/hletrd/Qwen3-4B-Instruct-2507-Uncensored
- Pagina de descargas del autor: https://hf.tst.eu/model#Qwen3-4B-Instruct-2507-Uncensored-GGUF
- Guia de uso de GGUF (referencia de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica comparativa de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre tipos de cuantizacion (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- FAQ y peticiones de cuantizacion del autor: https://huggingface.co/mradermacher/model_requests
- Sitio del autor (nethype GmbH): https://www.nethype.de/
