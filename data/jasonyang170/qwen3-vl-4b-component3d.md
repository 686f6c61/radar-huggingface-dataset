# JasonYANG170/Qwen3-VL-4B-Component3D

## Resumen

Qwen3-VL-4B-Component3D es un adaptador LoRA publicado por el usuario JasonYANG170 sobre el modelo base Qwen3-VL-4B-Instruct. Su objetivo es extraer dimensiones mecanicas de imagenes de datasheets de componentes electronicos (numero de pines, paso, ancho y largo del cuerpo, altura total) para alimentar un motor de modelado 3D que genera ficheros STEP de piezas de EDA. El adaptador se integra con el generador de modelos de dispositivos de EasyEDA (JLCEDA).

El proyecto V2 incluye un adaptador LoRA, tres plantillas de encapsulado de chip (dual, small y quad) y cinco muestras de conectores USB y HDMI. El modelo devuelve diez campos numericos a partir de una imagen y un tipo de encapsulado; un script local convierte esas dimensiones en un plan de modelado que invoca `build123d_model.py` para construir el cuerpo y la matriz de pines. El modelado en si se ejecuta en CPU con Python 3.12, mientras que la inferencia de vision requiere GPU compatible con BF16.

Es relevante porque automatiza un paso manual y propenso a errores en el diseno de PCB: leer cotas mecanicas de un datasheet y construir el modelo 3D del encapsulado. Los datos de evaluacion del autor muestran mejoras sustanciales de V1 a V2 en acierto de campos y en validacion por relectura del STEP generado, aunque el conjunto de test es muy pequeno (22 imagenes).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | adaptador LoRA (PEFT) sobre Qwen3-VL-4B-Instruct (transformer multimodal vision-language) |
| Parametros totales | 4B en el modelo base; parametros del adaptador no disponibles |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | el entrenamiento usa NF4 con doble cuantizacion; no se documentan cuantizaciones de inferencia |
| Idiomas soportados | chino (zh) |
| Licencia | no disponible |
| Formato de pesos | safetensors (repositorio PEFT); el modelo base en formato Hugging Face |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen3-VL-4B-Instruct, un modelo vision-language de 4 mil millones de parametros. Durante el entrenamiento se congela el codificador visual y solo se actualizan las capas 16 a 35 (indice desde 0) del modelo de lenguaje, en las proyecciones `q_proj`, `k_proj`, `v_proj` y `o_proj`, con LoRA de rango 16 y alpha 32. El entrenamiento emplea NF4 con doble cuantizacion y calculo en BF16. V2 continua el entrenamiento de V1 durante una epoca adicional, 72 pasos en total.

El conjunto de entrenamiento contiene 432 imagenes: 270 recortadas de 78 dibujos mecanicos de 62 datasheets de LCSC y 162 redibujadas a partir de 81 conjuntos de parametros de encapsulado. El conjunto de test proviene de otros 18 datasheets y suma 22 imagenes, de las cuales 8 difieren de la muestra de entrenamiento mas cercana en un solo campo anotado. La tarea es de extraccion estructurada de diez campos (numero de pines y nueve dimensiones lineales en milimetros) a partir de la imagen del dibujo y del tipo de encapsulado seleccionado.

## Capacidades

- Extraccion de dimensiones mecanicas de imagenes de datasheets de componentes electronicos: numero de pines, paso, cuerpo y altura total.
- Salida estructurada de diez campos numericos en milimetros.
- Clasificacion y parametrizacion por plantilla de encapsulado: `dual` (SOIC, SOP, TSSOP, MSOP), `small` (SOT-23, SC-70) y `quad` (LQFP, TQFP).
- Generacion indirecta de modelos 3D: los campos extraidos se traducen a un plan de modelado que invoca el motor de EasyEDA y produce un STEP.
- Soporte de plantillas de conector USB y HDMI en las cinco muestras incluidas (solo pruebas, no produccion).
- Capacidad multimodal imagen-texto heredada del Qwen3-VL-4B-Instruct; no se documentan capacidades adicionales especificas del adaptador.
- Tool calling y razonamiento multi-paso no disponibles en la informacion proporcionada.

## Casos de uso

- Generacion de modelos 3D de encapsulados LQFP: a partir de la imagen del dibujo mecanico y `layout=quad`, el adaptador extrae las cotas y el pipeline genera un STEP con cuerpo y matriz de pines, verificado por relectura geometrica.
- Modelado de encapsulados SOIC y TSSOP: con `layout=dual` se obtienen las dimensiones del cuerpo y el paso de pines para alimentar `tools/export.py` y producir el STEP del componente.
- Componentes discretos SOT-23 y SC-70: con `layout=small` el modelo parametriza el encapsulado de 3 a 6 pines para encapsulados discretos en bibliotecas de PCB.
- Automatizacion de bibliotecas de componentes en una empresa de electronica: un flujo que tome datasheets de proveedor, extraiga dimensiones con el adaptador y genere STEP que se asocian a huellas de PCB tras validar orientacion del pin 1, origen y altura fuera de placa.
- Integracion en un plugin de EasyEDA: un plugin recibe la seleccion del usuario (imagen de dibujo, tabla de dimensiones y tipo de encapsulado), pasa la imagen al modelo y usa los diez campos devueltos para invocar `build123d_model.py` y `model-plan.js`.
- Modelado a partir de dimensiones conocidas: si ya se dispone de las cotas (por ejemplo, un JSON con las dimensiones de un LQFP-48), el flujo de exportacion genera el STEP sin pasar por el adaptador.
- Generacion de conectores USB-C y HDMI: los ejemplos permiten generar STEP con documento de soporte de terminales y coordenadas de montaje tras revision manual, aunque no se recomienda como flujo automatico.

## Benchmarks y rendimiento

El autor publica metricas sobre las 22 imagenes del conjunto de test (datasheets no vistos) comparando V1 y V2 del adaptador. El modelo base sin adaptador tambien se evaluo en las cinco muestras de conectores.

| Metrica (22 imagenes de chips) | V1 | V2 |
|---|---:|---:|
| Numero de pines correcto | 20/22 | 22/22 |
| Campos que alcanzan tolerancia | 156/220 | 186/220 |
| Diez campos correctos (todos) | 1/22 | 9/22 |
| STEP generado y aprobado por relectura | 11/22 | 17/22 |
| Diez campos correctos y validacion de rango del fabricante | 1/22 | 6/22 |

Criterio de evaluacion: el numero de pines debe coincidir exactamente; las nueve dimensiones lineales deben tener un error no mayor de 0,1 mm respecto a la referencia del datasheet. La relectura del STEP comprueba que la geometria coincide con las dimensiones de entrada. En las cinco muestras de conectores (32 campos) el modelo base y V2 acertaron 14/32 y 11/32 campos respectivamente al leer directamente la imagen; con encuadre manual ambos acertaron las 22 dimensiones anotadas, pero ninguno genero un modelo conforme a la disposicion de montaje sin datos adicionales de terminales y coordenadas de montaje. Los detalles estan en `evaluation.json` del repositorio.

## Requisitos de hardware

- Inferencia de vision: GPU NVIDIA con soporte BF16; el entorno de pruebas del autor usa Python 3.13, PyTorch 2.8, CUDA 12.8.
- VRAM estimada para el modelo base de 4B en BF16: aproximadamente 8-10 GB para inferencia con precision completa; el adaptador LoRA anade una cantidad menor de parametros. Valores no publicados por el autor.
- ENTRENAMIENTO: uso de NF4 con doble cuantizacion y BF16 en calculo, reduciendo la huella respecto a BF16 completo; no se especifica la GPU empleada.
- Modelado 3D: requiere solo CPU con Python 3.12 y `cad/requirements.txt`; no descarga pesos del modelo base.
- Despliegue del adaptador: PEFT sobre Qwen3-VL-4B-Instruct. No se documentan configuraciones en vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- No cabe en CPU para la parte de vision del modelo en el flujo automatico; el modelado 3D si funciona en CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen3-VL-4B-Component3D (adaptador sobre Qwen3-VL-4B-Instruct) | 4B base + LoRA | no disponible | no disponible | Hugging Face (0 descargas, 0 likes) |
| Qwen3-VL-4B-Instruct (modelo base) | 4B | no disponible en la info proporcionada | no disponible en la info proporcionada | Hugging Face: Qwen/Qwen3-VL-4B-Instruct |
| Otros adaptadores LoRA para extraccion de dimensiones de datasheets | no disponible | no disponible | no disponible | no disponible |

No se han identificado modelos directamente comparables en el campo de extraccion de cotas mecanicas para EDA dentro de la informacion proporcionada. La comparacion natural es frente al propio modelo base: en las cinco muestras de conectores, el adaptador V2 rindio por debajo del base al leer directamente (11/32 frente a 14/32), lo que sugiere que el adaptador esta especializado en chips y no transfiere esa mejora a conectores.

## Limitaciones y advertencias

- El modelo esta especializado en dibujos mecanicos de encapsulados de chip en chino; los conectores USB y HDMI solo se han probado como muestras y no generan un modelo correcto sin revision humana.
- El propio autor indica que el flujo actual requiere que el usuario seleccione la imagen y especifique el tipo de encapsulado; no hay deteccion automatica del formato.
- Riesgo de alucinacion de cotas: V2 solo acierta los diez campos en 9 de 22 imagenes de test y 6 de 22 pasan ademas el filtro de rangos del fabricante. El uso en produccion exige revision humana de las dimensiones.
- Los modelos de conectores tienen contactos y dobleces simplificados; hay que verificar el espacio de montaje y el despeje mecanico antes del ensamblaje.
- El repositorio no incluye los pesos del modelo base, los datasheets originales ni el conjunto de entrenamiento; es necesario descargar Qwen3-VL-4B-Instruct por separado.
- Licencia no disponible: no se puede afirmar que el adaptador sea reutilizable en uso comercial sin consultar al autor.
- El adaptador solo soporta el idioma chino segun la metadata; el comportamiento en datasheets en ingles u otros idiomas no esta documentado.
- El conjunto de evaluacion es muy pequeno (22 imagenes y 5 conectores), por lo que las metricas tienen alta incertidumbre.
- Tamano del repositorio: 0.0 GB segun la metadata, lo que indica que el contenido real (adaptador, scripts y ejemplos) es pequeno y puede estar incompleto respecto a lo descrito.

## Enlaces

- Repositorio del modelo (Hugging Face): https://huggingface.co/JasonYANG170/Qwen3-VL-4B-Component3D
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-4B-Instruct
- Generador de modelos de dispositivos de EasyEDA: https://github.com/easyeda/eext-device-model-generator
- Datos de evaluacion (en el repositorio del modelo): `evaluation.json`
- Ejemplos de conectores USB y HDMI (en el repositorio): `examples/USB-HDMI-STEP.zip`
- Paquete de comparacion de STEP de chips (en el repositorio): `examples/IC-STEP-comparison.zip`
- Guia de modelado de USB-C (en el repositorio): `examples.md`
- Definicion de campos y prompts (en el repositorio): `prompts.json`
