# BH-Language-AI/lumi-vl-8b-cua

## Resumen

LUMI-VL-8B-CUA es un adaptador LoRA de tipo vision-language especializado en GUI grounding para aplicaciones de escritorio, es decir, localizar un elemento de interfaz solicitado en una captura de pantalla y devolver sus coordenadas normalizadas en el rango 0-1000. Lo desarrolla BH-Language-AI sobre el modelo base Qwen/Qwen3.5-9B (Apache-2.0), y se distribuye como adapter PEFT en safetensors, con un tamano de repositorio de 0,5 GB. Su proposito es servir como componente de percepcion en agentes de computer use que operan sobre Windows y otras aplicaciones de escritorio.

El modelo se entrena en dos etapas sobre 4.165 capturas de escritorio propias (aplicaciones Windows, 1280x720, entrada de 2 MP) y produce una respuesta JSON con formato de accion de tipo tap. La relevancia actual del proyecto radica en su enfoque metodologico: el autor publica de forma explicita el estado de cada cifra (medida, reportada en card o retirada) y mantiene un benchmark verificable con predicciones por item y scorer publico, lo que permite auditar los resultados en lugar de aceptarlos de forma acritica.

Segun la model card, el modelo alcanza un 65,8 % de precision single-shot en el shard de desarrollo de ScreenSpot-Pro (593 items) y hasta un 70,8 % con una cascada de zoom en inferencia (50 % y luego 25 %). El propio autor advierte que la mayor parte de la mejora procede del zoom en tiempo de inferencia (+5,0 pp) y no del entrenamiento adicional (+0,6 pp sobre los pesos), y que el resultado global verificable de su linea de computer use corresponde a una cascada de tres modelos, no a este adaptador de forma aislada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer vision-language (base Qwen3.5-9B) con adaptador LoRA sobre atencion y MLP |
| Parametros totales | 9B en el modelo base; el adaptador LoRA no declara recuento propio |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (entrenamiento e inferencia en bf16) |
| Idiomas soportados | bs, hr, sr, en |
| Licencia | Apache-2.0 (base y adaptador) |
| Formato de pesos | safetensors (adapter PEFT, libreria peft) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen/Qwen3.5-9B, un modelo vision-language de 9B parametros, mediante LoRA con rango 64 y alpha 128 sobre las capas de atencion y MLP, en precision bf16. El entrenamiento de Stage-2 se ejecuto en LUMI-G (8x MI250X) sobre 4.165 capturas de escritorio propias de aplicaciones Windows a 1280x720, con entrada de 2 MP. El formato de respuesta objetivo es `{"tool":"tap","args":{"x":<0-1000>,"y":<0-1000>}}`, con coordenadas normalizadas. El modelo se entreno sin modo de razonamiento, por lo que la model card exige `enable_thinking=False` en la plantilla de chat; no se mencionan fases de RLHF ni DPO.

La innovacion practica del proyecto no esta en el entrenamiento sino en la estrategia de inferencia: una cascada de zoom que recorta el 50 % de la imagen alrededor de la primera prediccion, repite la inferencia y desplaza las coordenadas de vuelta, y opcionalmente aplica un segundo recorte del 25 %. El script `zoom_cascade.py` del repositorio implementa este procedimiento con transformers y peft. La model card documenta tambien resultados negativos relevantes: anadir 13,2M pares GUI web (Aria-UI) degrada el resultado a 61,9 % (-7 pp), y 408k pares profesionales de escritorio (GroundCUA) no aportan ganancia sobre Stage-2 (67,5 %).

## Capacidades

- GUI grounding en aplicaciones de escritorio: localiza el elemento solicitado en una captura y devuelve coordenadas normalizadas 0-1000 listas para una accion de tap.
- Salida estructurada en JSON con esquema fijo de tool calling (`tool` y `args`), adecuada para integracion directa en pipelines de agentes.
- Procesamiento de imagen a resolucion nativa mediante `max_pixels = 1e8`, sin reescalado, segun el protocolo de evaluacion.
- Comprension de instrucciones en bosnio, croata, serbio e ingles.
- Inferencia determinista con decodificacion greedy y `max_new_tokens=32`, lo que reduce la latencia por paso.
- No dispone de modo de razonamiento: el modo thinking debe desactivarse obligatoriamente.
- No se documentan capacidades de audio, video ni generacion de texto libre fuera del formato de grounding.

## Casos de uso

- Automatizacion de tareas de escritorio: un agente recibe una captura de una aplicacion Windows y una instruccion como "pulsa Guardar"; el modelo devuelve la coordenada del boton y el orquestador ejecuta el clic. Es adecuado porque su entrenamiento se hizo precisamente sobre capturas de escritorio a 1280x720.
- Testing de interfaces graficas: en pipelines de QA automatizado, el modelo localiza controles por descripcion textual para verificar que existen y son accesibles en cada build, sin depender de selectores DOM ni de coordenadas fijas.
- RPA asistida por lenguaje natural: sustituye scripts de coordenadas fragiles por un paso de grounding que se recalcula en cada ejecucion, con la cascada de zoom para mejorar la precision en elementos pequenos.
- Agentes de computer use multi-paso: integrado como modulo de percepcion dentro de un bucle de planificacion, donde cada paso del agente consulta al modelo la ubicacion del siguiente control a accionar.
- Soporte a usuarios en remoto: dado un pantallazo de una aplicacion, el sistema puede senalar al usuario donde esta el control que necesita, usando la salida de coordenadas para dibujar una marca sobre la imagen.
- Investigacion en grounding visual: como punto de comparacion reproducible en experimentos de ScreenSpot-Pro, gracias a que el autor publica el protocolo exacto (punto dentro del bbox sin tolerancia, resolucion nativa, greedy) y un scorer publico.
- Preprocesado para modelos mayores: usar este adaptador como primera etapa de una cascada de tres modelos, tal como describe el autor en el repositorio de la cascada, para acotar la region de interes antes de consultar un modelo de mayor capacidad.

## Benchmarks y rendimiento

Resultados reportados en la model card sobre ScreenSpot-Pro con protocolo oficial, shard de desarrollo de 593 items (de 4.743 anotaciones, 1.581 imagenes y 26 aplicaciones):

| Modo | Precision | Texto | Icono |
|---|---|---|---|
| Single-shot | 65,8 % | 75,7 % | 50,2 % |
| + zoom (recorte 35 %) | 69,5 % | 79,6 % | 53,7 % |
| + zoom (recorte 50 %) | 69,8 % | 80,4 % | 53,2 % |
| + cascada de zoom (50 % y 25 %) | 70,8 % | 81,8 % | 53,7 % |

Comparaciones citadas en la misma card sobre los mismos items:

| Modelo | Precision |
|---|---|
| Qwen/Qwen3.5-9B stock (proveedor) | 65,2 % |
| LUMI-VL-8B-CUA Stage-2 (single-shot) | 65,8 % |
| Qwen3.5-27B zero-shot | 64,3 % |
| Indeed-UI-32B | 61,8 % |
| Qwen3.5-122B-A10B con LoRA, mismos datos | 41 % |

Advertencias del autor: la cifra de 64,5 % citada en una version anterior de la card no tiene predicciones publicadas y queda marcada como reportada en card; el resultado global verificable de la linea (cascada de tres modelos, 1.355/1.581 = 85,71 %) corresponde a otro repositorio, no a este adaptador. Los numeros de esta ficha se midieron en el shard de 593 items, no en el conjunto completo de 4.743.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el modelo base es de 9B parametros y la carga en bf16 requiere aproximadamente 18 GB solo para pesos, mas el adaptador LoRA y las activaciones de imagen a resolucion nativa, que anaden consumo adicional no cuantificado en la informacion disponible.
- GPU recomendadas: el autor entreno en 8x AMD MI250X (LUMI-G); para inferencia se cita `device_map={"": 0}` en una sola GPU CUDA, sin especificar modelo.
- GPU de consumo: no se confirma que quepa en GPU de consumo; una RTX 4090 de 24 GB queda al limite por los pesos en bf16 y el procesamiento de imagen a resolucion nativa, y no hay datos publicados de ejecucion en cuantizacion de 4 u 8 bits.
- Despliegue: transformers con peft (procedimiento documentado en la card); no se mencionan vLLM, llama.cpp, Ollama ni TGI, y la condicion de adaptador PEFT complica el despliegue en servidores de inferencia que esperan pesos completos.
- Latencia y throughput: no disponibles. La decodificacion es greedy con `max_new_tokens=32`, lo que acota la generacion, pero la cascada de zoom multiplica por dos o tres el numero de pasadas por instruccion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | ScreenSpot-Pro (mismos items) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LUMI-VL-8B-CUA | 9B (base) + LoRA | no disponible | 65,8 % single-shot; 70,8 % con cascada | Apache-2.0 | Hugging Face (adapter PEFT) |
| Qwen/Qwen3.5-9B stock | 9B | no disponible | 65,2 % | Apache-2.0 | Hugging Face |
| Qwen3.5-27B zero-shot | 27B | no disponible | 64,3 % | no disponible | Hugging Face |
| Indeed-UI-32B | 32B | no disponible | 61,8 % | no disponible | no disponible |

La comparativa se limita a los datos publicados en la model card; no se dispone de informacion sobre contexto, cuantizaciones ni condiciones de licencia de los modelos alternativos mas alla de lo citado.

## Limitaciones y advertencias

- Los iconos sin texto son el principal punto debil: precision del 50-54 % frente al 76-82 % en elementos de texto.
- El autor documenta que modelos mayores no mejoran en esta tarea: Qwen3.5-122B-A10B con los mismos datos baja a 41 %, lo que sugiere que el ajuste fino de modelos grandes sobre este dataset no escala.
- Los datos GUI web degradan el rendimiento (-7 pp con 13,2M pares de Aria-UI), por lo que ampliar el dataset con datos web no es una via recomendada.
- El modelo no tiene modo de razonamiento y exige `enable_thinking=False`; usarlo con thinking activado puede degradar la calidad de la respuesta.
- La cifra de 64,5 % de versiones anteriores de la card queda marcada como reportada en card y no verificada con predicciones publicadas.
- Los resultados se midieron en un shard de 593 items y no se repitieron sobre el conjunto completo de 4.743 anotaciones.
- El entrenamiento se limita a capturas de escritorio Windows a 1280x720; el comportamiento en otras resoluciones, sistemas operativos o interfaces web no esta documentado.
- El soporte linguistico declarado se reduce a bosnio, croata, serbio e ingles; no hay datos sobre castellano.
- La distribucion como adaptador LoRA obliga a cargar el modelo base Qwen3.5-9B y aplicar el adaptador, lo que complica el despliegue en infraestructura de inferencia estandar y anade requisitos de VRAM.
- Licencia Apache-2.0 en base y adaptador, sin restricciones comerciales declaradas; conviene verificar igualmente las condiciones del modelo base.
- Riesgo de alucinacion de coordenadas en elementos ambiguos o ausentes: el formato de salida siempre devuelve una posicion, sin mecanismo documentado para indicar que el elemento no existe.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/BH-Language-AI/lumi-vl-8b-cua
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Cascada verificable del sistema: https://huggingface.co/BH-Language-AI/gama-cascade-sspro
- Repositorio del benchmark y scorer: https://github.com/gamai-io/cua
- DOI del benchmark ScreenSpot-Pro de la linea: https://doi.org/10.5281/zenodo.24732632
- DOI de evidencia de acciones firmadas (gama-mandate 1.0.58): https://doi.org/10.5281/zenodo.24732646
