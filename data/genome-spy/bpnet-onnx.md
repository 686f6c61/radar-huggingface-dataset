# genome-spy/BPNet-ONNX

## Resumen

BPNet-ONNX es un paquete de 11.695 modelos en formato ONNX derivados de los modelos BPNet originales del Kundaje Lab, entrenados con datos ENCODE para la prediccion de union de proteinas a ADN mediante ChIP-seq. Cubre 2.339 experimentos, con cinco pliegues (folds) por experimento, y esta empaquetado para su ejecucion con ONNX Runtime en Python o con ONNX Runtime Web en navegador (WebGPU o WASM). El repositorio ocupa 8,5 GB y utiliza una licencia MIT.

La relevancia de este lanzamiento radica en su orientacion a la inferencia en el navegador: al convertir los modelos de Keras/TensorFlow originales a ONNX, se habilita el analisis genomico interactivo desde una aplicacion web sin necesidad de infraestructura de servidor. El paquete incluye un manifiesto (`accepted-manifest.json`) que enumera los modelos disponibles y sus artefactos, asi como el codigo y los resultados originales en el directorio `source/`.

Cada modelo procesa secuencias de ADN de 2.114 bases codificadas en cuatro canales float32 (A, C, G, T) y devuelve logits de perfil por posicion (dos hebras, 1.000 posiciones) junto con el logaritmo del conteo total predicho. No es un modelo de lenguaje: es un modelo especializado de biologia computacional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BPNet (red convolucional de base dilatable para perfiles de ChIP-seq, exportada a ONNX) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 2.114 bases de ADN de entrada (ventana fija); 1.000 posiciones de salida a partir de la base 557 (hg38) |
| Tipos de cuantizacion | no disponible (pesos exportados en ONNX; el ejemplo usa float32) |
| Idiomas soportados | no aplica (modelo de genomica, no de lenguaje) |
| Licencia | MIT |
| Formato de pesos | ONNX (ejecutable con ONNX Runtime y ONNX Runtime Web: WebGPU y WASM) |

## Arquitectura y entrenamiento

BPNet es una arquitectura de red convolucional dilatada disenada para predecir perfiles de union de factores de transcripcion a resolucion de base a partir de datos de ChIP-seq. El modelo consume una secuencia de 2.114 bases en codificacion one-hot (cuatro canales A, C, G, T; las bases desconocidas se codifican como cuatro ceros) y produce dos salidas: `profile_logits` con forma `[N, 2, 1000]` para las hebras plus y minus, y `log_counts` con forma `[N, 1]` para el logaritmo natural del conteo total. Las dos hebras comparten un unico conteo total.

Los modelos originales fueron desarrollados por el Kundaje Lab con datos de ENCODE y posteriormente convertidos a ONNX por genome-spy. El paquete incluye 11.695 modelos: cinco pliegues por cada uno de los 2.339 experimentos. El entrenamiento y los detalles completos de los datos originales se conservan en el directorio `source/` del repositorio. No se dispone de informacion sobre el numero de tokens, la composicion del dataset o el uso de tecnicas de ajuste por refuerzo en la informacion proporcionada.

## Capacidades

- Prediccion de perfiles de union de proteinas a ADN (ChIP-seq) a resolucion de base.
- Prediccion del conteo total de lecturas (log-count) para cada region de entrada.
- Codificacion dual de hebras (plus y minus) con conteo compartido.
- Soporte de controles experimentales: entradas `profile_controls` (`[N, 2, 1000]`) y `count_controls` (`[N, 2]`) para incorporar conteos natural-log de control, o ceros para prediccion solo a partir de secuencia.
- Inferencia en Python via ONNX Runtime (`CPUExecutionProvider` en el ejemplo) y en navegador via ONNX Runtime Web con WebGPU o WASM.
- Manejo de bases desconocidas (N) mediante cuatro ceros en la codificacion.
- Procesamiento por lotes (dimension N en todas las entradas y salidas).
- No dispone de capacidades de generacion de texto, razonamiento, codigo ni tool calling.

## Casos de uso

- Visualizacion interactiva de ChIP-seq en el navegador: al exportar a ONNX y soportar ONNX Runtime Web con WebGPU/WASM, una herramienta cliente (como GenomeSpy) puede predecir perfiles de union sin servidor, mostrando el perfil predicho sobre el genoma en tiempo real.
- Analisis de variantes en regiones no codificantes: para cada variante candidata, se evalua la diferencia entre el perfil predicho para la secuencia de referencia y para la alternativa, estimando el efecto sobre la union del factor de transcripcion correspondiente.
- Priorizacion de experimentos ENCODE: con 2.339 experimentos cubiertos por cinco pliegues cada uno, se pueden comparar predicciones entre modelos para seleccionar regiones reguladoras candidatas en estudios de epigenomica.
- Prediccion de solo secuencia cuando no hay controles disponibles: las entradas de control admiten ceros, lo que permite obtener una primera aproximacion de perfil y conteo a partir unicamente de la secuencia de 2.114 bases.
- Control de calidad de datos experimentales: comparar los conteos medidos con la prediccion del modelo para detectar regiones o muestras anomalas en un flujo de ChIP-seq.
- Investigacion reproducible: el manifiesto `accepted-manifest.json` y el directorio `source/` permiten fijar versiones concretas de modelos y pliegues, facilitando la replicacion de resultados en entornos Python o web.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el repositorio total ocupa 8,5 GB, pero los pesos por modelo individual no se detallan. El ejemplo oficial funciona en CPU con `CPUExecutionProvider` y float32.
- GPU recomendadas: no disponible. Al ser modelos ONNX, son compatibles con los backend de ONNX Runtime (CUDA, DirectML, WebGPU) y con ejecucion en CPU.
- Cabida en GPU de consumo: no disponible de forma cuantificada; los modelos individuales son pequenos comparados con LLM, y el ejemplo del autor corre en CPU.
- Opciones de despliegue: ONNX Runtime en Python (CPU y otros proveedores), ONNX Runtime Web para navegador (WebGPU y WASM). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Entrada | Salida | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BPNet-ONNX (este) | Red convolucional dilatada, 11.695 modelos ONNX | 2.114 bases ADN | Perfil 2x1000 + log-count | MIT | Hugging Face, formato ONNX |
| BPNet original (Kundaje Lab) | Red convolucional dilatada | 2.114 bases ADN | Perfil + log-count | no disponible en la informacion | Hugging Face (kundajelab) |
| Otros modelos de union de factores | no disponible | no disponible | no disponible | no disponible | no disponible |

El modelo original del Kundaje Lab es la alternativa directa; la diferencia principal es el formato (native de Keras/TensorFlow frente a ONNX) y el objetivo de despliegue (servidor frente a navegador con WebGPU/WASM).

## Limitaciones y advertencias

- Vendore: el paquete incluye 11.695 archivos ONNX y el repositorio ocupa 8,5 GB; descargar el conjunto completo puede ser costoso, por lo que conviene usar `accepted-manifest.json` para seleccionar solo los modelos necesarios.
- Ventana fija de 2.114 bases: las predicciones fuera de esa ventana requieren desplazar la ventana manualmente; la salida de 1.000 posiciones comienza en la base 557 (coordenadas hg38).
- No es un modelo de lenguaje: no ofrece generacion de texto, razonamiento, tool calling ni capacidades multilingues.
- Riesgo de alucinacion: no aplica en el sentido de LLM, pero las predicciones son aproximaciones estadisticas y deben validarse experimentalmente.
- La predcision depende de los controles: usar ceros en las entradas de control da lugar a predicciones de solo secuencia menos calibradas que las que incorporan controles medidos.
- Codificacion de bases desconocidas como cuatro ceros: secuencias con muchos N pueden degradar la prediccion.
- Licencia MIT en los pesos, con atribucion a los modelos originales del Kundaje Lab; no obstante, el uso comercial de datos ENCODE de origen puede estar sujeto a terminos propios de ENCODE no detallados aqui.
- No se han publicado benchmarks en la informacion disponible, por lo que el rendimiento comparativo frente a los modelos originales del Kundaje Lab no esta verificado en esta ficha.

## Enlaces

- Hugging Face: https://huggingface.co/genome-spy/BPNet-ONNX
- Modelos originales (Kundaje Lab): https://huggingface.co/kundajelab
- Manifiesto de modelos: `accepted-manifest.json` en el repositorio Hugging Face
- Descripciones y resultados originales: directorio `source/` del repositorio
- Licencia: `LICENSE` en el repositorio Hugging Face
