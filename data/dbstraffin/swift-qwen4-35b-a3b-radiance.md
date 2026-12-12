# dbstraffin/Swift-Qwen4-35B-A3B-Radiance

## Resumen

Swift-Qwen4-35B-A3B-Radiance es un repositorio de cuantizacion publicado por el usuario dbstraffin que contiene contenedores en formato `.rad` (Radiance) del modelo ukisai/Swift-Qwen4-35B-A3B, un finetune en bf16 de Qwen/Qwen4-35B-A3B. El modelo subyacente es un transformer de tipo mixture-of-experts (MoE) con 35.000 millones de parametros totales y 3.000 millones de parametros activos por token, segun la nomenclatura del identificador (A3B). El repositorio no distribuye pesos nuevos ni un modelo entrenado desde cero: distribuye artefactos de cuantizacion optimizados para servir el modelo en una unica tarjeta AMD R9700 (tp1).

La relevancia de este repositorio es operativa mas que cientifica. El autor disena la estructura para que sea agnostica al tamano: cada variante de cuantizacion ocupa un subdirectorio independiente, de modo que anadir un nuevo nivel de compresion no requiere crear un repositorio nuevo. En la fecha de publicacion solo esta disponible la variante `iq4r-v4/`, descrita como un build hibrido IQ4R-V4 con variantes de drafter MTP y DFlash2.

El pipeline declarado es image-text-to-text, lo que indica que el modelo base admite entrada de imagen y texto, aunque la model card no detalla la arquitectura de vision ni la composicion del dataset de entrenamiento. La licencia es Apache 2.0 y el repositorio no registra descargas ni interacciones en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mixture-of-experts), segun el identificador A3B del modelo base; detalles no disponibles |
| Parametros totales | 35.000 millones (35B, segun el identificador) |
| Parametros activos | 3.000 millones (3B, segun el identificador A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ4R-V4 (build hibrido); unica variante publicada en `iq4r-v4/` |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Contenedores `.rad` (Radiance), no safetensors ni GGUF |
| Modelo base | ukisai/Swift-Qwen4-35B-A3B (finetune bf16 de Qwen/Qwen4-35B-A3B) |
| Herramienta de conversion/servicio | radiance >= 2.6.0 |
| Layout de despliegue | Una sola tarjeta (tp1), AMD R9700 |

## Arquitectura y entrenamiento

El modelo subyacente es un finetune en bf16 de Qwen/Qwen4-35B-A3B, identificado por su nomenclatura como un MoE con 35B de parametros totales y 3B activos. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF o DPO, ni sobre innovaciones de atencion o decodificacion del modelo base. La model card del repositorio Radiance no documenta el proceso de entrenamiento del finetune, solo el proceso de cuantizacion.

La contribucion tecnica del repositorio es la cuantizacion IQ4R-V4 en contenedores `.rad`, con dos variantes de drafter (MTP y DFlash2) orientadas a decodificacion especulativa. El autor indica que las "Grams" de calibracion son agnosticas al objetivo, es decir, que el corpus de calibracion no depende del hardware de destino. La model card menciona que la procedencia, el corpus de calibracion, el censo de outliers, la tabla de calidad KL y la tabla de benchmarks estan pendientes de finalizacion y se anadiran proximamente, por lo que no hay datos verificables de perdida de calidad por cuantizacion.

## Capacidades

- Generacion de texto y razonamiento: heredadas del modelo base Qwen4-35B-A3B; el repositorio no documenta capacidades adicionales.
- Entrada multimodal imagen-texto: el pipeline declarado es image-text-to-text, por lo que se espera soporte de vision, aunque no se detalla la arquitectura del encoder visual.
- Decodificacion especulativa: las variantes de drafter MTP y DFlash2 del build IQ4R-V4 estan disenadas para acelerar la generacion mediante prediccion especulativa de tokens.
- Tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible; el repositorio no declara idiomas.
- Modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Despliegue en hardware AMD de una sola tarjeta: el repositorio esta disenado explicitamente para servir el modelo en una unica AMD R9700 con layout tp1, lo que permite ejecutar un MoE de 35B en una estacion de trabajo con GPU AMD en lugar de requerir un cluster multi-GPU.
- Inferencia de bajo coste con MoE disperso: al activar solo 3B de parametros por token, el modelo resulta adecuado para cargas de generacion de texto donde el coste por token es critico, siempre que el hardware disponga de memoria suficiente para los pesos cuantizados.
- Aceleracion con decodificacion especulativa: las variantes de drafter MTP y DFlash2 permiten reducir la latencia en tareas de generacion interactiva, como asistentes conversacionales o autocompletado, al predecir varios tokens por paso.
- Procesamiento de documentos con imagen y texto: dado el pipeline image-text-to-text, el modelo puede emplearse para extraer y razonar sobre contenido de capturas, formularios o diagramas combinados con instrucciones textuales.
- Evaluacion de calidad de cuantizacion: el repositorio sirve como banco de pruebas para medir la perdida KL y la degradacion de perplexidad al pasar de bf16 a IQ4R-V4, util para equipos que investigan tecnicas de compresion.
- Estandarizacion de artefactos en pipelines internos: la estructura de subdirectorios por tamano permite a un equipo mantener multiples niveles de cuantizacion del mismo modelo bajo un unico repositorio y una unica imagen de `radiance`, simplificando la gestion de versiones.
- Prototipado de asistentes multimodales en entornos con restricciones de VRAM: la cuantizacion a 4 bits reduce la huella de memoria frente a bf16, lo que facilita iterar sobre prototipos sin acceso a GPUs de gama alta.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que la tabla de calidad KL y la tabla de benchmarks estan pendientes de finalizacion.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita. Para un MoE de 35B en cuantizacion de 4 bits, la huella de pesos se situa teoricamente en torno a 17-20 GB, pero el repositorio no publica la cifra exacta ni el overhead de los drafters.
- GPU objetivo: una unica AMD R9700, segun la model card (layout tp1).
- Compatibilidad con GPU de consumo: no confirmada; el autor solo valida la R9700 y no menciona tarjetas NVIDIA ni otras AMD.
- Opciones de despliegue: `radiance >= 2.6.0`, usando la misma imagen para convertir y servir; se requiere el yaml de servicio especifico de cada variante.
- vLLM, llama.cpp, Ollama o TGI: no disponibles para este formato; los contenedores `.rad` no son compatibles con esos runners segun la informacion proporcionada.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|---|
| Swift-Qwen4-35B-A3B-Radiance (este) | 35B | 3B | no disponible | Apache 2.0 | `.rad` | Repositorio Hugging Face, 0 descargas |
| ukisai/Swift-Qwen4-35B-A3B | 35B | 3B | no disponible | no disponible | bf16 | Modelo base del que deriva este repositorio |
| Qwen/Qwen4-35B-A3B | 35B | 3B | no disponible | no disponible | no disponible | Modelo original del que deriva el finetune |

No se dispone de datos de rendimiento para establecer una comparativa cuantitativa con alternativas de la misma categoria. La comparacion se limita a la relacion de derivacion entre los tres artefactos.

## Limitaciones y advertencias

- Model card incompleta: el autor declara que la procedencia, el corpus de calibracion, el censo de outliers, la tabla de calidad KL y la tabla de benchmarks estan pendientes, por lo que no es posible evaluar la perdida de calidad introducida por la cuantizacion IQ4R-V4.
- Sin validacion independiente: el repositorio registra 0 descargas y 0 likes, y no hay evidencia de uso o evaluacion por terceros.
- Dependencia de herramienta propietaria del formato: los contenedores `.rad` requieren `radiance >= 2.6.0`; no son cargables con vLLM, llama.cpp, Ollama ni TGI, lo que limita la portabilidad.
- Restriccion de hardware: el layout esta validado solo para una AMD R9700 en tp1; no se documenta compatibilidad con NVIDIA, multiples GPU ni otras arquitecturas AMD.
- Idiomas no declarados: se desconoce el soporte multilingue real del finetune.
- Riesgo de alucinacion: inherente a los modelos generativos; no cuantificado en esta ficha por ausencia de evaluaciones.
- Sesgos: no documentados en la informacion proporcionada.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base y el finetune intermedios podrian tener condiciones adicionales no reflejadas en este repositorio; conviene verificar las licencias de ukisai/Swift-Qwen4-35B-A3B y Qwen/Qwen4-35B-A3B antes de desplegar en produccion.
- Fecha de creacion futura: el repositorio figura creado el 2026-12-12, lo que sugiere metadatos inconsistentes o un entorno de publicacion no convencional; conviene tratarlo con cautela.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/dbstraffin/Swift-Qwen4-35B-A3B-Radiance
- Modelo base del finetune: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- Modelo original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Herramienta Radiance: no disponible (no se proporciona URL en la informacion)
