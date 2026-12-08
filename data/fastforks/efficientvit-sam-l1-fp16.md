# fastforks/efficientvit-sam-l1-fp16

## Resumen

efficientvit-sam-l1-fp16 es una conversión a float16 del modelo EfficientViT-SAM-L1 desarrollado originalmente por MIT HAN Lab. EfficientViT-SAM es un modelo de segmentación promptable que combina un encoder de imagen EfficientViT (una familia de arquitecturas transformer eficientes con atención lineal) con un decoder de máscaras estilo SAM (Segment Anything Model). El modelo resuelve la tarea de segmentación de imágenes guiada por prompts (puntos, cajas o máscaras), ofreciendo un coste computacional muy inferior al de SAM original.

Esta ficha concreta corresponde a un artefacto publicado por el usuario fastforks, que convierte los pesos originales en float32 (formato torch pickle) a safetensors float16 sin reentrenamiento. El resultado ocupa 160,9 MB frente a los 190,9 MB del original, con 12 de 465 tensores en float16 y el resto mantenidos en float32 para preservar la precisión numérica.

La relevancia de esta versión es práctica: facilita el despliegue en entornos que consumen safetensors y reduce el tamaño en disco, manteniendo la licencia Apache-2.0 del modelo base. No aporta mejoras de capacidad ni de calidad respecto al original; es un artefacto de empaquetado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | EfficientViT (encoder de imagen) + prompt encoder y mask decoder estilo SAM |
| Parametros totales | no disponible (pesos en fp16: 160,9 MB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, no de texto) |
| Tipos de cuantizacion | float16 (parcial: 12 de 465 tensores en fp16, resto en fp32) |
| Idiomas soportados | no disponible (modelo de visión, sin capacidades lingüísticas) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (fichero `efficientvit-sam-l1-fp16.safetensors`) |

## Arquitectura y entrenamiento

El modelo base EfficientViT-SAM-L1 emplea un encoder de imagen EfficientViT, una arquitectura transformer con atención lineal y bloques convolucionales intercalados que reduce drásticamente el coste de atención frente a los transformers de atención cuadrática. Sobre ese encoder se monta un prompt encoder y un mask decoder heredados del diseño de SAM, que reciben puntos, cajas o máscaras de entrada y producen máscaras de segmentación. El tamaño "L1" corresponde a una variante grande dentro de la familia EfficientViT-SAM.

No se dispone de información sobre el volumen de datos de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o ajuste por preferencias; estos detalles corresponden al modelo original de MIT HAN Lab y no se recogen en la model card de esta conversión. La conversión realizada por fastforks no reentrena el modelo: lee el checkpoint original con `torch.load(weights_only=True)`, lo aplana a safetensors float32 y aplica `convert_fp16.py` conservando en float32 las estadísticas de normalización, embeddings de posición y token, tensores 0-d y 1-d, matrices que float16 alteraría de forma apreciable (|x| > 65504 o error relativo > 1e-3) y todos los tensores bajo `mask_decoder.`, `prompt_encoder.`, `image_encoder.neck.` y las etapas 0 a 4 del backbone. Los nombres de claves, formas y tensores enteros se mantienen inalterados.

## Capacidades

- Segmentación de imágenes promptable: genera máscaras a partir de puntos, cajas delimitadoras o máscaras de entrada.
- Segmentación zero-shot: no requiere ajuste específico por clase ni por dominio para producir máscaras.
- Integración en pipelines de visión: el encoder EfficientViT procesa imágenes y el decoder produce máscaras de resolución completa.
- No soporta generación de texto, razonamiento, código ni matemáticas.
- No dispone de tool calling ni de capacidades de agente.
- No tiene capacidades multilingües ni de audio.
- No incorpora modo de razonamiento extendido ni etiquetas think.

## Casos de uso

- Segmentación interactiva en herramientas de edición de imagen: el usuario marca un punto o dibuja una caja y el modelo devuelve la máscara del objeto, aprovechando el bajo coste del encoder EfficientViT para respuesta casi inmediata.
- Anotación automática de datasets de visión: generar máscaras de preentrenamiento sobre grandes volúmenes de imágenes para acelerar el etiquetado semántico o de instancias.
- Segmentación en dispositivos con recursos limitados: el tamaño reducido de los pesos (160,9 MB en fp16) permite desplegar el modelo en GPUs de consumo e incluso en entornos edge.
- Preprocesado en pipelines de visión por computador: aislar regiones de interés antes de tareas posteriores de clasificación, detección u OCR.
- Segmentación médica o industrial asistida: delimitar regiones en imágenes donde no se dispone de un modelo específico entrenado, usando prompts de caja o punto.
- Investigación en segmentación promptable: servir como baseline eficiente para comparar frente a variantes de SAM de mayor coste computacional.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB para los pesos en fp16 (160,9 MB), más el espacio de activaciones según la resolución de imagen de entrada.
- GPU recomendadas: cualquier GPU con soporte de operaciones float16; no se requiere una GPU de datacenter.
- Cabe en GPU de consumo: sí, en tarjetas como RTX 3060, RTX 4060, RTX 4090 y similares, así como en GPUs integradas con suficiente memoria compartida.
- Opciones de despliegue: el modelo se distribuye como safetensors y depende del runner de fastforks, que repacka y pliega convoluciones en float32; no se indica compatibilidad con vLLM, llama.cpp, Ollama o TGI, que están orientados a modelos de lenguaje.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros / tamano | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| efficientvit-sam-l1-fp16 (este) | 160,9 MB en fp16 | no aplica | Segmentación promptable | Apache-2.0 | Hugging Face (fastforks) |
| mit-han-lab/efficientvit-sam (L1 original) | 190,9 MB en fp32 | no aplica | Segmentación promptable | Apache-2.0 | Hugging Face (MIT HAN Lab) |
| SAM (Meta) | no disponible en la información | no aplica | Segmentación promptable | no disponible en la información | no disponible en la información |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- La conversión a float16 es parcial: 12 de 465 tensores se convierten, el resto permanece en float32, por lo que el ahorro de memoria es moderado y no equivale a una cuantización completa.
- El runner de fastforks computa en float32 los tensores bajo `mask_decoder.`, `prompt_encoder.`, `image_encoder.neck.` y las etapas del backbone; usar otro runtime puede alterar los pesos cargados.
- Es un artefacto de terceros no afiliado a los autores originales; la reproducibilidad depende del commit `3749d1977` del repositorio de fastforks.
- No se han publicado métricas de calidad ni comparaciones con el modelo original en esta conversión.
- Riesgo de alucinación no aplica en el sentido de texto, pero sí puede producir máscaras incorrectas en objetos ambiguos, oclusiones o dominios alejados del entrenamiento.
- Sin información sobre sesgos demográficos o de dominio del modelo base.
- Licencia Apache-2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base de MIT HAN Lab.
- No apto para tareas de lenguaje, razonamiento o agentes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/fastforks/efficientvit-sam-l1-fp16
- Modelo base: https://huggingface.co/mit-han-lab/efficientvit-sam
- Repositorio fastforks: https://github.com/kleinicke/fastforks
- Commit de conversión: `3749d1977` en el repositorio anterior
