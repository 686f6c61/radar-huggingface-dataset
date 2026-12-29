# JasonYANG170/Qwen3.5-2B-EasyEDA-ONNX

## Resumen

Qwen3.5-2B-EasyEDA-ONNX es una conversion a formato ONNX del modelo Qwen3.5-2B-EasyEDA, un modelo multimodal (imagen-texto) de 2.000 millones de parametros especializado en tareas de ingenieria electronica y diseno de PCB dentro del ecosistema EasyEDA. Lo desarrolla el usuario JasonYANG170 y deriva del checkpoint generalista Qwen3.5-2B, sobre cuyo decodificador se han fusionado las LoRA de cuatro tareas especificas de lectura e interpretacion de esquematicos y encapsulados.

La version ONNX esta pensada para su uso en entornos JavaScript y Node.js mediante Transformers.js, con pesos en FP16 y compatibilidad con ONNX Runtime, lo que permite desplegar el modelo en CPU, GPU o aceleradores sin depender de Python. El repositorio ocupa 5,5 GB e incluye los ficheros de datos externos necesarios para la inferencia.

Su relevancia radica en que demuestra un caso de uso vertical muy concreto: extraer informacion estructurada (pinout, dimensiones de pad, cotas mecanicas) de imagenes tecnicas y asistir en la seleccion de opciones de layout, con un modelo de solo 2B parametros que cabe en hardware de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (imagen-texto) basado en Qwen3.5-2B, con codificador visual congelado y decodificador con LoRA fusionadas |
| Parametros totales | 2B (familia Qwen3.5-2B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP16 unicamente en esta conversion ONNX |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (FP16, con directorio `onnx` y ficheros de datos externos) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura de Qwen3.5-2B: un transformer multimodal con un codificador visual que permanece congelado durante el ajuste y un decodificador de lenguaje sobre el que se han entrenado y fusionado cuatro LoRA especificas de tarea. Las imagenes se escalan manteniendo la relacion de aspecto y se rellenan hasta 448 x 448. Durante el entrenamiento el modo de razonamiento (etiquetas think) estaba desactivado.

El entrenamiento se realizo por separado para cada tamano de parametros a partir del checkpoint generalista Qwen3.5-2B correspondiente, con un conjunto de 16.097 muestras que incluye la misma imagen con distintas preguntas y datos aumentados. Las cuatro tareas cubiertas son reconocimiento de pines (`symbol`), extraccion de dimensiones de pad (`footprint`), lectura de cotas mecanicas (`dual`, `quad`, `small`) y seleccion de candidatos de diseno PCB (`layout`, `route`, `layer`, `pair`, `via`, `style`). La conversion ONNX adopta las grafias, configuracion de ejecucion y estructura del paquete de la comunidad ONNX para Qwen3.5-2B, escribiendo las proyecciones del decodificador segun el diseno original. No se ha realizado una evaluacion end-to-end de esta conversion.

## Capacidades

- Reconocimiento de pinout: a partir de la imagen de un simbolo de componente, devuelve un JSON con los nombres de los pines ordenados por numero de pin.
- Extraccion de dimensiones de encapsulado: devuelve num. de pads, paso entre pines en la misma fila, distancia entre filas, ancho y largo.
- Lectura de cotas mecanicas en milimetros: devuelve un JSON con las dimensiones indicadas en planos de componentes de dos, cuatro o tres pines.
- Interpretacion de anotaciones de dimension (callouts), distinguiendo distancia interior, exterior y entre centros.
- Seleccion de candidatos de diseno PCB (layout, ruteo, capas, pares, vias) eligiendo entre opciones A y B, con posibilidad de devolver C en las tareas que lo permiten.
- Entrada multimodal imagen-texto con instrucciones en lenguaje natural.
- Conversacion multi-turno (formato conversacional), aunque la evaluacion publicada se centra en tareas de un turno con decodificacion greedy.
- Ejecucion en JavaScript via Transformers.js, sin dependencias de Python.

## Casos de uso

- Automatizacion de generacion de símbolos en EasyEDA: a partir de capturas de la hoja de datos, obtener el JSON de pines y crear el simbolo programaticamente, reduciendo errores manuales en componentes con muchos pines.
- Extraccion de footprints para librerias de componentes: alimentar el modelo con el diagrama de encapsulado y usar las dimensiones devueltas para crear o verificar la huella de forma automatica.
- Verificacion de dimensiones en disenos existentes: comprobar que las cotas de un componente en un plano coinciden con las del modelo, como control antes de la fabricacion.
- Asistente integrado en un IDE de PCB para escoger la alternativa de layout o ruteo: el modelo compara las opciones visualizadas A y B y devuelve una recomendacion.
- Revision de documentacion de componentes en flujo de control de calidad: procesar planos mecanicos y comprobar que las nueve cotas relevantes cumplen la tolerancia de 0,1 mm.
- Pipeline de enriquecimiento de inventario: procesar fotos o recortes de componentes para poblar una base de datos con pinout y dimensiones sin intervencion manual.
- Prototipado web de herramientas CAD: gracias al soporte Transformers.js, puede incrustarse en una aplicacion Node.js o navegador para asistir a un ingeniero durante la edicion.

## Benchmarks y rendimiento

El modelo card publicado por el autor indica que las metricas de comparativa corresponden a la version original en BF16 (Qwen3.5-2B-EasyEDA), no a esta conversion ONNX. Se compararon el modelo base y el modelo fusionado con 2.084 muestras de prueba usando decodificacion greedy:

- Reconocimiento de pines, dimensiones de pad y planos mecanicos: se evaluo con "numero de pines correcto y las nueve dimensiones dentro de ±0,1 mm".
- Ejemplo concreto documentado: en un caso el pin se leyo como 0,72 mm frente al valor de referencia de 0,835 mm (diferencia de 0,115 mm, fuera de tolerancia).
- Tareas de PCB: solo se evaluo la correcta eleccion entre opciones candidatas.
- El autor advierte que los tres primeros pruebas tienen un numero reducido de muestras, por lo que los resultados son orientativos.
- No se reportan cifras numericas de exactitud en el texto disponible; solo la mencion de que se evaluaron 2.084 items.
- No se ha publicado una evaluacion end-to-end de esta version ONNX y se avisa de que la precision puede diferir de la version original.

No se han publicado resultados de benchmarks comparativos con modelos similares en la informacion disponible.

## Requisitos de hardware

- Tamaño del repositorio: 5,5 GB. Peso en FP16 de un modelo de 2B con torre visual: aproximadamente 4-5 GB de VRAM/RAM.
- Puede ejecutarse en CPU gracias a ONNX Runtime; el script de ejemplo usa CPU por defecto y permite seleccionar dispositivo con la variable DEVICE.
- Cabe en GPUs de consumo con 6-8 GB de VRAM o mas (por ejemplo, RTX 3060, RTX 4060, RTX 4070, RTX 4080, RTX 4090) en FP16; en GPUs con menos de 6 GB no es recomendable con este formato.
- Compatible con aceleradores Intel NPU y tarjetas RK3576/RK3588 mediante versiones especificas del repositorio (enlaces en la tabla de seleccion de version del modelo card).
- Despliegue: principalmente Transformers.js 4 (`@huggingface/transformers@4`), que usa ONNX Runtime. Requiere apoyo para las extensiones de Microsoft en el runtime.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-2B-EasyEDA-ONNX (este) | 2B | no disponible | Si (imagen-texto) | Apache-2.0 | ONNX / Transformers.js |
| Qwen3.5-2B-EasyEDA | 2B | no disponible | Si | Apache-2.0 | PyTorch (repo original) |
| Qwen3.5-4B-EasyEDA-ONNX | 4B | no disponible | Si | Apache-2.0 | ONNX |
| Qwen3.5-2B-ONNX (ONNX Community) | 2B | no disponible | Si | Apache-2.0 (segun repo base) | ONNX / Transformers.js |

Diferencias clave: las variantes EasyEDA estan especializadas en cuatro tareas tecnicas concretas (reconocimiento de pinout, extraccion de dimensiones, lectura de planos, seleccion de opciones de diseno), mientras que las versiones generalistas de Qwen3.5 son mas versatiles pero no tan precisas en esos dominios. La version 4B ofrece presumiblemente mas capacidad pero mayor coste de despliegue. No se dispone de datos de rendimiento comparativos publicados.

## Limitaciones y advertencias

- La conversion ONNX no ha sido evaluada end-to-end por el autor; la precision real puede diferir de la version original en BF16.
- Solo incluye el formato FP16; es necesario declarar explicitamente `dtype: "fp16"` al cargar.
- Requiere descargar el repositorio completo (5,5 GB) conservando el directorio `onnx` y los ficheros de datos externos.
- No genera archivos de PCB ni modelos 3D: solo produce lecturas (JSON) y elecciones entre opciones. La leyenda del autor recomienda verificar contra la hoja de datos del fabricante y ejecutar DRC antes de fabricar.
- Ejemplo de error documentado: en un caso el modelo leyo 0,72 mm en lugar de 0,835 mm, superando la tolerancia de ±0,1 mm. Errores de precision decimal son posibles.
- El modo razonamiento (etiquetas think) esta desactivado durante el entrenamiento, por lo que no se espera un razonamiento explicito en las respuestas.
- El idioma de entrenamiento no esta documentado; los ejemplos publicados usan instrucciones en chino dentro de prompts del autor. El soporte multilingue no esta verificado.
- El modelo se limita a las cuatro familias de tareas para las que se entreno; usos fuera de ese dominio no estan evaluados.
- Licencia Apache-2.0: permite uso comercial, pero se debe mantener la atribucion y las notas de licencia.
- La libreria indicada es Transformers.js 4; herramientas como vLLM, TGI o llama.cpp no son compatibles con este paquete ONNX.
- No se ha publicado el contexto maximo, la composicion exacta del dataset de entrenamiento ni la frecuencia de cada tarea dentro de este repositorio; parte de esa informacion esta referenciada en `training.json` del repositorio original.

## Enlaces

- Modelo en Hugging Face (este repositorio): https://huggingface.co/JasonYANG170/Qwen3.5-2B-EasyEDA-ONNX
- Modelo base (repo original): https://huggingface.co/JasonYANG170/Qwen3.5-2B-EasyEDA
- Variante 4B ONNX: https://huggingface.co/JasonYANG170/Qwen3.5-4B-EasyEDA-ONNX
- Variante 2B Intel NPU: https://huggingface.co/JasonYANG170/Qwen3.5-2B-EasyEDA-Intel-NPU
- Variante 2B RKNN/RKLLM: https://huggingface.co/JasonYANG170/Qwen3.5-2B-EasyEDA-RKNN-RKLLM
- Variante 4B Intel NPU: https://huggingface.co/JasonYANG170/Qwen3.5-4B-EasyEDA-Intel-NPU
- Variante 4B RKNN/RKLLM: https://huggingface.co/JasonYANG170/Qwen3.5-4B-EasyEDA-RKNN-RKLLM
- ONNX Community graph y processor (referencia): https://huggingface.co/onnx-community/Qwen3.5-2B-ONNX/tree/315216e893038beefcc6eba41ac168913dd0d879
