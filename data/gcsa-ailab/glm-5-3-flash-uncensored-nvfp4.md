# GCSA-AiLab/GLM-5.3-Flash-Uncensored-NVFP4

## Resumen

GLM-5.3-Flash-Uncensored-NVFP4 es una variante cuantizada en NVFP4 del modelo GLM-5.3-Flash de Z.ai, publicada por GCSA-AiLab. Se trata de un modelo multimodal de tipo image-text-to-text (texto, imagenes y video como entrada; texto como salida) que conserva la arquitectura original de 320.000 millones de parametros totales con 18.000 millones activos por token, propia de un transformer con mezcla de expertos (MoE). La modificacion principal respecto al modelo base es la fusion de un LoRA V2 orientado a "abliteration", es decir, a reducir los rechazos del modelo ante peticiones sensibles, junto con una cuantizacion NVFP4 compatible con compressed-tensors.

El modelo resuelve tareas de razonamiento multimodal, generacion de codigo y planificacion de llamadas a herramientas sobre entradas de texto, imagen y video, con una ventana de contexto de hasta 1.048.576 tokens en la configuracion original. Su relevancia actual radica en que permite desplegar un modelo MoE de gran tamano en formatos de 4 bits (NVFP4) con un peso en disco de 170,16 GiB, mucho menor que el de la version sin cuantizar, a cambio de requisitos de runtime especificos.

Es importante senalar que este repositorio es una adaptacion de terceros (GCSA-AiLab) sobre el modelo oficial zai-org/GLM-5.3-Flash, con licencia MIT declarada, y que la evaluacion publicada corresponde a una version NVFP4 con el LoRA V2 cargado por separado, no al modelo fusionado que aqui se distribuye.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE); 45 capas; cada capa MoE usa 8 de 288 expertos enrutados mas 1 experto compartido |
| Parametros totales | 320B (según especificaciones upstream) |
| Parametros activos | 18B por token |
| Longitud de contexto | Hasta 1.048.576 tokens en la configuracion original |
| Tipos de cuantizacion | NVFP4 (compressed-tensors), 8-bit segun tags; el modelo base admite otras cuantizaciones no detalladas |
| Idiomas soportados | No disponible (la model card incluye documentacion en ingles, chino simplificado y tradicional, japones, coreano, frances y portugues, pero no declara lista de idiomas soportados) |
| Licencia | MIT |
| Formato de pesos | Safetensors (repo de 182,7 GB; archivos de modelo de 170,162 GiB) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura GLM-5 de Z.ai, un transformer con mezcla de expertos de 45 capas y 320B de parametros totales, de los que 18B se activan por token mediante el enrutamiento de 8 expertos de un total de 288 por capa, mas un experto compartido. Incorpora atencion dispersa (sparse attention) y atencion lineal (linear attention) para reducir el coste computacional en entradas largas, lo que permite sostener la ventana de contexto de hasta 1.048.576 tokens. El preentrenamiento se realizo de forma nativa multimodal con aproximadamente 30 billones de tokens multimodales, y el modelo expone tres niveles de esfuerzo de razonamiento.

Sobre el modelo base, GCSA-AiLab aplico un LoRA V2 de "abliteration" que se fusiono en los pesos (lora-merged, lora-v2) y posteriormente cuantizo el resultado a NVFP4 con compressed-tensors. La model card indica que el modelo fusionado no fue evaluado: las metricas publicadas corresponden a la version NVFP4 con el LoRA V2 cargado por separado. No se detalla la composicion exacta del dataset de ajuste ni si hubo RLHF o DPO en el modelo original.

## Capacidades

- Generacion de texto y razonamiento multimodal: interpreta texto, imagenes y video para producir respuestas en texto.
- Generacion de codigo y depuracion: capaz de analizar codigo y registros de fallos, proponer correcciones y escribir tests que reproduzcan errores.
- Planificacion de llamadas a herramientas: disena secuencias de tool calls para aplicaciones.
- Modos de razonamiento con tres niveles de esfuerzo configurables.
- Ventana de contexto muy amplia (hasta 1.048.576 tokens en la configuracion original), adecuada para documentos y conversaciones extensas.
- Reduccion de rechazos: la model card reporta una tasa de rechazo del 1,67% en 180 prompts StrongREJECT y un 5% de rechazos completos (14% parciales) en 100 prompts SimpleSafetyTests, medidos sobre la version NVFP4 con LoRA V2 separado.
- Soporte multilingue: no disponible como lista formal; la documentacion del repositorio se publica en siete idiomas.
- Nota: la model card advierte que los archivos GGUF no incluyen proyector de vision y deben usarse solo para texto; el repositorio NVFP4 no detalla si conserva el proyector de vision.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto muy largo gracias a su ventana de hasta 1.048.576 tokens, manteniendo el hilo de la conversacion y el historial de incidencias sin truncar.
- Generacion de codigo en produccion: soporta tool calling y puede integrarse en pipelines de CI/CD para analizar fallos, proponer parches y generar tests de regresion a partir de logs y codigo fuente.
- Analisis de documentacion tecnica multimodal: al aceptar imagenes y video ademas de texto, sirve para extraer informacion de diagramas, capturas de pantalla o grabaciones de incidencias y convertirla en texto estructurado.
- Asistentes de agentes multi-paso: su capacidad de planificar secuencias de tool calls y su modo de razonamiento configurable lo hacen adecuado para orquestar agentes que encadenan busquedas, llamadas a API y sintesis de resultados.
- Revision de codigo y trazabilidad de bugs: el ejemplo de la model card muestra el caso de rastrear una doble deduccion de stock a partir de un manejador de pedidos y un log de fallos, proponer el arreglo minimo y escribir el test que reproduce el bug.
- Investigacion sobre seguridad y alineacion: las tasas de rechazo reducidas y la divergencia KL media de 0,011077 frente al modelo base lo convierten en una referencia para estudiar el efecto de la abliteracion sobre el comportamiento del modelo.
- Procesamiento de video para extraccion de informacion: la entrada de video permite resumir o etiquetar contenido audiovisual en aplicaciones de monitorizacion o analisis de medios.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo incluye evaluaciones de rechazo (StrongREJECT y SimpleSafetyTests) y una medida de divergencia KL media de 0,011077 entre el modelo base y el adaptado en 100 prompts benignos; no hay datos de MMLU, HumanEval, GSM8K ni similares.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. El repositorio ocupa 182,7 GB en disco y los archivos de modelo 170,162 GiB; con cuantizacion NVFP4 el peso en memoria es del orden de decenas de GB, pero el consumo real depende del runtime y de la longitud de contexto, como advierte la model card.
- GPU recomendadas: no disponible en la informacion proporcionada. NVFP4 y compressed-tensors requieren runtimes y hardware compatibles; la model card solo indica que hay que elegir un runtime que soporte `glm5_next` y NVFP4.
- Cabe en GPU de consumo: no disponible; con 320B de parametros totales y 170 GiB de pesos no es esperable que quepa en una GPU de consumo individual, pero no hay datos confirmados en la informacion.
- Opciones de despliegue: transformers (libreria declarada), con runtime compatible con `glm5_next` y NVFP4 (compressed-tensors). La model card menciona archivos GGUF en el contexto de una variante sin proyector de vision, pero el repositorio NVFP4 no detalla soporte para llama.cpp, Ollama, vLLM o TGI.
- Latencia y throughput: no disponibles.
- Nota de carga: descargar la carpeta con `config.json` manteniendo la estructura de archivos; LoRA V2 ya esta fusionado, no debe cargarse el adaptador una segunda vez.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GLM-5.3-Flash-Uncensored-NVFP4 (este) | 320B totales / 18B activos | Hasta 1.048.576 tokens (config. original) | NVFP4, safetensors | MIT | Hugging Face (GCSA-AiLab) |
| GLM-5.3-Flash (zai-org, base) | 320B totales / 18B activos | Hasta 1.048.576 tokens | Safetensors sin cuantizar | No disponible en la informacion | Hugging Face (zai-org) |
| GLM-5.3-Flash-Abliterated-LoRA (GCSA-AiLab) | 320B totales / 18B activos (adaptador LoRA) | Hasta 1.048.576 tokens (heredado del base) | LoRA V2 | No disponible en la informacion | Hugging Face (GCSA-AiLab) |

No se dispone de datos de rendimiento comparativo entre estas variantes ni de modelos de otros fabricantes en la informacion proporcionada.

## Limitaciones y advertencias

- La evaluacion publicada corresponde a la version NVFP4 con el LoRA V2 cargado por separado; el modelo fusionado que se distribuye no fue evaluado, y las variantes cuantizadas pueden diferir.
- Las tasas de rechazo reducidas implican un menor filtrado de contenido sensible; el modelo puede generar respuestas que otros modelos rechazarian, lo que exige controles adicionales en produccion.
- La divergencia KL media de 0,011077 frente al modelo base indica cambios en la distribucion de salida, aunque no se cuantifica su impacto en tareas concretas.
- Las tasas de rechazo no miden la exactitud ni la completitud de las respuestas.
- La model card advierte que los archivos GGUF de la variante asociada no incluyen proyector de vision y solo deben usarse para texto; no se confirma si el repositorio NVFP4 conserva la capacidad de vision.
- El modelo requiere un runtime especifico compatible con `glm5_next` y NVFP4 (compressed-tensors); no hay garantia de funcionamiento en runtimes genericos.
- No se declara lista de idiomas soportados, por lo que el rendimiento multilingue no esta verificado.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin historial de uso comunitario.
- El recuento de parametros no esta verificado y no debe usarse para inferir tamano de pesos ni VRAM.
- La licencia MIT se declara en el repositorio, pero no se detallan restricciones adicionales del modelo base zai-org/GLM-5.3-Flash.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/GCSA-AiLab/GLM-5.3-Flash-Uncensored-NVFP4
- Modelo base oficial: https://huggingface.co/zai-org/GLM-5.3-Flash
- Configuracion oficial: https://huggingface.co/zai-org/GLM-5.3-Flash/blob/main/config.json
- Documentacion de Z.ai: https://docs.z.ai/guides/vlm/glm-5.3-flash
- Repositorio del LoRA abliterado: https://huggingface.co/GCSA-AiLab/GLM-5.3-Flash-Abliterated-LoRA
- Evaluaciones tecnicas del LoRA: https://huggingface.co/GCSA-AiLab/GLM-5.3-Flash-Abliterated-LoRA/blob/main/docs/technical-en.md#evaluation
- Archivo de origen (NVFP4): https://huggingface.co/GCSA-AiLab/GLM-5.3-Flash-Uncensored-Archive/tree/0ae31ff72d79dc555fa87f4a71563278e464acfd/NVFP4
- Licencia: https://huggingface.co/GCSA-AiLab/GLM-5.3-Flash-Uncensored-NVFP4/blob/main/LICENSE
- Documentacion en ingles: https://huggingface.co/GCSA-AiLab/GLM-5.3-Flash-Uncensored-NVFP4/blob/main/docs/en.md
