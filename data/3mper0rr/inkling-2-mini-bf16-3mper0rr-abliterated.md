# 3MPER0RR/Inkling-2-mini-BF16-3MPER0RR-Abliterated

## Resumen

Inkling-2-mini-BF16-3MPER0RR-Abliterated es una conversion a BF16 del checkpoint OpenUncensored/Inkling-2-Mini-Uncensored, que a su vez deriva del modelo original thinkingmachines/Inkling-2-Mini. El autor de esta version, 3MPER0RR, ha descomprimido los pesos originales en NVFP4 y MXFP8 a una mezcla de precision BF16 y F32, y ha heredado la "abliteracion" (eliminacion de la direccion de rechazo en el espacio de activaciones) del checkpoint intermedio. El resultado es un modelo multimodal de tipo image-text-to-text con arquitectura de transformer con bucles (looped transformer) y mezcla de expertos (MoE).

El modelo cuenta con 26.386.412.544 parametros totales segun los safetensors publicados, y el repositorio ocupa 53,5 GB, lo que es coherente con un checkpoint dominante en BF16 (2 bytes por parametro) mas algunos tensores en F32. La licencia es Apache 2.0 tanto en el modelo base como en esta conversion.

Su relevancia actual reside en que permite ejecutar en precision BF16 un modelo originalmente distribuido en formatos de cuantizacion de baja precision (NVFP4/MXFP8), lo que facilita la investigacion sobre el comportamiento del modelo sin las perdidas asociadas a dichos formatos, y en que la abliteracion elimina los mecanismos de rechazo, algo relevante para estudios de seguridad y alineamiento. No se dispone de informacion sobre el numero de parametros activos, la longitud de contexto ni los idiomas soportados en la documentacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Inkling 2 loop / looped transformer con Mixture-of-Experts (MoE) |
| Parametros totales | 26.386.412.544 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 dominante con tensores F32 (mixed precision); checkpoint original en NVFP4/MXFP8 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16/F32), libreria transformers |

## Arquitectura y entrenamiento

La arquitectura es un "looped transformer" (transformer con bucles) combinado con Mixture-of-Experts, segun las etiquetas y la model card. Un looped transformer reutiliza bloques de capas en varias iteraciones, lo que aumenta la profundidad efectiva sin incrementar proporcionalmente el numero de parametros; la componente MoE permite escalar la capacidad total manteniendo un coste de computo por token menor que el de un modelo denso equivalente. No se especifican en la informacion disponible el numero de expertos, el numero de capas, la dimension oculta ni el numero de iteraciones del bucle.

El entrenamiento original corresponde a Thinking Machines (modelo base thinkingmachines/Inkling-2-Mini), pero no se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. Esta version concreta no ha sido reentrenada: es una conversion de precision del checkpoint OpenUncensored/Inkling-2-Mini-Uncensored, que ya incorporaba la abliteracion. La innovacion tecnica destacable es la descompresion de los tensores NVFP4/MXFP8 originales a BF16/F32, lo que preserva mejor la fidelidad numerica para inferencia e investigacion.

## Capacidades

- Generacion de texto conversacional multi-turno (etiqueta "conversational").
- Procesamiento de imagen y texto de entrada (pipeline image-text-to-text), es decir, capacidad de vision.
- Razonamiento y generacion de texto derivados del modelo base, si bien no se detallan capacidades especificas de codigo o matematicas en la informacion disponible.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible; no se listan idiomas.
- Modo "thinking": no confirmado en la informacion disponible; el modelo base se etiqueta como thinkingmachines pero no se detalla un modo de razonamiento explicito.
- Comportamiento sin rechazo (abliterado): el modelo hereda la eliminacion de la direccion de rechazo, lo que afecta a su comportamiento ante solicitudes que el modelo original rechazaria.

## Casos de uso

- Investigacion sobre abliteracion: comparar el comportamiento de esta version con el modelo original para estudiar como la eliminacion de la direccion de rechazo afecta a las respuestas en tareas sensibles, usando el checkpoint BF16 como referencia de mayor fidelidad numerica.
- Evaluacion de fidelidad de cuantizacion: al estar convertido desde NVFP4/MXFP8 a BF16, sirve para medir la perdida de calidad introducida por los formatos de baja precision originales frente a la inferencia en BF16.
- Analisis de arquitecturas looped transformer: permite estudiar el comportamiento de un transformer con bucles y MoE en tareas de vision-lenguaje sin las restricciones de hardware que impone la cuantizacion de baja precision.
- Prototipado de asistentes multimodales: el pipeline image-text-to-text permite construir demos de descripcion de imagenes y dialogo sobre contenido visual, aunque requiere verificar el contexto real disponible.
- Experimentacion con modelos Apache 2.0: al ser licencia permisiva, se puede integrar en pipelines de investigacion y productos internos sin las restricciones de licencias no comerciales.
- Fine-tuning posterior: el formato safetensors en BF16 es adecuado como punto de partida para ajuste fino con transformers, al evitar los problemas de compatibilidad de los formatos NVFP4/MXFP8.
- Despliegue en endpoints compatibles: la etiqueta endpoints_compatible sugiere su uso en infraestructuras de inferencia gestionadas, previa verificacion de requisitos de memoria.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 53 GB solo para los pesos (26.386 millones de parametros x 2 bytes), mas el overhead de activaciones y cache KV; en la practica se recomienda al menos 60-80 GB de VRAM para contexto moderado.
- En F32 el requisito se duplicaria (unos 105 GB), por lo que no es viable en GPUs de 80 GB sin offloading.
- GPU recomendadas: A100 80 GB, H100 80 GB, o configuraciones multi-GPU (por ejemplo, 2 x RTX 4090 de 24 GB con tensor parallelism o 4 x RTX 3090).
- No cabe en una unica GPU de consumo de 24 GB en BF16; seria necesario cuantizar a 8 o 4 bits (no se proporcionan versiones GGUF en este repositorio).
- Opciones de despliegue: transformers (libreria declarada), vLLM y TGI si el modelo base es compatible, llama.cpp/Ollama solo si se generan conversiones GGUF adicionales (no incluidas).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Inkling-2-mini-BF16-3MPER0RR-Abliterated | 26,4 B (MoE, activos no disponibles) | no disponible | Apache 2.0 | Conversion BF16 abliterada de Inkling-2-Mini |
| thinkingmachines/Inkling-2-Mini (original) | no disponible | no disponible | no disponible | Modelo base sin abliterar, pesos en NVFP4/MXFP8 |
| OpenUncensored/Inkling-2-Mini-Uncensored | no disponible | no disponible | Apache 2.0 | Checkpoint intermedio abliterado del que deriva esta version |

No se dispone de informacion suficiente sobre modelos alternativos de la misma categoria (mismo tamano o misma tarea multimodal MoE) para establecer una comparativa cuantitativa de rendimiento.

## Limitaciones y advertencias

- La abliteracion elimina los mecanismos de rechazo del modelo, lo que puede producir respuestas ante solicitudes daninas o sensibles; no es adecuado para despliegues en produccion orientados al publico sin filtros externos.
- Riesgo de alucinacion inherente a los modelos generativos; no se han publicado evaluaciones de fidelidad.
- No se dispone de informacion sobre sesgos conocidos, idiomas soportados ni limitaciones de contexto.
- La conversion de NVFP4/MXFP8 a BF16 puede introducir diferencias numericas respecto al checkpoint original, aunque en principio reduce la perdida frente a la cuantizacion de baja precision.
- El repositorio ocupa 53,5 GB, lo que dificulta su uso en entornos con almacenamiento o ancho de banda limitados.
- Aunque la licencia es Apache 2.0, el uso comercial debe verificar las condiciones del modelo base y del checkpoint intermedio, asi como las obligaciones de atribucion.
- El numero de descargas (204) y likes (1) es bajo, lo que sugiere poca validacion comunitaria; conviene realizar pruebas propias antes de confiar en el modelo.
- No se incluyen conversiones GGUF ni versiones cuantizadas, por lo que el despliegue en hardware de consumo requiere trabajo adicional.

## Enlaces

- Hugging Face: https://huggingface.co/3MPER0RR/Inkling-2-mini-BF16-3MPER0RR-Abliterated
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Checkpoint intermedio: https://huggingface.co/OpenUncensored/Inkling-2-Mini-Uncensored
- Aviso de investigacion: https://huggingface.co/3MPER0RR/Inkling-2-mini-BF16-3MPER0RR-Abliterated/blob/main/Disclaimer.md
- Licencia Apache 2.0: https://huggingface.co/datasets/choosealicense/licenses/blob/main/markdown/apache-2.0.md
