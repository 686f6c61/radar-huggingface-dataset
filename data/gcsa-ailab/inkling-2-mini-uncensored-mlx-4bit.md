# GCSA-AiLab/Inkling-2-Mini-Uncensored-MLX-4bit

## Resumen

Inkling-2-Mini-Uncensored-MLX-4bit es una cuantización en 4 bits para el framework MLX del modelo multimodal Inkling-2-Mini, desarrollado originalmente por Thinking Machines. La versión publicada por GCSA-AiLab aplica una modificación de comportamiento de rechazo (etiquetada como "uncensored" mediante la herramienta abliterix) y empaqueta los pesos en formato MLX safetensors para su ejecución en hardware Apple Silicon.

El modelo base es una arquitectura MoE (mixture of experts) multimodal con pipeline image-text-to-text, lo que permite procesar entradas combinadas de imagen y texto. La cuantización en 4 bits reduce el repositorio a unos 16,105 GiB (17,3 GB en disco), lo que facilita su despliegue en equipos con memoria unificada de Apple. Es relevante para desarrolladores que necesitan un VLM MoE ejecutable localmente en Mac sin depender de GPU dedicadas, aunque con las advertencias propias de un modelo con salvaguardas debilitadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE multimodal (image-text-to-text), framework MLX |
| Parametros totales | no disponible (el recuento del repo no está verificado; el autor no publica cifra) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits (etiqueta "4bit"); expertos en NVFP4 (capas 0-19) y MXFP8 (capas 20-23) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors MLX (4 archivos de pesos, ~16,105 GiB) |

## Arquitectura y entrenamiento

El modelo base, thinkingmachines/Inkling-2-Mini, emplea una arquitectura MoE con capacidad multimodal de entrada imagen-texto, según las etiquetas del repositorio (`moe`, `multimodal`, `image-text-to-text`, `inkling2_loop`). La variante aquí descrita es una cuantización de 4 bits realizada con MLX-VLM: las capas de texto no expertas se etiquetan como 4 bits, mientras que los expertos conservan NVFP4 en las capas 0-19 y MXFP8 en las capas 20-23, según indica la model card.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO. La modificación "uncensored" se aplica mediante abliterix, una técnica de ablación de direcciones de rechazo en los pesos; la model card advierte que estos cambios pueden debilitar las salvaguardas y recomienda revisar la calidad y seguridad de las salidas para cada tarea.

## Capacidades

- Generación de texto conversacional multi-turno (pipeline `conversational`).
- Procesamiento multimodal imagen-texto (entrada de imagen junto a texto).
- Arquitectura MoE con enrutamiento por expertos.
- Compatible con el runtime MLX-VLM para Apple Silicon.
- Comportamiento de rechazo modificado (abliterated), orientado a reducir negativas del modelo.
- No se documentan capacidades de tool calling, agentes, matemáticas, código ni modo de razonamiento explícito en la información disponible.

## Casos de uso

- Análisis de imágenes en local en Mac: el modelo puede recibir una imagen y texto asociado para descripción o preguntas sobre el contenido, ejecutándose íntegramente en memoria unificada de Apple Silicon gracias al formato MLX 4 bits.
- Prototipado de asistentes conversacionales multimodales: útil para desarrolladores que quieren iterar sobre un VLM MoE sin infraestructura de GPU dedicada, usando el runtime MLX-VLM.
- Investigación sobre alineación y comportamiento de rechazo: la variante abliterated permite estudiar cómo cambia la tasa de negativas respecto al modelo base en tareas de evaluación de seguridad.
- Evaluación de cuantización MoE en 4 bits: sirve como caso de estudio de cómo se comportan expertos en NVFP4/MXFP8 frente a capas de texto en 4 bits en un mismo modelo.
- Pruebas de pipeline image-text-to-text en entornos de desarrollo con `pipeline_tag` compatible con Hugging Face.
- Generación de texto conversacional en aplicaciones de escritorio para macOS donde no se desea enviar datos a la nube.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Repositorio en disco: ~16,105 GiB (17,3 GB) para los 4 archivos de pesos más ficheros auxiliares.
- Memoria en tiempo de ejecución: no disponible; el tamaño en disco excluye la memoria del runtime, según advierte la model card.
- Hardware objetivo: Apple Silicon (formato MLX), con runtime MLX-VLM compatible con Inkling 2.
- GPU dedicadas (A100, H100, RTX 4090): no aplica directamente, al ser pesos MLX; no se documenta compatibilidad con backends CUDA.
- Opciones de despliegue: MLX / MLX-VLM; no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Inkling-2-Mini-Uncensored-MLX-4bit | no disponible | no disponible | Apache-2.0 | MLX safetensors 4 bits | Variante abliterated, solo Apple Silicon |
| thinkingmachines/Inkling-2-Mini (base) | no disponible | no disponible | no disponible | no disponible | Modelo original sin modificar salvaguardas |
| GCSA-AiLab/Inkling-2-Mini-Uncensored-MLX | no disponible | no disponible | Apache-2.0 | MLX safetensors | Versión previa sin cuantizar en 4 bits |

No se dispone de datos de benchmarks ni de parámetros para establecer comparaciones cuantitativas con alternativas de la misma categoría.

## Limitaciones y advertencias

- La modificación "uncensored" debilita las salvaguardas del modelo base; la model card pide revisar la calidad y seguridad de las salidas para cada tarea.
- No debe usarse como filtro de seguridad, según la propia model card.
- Riesgo de alucinación no cuantificado; no hay benchmarks publicados.
- Idiomas soportados no documentados; no se garantiza cobertura multilingüe.
- Solo compatible con runtime MLX-VLM para Inkling 2; no se documenta funcionamiento en otros backends.
- El tamaño en disco no incluye la memoria del runtime; la model card advierte que una descarga correcta no garantiza que el modelo se ejecute.
- La licencia Apache-2.0 obliga a conservar avisos de licencia, copyright y atribución al redistribuir; el software de runtime tiene sus propios términos.
- Debe respetarse la Acceptable Use Policy de Thinking Machines y la legislación aplicable.
- El recuento de parámetros del repositorio no está verificado; no debe inferirse tamaño de pesos ni VRAM a partir de él.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/GCSA-AiLab/Inkling-2-Mini-Uncensored-MLX-4bit
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Versión MLX sin cuantizar: https://huggingface.co/GCSA-AiLab/Inkling-2-Mini-Uncensored-MLX
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
- Acceptable Use Policy: https://thinkingmachines.ai/model-acceptable-use-policy/
- Documentación en inglés: https://huggingface.co/GCSA-AiLab/Inkling-2-Mini-Uncensored-MLX-4bit/blob/main/docs/en.md
