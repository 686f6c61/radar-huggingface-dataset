# genome-spy/ChromBPNet-WebGPU

## Resumen

ChromBPNet-WebGPU es un repositorio de pesos del modelo ChromBPNet, una red neuronal de deep learning para genómica que predice la accesibilidad de la cromatina (ATAC-seq y DNase-seq) a partir de secuencias de ADN. Lo publica el usuario `genome-spy` en Hugging Face, pero los modelos originales proceden del Kundaje Lab y se entrenaron con datos de ENCODE. En concreto, se trata de las variantes corregidas por sesgo, denominadas `nobias` en la publicación original.

El repositorio contiene 7.560 archivos de pesos: cinco modelos (folds) para cada una de las 1.512 experiencias disponibles, lo que da un total de 7.560 combinaciones. Los pesos están en formato `.bin` y requieren el runner WebGPU propio de GenomeSpy (`chrombpnet-wgsl@1`), cuyo código no se incluye en el repositorio. Para ONNX Runtime existe un repositorio hermano, ChromBPNet-ONNX.

Su relevancia radica en que permite ejecutar inferencia de modelos genómicos directamente en el navegador mediante WebGPU, sin depender de servidores ni de entornos Python, lo que facilita la visualización interactiva de predicciones de accesibilidad de cromatina en herramientas de genómica como GenomeSpy. El tamaño del repositorio es de 193,4 GB, lo que refleja la gran cantidad de modelos incluidos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal convolucional para genómica (ChromBPNet, tipo CNN con ramas de perfil y conteo) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; entrada fija de 2.114 bases de ADN |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de genómica, no de lenguaje) |
| Licencia | MIT |
| Formato de pesos | `.bin` (requiere runner WebGPU `chrombpnet-wgsl@1`); existe variante ONNX en otro repositorio |

## Arquitectura y entrenamiento

ChromBPNet es una arquitectura de red neuronal convolucional diseñada para predecir perfiles de accesibilidad de la cromatina a partir de secuencias de ADN. El modelo recibe una secuencia de ADN codificada como cuatro canales float32 en orden A, C, G, T (1 para la base coincidente, 0 en caso contrario; las bases desconocidas se codifican con cuatro ceros) y produce dos salidas: `profile_logits` con forma `[1, 1, 1000]`, que contiene las puntuaciones para cada posición de salida, y `log_counts` con forma `[1, 1]`, que representa log(1 + conteo total predicho). Las 1.000 bases predichas comienzan 557 bases dentro de la secuencia de entrada (referencia humana hg38).

Los modelos incluidos son las variantes corregidas por sesgo (`nobias`) del lanzamiento original del Kundaje Lab, entrenadas con datos de ENCODE. El repositorio no proporciona detalles sobre el número de tokens de entrenamiento, la composición exacta del dataset ni si se emplearon técnicas de ajuste como RLHF o DPO, ya que no es un modelo de lenguaje. La innovación técnica destacable es la adaptación de los pesos a un runner WebGPU escrito en WGSL, que permite ejecutar la inferencia en el navegador procesando una secuencia cada vez.

## Capacidades

- Predicción de accesibilidad de la cromatina (ATAC-seq y DNase-seq) a partir de secuencias de ADN.
- Generación de perfiles de accesibilidad a resolución de 1.000 posiciones de salida por secuencia de entrada.
- Predicción de conteo total de lecturas (log-counts) asociado a la secuencia.
- Inferencia en el navegador mediante WebGPU y WGSL, sin necesidad de servidor.
- Cobertura de 1.512 experiencias (combinaciones de tipo celular y ensayo) con cinco folds cada una.
- Procesamiento secuencial de una secuencia de ADN por ejecución del runner.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües, al no ser un modelo de lenguaje.

## Casos de uso

- Visualización interactiva de accesibilidad de cromatina en el navegador: integración con GenomeSpy para mostrar predicciones de ATAC-seq o DNase-seq sobre secuencias genómicas sin infraestructura de servidor, aprovechando el runner WebGPU incluido en la herramienta.
- Análisis de variantes genómicas: comparar la predicción de accesibilidad entre la secuencia de referencia y una secuencia con variantes para evaluar el impacto funcional de mutaciones en regiones reguladoras.
- Priorización de variantes no codificantes: usar las puntuaciones de perfil y log-counts para clasificar variantes según su efecto predicho sobre la accesibilidad de la cromatina en un tipo celular concreto.
- Selección de modelos por tipo celular: elegir entre las 1.512 experiencias disponibles la más adecuada para el tejido o línea celular de interés, con cinco folds para evaluar variabilidad entre modelos.
- Educación y divulgación en genómica: ejecutar predicciones en el navegador del usuario para demostrar conceptos de regulación génica y accesibilidad de cromatina sin instalaciones complejas.
- Integración en pipelines de análisis genómico: descargar pesos concretos mediante `huggingface_hub` y el `manifest.json`, y ejecutarlos con el runner WebGPU o con la variante ONNX en entornos de análisis.
- Desarrollo de herramientas de genómica web: usar los pesos y el manifiesto como base para construir aplicaciones que predicen accesibilidad de cromatina en el cliente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el tamaño de cada modelo individual no se detalla, aunque el repositorio completo ocupa 193,4 GB por contener 7.560 archivos de pesos.
- GPU recomendadas: no disponible; al ejecutarse mediante WebGPU, requiere un navegador y GPU con soporte WebGPU (por ejemplo, Chrome o Edge con GPU compatible).
- Cabe en GPU consumer: no disponible; la inferencia WebGPU está pensada para ejecutarse en el navegador del usuario, pero no se especifican requisitos mínimos de memoria.
- Opciones de despliegue: runner WebGPU `chrombpnet-wgsl@1` de GenomeSpy (código no incluido en el repositorio) y variante ONNX Runtime en el repositorio ChromBPNet-ONNX.
- Latencia y throughput estimados: no disponible; el runner procesa una secuencia cada vez.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ChromBPNet-WebGPU | no disponible | Entrada fija de 2.114 bases | Predicción de accesibilidad de cromatina (ATAC-seq/DNase-seq) | MIT | Hugging Face (genome-spy) |
| ChromBPNet-ONNX | no disponible | Entrada fija de 2.114 bases | Predicción de accesibilidad de cromatina | no disponible | Hugging Face (genome-spy) |
| Modelos originales del Kundaje Lab | no disponible | Entrada fija de 2.114 bases | Predicción de accesibilidad de cromatina | no disponible | Hugging Face (kundajelab) |

## Limitaciones y advertencias

- Sesgos conocidos: los modelos son las variantes corregidas por sesgo (`nobias`), pero no se documentan sesgos específicos en la información disponible.
- Riesgo de alucinación: no aplica en el sentido habitual de modelos de lenguaje, pero las predicciones son estimaciones estadísticas y deben interpretarse con cautela.
- Limitaciones de contexto o idioma: la entrada es una secuencia fija de 2.114 bases de ADN; no procesa secuencias más largas ni otros tipos de datos. Las 1.000 bases predichas comienzan 557 bases dentro de la entrada (hg38).
- Restricciones de licencia: los pesos se distribuyen bajo licencia MIT; los detalles y citas de los modelos originales están en `original-metadata.tar.gz`. No se especifican restricciones adicionales para uso comercial.
- Caveats para producción: los archivos `.bin` requieren el runner WebGPU `chrombpnet-wgsl@1`, cuyo código no está incluido en el repositorio; el runner procesa una secuencia cada vez, lo que limita el throughput; el repositorio completo ocupa 193,4 GB, por lo que conviene descargar solo los modelos necesarios mediante `manifest.json`.
- No es un modelo de lenguaje: no soporta generación de texto, código, tool calling ni capacidades multilingües.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/genome-spy/ChromBPNet-WebGPU
- Repositorio ChromBPNet-ONNX: https://huggingface.co/genome-spy/ChromBPNet-ONNX
- Modelos originales del Kundaje Lab: https://huggingface.co/kundajelab
