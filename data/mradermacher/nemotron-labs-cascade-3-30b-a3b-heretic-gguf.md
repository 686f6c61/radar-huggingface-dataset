# mradermacher/Nemotron-Labs-Cascade-3-30B-A3B-Heretic-GGUF

## Resumen

Nemotron-Labs-Cascade-3-30B-A3B-Heretic-GGUF es la version cuantizada en formato GGUF del modelo Nemotron-Labs-Cascade-3-30B-A3B-Heretic, un modelo de lenguaje de tipo mixture-of-experts (MoE) con arquitectura hibrida que combina capas Mamba-2 con mecanismos de atencion. El modelo original procede de la familia Nemotron de NVIDIA y ha sido adaptado por el usuario synthetic0x en una variante "Heretic" (abliterated), es decir, con las capas de rechazo eliminadas mediante tecnicas de abliteracion. Esta version GGUF ha sido generada por mradermacher para facilitar su despliegue en entornos con llama.cpp y herramientas compatibles.

El modelo cuenta con aproximadamente 31.600 millones de parametros totales, de los cuales unos 3.000 millones estan activos por token (de ahi la nomenclatura A3B), lo que reduce el coste computacional en inferencia respecto a un modelo denso del mismo tamano. Esta pensado para tareas de razonamiento, uso de herramientas (tool calling) y generacion conversacional. Su relevancia actual radica en que ofrece una alternativa abierta y cuantizable de un modelo MoE hibrido Mamba-2, con licencia permisiva OpenMDW 1.1, adecuada para despliegues locales en GPU de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts hibrida con Mamba-2 y atencion (familia nemotron_h) |
| Parametros totales | 31.577.940.288 (~31,6B) |
| Parametros activos | ~3B (denominacion A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, IQ4_XS, x-f16 |
| Idiomas soportados | ingles (en) |
| Licencia | openmdw-1.1 (OpenMDW 1.1) |
| Formato de pesos | GGUF (derivado de safetensors del modelo base) |

## Arquitectura y entrenamiento

La arquitectura es de tipo MoE hibrida, etiquetada en el Hub como `nemotron_h` y con componentes Mamba-2. Esto implica que el modelo combina capas de espacio de estado (state space model) de tipo Mamba-2 con capas de atencion, una tendencia habitual en modelos recientes para reducir el coste de atencion en contextos largos manteniendo capacidad de recuperacion de informacion. Al ser MoE, solo una fraccion de los parametros (aproximadamente 3B de los ~31,6B) se activa por token, lo que reduce el FLOPs por token frente a un denso equivalente.

No se dispone en la informacion proporcionada de datos sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO. La variante "Heretic" es una modificacion post-entrenamiento mediante abliteracion, que elimina direcciones de rechazo en los pesos para reducir las negativas del modelo a peticiones que el modelo original rechazaria. El modelo base (`synthetic0x/Nemotron-Labs-Cascade-3-30B-A3B-Heretic`) es a su vez un derivado de la familia Nemotron-Labs-Cascade-3 de NVIDIA. Esta version GGUF ha sido cuantizada por mradermacher con cuantizaciones estaticas (quantize_version 2, output_tensor_quantised 1).

## Capacidades

- Generacion de texto conversacional multi-turno.
- Razonamiento (tag `reasoning`), con soporte para modo de pensamiento segun la model card original.
- Uso de herramientas y function calling (tag `tool-use`).
- Capacidad de agentes y razonamiento multi-paso derivada del soporte de tool use y reasoning.
- Modelo unicamente en ingles segun los metadatos del Hub.
- Variante abliterated: reduce los rechazos del modelo original ante peticiones que este bloquearia.
- No se indica soporte de vision, audio ni multimodalidad en la informacion disponible.

## Casos de uso

- Agentes de codigo y automatizacion de tareas: el modelo soporta tool calling y razonamiento multi-paso, lo que permite integrarlo en pipelines donde deba invocar funciones externas, ejecutar comandos o consultar APIs de forma iterativa.
- Asistentes conversacionales en ingles: con ~31,6B de parametros totales y ~3B activos, puede gestionar conversaciones multi-turno con un coste de inferencia moderado en GPU de consumo cuantizado a Q4_K_M (24,6 GB).
- Razonamiento con modo de pensamiento: util en tareas de analisis, resolucion de problemas y planificacion donde se beneficia de cadenas de razonamiento explicitas.
- Despliegue local en estaciones de trabajo: las cuantizaciones Q4_K_S (22,0 GB) y Q3_K_M (19,9 GB) permiten ejecutar el modelo en GPUs de 24 GB (RTX 3090/4090) con llama.cpp u Ollama.
- Prototipado de investigacion sobre modelos MoE hibridos Mamba-2: permite estudiar el comportamiento de una arquitectura hibrida SSM+atencion en entornos locales sin depender de infraestructura en la nube.
- Evaluacion de tecnicas de abliteracion: la variante Heretic permite comparar el impacto de la eliminacion de direcciones de rechazo sobre calidad, seguridad y utilidad frente al modelo original.
- Generacion de contenido sin filtros restrictivos en entornos controlados: la abliteracion reduce los rechazos, util en aplicaciones de investigacion donde se requiere baja censura, siempre con las cautelas de seguridad oportunas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia segun cuantizacion (tamano del fichero GGUF):
  - Q2_K / Q3_K_S: ~18,0 GB
  - Q3_K_M: ~19,9 GB
  - Q3_K_L: ~20,8 GB
  - Q4_K_S: ~22,0 GB (recomendado, rapido)
  - Q4_K_M: ~24,6 GB (recomendado, rapido)
  - Q6_K: ~33,6 GB (muy buena calidad)
  - Q8_0: ~33,7 GB (mejor calidad)
- GPU recomendadas: para Q4_K_M, una GPU de 24 GB (RTX 3090, RTX 4090, A10G) es suficiente; para Q6_K/Q8_0 se necesita una GPU de 40-48 GB (A100 40GB, A6000, L40S) o repartir capas entre varias GPU.
- Cabe en GPU de consumo: si, en RTX 3090/4090 con cuantizaciones Q4_K_M o inferiores; en GPUs de 16 GB solo con cuantizaciones muy agresivas (Q2_K) y posible descarga parcial a RAM.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui y cualquier runtime compatible con GGUF; el modelo base tambien es compatible con transformers y endpoints compatibles segun los tags del Hub.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. Al ser MoE con ~3B activos, el throughput esperado es superior al de un denso de 30B, pero no se aportan cifras concretas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Nemotron-Labs-Cascade-3-30B-A3B-Heretic-GGUF (este) | ~31,6B totales / ~3B activos | no disponible | openmdw-1.1 | GGUF en HF |
| Nemotron-Labs-Cascade-3-30B-A3B-Heretic (base) | ~31,6B totales / ~3B activos | no disponible | openmdw-1.1 | safetensors en HF |
| Modelos MoE abiertos de ~30B (p. ej. Mixtral 8x7B, Qwen MoE) | ~30-47B totales | variable | variable | variable |

No se dispone en la informacion proporcionada de datos de rendimiento comparativo con alternativas concretas, por lo que la comparativa se limita a parametros y licencia. El modelo base y esta version GGUF comparten arquitectura y licencia; la diferencia principal es el formato de pesos (safetensors frente a GGUF) y que la version GGUF esta cuantizada en multiples niveles.

## Limitaciones y advertencias

- La variante "Heretic" (abliterated) elimina direcciones de rechazo, lo que reduce las salvaguardas del modelo original y aumenta el riesgo de generar contenido inapropiado o danino; debe usarse con cautela en produccion.
- Riesgo de alucinacion propio de los modelos de lenguaje; no se han publicado evaluaciones de fiabilidad en la informacion disponible.
- Soporte unicamente en ingles segun los metadatos; el rendimiento en castellano u otros idiomas no esta garantizado.
- Longitud de contexto no disponible en la informacion proporcionada; debe verificarse antes de usarlo en tareas de contexto largo.
- Licencia OpenMDW 1.1: es una licencia abierta, pero conviene revisar sus terminos exactos antes de uso comercial; la model card enlaza a https://openmdw.ai/license/1-1/.
- Las cuantizaciones de baja calidad (Q2_K, Q3_K_S, Q3_K_M etiquetada como "lower quality") pueden degradar notablemente la calidad de generacion; se recomienda Q4_K_M o superior para produccion.
- No hay cuantizaciones ponderadas/imatrix disponibles en el momento de la publicacion segun la model card; solo cuantizaciones estaticas.
- El modelo tiene 0 descargas y 1 like en el momento de la consulta, lo que indica que es una publicacion muy reciente y sin validacion comunitaria extensa.

## Enlaces

- Hugging Face (esta version GGUF): https://huggingface.co/mradermacher/Nemotron-Labs-Cascade-3-30B-A3B-Heretic-GGUF
- Modelo base: https://huggingface.co/synthetic0x/Nemotron-Labs-Cascade-3-30B-A3B-Heretic
- Pagina de resumen del cuantizador: https://hf.tst.eu/model#Nemotron-Labs-Cascade-3-30B-A3B-Heretic-GGUF
- Licencia OpenMDW 1.1: https://openmdw.ai/license/1-1/
- Guia de uso de GGUF (referencia TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Solicitudes de cuantizacion de mradermacher: https://huggingface.co/mradermacher/model_requests
- Grafica de calidad de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones de Artefact2: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
