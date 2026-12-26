# JasonYANG170/Qwen3-VL-4B-PCB-STEP

## Resumen

Qwen3-VL-4B-PCB-STEP es un adaptador LoRA (PEFT) sobre el modelo base Qwen/Qwen3-VL-4B-Instruct, publicado por JasonYANG170, orientado a la lectura de dibujos mecánicos de encapsulados de circuitos integrados y a la generación de modelos 3D en formato STEP para flujos de diseño electrónico (EDA). El modelo extrae de la imagen del manual de un componente parámetros como el número de pines, la separación entre pines, las dimensiones del cuerpo y la altura total, y devuelve diez campos estructurados que un script local convierte en un plan de modelado de EasyEDA (嘉立创 EDA) para generar el fichero STEP mediante el motor build123d.

El adaptador V2 se entrenó sobre 432 imágenes (270 recortes de 78 dibujos mecánicos procedentes de 62 manuales y 162 redibujados a partir de 81 conjuntos de parámetros de encapsulado) y se evalúa con 22 imágenes de 18 manuales no vistos. La propuesta es relevante para desarrolladores de herramientas EDA porque acorta la creación de modelos 3D de huellas y encapsulados a partir de documentación en PDF, aunque el flujo actual requiere que el usuario seleccione la imagen y especifique el tipo de encapsulado.

Comprende plantillas para tres familias de encapsulado (doble fila simétrica con aletas gull-wing, encapsulados pequeños de 3, 5 o 6 pines, y encapsulados cuadrados de cuatro lados) más plantillas específicas de conectores USB y HDMI. El repositorio no contiene los pesos del modelo base, los manuales originales ni el conjunto de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre Qwen3-VL-4B-Instruct (modelo de vision-lenguaje transformer) |
| Parametros totales | No disponible (adaptador LoRA con rango 16 y alpha 32 sobre capas q_proj, k_proj, v_proj y o_proj de las capas 16 a 35 del modelo de lenguaje; el modelo base tiene 4B) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Entrenamiento con NF4 de doble cuantizacion y calculo en BF16; cuantizaciones de inferencia distribuidas no disponibles |
| Idiomas soportados | chino (zh) |
| Licencia | No disponible |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen3-VL-4B-Instruct, un modelo de vision-lenguaje de 4B parametros. Durante el entrenamiento se congelo el codificador visual y solo se actualizaron las capas 16 a 35 (indexadas desde 0) de las proyecciones q_proj, k_proj, v_proj y o_proj del modelo de lenguaje, con un LoRA de rango 16 y alpha 32. El entrenamiento empleo cuantizacion NF4 de doble cuantizacion con calculo en BF16, y la version V2 continuo el entrenamiento de V1 durante una epoca adicional, 72 pasos en total.

El conjunto de entrenamiento consta de 432 imagenes: 270 recortes de 78 dibujos mecanicos procedentes de 62 manuales de dispositivos de LCSC (立创商城) y 162 imagenes redibujadas a partir de 81 conjuntos de parametros de encapsulado. El conjunto de prueba procede de otros 18 manuales, con 22 imagenes, de las cuales 8 difieren de la muestra de entrenamiento mas cercana en un solo campo anotado. El modelo devuelve diez campos por imagen (numero de pines y nueve dimensiones lineales en milimetros) que alimentan un plan de modelado; el script export.py emite el STEP y el sistema de validacion model-plan.js puede comprobar el plan.

## Capacidades

- Lectura de dibujos mecanicos de encapsulados en imagen: extraccion de numero de pines, paso de pines y dimensiones del cuerpo.
- Salida estructurada de diez campos por imagen, consumible por un script de modelado.
- Generacion de geometria STEP mediante el motor de modelado de EasyEDA (build123d_model.py), con plantillas para encapsulados dual (SOIC, SOP, TSSOP, MSOP), small (SOT-23, SC-70) y quad (LQFP, TQFP).
- Plantillas especificas para conectores USB y HDMI, con cinco muestras de conectores (USB-C C2765186, entre otros).
- Validacion del plan de modelado y comprobacion de la geometria generada mediante relectura del STEP.
- Capacidad de modelar directamente cuando las dimensiones ya se conocen sin necesidad de leer imagen.
- Idioma: chino.
- No se documentan capacidades de tool calling, agentes, modo thinking ni audio.

## Casos de uso

- Creacion de huellas y modelos 3D para librerias de componentes: a partir de la imagen del dibujo mecanico del manual de un encapsulado LQFP-48, el modelo devuelve los diez campos de dimensiones y el script export.py genera el STEP con el cuerpo y la matriz de pines, evitando modelar a mano cada encapsulado.
- Integracion en plugins de EDA: el plugin pasa al modelo la imagen mecanica, la tabla de dimensiones y el tipo de encapsulado seleccionados por el usuario, recibe los diez campos y llama al motor de modelado de EasyEDA para insertar el modelo en la libreria del proyecto.
- Estandarizacion de librerias de componentes pasivos y de pequeno formato: con la plantilla `small` (SOT-23, SC-70) se automatiza la generacion de modelos de transistores y reguladores de tres a seis pines a partir de sus manuales.
- Modelado de conectores USB y HDMI: con las plantillas de conector y, tras anadir el numero de terminales y las coordenadas de montaje, se generan STEP que pasan la relectura; sirve para muestras de conectores como el USB-C C2765186.
- Validacion de modelos existentes frente a documentacion: la comparacion entre el STEP leido de vuelta y las dimensiones de entrada permite detectar discrepancias antes de asociar el modelo a una huella de PCB.
- Prototipado rapido en proyectos de estudiantes o pequenos lotes: el flujo usa Python 3.12, CPU y plantillas predefinidas, sin necesidad de descargar los pesos del modelo base cuando ya se dispone de las dimensiones, lo que permite generar un LQFP-48 7 x 7 mm con 12 pines por lado y 0,5 mm de paso directamente desde ejemplos como examples/LQFP-48.json.
- Auditoria de parametros en catalogos de componentes: la extraccion estructurada de dimensiones puede usarse para contrastar la tabla de datos de un fabricante con el dibujo mecanico del mismo manual.

## Benchmarks y rendimiento

| Misma tanda de dibujos de encapsulados | V1 | V2 |
|---|---:|---:|
| Numero de pines correcto | 20/22 | 22/22 |
| Campos que cumplen el umbral | 156/220 | 186/220 |
| Diez lecturas todas correctas | 1/22 | 9/22 |
| STEP generado y valido tras relectura | 11/22 | 17/22 |
| Diez lecturas correctas y cribado de dimensiones del fabricante | 1/22 | 6/22 |

Criterio de evaluacion: el numero de pines debe coincidir exactamente y las nueve dimensiones lineales deben situarse a menos de 0,1 mm de la referencia del manual. La relectura del STEP comprueba que la geometria generada concuerda con las dimensiones de entrada; de los 17 STEP que superan la relectura, 9 tienen las diez lecturas correctas y 6 pasan ademas el contraste con el rango del fabricante y el grosor del cuerpo. En los cinco conectores usados solo para prueba, la lectura directa de imagen obtiene 14/32 campos correctos en el modelo base y 11/32 en V2, sin generar ningun modelo conforme a la disposicion de montaje; con encuadre manual, ambos leen correctamente 22 dimensiones anotadas, y anadiendo el numero de terminales y las coordenadas de montaje los cinco STEP pasan la relectura. No se publican resultados de benchmarks generales (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- Inferencia de lectura de imagen: entorno con Python 3.13, PyTorch 2.8, CUDA 12.8 y GPU NVIDIA compatible con BF16, segun el entorno de prueba del autor. No se indica la VRAM precisa; por el tamano del modelo base (4B) puede estimarse en el orden de 8 a 12 GB en BF16, aunque el dato no esta publicado.
- Generacion de STEP: Python 3.12 y CPU, sin GPU.
- La inferencia completa requiere descargar los pesos de Qwen/Qwen3-VL-4B-Instruct (revision ebb281ec70b05090aa6165b016eac8ec08e71b17) en un directorio local; el repositorio del adaptador no los incluye.
- No se documentan opciones de despliegue con vLLM, llama.cpp, Ollama ni TGI, ni latencia o throughput medidos.
- El repositorio ocupa 0,0 GB, coherente con un adaptador LoRA de pocos parametros.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| Qwen3-VL-4B-PCB-STEP (adaptador) | Base de 4B + LoRA rango 16 | No disponible | No disponible | Extraccion de dimensiones de encapsulados y generacion de STEP |
| Qwen3-VL-4B-Instruct (base) | 4B | No disponible | No disponible | Vision-lenguaje de proposito general |
| Modelos percibidos de vision-lenguaje aplicados a EDA | No disponible | No disponible | No disponible | No se han identificado alternativas publicadas en la informacion disponible |

## Limitaciones y advertencias

- Requiere seleccion manual de la imagen y especificacion explicita del tipo de encapsulado en cada lectura y exportacion; no hay deteccion automatica de la familia de encapsulado.
- En los conectores USB y HDMI, la lectura directa de imagen rinde por debajo del 50 % de campos correctos (14/32 en el modelo base y 11/32 en V2) y no genera modelos conformes a la disposicion de montaje sin encuadre manual y datos de montaje.
- Los contactos internos y los pliegues de los conectores estan simplificados; antes de ensamblar hay que revisar holguras mecanicas y espacio de insercion.
- Antes de asociar el STEP a una huella de PCB deben comprobarse la orientacion del pin 1, el origen del componente, la altura sobre placa y la posicion de los pads.
- Alucinacion en la lectura de dimensiones: en la evaluacion sobre encapsulados, solo 9 de 22 imagenes tienen los diez campos correctos en V2; el umbral de 0,1 mm puede no cubrir tolerancias exigidas por el fabricante.
- Riesgo de sobreajuste a los manuales de LCSC: 8 de las 22 imagenes de prueba difieren de la muestra de entrenamiento mas cercana en un solo campo anotado.
- El adaptador solo se documenta para chino (zh); no hay datos de idiomas adicionales.
- Licencia no disponible: no esta confirmado si puede usarse comercialmente ni bajo que condiciones se distribuye el adaptador ni el modelo base.
- El repositorio no incluye el modelo base, los manuales originales ni el conjunto de entrenamiento; la reproducibilidad del entrenamiento queda limitada a lo documentado en la model card.
- Uso de NF4 con BF16 en entrenamiento; no se publican pesos cuantizados para inferencia en CPU.

## Enlaces

- Adaptador en Hugging Face: https://huggingface.co/JasonYANG170/Qwen3-VL-4B-PCB-STEP
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-4B-Instruct
- Motor de modelado de dispositivos de EasyEDA: https://github.com/easyeda/eext-device-model-generator
- Documentacion de campos del plan de modelado (prompts.json): https://huggingface.co/JasonYANG170/Qwen3-VL-4B-PCB-STEP/blob/main/prompts.json
- Ejemplos de conectores USB y HDMI: https://huggingface.co/JasonYANG170/Qwen3-VL-4B-PCB-STEP/blob/main/examples.md
- Paquete de STEP de conectores USB y HDMI: https://huggingface.co/JasonYANG170/Qwen3-VL-4B-PCB-STEP/blob/main/examples/USB-HDMI-STEP.zip
- Datos de evaluacion: https://huggingface.co/JasonYANG170/Qwen3-VL-4B-PCB-STEP/blob/main/evaluation.json
- Paquete comparativo de STEP de encapsulados: https://huggingface.co/JasonYANG170/Qwen3-VL-4B-PCB-STEP/blob/main/examples/IC-STEP-comparison.zip
- Ejemplo LQFP-48: https://huggingface.co/JasonYANG170/Qwen3-VL-4B-PCB-STEP/blob/main/examples/LQFP-48.json
