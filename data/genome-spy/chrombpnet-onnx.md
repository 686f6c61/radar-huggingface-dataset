# genome-spy/ChromBPNet-ONNX

## Resumen

ChromBPNet-ONNX es un paquete de 7.560 modelos en formato ONNX derivados de la familia ChromBPNet, una arquitectura de redes neuronales convolucionales (CNN) disenada para predecir accesibilidad de cromatina a partir de secuencia de ADN. Los modelos originales fueron entrenados por el Kundaje Lab con datos de ENCODE, y esta version los convierte a ONNX para su ejecucion tanto en Python (ONNX Runtime) como en navegador (ONNX Runtime Web con WebGPU o WASM). La coleccion cubre 1.512 experimentos, cada uno con cinco pliegues (folds) de validacion cruzada, sumando 7.560 artefactos.

El modelo resuelve una tarea de genomica funcional: dado un fragmento de ADN de 2.114 bases (referencia hg38), predice un perfil de 1.000 posiciones con la distribucion esperada de lecturas de ATAC-seq o DNase-seq, junto con el recuento total esperado en escala logaritmica. Estos son los modelos "nobias", es decir, la variante corregida frente a sesgos de secuencia y de huella de accesibilidad, que separa la senal biologica real del sesgo tecnico del ensayo.

La relevancia actual reside en su portabilidad: al estar en ONNX, permite inferencia en el navegador sin backend, lo que habilita herramientas interactivas de visualizacion genomica (el autor esta vinculado al proyecto GenomeSpy) y despliegues ligeros. El repositorio ocupa 192,9 GB, reflejo de la gran cantidad de modelos incluidos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN (ChromBPNet, variante bias-corrected "nobias") |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 2.114 bases de ADN de entrada; salida de 1.000 posiciones |
| Tipos de cuantizacion | no disponible (pesos en ONNX, presumiblemente float32) |
| Idiomas soportados | no aplica (modelo de genomica, no de lenguaje) |
| Licencia | MIT |
| Formato de pesos | ONNX (ejecutable con ONNX Runtime y ONNX Runtime Web) |

## Arquitectura y entrenamiento

ChromBPNet es una red convolucional de una sola dimension que procesa secuencias de ADN codificadas en cuatro canales (A, C, G, T) con codificacion one-hot. La variante "nobias" incorpora un sesgo de accesibilidad aprendido que se resta de la prediccion, de modo que el perfil de salida refleja la accesibilidad de cromatina atribuible a la secuencia y no a artefactos del ensayo. La salida consta de dos cabezas: `profile_logits` (puntuaciones por posicion para 1.000 bases, que comienzan 557 bases dentro de la ventana de entrada) y `log_counts` (logaritmo de 1 mas el recuento total predicho).

Los modelos originales fueron entrenados por el Kundaje Lab sobre datos de ENCODE para 1.512 experimentos de ATAC-seq y DNase-seq, con cinco particiones (folds) por experimento para validacion cruzada. Esta version no reentrena: exporta los pesos originales a ONNX. No se dispone en la informacion proporcionada de detalles sobre numero de tokens de entrenamiento (no aplica), composicion exacta del dataset ni uso de tecnicas de RLHF/DPO (no aplicables a este dominio).

## Capacidades

- Prediccion de accesibilidad de cromatina a partir de secuencia de ADN para ensayos ATAC-seq y DNase-seq.
- Generacion de perfil posicional de 1.000 bases y recuento total esperado (escala log).
- Modelos corregidos de sesgo ("nobias") que separan senal biologica de artefactos tecnicos.
- Cobertura de 1.512 experimentos con cinco folds cada uno para robustez estadistica.
- Inferencia en Python mediante ONNX Runtime (CPU u otros proveedores).
- Inferencia en navegador mediante ONNX Runtime Web con WebGPU o WASM.
- Manejo de bases desconocidas (N) mediante codificacion de cuatro ceros.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues: es un modelo de genomica, no de lenguaje.

## Casos de uso

- Visualizacion genomica interactiva en navegador: al ejecutarse con ONNX Runtime Web y WebGPU, permite calcular predicciones de accesibilidad en el cliente sin servidor, integrable en herramientas como GenomeSpy para explorar variantes.
- Analisis de variantes no codificantes: comparar la prediccion del modelo sobre la secuencia de referencia y sobre una variante para estimar el impacto funcional sobre la accesibilidad de cromatina.
- Priorizacion de regiones regulatorias: usar el recuento total predicho (`log_counts`) para rankear regiones candidatas en estudios de asociacion o cribados de elementos reguladores.
- Interpretacion de experimentos ENCODE: reproducir y contrastar predicciones para los 1.512 experimentos cubiertos, con cinco folds para estimar incertidumbre.
- Pipelines de inferencia por lotes: ejecutar en Python con ONNX Runtime sobre CPU para procesar grandes conjuntos de secuencias sin dependencia de frameworks de deep learning pesados.
- Educacion y prototipado: el ejemplo incluido en la model card permite validar rapidamente el flujo de entrada/salida con una secuencia sintetica antes de integrar datos reales.
- Despliegue en entornos con recursos limitados: al no requerir GPU dedicada para inferencia basica, puede ejecutarse en contenedores ligeros o en el propio navegador del usuario.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El tamano del repositorio (192,9 GB) corresponde a los 7.560 modelos; cada fold individual es mucho menor, pero no se especifica su tamano exacto.
- GPU recomendadas: no disponible. La model card menciona WebGPU para navegador y CPU para Python, sin recomendar GPU concretas.
- Cabe en GPU de consumo: probablemente si para un fold individual (CNN de genomica de tamano moderado), aunque no se confirma en la informacion disponible.
- Opciones de despliegue: ONNX Runtime (Python, `CPUExecutionProvider` u otros), ONNX Runtime Web (WebGPU o WASM).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ChromBPNet-ONNX | no disponible | 2.114 bases de entrada | Accesibilidad de cromatina (ATAC/DNase) | MIT | Hugging Face (ONNX) |
| ChromBPNet original (Kundaje Lab) | no disponible | 2.114 bases de entrada | Accesibilidad de cromatina | no disponible en la informacion | Hugging Face (Kundaje Lab) |
| Otros modelos de genomica | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento comparativo en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo especifico de genomica: no procesa texto ni lenguaje natural; las filas de idiomas y tool calling no aplican.
- Solo cubre ATAC-seq y DNase-seq para los 1.512 experimentos incluidos; no generaliza a otros ensayos ni a otras especies fuera de las contempladas (referencia hg38 para las coordenadas).
- La entrada debe ser exactamente de 2.114 bases con codificacion one-hot en orden A, C, G, T; bases desconocidas se codifican como ceros.
- Las predicciones son estimaciones estadisticas y no sustituyen validacion experimental.
- Riesgo de sesgo: los modelos se entrenaron con datos ENCODE, con la composicion de tipos celulares y condiciones de dicho consorcio; pueden rendir peor en contextos no representados.
- Riesgo de alucinacion en sentido figurado: el modelo puede producir predicciones plausibles pero incorrectas en regiones fuera de la distribucion de entrenamiento.
- El repositorio es muy grande (192,9 GB); descargar todos los modelos puede ser costoso en almacenamiento y ancho de banda. Se recomienda descargar solo los folds necesarios mediante el manifiesto.
- Licencia MIT para los pesos, lo que permite uso comercial; no obstante, conviene revisar las condiciones de los datos ENCODE originales y las citas conservadas en `source/`.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/genome-spy/ChromBPNet-ONNX
- Modelos originales del Kundaje Lab: https://huggingface.co/kundajelab
- Proyecto GenomeSpy: no disponible en la informacion proporcionada
- Paper de ChromBPNet: no disponible en la informacion proporcionada
- Datos ENCODE: no disponible en la informacion proporcionada
