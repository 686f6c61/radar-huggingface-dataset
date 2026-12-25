# Fumiipo2/ocula-eye-state-mobilenetv2

## Resumen

Ocula Eye-State MobileNetV2 es un clasificador de imagen binario publicado por Fumiipo2 que determina si un ojo recortado esta abierto o cerrado. Se basa en MobileNetV2 con transfer learning desde ImageNet y un cabeza de clasificacion binaria, ajustado sobre el MRL Eye Dataset (24.000 muestras equilibradas con particion agrupada por sujeto) y exportado como ONNX cuantizado dinamicamente a INT8 con un tamano de 2,32 MB.

El modelo resuelve la deteccion de fatiga y el seguimiento de la mirada en entornos con recursos limitados: al ser un ONNX INT8 de 2,32 MB con entrada de 64x64 pixels, puede ejecutarse integramente en el navegador mediante onnxruntime-web (WASM) o en dispositivos edge sin aceleracion dedicada. Es relevante por su enfoque de inferencia 100% en cliente, sin envio de imagenes a servidores, y por su evaluacion estricta en sujetos no vistos durante el entrenamiento.

La salida es una probabilidad unica (`open_prob`) en el rango [0,0, 1,0], con un umbral sugerido de 0,45 por el autor. El modelo no es un dispositivo medico certificado y esta pensado para investigacion, educacion y prototipado de bienestar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MobileNetV2 (transfer learning desde ImageNet con cabeza binaria) |
| Parametros totales | no disponible (peso del fichero INT8: 2,32 MB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision; entrada de imagen 3x64x64) |
| Tipos de cuantizacion | INT8 con cuantizacion dinamica (ONNX opset 14) |
| Idiomas soportados | no aplica (clasificacion de imagen, sin texto) |
| Licencia | MIT |
| Formato de pesos | ONNX (INT8 cuantizado dinamicamente) |

Datos adicionales de la model card: entrada `input` de tipo `float32[batch, 3, 64, 64]` con valores en [0,0, 1,0] y normalizacion de ImageNet integrada en el grafo; salida `open_prob` de tipo `float32[batch, 1]` con la probabilidad de ojo abierto.

## Arquitectura y entrenamiento

El modelo parte de una MobileNetV2 preentrenada en ImageNet y anade una cabeza de clasificacion binaria. La entrada es una imagen RGB de 64x64 pixels a la que la normalizacion de ImageNet se ha incorporado dentro del grafo ONNX, de modo que el consumidor solo debe escalar los pixeles a [0,0, 1,0]. El fichero se exporta a ONNX opset 14 y se cuantiza dinamicamente a INT8, reduciendo el peso a 2,32 MB para habilitar inferencia en navegador y dispositivos edge.

El entrenamiento se realizo sobre el MRL Eye Dataset con 24.000 muestras equilibradas y una particion agrupada por sujeto (`GroupShuffleSplit` por identificador de sujeto), lo que evita fuga de informacion entre conjuntos. La model card no detalla el numero de epocas, el optimizador, la tasa de aprendizaje ni si se aplicaron tecnicas de aumento de datos o regularizacion adicionales. No se menciona RLHF ni DPO, al tratarse de una tarea de vision supervisada.

## Capacidades

- Clasificacion binaria de estado ocular: devuelve `open_prob` como probabilidad de ojo abierto (0 cerrado, 1 abierto).
- Deteccion de fatiga y somnolencia a partir de recortes de ojos, util en sistemas de seguimiento de alerta del conductor.
- Inferencia local en navegador mediante onnxruntime-web (WASM) y en dispositivos edge sin acelerador dedicado.
- Flujo de preprocesado sencillo: conversion a grises y de nuevo a RGB, redimensionado a 64x64 y escalado a [0,0, 1,0].
- No soporta tool calling, agentes, generacion de texto ni capacidades multilingues, al ser un clasificador de imagen puro.
- No dispone de modo thinking ni capacidades de audio o video propias; el analisis temporal (parpadeo, cierre prolongado) debe construirse externamente sobre las predicciones por frame.

## Casos de uso

- Deteccion de fatiga en vehiculos: integrar el modelo en un pipeline de camara frontal que recorta cada ojo y calcula la probabilidad de cierre; su baja latencia en edge permite estimar la tasa de parpadeo y la duracion del cierre en tiempo real.
- Bienestar digital en el navegador: una aplicacion web que usa onnxruntime-web puede procesar fotogramas del usuario en cliente sin enviar imagenes a un servidor, adecuada para recordatorios de descanso visual o sesiones de relajacion.
- Prototipado de interfaces de accesibilidad: control por parpadeo para usuarios con movilidad reducida, combinando la probabilidad de ojo abierto con umbrales configurables y filtros temporales.
- Seguimiento de atencion en entornos formativos: detectar cierres oculares prolongados en sesiones online para medir fatiga durante clases largas o tareas de concentracion.
- Sistemas de control de presencia en pantallas: activar o suspender una interfaz cuando el usuario aparta la mirada o cierra los ojos durante intervalos configurados.
- Investigacion sobre procesado de imagen en edge: punto de partida para comparar rendimiento onnxruntime-web frente a onnxruntime nativo en pruebas de latencia y consumo en moviles y microcontroladores.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre un conjunto de test de 6.896 recortes de ojos de sujetos nunca vistos durante el entrenamiento (particion `GroupShuffleSplit` por sujeto):

| Metrica | Valor |
|---|---|
| Accuracy | 97,03 % |
| Precision | 98,77 % |
| Recall | 95,39 % |
| F1 Score | 97,05 % |
| ROC-AUC | 0,9965 |

No se han publicado resultados comparativos frente a otros modelos en la informacion disponible.

## Requisitos de hardware

- Inferencia en ONNX Runtime nativo: el peso INT8 de 2,32 MB necesita muy poca memoria; con la cuantizacion dinastica, la VRAM adicional es marginal y el modelo entra en cualquier GPU, incluida una RTX 3050 o integradas.
- Inferencia en navegador: funciona con onnxruntime-web y el ejecutor WASM, sin GPU dedicada obligatoria; en CPUs modernas el coste por imagen de 64x64 es lo bastante bajo para procesar fotogramas a tasa de camara.
- GPU recomendadas: no requiere GPU dedicada; en entornos de servidor puede ejecutarse en CPU con ONNX Runtime, y en GPU conviene usar TensorRT para mayor throughput.
- Cabida en consumer GPU: si, con amplio margen, en cualquier tarjeta compatible con ONNX Runtime; tambien cabe en SoCs edge y moviles via WASM o ejecutores nativos.
- Opciones de despliegue: onnxruntime (Python, C, C++), onnxruntime-web (WASM) en navegador y edge; llama.cpp, vLLM, Ollama y TGI no aplican, al no ser un modelo generativo de texto.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Arquitectura | Tamano del peso | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ocula Eye-State MobileNetV2 (INT8) | MobileNetV2 binaria | 2,32 MB | ONNX INT8 | MIT | Hugging Face, app web y GitHub |
| Clasificadores CNN de ojos genericos | no disponible | no disponible | no disponible | no disponible | no disponible |
| Modelos de deteccion de fatiga por landmarks faciales | no disponible | no disponible | no disponible | no disponible | no disponible |

En la informacion disponible no constan modelos comparables de la misma tarea con parametros y metricas publicados.

## Limitaciones y advertencias

- No es un dispositivo medico certificado: el autor indica que esta destinado a investigacion, educacion y prototipado de bienestar, no a diagnostico clinico ni a sistemas de seguridad criticos.
- Riesgo de alucinacion no aplica en sentido generativo, pero puede producir clasificaciones erroneas cuando el recorte no contiene un ojo real o presenta oclusiones graves; el umbral 0,45 sugerido por el autor debe calibrarse por caso de uso.
- Depende del dominio del MRL Eye Dataset: condiciones de iluminacion, camaras o gafas distintas a las del dataset pueden degradar la precision; no se reportan resultados fuera de dominio.
- Entrada fija de 64x64: recortes de baja resolucion o mal encuadrados limitaran el rendimiento; no hay deteccion de ojo, solo clasificacion sobre el recorte suministrado.
- La metrica de recall (95,39 %) es inferior a la precision (98,77 %), por lo que los falsos negativos (ojos cerrados clasificados como abiertos) son mas frecuentes; en aplicaciones de fatiga conviene ajustar el umbral a la baja.
- No se reportan sesgos por genero, edad o etnia; faltan datos de evaluacion en subpoblaciones.
- No se especifica la composicion etnica y demografica del MRL Eye Dataset en esta model card.
- Licencia MIT: permite uso comercial con atribucion, sin garantias implicitas.
- El numero de descargas y likes del repositorio es 0 en el momento de la redaccion, por lo que no existe validacion de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Fumiipo2/ocula-eye-state-mobilenetv2
- Aplicacion web Ocula: https://fumi4096.github.io/Ocula/
- Repositorio y cuaderno de entrenamiento: https://github.com/FumI4096/Ocula
