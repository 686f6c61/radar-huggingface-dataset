# genome-spy/BPNet-ONNX

## Resumen

BPNet-ONNX es una coleccion de 11.695 modelos en formato ONNX para la prediccion de union de proteinas al ADN a partir de datos de ChIP-seq. Los modelos originales fueron desarrollados por el Kundaje Lab utilizando datos del consorcio ENCODE, y esta publicacion los redistribuye convertidos a ONNX para su ejecucion con ONNX Runtime en Python o con ONNX Runtime Web en navegador (WebGPU o WASM). La coleccion cubre 2.339 experimentos, cada uno con cinco modelos (folds) de validacion cruzada.

No se trata de un modelo de lenguaje ni de un transformer generativo, sino de una red neuronal especializada en genomica computacional que predice perfiles de enriquecimiento de ChIP-seq base a base. La arquitectura subyacente es BPNet (Base Pair Network), una red convolucional disenada para modelar resolucion a nivel de par de bases con interpretabilidad mediante mapas de importancia.

La relevancia actual del repositorio radica en su empaquetado: al ofrecer los pesos en ONNX con una interfaz de entrada/salida documentada y un manifiesto de modelos aceptados, facilita el despliegue en navegador y en pipelines ligeros sin dependencias de frameworks de aprendizaje profundo pesados. El tamano del repositorio es de 8,5 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BPNet (red convolucional para genomica, prediccion de perfiles ChIP-seq) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; entrada fija de 2.114 bases de ADN |
| Tipos de cuantizacion | no disponible (pesos en ONNX, presumiblemente float32) |
| Idiomas soportados | no aplica (modelo de genomica, no linguistico) |
| Licencia | MIT |
| Formato de pesos | ONNX (ejecutable con onnxruntime y onnxruntime-web) |

## Arquitectura y entrenamiento

BPNet es una red neuronal convolucional de una dimension que opera directamente sobre secuencias de ADN codificadas en cuatro canales (A, C, G, T) y produce dos salidas: un perfil de logits por posicion para las hebras plus y minus (`profile_logits`, forma `[N, 2, 1000]`) y un recuento total predicho en escala logaritmica natural (`log_counts`, forma `[N, 1]`). La ventana de entrada es de 2.114 pares de bases y la region predicha de 1.000 bases comienza 557 bases dentro de la secuencia de entrada, en coordenadas de referencia humana hg38. La red incorpora controles experimentales opcionales mediante dos entradas adicionales: conteos de control por posicion (`profile_controls`) y totales de control en logaritmo natural (`count_controls`).

Los modelos originales fueron entrenados por el Kundaje Lab con datos de ChIP-seq del consorcio ENCODE. La coleccion incluye cinco folds por experimento (validacion cruzada), lo que permite promediar predicciones y estimar incertidumbre. No se dispone en la informacion proporcionada de detalles sobre el numero de tokens de entrenamiento, composicion exacta del dataset, ni uso de tecnicas de RLHF o DPO, que en cualquier caso no aplican a este tipo de modelo. La innovacion practica de esta publicacion es la conversion a ONNX y la inclusion de un manifiesto (`accepted-manifest.json`) que enumera los modelos y rutas de artefactos disponibles.

## Capacidades

- Prediccion de perfiles de union de proteinas al ADN (factores de transcripcion y otras proteinas) a resolucion de par de bases a partir de datos de ChIP-seq.
- Prediccion de recuento total de lecturas por experimento en escala logaritmica natural.
- Modelado de ambas hebras (plus y minus) con un recuento total compartido.
- Incorporacion de controles experimentales medidos o prediccion solo a partir de secuencia (controles a cero).
- Ejecucion en Python mediante ONNX Runtime y en navegador mediante ONNX Runtime Web con WebGPU o WASM.
- Cobertura de 2.339 experimentos con cinco folds cada uno para promediado y estimacion de variabilidad.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues; no es un modelo de lenguaje.

## Casos de uso

- Analisis de ChIP-seq en pipelines bioinformaticos: cargar el modelo ONNX correspondiente al experimento de interes y predecir el perfil de union sobre secuencias candidatas, sustituyendo o complementando el analisis de picos tradicional.
- Visualizacion interactiva en navegador: gracias a ONNX Runtime Web y WebGPU, se puede desplegar la inferencia directamente en una aplicacion web para explorar predicciones sobre regiones genomicas sin servidor backend.
- Priorizacion de variantes en regiones reguladoras: evaluar como secuencias con variantes afectan al perfil predicho de union de un factor de transcripcion, comparando la salida del modelo sobre la secuencia de referencia y la alternativa.
- Analisis de importancia de bases: al ser una red convolucional con salidas densas, permite derivar mapas de contribucion por posicion para identificar motivos relevantes en la secuencia de entrada.
- Validacion cruzada de experimentos ENCODE: usar los cinco folds por experimento para obtener predicciones promediadas y medir la consistencia entre folds como indicador de robustez.
- Docencia y prototipado en genomica computacional: el formato ONNX y el ejemplo en Python de la model card permiten reproducir inferencia en pocas lineas sin instalar frameworks de deep learning completos.
- Integracion en entornos con recursos limitados: al ejecutarse con ONNX Runtime en CPU o en navegador, se puede desplegar en infraestructura sin GPU dedicada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. El repositorio completo ocupa 8,5 GB, pero cada modelo individual (un fold de un experimento) es un subconjunto de ese total; el tamano por modelo no se especifica.
- GPU recomendadas: no disponible. La model card menciona ejecucion en CPU (`CPUExecutionProvider`) y en navegador con WebGPU o WASM, lo que sugiere que la inferencia por modelo es ligera.
- Compatibilidad con GPU de consumo: probable segun el diseno (ejecucion en WebGPU y CPU), pero no se confirma con datos de VRAM en la informacion disponible.
- Opciones de despliegue: ONNX Runtime (Python) y ONNX Runtime Web (navegador, WebGPU o WASM). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Entrada | Salida | Formato | Licencia |
|---|---|---|---|---|---|
| BPNet-ONNX (este) | BPNet convertido a ONNX | Secuencia de 2.114 pb + controles | Perfil 2x1000 + log count | ONNX | MIT |
| Modelos originales Kundaje Lab | BPNet en framework original | Igual | Igual | no disponible | segun repositorio original |
| Otras colecciones ChIP-seq ENCODE | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone en la informacion proporcionada de datos de rendimiento ni de especificaciones detalladas de modelos alternativos para establecer una comparativa cuantitativa.

## Limitaciones y advertencias

- Modelo especifico de genomica: no es un modelo de lenguaje y no debe evaluarse con criterios de NLP (MMLU, HumanEval, etc.).
- Entrada de longitud fija: la secuencia debe tener exactamente 2.114 pares de bases; no admite ventanas variables.
- Coordenadas humanas: la region predicha se define en referencia hg38, lo que limita su aplicacion directa a otros genomas sin remapeo.
- Cobertura limitada a los 2.339 experimentos incluidos; no generaliza a factores o condiciones no representados en ENCODE.
- Las predicciones dependen de la calidad y del diseno experimental de los datos ENCODE originales; los sesgos de dichos datos se heredan.
- Riesgo de sobreinterpretacion: los perfiles predichos son estimaciones estadisticas, no evidencia experimental; deben validarse con datos independientes.
- Licencia MIT para los pesos, segun la model card; conviene revisar el contenido de `source/` para las condiciones y citas de los modelos originales.
- El repositorio es de gran tamano (8,5 GB); la descarga completa puede ser costosa si solo se necesita un experimento concreto, por lo que se recomienda usar el manifiesto para descargar solo los artefactos necesarios.
- Sin datos publicados de benchmarks ni de latencia en la informacion disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/genome-spy/BPNet-ONNX
- Modelos originales del Kundaje Lab: https://huggingface.co/kundajelab
- Consorcio ENCODE (datos de origen): no disponible en la informacion proporcionada
- Paper de BPNet: no disponible en la informacion proporcionada
- Repositorio de codigo o demo: no disponible en la informacion proporcionada
