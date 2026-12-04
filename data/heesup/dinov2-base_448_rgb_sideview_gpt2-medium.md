# heesup/dinov2-base_448_RGB_Sideview_gpt2-medium

## Resumen

Image2PlantArchitecture es un modelo vision-encoder-decoder especializado en reconstruir la arquitectura organo-nivel de plantas de caupi (cowpea, *Vigna unguiculata*) a partir de imagenes RGB multi-vista. Lo desarrolla un equipo academico (Yun, Uyehara, Droutsas, Ranario, Diepenbrock, Bailey y Earles) y se publica junto al articulo "A vision language model for generating XML-based organ-level plant architecture representations of cowpea from simulated images" en *Frontiers in Artificial Intelligence* (2026). El modelo combina un codificador visual DINOv2-Base congelado con un decodificador de texto GPT-2-Medium con atencion cruzada, y genera directamente una representacion XML recursiva que describe tallos, hojas, flores y vainas con sus coordenadas y atributos.

El problema que resuelve es el cuello de botella del fenotipado 3D de plantas: en lugar de requerir escaneos LiDAR o fotogrametria multi-camara costosa, el modelo infiere la estructura organica completa a partir de cuatro vistas RGB (una cenital y tres laterales) a resolucion 448x448. Es relevante para fitomejoramiento de alto rendimiento y para pipelines de simulacion de cultivos (por ejemplo, acoplados a HELIOS, el framework de simulacion de dosel vegetal citado en los tags), donde la geometria explicita de cada organo alimenta modelos de interceptacion de luz y fotosintesis.

El checkpoint publicado (499.111.168 parametros, ~2 GB en safetensors) es el de mejor rendimiento de los evaluados en el articulo, con BLEU-4 del 94,00 % y un MAPE de area foliar del 3,2 % sobre 4.000 muestras de test. La licencia es MIT, lo que facilita su reutilizacion en investigacion y en productos comerciales de agricultura de precision.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-encoder-decoder (DINOv2-Base ViT-B congelado + GPT-2-Medium con atencion cruzada) |
| Parametros totales | 499.111.168 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible de forma explicita; la generacion usa `max_length=4096*2` en el ejemplo de la model card |
| Tipos de cuantizacion | no disponible (el ejemplo usa `torch.float16`) |
| Idiomas soportados | no disponible (la salida es XML estructurado, no lenguaje natural) |
| Licencia | MIT |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo sigue un esquema encoder-decoder clasico adaptado a vision-lenguaje. El codificador es `facebook/dinov2-base`, un Vision Transformer de 86 M de parametros que se mantiene congelado durante todo el entrenamiento; procesa imagenes a 448x448 en configuracion multi-vista (vista cenital mas tres vistas laterales). El decodificador es `gpt2-medium` (355 M de parametros) al que se le anaden capas de atencion cruzada sobre las representaciones visuales, de modo que cada token XML generado puede condicionarse sobre las caracteristicas de las cuatro vistas. El total de 499 M de parametros corresponde a la suma de ambos componentes mas las capas de proyeccion y atencion cruzada.

El entrenamiento se realiza sobre el dataset `heesup/Cowpea-Architecture-XML`, con parcelas de entrenamiento `0000`-`7999`, validacion `8000`-`8999` y test `9000`-`9099` (semilla 42). Los datos son imagenes simuladas emparejadas con representaciones XML organo-nivel. La innovacion principal no esta en la arquitectura (que es un patron estandar de captioning) sino en la tokenizacion: el XML se convierte en una secuencia de tokens numericos (`token2vec` / `vec2xml`) que el modelo aprende a generar autoregresivamente, incluyendo la topologia recursiva de la planta. No se documenta en la informacion disponible el uso de RLHF, DPO ni el volumen exacto de tokens de entrenamiento.

## Capacidades

- Generacion de XML estructurado que describe la arquitectura organo-nivel de una planta de caupi: tallos, hojas, flores y vainas con atributos geometricos y topologicos.
- Reconstruccion 3D implicita a partir de cuatro vistas RGB (una cenital y tres laterales) a 448x448.
- Estimacion de area foliar y conteo de hojas con alta fidelidad (MAPE del 3,2 % y 4,1 % respectivamente en test).
- Generacion autoregresiva condicionada por un prefijo (`decoder_input_ids`) que aporta informacion de la planta, lo que permite controlar parcialmente la salida.
- Conversion de la salida tokenizada a XML recursivo y a XML enlazado mediante utilidades del repositorio (`recursive_to_linked`, `pretty_print_xml`).
- No soporta tool calling, function calling, agentes multi-paso ni modo thinking.
- No es un modelo multilingue ni de proposito general: su dominio es exclusivamente morfologia vegetal de caupi.

## Casos de uso

- Fenotipado de alto rendimiento en fitomejoramiento: capturar cuatro fotografias por planta en campo o invernadero y obtener la estructura organica completa en XML para medir area foliar, numero de hojas y arquitectura de ramificacion sin escaneo 3D manual.
- Simulacion de dosel acoplada a HELIOS: la salida XML organo-nivel alimenta directamente el simulador de interceptacion de luz y fotosintesis, sustituyendo la reconstruccion manual de geometria por inferencia desde imagenes.
- Modelos de cultivo basados en procesos: la geometria explicita por organo permite parametrizar modelos funcionales-estructurales de planta (FSPM) con datos de campo a escala de parcela.
- Deteccion temprana de estres hidrico o nutricional: comparar la arquitectura inferida frente a una linea base genetica para cuantificar cambios morfologicos (reduccion de area foliar, alteracion de angulos) asociados a estres.
- Estimacion de biomasa aerea: derivar area foliar total por planta desde el XML y correlacionarla con biomasa medida destructivamente, reduciendo el numero de muestras destructivas necesarias.
- Seleccion varietal asistida: procesar lotes de imagenes de lineas de caupi y clasificar genotipos por rasgos arquitectonicos cuantitativos (por ejemplo, distribucion vertical de hojas) para priorizar cruces.
- Docencia e investigacion en vision por computador aplicada a agricultura: el par encoder congelado + decoder con atencion cruzada sirve como referencia reproducible para tareas de captioning estructurado en dominios cientificos.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre 4.000 muestras de test (parcelas `9000`-`9099`):

| Metrica | Resultado |
|---|---|
| BLEU-4 | 94,00 % |
| ROUGE-L | 0,5182 |
| MAPE area foliar | 3,2 % |
| MAPE conteo de hojas | 4,1 % |

No se han publicado en la informacion disponible resultados comparativos con otros modelos en MMLU, HumanEval, GSM8K ni benchmarks de proposito general, ya que el modelo no esta disenado para esas tareas.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: aproximadamente 1,0-1,5 GB para los pesos (499 M de parametros) mas el coste de activaciones de las cuatro imagenes a 448x448; en la practica cabe holgadamente en 4-6 GB.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060 12 GB, RTX 4060 Ti, RTX 4090) es suficiente; en el extremo profesional, A100 o H100 no aportan ventaja significativa por el tamano reducido del modelo.
- Cabe en GPU consumer: si, incluso en tarjetas de 8 GB.
- Opciones de despliegue: `transformers` con la clase `PlantArchitectureModel` del repositorio GitHub (no es un `AutoModelForVision2Seq` estandar). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, y la naturaleza vision-encoder-decoder con tokenizador XML personalizado hace poco probable un despliegue directo en esos motores sin adaptacion.
- Latencia y throughput: no disponibles en la informacion proporcionada. La generacion usa `max_length=4096*2`, lo que sugiere secuencias de salida largas y, por tanto, latencia dominada por el decodificador autoregresivo.

## Comparativa con modelos similares

No se dispone en la informacion proporcionada de modelos comparables directos (misma tarea de reconstruccion de arquitectura vegetal desde imagenes). Como referencia cualitativa de la categoria vision-encoder-decoder:

| Modelo | Parametros | Contexto | Tarea | Licencia |
|---|---|---|---|---|
| Este modelo (DINOv2-Base + GPT-2-Medium) | 499 M | no disponible | XML de arquitectura de caupi | MIT |
| BLIP-2 (variantes) | 188 M - 12 B | 512 tokens tipico | Captioning general de imagenes | BSD-3 / MIT segun variante |
| GIT-base | 177 M | 512 tokens | Captioning y VQA general | MIT |
| Donut-base | 200 M | 2048 tokens | Comprension de documentos (OCR estructurado) | MIT |

La comparacion cuantitativa de rendimiento no esta disponible porque los benchmarks de este modelo (BLEU-4 sobre XML de plantas) no son directamente trasladables a los de captioning general.

## Limitaciones y advertencias

- Dominio muy restringido: solo caupi y solo con el esquema XML del dataset `Cowpea-Architecture-XML`; no generaliza a otras especies ni a otros formatos de salida sin reentrenamiento.
- Entrenado con imagenes simuladas: el salto a fotografias reales de campo (iluminacion variable, oclusion, ruido de fondo) no esta validado en la informacion disponible y es un riesgo conocido en este tipo de pipelines.
- Requiere exactamente la configuracion multi-vista (cenital mas tres laterales) y resolucion 448x448; desviaciones en el numero o angulo de vistas degradaran la salida sin aviso.
- Riesgo de alucinacion estructural: al ser un decoder autoregresivo, puede generar organos o atributos plausibles pero inexistentes, especialmente en plantas con morfologia atipica o fuera de la distribucion de entrenamiento.
- El tokenizador XML y la clase de modelo son personalizados: no funciona con `AutoModel` de transformers ni con herramientas de serializacion estandar, lo que complica el despliegue en produccion.
- Sin soporte multilingue ni de lenguaje natural: no debe usarse para tareas de texto general.
- Licencia MIT: permite uso comercial sin restricciones, pero el articulo y el dataset asociados pueden tener terminos propios que conviene revisar.
- El checkpoint usa `torch.float16` en el ejemplo; no se documenta comportamiento en cuantizaciones de 8 o 4 bits, por lo que la calidad en esos regimenes es desconocida.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/heesup/dinov2-base_448_RGB_Sideview_gpt2-medium
- Dataset: https://huggingface.co/datasets/heesup/Cowpea-Architecture-XML
- Articulo en Frontiers in Artificial Intelligence: https://www.frontiersin.org/journals/artificial-intelligence/articles/10.3389/frai.2026.1844338/full
- DOI: https://doi.org/10.3389/frai.2026.1844338
- arXiv: https://arxiv.org/abs/2603.22622
- Codigo en GitHub: https://github.com/GEMINI-Breeding/Image2PlantArchitecture
- Codificador base DINOv2: https://huggingface.co/facebook/dinov2-base
- Decodificador base GPT-2-Medium: https://huggingface.co/openai-community/gpt2-medium
