# mradermacher/ArchyCore-Msirda-3B-Granite-GGUF

## Resumen

ArchyCore-Msirda-3B-Granite-GGUF es una coleccion de cuantizaciones estaticas en formato GGUF del modelo base ArchyCore-Msirda-3B-Granite, publicado por el usuario medismera en Hugging Face. El repositorio ha sido generado por mradermacher, un perfil ampliamente conocido en la comunidad por producir versiones cuantizadas de modelos open source para su uso con llama.cpp y herramientas compatibles. La model card es extremadamente escueta: se limita a indicar que se trata de "static quants" del modelo original, sin aportar informacion sobre arquitectura, entrenamiento ni capacidades.

El nombre del modelo sugiere una base de la familia Granite de IBM con aproximadamente 3.000 millones de parametros, si bien esta inferencia no esta confirmada en la informacion disponible. No se dispone de datos sobre el proceso de entrenamiento, el dataset utilizado, la licencia ni los idiomas soportados. El repositorio registra cero descargas y cero likes en el momento de la consulta, lo que indica que se trata de una publicacion reciente y sin traccion comunitaria.

La relevancia de esta ficha es limitada y debe interpretarse como una referencia tecnica del empaquetado GGUF mas que del modelo en si. Para evaluar el modelo subyacente es imprescindible acudir al repositorio original de medismera, ya que toda la informacion sustantiva (arquitectura, contexto, licencia) queda fuera del alcance de los datos proporcionados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (presumiblemente transformer, no confirmado) |
| Parametros totales | no disponible (el nombre sugiere ~3B, no confirmado) |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | x-f16, Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, IQ4_XS |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizaciones estaticas) |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura del modelo base ArchyCore-Msirda-3B-Granite en los datos proporcionados. El nombre sugiere una posible relacion con la familia Granite de IBM, habitualmente construida sobre transformers decoder-only, pero esta afirmacion no puede confirmarse con la informacion disponible. Tampoco se documentan el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de alineacion como RLHF o DPO.

Respecto al proceso de cuantizacion, la model card incluye metadatos que indican `quantize_version: 2`, `output_tensor_quantised: 1` y `convert_type: hf`, lo que sugiere que la conversion se realizo a partir de pesos en formato Hugging Face mediante la herramienta de cuantizacion de llama.cpp (probablemente `llama-quantize`). Se ofrecen tanto cuantizaciones K-quant clasicas como una variante IQ4_XS (importancia-matrix quantization), orientada a preservar calidad con menor huella de memoria. No se documenta ninguna innovacion arquitectonica adicional.

## Capacidades

- Generacion de texto: presumiblemente soportada al tratarse de un modelo de lenguaje, aunque no se detalla en la informacion disponible.
- Razonamiento y matematicas: no disponible.
- Generacion de codigo: no disponible.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Capacidades especiales (modo thinking, vision, audio): no disponible.

## Casos de uso

- Despliegue en CPU o GPU de gama baja: las cuantizaciones Q4_K_M y Q5_K_M permiten ejecutar un modelo de ~3B parametros en equipos con 4-8 GB de RAM o VRAM, lo que facilita prototipado local sin infraestructura dedicada.
- Experimentacion con llama.cpp y Ollama: al estar en formato GGUF, el modelo puede cargarse directamente en estas herramientas para pruebas de inferencia y comparativas de velocidad entre cuantizaciones.
- Evaluacion de la calidad del modelo base: las distintas variantes (desde Q2_K hasta Q8_0) permiten medir la degradacion de calidad segun la cuantizacion, util para decidir el compromiso optimo en produccion.
- Integracion en aplicaciones de escritorio o edge: el tamano reducido del archivo GGUF (estimado en 1-3 GB segun cuantizacion) lo hace apto para asistentes locales en portatiles o dispositivos con recursos limitados.
- Fine-tuning ligero o LoRA sobre el modelo base: aunque el repositorio solo contiene GGUF, sirve como referencia para comparar el comportamiento del modelo original antes de aplicar adaptadores.
- Benchmarking interno de latencia y throughput: util para medir el rendimiento de llama.cpp en distintas configuraciones de hardware con un modelo de ~3B parametros.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (orientativa, asumiendo ~3B parametros): Q2_K ~1,5 GB; Q3_K_M ~1,8 GB; Q4_K_M ~2,2 GB; Q5_K_M ~2,5 GB; Q6_K ~2,8 GB; Q8_0 ~3,5 GB; x-f16 ~6,5 GB. Estas cifras son estimaciones basadas en el tamano nominal y no estan confirmadas en la model card.
- GPU recomendadas: no disponible en la informacion proporcionada; por tamano, cualquier GPU con 4 GB o mas de VRAM (GTX 1650, RTX 3050, RTX 4060) deberia poder ejecutar las cuantizaciones Q4 y Q5.
- Cabe en GPU consumer: presumiblemente si, en la mayoria de tarjetas modernas con 6-8 GB de VRAM, aunque no confirmado.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui y cualquier runtime compatible con GGUF. vLLM y TGI no soportan GGUF de forma nativa en todas sus versiones.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. No se dispone de informacion sobre el modelo base ni sobre alternativas comparables en la informacion proporcionada.

## Limitaciones y advertencias

- La model card no documenta licencia, por lo que no puede determinarse si el uso comercial esta permitido; es imprescindible consultar el repositorio original de medismera.
- No se especifican los idiomas soportados ni el contexto maximo, lo que impide garantizar un comportamiento adecuado en castellano o en tareas de contexto largo.
- Al ser cuantizaciones estaticas, las variantes de menor precision (Q2_K, Q3_K_S) pueden degradar notablemente la calidad respecto al modelo original en tareas de razonamiento o codigo.
- No hay informacion sobre sesgos, alineacion o seguridad del modelo base.
- El repositorio registra cero descargas y cero likes, lo que sugiere ausencia de validacion comunitaria; conviene tratar el modelo con cautela en entornos de produccion.
- Riesgo de alucinacion: no evaluado en la informacion disponible.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/ArchyCore-Msirda-3B-Granite-GGUF
- Modelo base referenciado: https://huggingface.co/medismera/ArchyCore-Msirda-3B-Granite
- Perfil del autor de las cuantizaciones: https://huggingface.co/mradermacher
