# mobilint/YOLOv5x6

## Resumen

YOLOv5x6 es un modelo de deteccion de objetos de la familia YOLOv5, en su variante x6 (la de mayor resolucion de entrada y mayor capacidad dentro de la gama YOLOv5 de Ultralytics). Esta ficha corresponde a la version publicada por Mobilint, que no es el modelo original en PyTorch sino una version cuantizada y compilada para el runtime y el acelerador ARIES-RB de Mobilint, distribuida en formato MXQv7 dentro del repositorio.

El modelo resuelve el problema de deteccion de objetos en imagenes (localizacion con cajas delimitadoras y clasificacion de clase) sobre el conjunto COCO, con 80 categorias. Su relevancia practica radica en que permite ejecutar una red de deteccion de alta precision en el hardware de Mobilint con una perdida minima de precision respecto al modelo base: el release check reporta un mAP50-95 de 0,54192 sobre las 5000 imagenes de COCO val2017, con una retencion del 99,055 % respecto al modelo de referencia.

El repositorio ocupa 2,2 GB e incluye el artefacto MXQ compilado (151.964.007 bytes) junto con los ficheros auxiliares. La licencia es GPL-3.0, heredada de Ultralytics.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLOv5x6 (detector de objetos de una etapa, familia YOLOv5 de Ultralytics) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | variante GPTQ segun el manifiesto del modelo; modos de ejecucion soportados: single, multi, global4, global8 |
| Idiomas soportados | no disponible (no aplica) |
| Licencia | GPL-3.0 |
| Formato de pesos | MXQv7 (artefacto compilado para ARIES-RB); el modelo base Ultralytics/YOLOv5 se distribuye en PyTorch |

## Arquitectura y entrenamiento

YOLOv5x6 es un detector de objetos de una etapa basado en una red convolucional (CNN) con backbone CSPDarknet, cuello PANet y cabeza de deteccion acoplada. La variante x6 se caracteriza por una resolucion de entrada superior (tipicamente 1280 px) y por una arquitectura escalada en anchura y profundidad respecto a las variantes s, m y l de la misma familia, lo que la convierte en la variante de mayor precision de YOLOv5 a costa de un mayor coste computacional.

El modelo base fue entrenado por Ultralytics sobre el conjunto COCO. La version de Mobilint es una cuantizacion del modelo base (relacion `base_model_relation: quantized`) con la variante GPTQ segun el manifiesto, compilada con el toolchain de Mobilint (hash `2ce0bc8a4676`) y validada en el release check 1.5.1 (run `20261205T091501Z-f25decea`). No se dispone de informacion sobre el numero de tokens, la composicion exacta del dataset ni el esquema de aumento de datos empleado en el entrenamiento original.

## Capacidades

- Deteccion de objetos en imagenes con cajas delimitadoras y clasificacion en las 80 clases de COCO.
- Inferencia en cuatro modos de ejecucion del runtime de Mobilint: single, multi, global4 y global8.
- Ejecucion compilada para el acelerador ARIES-RB de Mobilint.
- No es un modelo de lenguaje: no soporta generacion de texto, razonamiento, codigo, matematicas ni tool calling.
- No soporta agentes ni razonamiento multi-paso.
- No dispone de capacidades multilingues (no aplica).
- No dispone de modo thinking, vision multimodal ni audio.

## Casos de uso

- Deteccion de objetos en tiempo real en dispositivos con acelerador ARIES-RB: el modelo compilado en MXQv7 se ejecuta directamente sobre el hardware de Mobilint, lo que permite desplegar deteccion de alta precision en equipos con recursos limitados sin depender de un runtime de PyTorch.
- Monitorizacion de video en vigilancia y seguridad: el modelo detecta personas, vehiculos y objetos en fotogramas individuales, y los modos multi, global4 y global8 permiten procesar lotes o configuraciones de paralelismo segun el hardware disponible.
- Analisis de imagenes en entornos industriales: inspeccion de presencia o ausencia de componentes, deteccion de defectos visibles o conteo de piezas en lineas de produccion, aprovechando la resolucion de entrada de la variante x6 para objetos pequenos.
- Aplicaciones de movilidad y trafico: deteccion de vehiculos, peatones y senales en imagenes de camaras, con la precision de COCO val2017 (mAP50-95 de 0,54192) como referencia de calidad.
- Procesamiento de imagenes en el borde (edge): al estar compilado para ARIES-RB, el modelo puede integrarse en dispositivos empotrados que requieran inferencia local sin conexion a la nube.
- Validacion y benchmarking de hardware: el manifiesto incluye protocolo de evaluacion (`coco/coco-bbox-map@1`), hashes de anotaciones y lista de muestras, lo que permite reproducir la evaluacion y comparar el rendimiento del acelerador frente al modelo base.

## Benchmarks y rendimiento

Datos del release check 1.5.1 (run `20261205T091501Z-f25decea`, toolchain `2ce0bc8a4676`) sobre COCO val2017 (5000 muestras):

| Metrica | Valor |
|---|---|
| mAP50-95 | 0,54192 |
| Retencion de mAP50-95 respecto al modelo base | 99,055 % |
| Conjunto de evaluacion | coco/val2017/all |
| Protocolo | coco/coco-bbox-map@1 |

No se han publicado en la informacion disponible resultados de mAP50, mAP75 ni comparativas con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El artefacto compilado MXQ ocupa 151.964.007 bytes (aproximadamente 145 MiB), pero el consumo de memoria en ejecucion depende del runtime y del modo seleccionado (single, multi, global4, global8).
- GPU recomendadas: el modelo esta compilado para el acelerador ARIES-RB de Mobilint; no se indica compatibilidad con GPU convencionales (A100, H100, RTX 4090).
- Cabe en GPU consumer: no disponible; la ejecucion esta orientada al hardware ARIES-RB.
- Opciones de despliegue: runtime de Mobilint con el artefacto MXQv7. No se indica soporte para vLLM, llama.cpp, Ollama ni TGI (no aplica a un modelo de vision).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| YOLOv5x6 (Mobilint, MXQv7) | no disponible | no aplica | mAP50-95 0,54192 en COCO val2017 | GPL-3.0 | Hugging Face (mobilint/YOLOv5x6) |
| Ultralytics/YOLOv5 (modelo base) | no disponible | no aplica | referencia del modelo base; retencion del 99,055 % en la version cuantizada | GPL-3.0 | GitHub de Ultralytics |
| Otras variantes YOLOv5 (s, m, l) | no disponible | no aplica | no disponible en la informacion proporcionada | GPL-3.0 | GitHub de Ultralytics |

No se dispone de datos de benchmarks de las alternativas en la informacion proporcionada, por lo que la comparativa se limita a licencia, formato y disponibilidad.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada; al estar entrenado sobre COCO, hereda los sesgos de dicho conjunto (clases y contextos representados).
- Riesgo de alucinacion: no aplica en el sentido de generacion de texto, pero si existen falsos positivos y falsos negativos propios de un detector de objetos.
- Limitaciones de contexto o idioma: no aplica; el modelo no procesa texto ni lenguaje.
- Restricciones de licencia: GPL-3.0. El uso comercial esta permitido por la licencia, pero impone obligaciones de copyleft sobre el software derivado; conviene revisar las implicaciones antes de integrarlo en productos propietarios.
- Caveats para produccion: el artefacto esta compilado especificamente para el acelerador ARIES-RB y el runtime de Mobilint; no es portable a otros runtimes sin recompilacion. La cuantizacion GPTQ introduce una perdida de precision del 0,945 % en mAP50-95 respecto al modelo base. El repositorio tiene solo 11 descargas y 0 likes, lo que indica una validacion comunitaria muy limitada.

## Enlaces

- Hugging Face: https://huggingface.co/mobilint/YOLOv5x6
- Repositorio de modelos de Mobilint (arxiv): https://github.com/mobilint/mblt-model-arxiv/tree/main/models/object_detection/YOLOv5x6
- Codigo fuente de Ultralytics YOLOv5: https://github.com/ultralytics/yolov5
