# manil-max/t3-efficientad-pcb

## Resumen

T3 EfficientAD-S PCB es un paquete de modelos de deteccion de anomalias y segmentacion de defectos en placas de circuito impreso (PCB), desarrollado por el usuario manil-max para el reto T3 Gemstone Challenge (categoria Edge AI) sobre la placa T3 Gemstone O1, basada en el SoC Texas Instruments AM67A/J722S. Se trata de cuatro modelos EfficientAD-S independientes, uno por cada categoria PCB1–PCB4 del dataset VisA, compilados como artefactos TIDL de 16 bits para ejecutarse en los aceleradores C7x/MMA de la placa.

El modelo no es un modelo generativo de lenguaje, sino un detector de anomalias visual por reconstruccion y destilacion (teacher-student-autoencoder) que recibe imagenes RGB de 256x256 y produce un mapa de anomalia de 64x64, cuya puntuacion maxima escalada a 256 constituye el score de imagen. Su relevancia radica en que demuestra un despliegue real de inspeccion visual industrial en hardware de bajo consumo, con un AUROC de imagen de 0,9881 de media en las cuatro categorias y un tiempo de inferencia de aproximadamente 945 ms por imagen (1,06 FPS) en la propia placa O1.

El repositorio ocupa 0,3 GB y contiene cuatro archivos tar de 76.759.040 bytes cada uno, con los grafos ONNX (teacher, student, autoencoder y variante ARM) y las carpetas de artefactos TIDL compiladas con TI edgeai-tidl-tools 11_00_06.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | EfficientAD-S (PDN-S teacher + student + autoencoder), red convolucional de destilacion para deteccion de anomalias |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision; entrada 256x256 RGB, salida mapa 64x64) |
| Tipos de cuantizacion | TIDL 16 bits (`tensor_bits 16`) para los artefactos C7x/MMA; autoencoder en FP32 sobre Arm A53; ONNX ejecutable en CPU |
| Idiomas soportados | no disponible (modelo de vision, sin capacidades linguisticas) |
| Licencia | MIT para el codigo y los archivos del modelo; pesos teacher derivados de nelson1425/EfficientAD (Apache-2.0); datos VisA bajo CC BY 4.0 |
| Formato de pesos | ONNX (`efficientad_s.onnx`, `ogrenci.onnx`, `ae.onnx`, `efficientad_s_arm.onnx`) y artefactos TIDL (`tidl/`, `tidl_ogrenci/`) empaquetados en tar |

## Arquitectura y entrenamiento

EfficientAD-S, propuesto por Batzner, Heckler y Konig en WACV 2024, combina un teacher PDN-S preentrenado, un student que aprende a imitar al teacher y un autoencoder que reconstruye la imagen. La deteccion se basa en la discrepancia entre la salida del student y la del teacher junto con el error de reconstruccion del autoencoder. La entrada es una imagen RGB de 256x256 con rango 0..255 y normalizacion incluida dentro del grafo; la salida es un mapa de anomalia de 64x64 y el score de imagen se obtiene como el maximo del mapa reescalado a 256.

En la placa O1 el reparto de ejecucion es hibrido: las convoluciones del teacher y del student se ejecutan en los dos nucleos C7x/MMA mediante TIDL (aproximadamente el 98 % de las MAC de la red), las ReLU y el pooling se resuelven en las fronteras de subgrafo, y el autoencoder en FP32 junto con el postprocesado del mapa se ejecutan en el Arm A53 con onnxruntime CPU. Los artefactos TIDL se compilaron con edgeai-tidl-tools 11_00_06, firmware C7x 11_00_00_00 y version de red 0x20250429 para t3-gem-o1-edgeai 11.0. El student y el autoencoder se entrenaron unicamente con imagenes normales del split de entrenamiento de VisA (PCB1–PCB4); no se uso ninguna imagen del split de test para entrenamiento, calibracion ni umbrales.

## Capacidades

- Deteccion de anomalias y defectos en imagenes de PCB, con un modelo especializado por categoria (PCB1, PCB2, PCB3 y PCB4).
- Segmentacion de defectos mediante mapa de anomalia de 64x64 reescalado a la resolucion de entrada.
- Puntuacion de imagen por maximo del mapa de anomalia, apta para umbralizacion binaria.
- Ejecucion en hardware edge con aceleracion TIDL en C7x/MMA y fallback a onnxruntime CPU.
- Inferencia offline, sin dependencias de red una vez descargados los artefactos.
- No soporta generacion de texto, razonamiento, codigo, tool calling, agentes ni capacidades multilingues.

## Casos de uso

- Inspeccion visual en linea de placas PCB: el modelo se integra en la cadena de captura de la placa O1 y clasifica cada imagen como normal o defectuosa usando el score maximo del mapa de anomalia, con un throughput de aproximadamente 1,06 FPS suficiente para inspeccion por muestreo.
- Control de calidad en fabricacion electronica de bajo volumen: al ejecutarse sobre un SoC AM67A/J722S, permite desplegar inspeccion automatizada en estaciones compactas sin servidor GPU.
- Segmentacion y localizacion de defectos: el mapa de 64x64 reescalado a 256 permite senalar la region sospechosa para revision humana o para recorte y analisis posterior.
- Clasificacion por categoria de placa: los cuatro modelos PCB1–PCB4 permiten seleccionar el detector adecuado segun el tipo de placa que entra en la linea.
- Prototipado de sistemas de vision industrial en entornos educativos o de competicion: el paquete incluye scripts de descarga con verificacion SHA256 y extraccion, lo que facilita la reproducibilidad.
- Validacion de pipelines TIDL en hardware TI: los artefactos compilados sirven como referencia para medir el reparto de carga entre C7x/MMA y Arm A53 en redes de deteccion de anomalias.
- Deteccion de anomalias en otros dominios industriales: la metodologia EfficientAD-S es transferible a otros datasets de inspeccion, aunque estos pesos concretos estan entrenados solo para PCB de VisA.

## Benchmarks y rendimiento

Resultados publicados en la model card, medidos en la placa O1 con un conjunto de test de 240 imagenes (30 normales y 30 defectuosas por PCB, procedentes del split de test de VisA, en modo offline):

| Metrica | Valor |
|---|---|
| AUROC de imagen (media de 4 categorias) | 0,9881 |
| AUROC de imagen agrupado (pooled) | 0,9883 |
| AUROC de pixel | 0,9945 |
| AU-PRO@0.3 | 0,9448 |
| Latencia por imagen | ~945 ms |
| Throughput | ~1,06 FPS |

No se han publicado resultados comparativos frente a otros modelos en la informacion disponible.

## Requisitos de hardware

- Ejecucion nativa: placa T3 Gemstone O1 con SoC TI AM67A/J722S y runtime TIDL 11.0; se requieren permisos de root para TIDL.
- Memoria: el repositorio completo ocupa 0,3 GB; cada tar pesa 76.759.040 bytes y se descomprime en el directorio `model/tidl16_pcbN/`. No se especifica VRAM porque el despliegue es sobre acelerador integrado, no sobre GPU.
- Alternativa en otras maquinas: los archivos ONNX incluidos en cada tar pueden ejecutarse con onnxruntime CPU, sin aceleracion TIDL.
- GPU recomendadas: no aplica; el modelo esta disenado para C7x/MMA y CPU Arm.
- Opciones de despliegue: runtime TIDL 11.0 sobre AM67A/J722S, u onnxruntime CPU para los grafos ONNX.
- Latencia y throughput: aproximadamente 945 ms por imagen y 1,06 FPS en la placa O1, segun la model card.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| T3 EfficientAD-S PCB (este) | no disponible | 256x256 RGB, mapa 64x64 | AUROC imagen 0,9881; ~945 ms/imagen en O1 | MIT (pesos teacher Apache-2.0) | Hugging Face, 4 tar TIDL |
| EfficientAD original (nelson1425) | no disponible | 256x256 RGB | referencia del metodo (WACV 2024) | Apache-2.0 | GitHub |
| Otros detectores de anomalias en VisA | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes en la informacion proporcionada para una comparativa numerica con alternativas concretas.

## Limitaciones y advertencias

- Los artefactos TIDL solo funcionan en TI AM67A/J722S con runtime TIDL 11.0; fuera de esa plataforma hay que usar los ONNX con onnxruntime CPU.
- Cada modelo esta entrenado exclusivamente para una categoria de PCB de VisA (PCB1–PCB4); no se ha validado su generalizacion a otros tipos de placa ni a dominios distintos.
- El entrenamiento uso solo imagenes normales de VisA; el rendimiento depende de la similitud entre las imagenes de produccion y la distribucion de VisA.
- El throughput de aproximadamente 1,06 FPS limita su uso a inspeccion por muestreo o lineas lentas, no a inspeccion en tiempo real de alta velocidad.
- Riesgo de falsos positivos y negativos inherente a la umbralizacion del score de anomalia; los umbrales deben calibrarse con datos propios.
- La licencia MIT cubre el codigo y los archivos del modelo, pero los pesos teacher derivados de EfficientAD estan bajo Apache-2.0 y los datos VisA bajo CC BY 4.0, con obligaciones de atribucion.
- No se han publicado datos de sesgo, robustez ante cambios de iluminacion o camara, ni evaluaciones fuera del conjunto de test de VisA.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validacion externa de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/manil-max/t3-efficientad-pcb
- EfficientAD (codigo de referencia): https://github.com/nelson1425/EfficientAD
- Paper EfficientAD (WACV 2024): Batzner, Heckler, Konig, "EfficientAD: Accurate Visual Anomaly Detection at Millisecond-Level Latencies"
- Dataset VisA / SPot-the-Difference: https://github.com/amazon-science/spot-diff
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
