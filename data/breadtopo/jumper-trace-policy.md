# BreadTopo/jumper-trace-policy

## Resumen

BreadTopo Jumper Trace Policy 2.0 es una política de clonación de comportamiento (behavior cloning) desarrollada por BreadTopo para el seguimiento de cables jumper sobre una protoboard a partir de imágenes. No es un modelo de lenguaje: es una red convolucional feed-forward de 1.138.699 parámetros que, partiendo de un extremo de cable detectado, predice el movimiento a seguir para trazar el cable hasta su otro extremo. Se integra en el pipeline fotográfico de BreadTopo junto con detección de extremos, segmentación de instancias de cables y mapeo de la placa para identificar los dos agujeros que conecta cada jumper.

La versión 2.0 es una release experimental que congela el encoder, el readout de características, la cabeza de acción y la cabeza de distancia de salto de la versión pública 1.0, y entrena únicamente una nueva cabeza de predicción de trayectoria (path head) con 67.848 parámetros. La entrada es un recorte de 128 × 128 píxeles alineado con la dirección de avance, con seis canales: RGB, historial de traza, mapa de calor de extremos candidatos y máscara de instancia del cable objetivo.

Su relevancia es de nicho pero concreta: automatiza una tarea de visión industrial y de electrónica (el trazado de conexiones en protoboard) que normalmente requiere inspección manual, con un modelo lo suficientemente pequeño como para ejecutarse en CPU o GPU de consumo dentro de un pipeline de visión.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Red convolucional feed-forward con bloques convolucionales con stride, un bloque convolucional dilatado y tres cabezas: acción, distancia de salto y predicción de trayectoria de cuatro puntos |
| Parámetros totales | 1.138.699 (67.848 en la cabeza de predicción de trayectoria) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de visión, no de lenguaje); entrada de 128 × 128 píxeles con 6 canales |
| Tipos de cuantización | No disponible |
| Idiomas soportados | en, zh (etiquetas de la model card; el modelo no procesa texto) |
| Licencia | AGPL-3.0 |
| Formato de pesos | PyTorch (`model.pt`), SHA-256 `ea69366668eeecde241cdfca8e1fd891cd86692ed6e2ac1611495112d3536567` |
| Librería | PyTorch |
| Versión pública | 2.0 (experimental) |
| Inicialización | Jumper Trace Policy 1.0 público |

## Arquitectura y entrenamiento

La red procesa un recorte de 128 × 128 píxeles alineado con la dirección actual de avance. La entrada combina RGB (3 canales), historial de traza (1 canal), mapa de calor de extremos candidatos (1 canal) y máscara de instancia del cable objetivo (1 canal). Tres bloques convolucionales con stride y un bloque convolucional dilatado generan un mapa de características; la red lee su ventana central de 5 × 5 y la proyecta a un vector de 256 dimensiones compartido por las tres cabezas. La cabeza de acción puntúa 32 direcciones relativas más las acciones de salto y parada; la cabeza de salto produce un escalar que el controlador usa para estimar la distancia de salto; la cabeza de trayectoria regresa cuatro posiciones 2D en coordenadas normalizadas del recorte, dirigidas a distancias nominales de 8, 16, 24 y 32 píxeles a lo largo del cable (los objetivos más allá del final del cable permanecen en el extremo).

El entrenamiento de 2.0 actualizó solo la cabeza de predicción de trayectoria, partiendo de los pesos congelados de 1.0, con trayectorias sintéticas de cable y máscaras de instancia ground truth. El split de entrenamiento tiene 1.247 imágenes y 5.291 registros de cable; el split de selección de checkpoint tiene 96 imágenes y 416 registros de cable. Configuración: CUDA, 8 épocas, batch size 256, learning rate 0,0003, semilla 0. Se seleccionó el checkpoint de la época 6, con la menor pérdida Smooth L1 de validación en los puntos de trayectoria predichos. Cada ejemplo sitúa el origen de coordenadas en la posición actual del cable y rota la trayectoria anotada al mismo marco que el recorte; la supervisión toma cuatro puntos hacia delante a intervalos nominales de 8 píxeles y aplica pérdida Smooth L1 a los cuatro pares de coordenadas normalizadas. El dataset fijado (`BreadTopo/jumper-tracing`) es la referencia pública de los datos, aunque los checksums por imagen del entrenamiento original no estaban disponibles, por lo que no se pudo establecer igualdad exacta con las entradas leídas en aquella ejecución.

## Capacidades

- Seguimiento de cables jumper sobre protoboard a partir de un extremo detectado, con predicción de movimiento relativo en 32 direcciones, salto y parada.
- Estimación de distancia de salto mediante una cabeza escalar dedicada.
- Regresión de trayectoria de cuatro puntos a distancias nominales de 8, 16, 24 y 32 píxeles.
- Uso de máscara de instancia del cable objetivo como pista para seguir el cable correcto en cruces y zonas de proximidad entre cables.
- Uso de mapa de calor de extremos candidatos para reconocer llegadas y planificar saltos.
- Trazado bidireccional: el controlador combina coincidencias recíprocas y reintenta coincidencias unidireccionales desde el otro extremo, validando con una tolerancia de 12 píxeles en el percentil 90 de distancias al punto más cercano.
- No es un modelo de lenguaje: no tiene capacidades de generación de texto, razonamiento, código, matemáticas, tool calling ni agentes.

## Casos de uso

- Digitalización de prototipos en protoboard: el modelo traza cada jumper desde un extremo detectado hasta su pareja, y el pipeline lo combina con el mapeo de placa para reportar los dos agujeros conectados por cada cable, produciendo una netlist a partir de una fotografía.
- Verificación automática de montajes: comparar la netlist extraída de una foto con el esquema esperado para detectar cables mal colocados en una línea de montaje o en un laboratorio docente.
- Documentación de circuitos: generar diagramas de conexión legibles a partir de fotografías de prototipos, reduciendo el trabajo manual de transcripción de conexiones.
- Inspección de calidad en fabricación de arneses y cableado de baja densidad: el modelo sigue cables individuales usando la máscara de instancia para no confundirlos en cruces, lo que permite auditar continuidad visual.
- Herramientas educativas de electrónica: integrar el trazado automático en una aplicación que muestre al estudiante qué agujeros conecta cada jumper de su montaje.
- Automatización de pruebas en banco: en un pipeline de visión que fotografía la placa antes y después de una modificación, el modelo permite detectar qué conexiones han cambiado comparando las netlists extraídas.
- Reconstrucción de circuitos para mantenimiento: a partir de una foto de un equipo antiguo con cableado punto a punto, extraer las conexiones para documentar o replicar el diseño.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card menciona una evaluación con tres comparativas sobre conjuntos de validación congelados, donde el control usa los pesos públicos 1.0 con trazado basado en acciones y los resultados 2.0 incluyen la nueva predicción de trayectoria y el emparejamiento por trazado inverso, pero el texto proporcionado está truncado y no incluye las cifras.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja. Con 1,14 millones de parámetros en fp32, los pesos ocupan aproximadamente 4,5 MB; la VRAM real vendrá dominada por los tensores de entrada (recortes de 128 × 128 × 6) y el resto del pipeline de visión (detector de extremos y modelo de segmentación), no por esta política.
- GPU recomendadas: cualquier GPU con soporte CUDA, incluidas GTX 1060 o superiores; también es viable en CPU, dado el tamaño del modelo.
- Cabe en GPU de consumo: sí, en cualquier GPU de consumo moderna y en muchas integradas, siempre que el resto del pipeline quepa.
- Opciones de despliegue: PyTorch nativo (el repo usa `library_name: pytorch`); exportación a ONNX o TorchScript sería razonable pero no está documentada en la información disponible. No hay soporte de llama.cpp, Ollama, vLLM ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. No se han identificado en la información proporcionada modelos comparables de trazado de cables en protoboard ni políticas de clonación de comportamiento equivalentes en esta categoría.

## Limitaciones y advertencias

- Release experimental (2.0): el propio autor la etiqueta como tal, por lo que no debe asumirse estabilidad de API ni de comportamiento en producción.
- Dependencia del pipeline: el modelo no funciona de forma aislada; requiere detector de extremos, modelo de segmentación de instancias y mapeo de placa para producir resultados útiles.
- Sin datos de benchmarks publicados en la información disponible: no hay cifras verificables de precisión de trazado ni de tasa de emparejamiento correcto.
- Reproducibilidad del entrenamiento limitada: los checksums por imagen del entrenamiento original no estaban disponibles, por lo que no se pudo verificar igualdad exacta con el dataset público fijado.
- Sesgos conocidos: no disponibles; al ser un modelo de visión entrenado con trayectorias sintéticas y un dataset propio, su generalización a condiciones de iluminación, tipos de cable o densidades de protoboard distintas de las del dataset no está documentada.
- Riesgo de error en cruces: la máscara de instancia es la única pista para seguir el cable correcto cuando varios cables se cruzan o pasan cerca; errores de segmentación pueden propagarse al trazado.
- Límite de pasos y salida de imagen: una trayectoria puede terminar sin encontrar pareja si sale del recorte o agota el presupuesto de pasos, lo que produce coincidencias incompletas.
- Licencia AGPL-3.0: es una licencia copyleft fuerte; el uso comercial es posible, pero la distribución de obras derivadas o el uso como servicio en red puede obligar a liberar el código fuente. Conviene revisar el cumplimiento antes de integrarlo en productos propietarios.
- Tamaño del repo: 0,0 GB según Hugging Face, lo que sugiere que los pesos pueden no estar subidos o son muy pequeños; verificar la disponibilidad real de `model.pt` antes de integrar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/BreadTopo/jumper-trace-policy
- Pesos de inicialización 1.0: https://huggingface.co/BreadTopo/jumper-trace-policy/tree/3ec1c3569cf5a8ade49119e44074c3a19da9aa3f
- Dataset fijado de entrenamiento: https://huggingface.co/datasets/BreadTopo/jumper-tracing/tree/eda7d3d96ada90c85e505888066a7694af0529ce
- Dataset (referencia general): https://huggingface.co/datasets/BreadTopo/jumper-tracing
