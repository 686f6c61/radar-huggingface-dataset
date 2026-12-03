# cocotofficial/Qwen3.5-4B-CoCoT-DPO-v8-equal-Step50-Small-Epoch02-GSPO-Stage1-Step20-ObjectAdv

## Resumen

Qwen3.5-4B-CoCoT-DPO-v8-equal-Step50-Small-Epoch02-GSPO-Stage1-Step20-ObjectAdv es un ajuste fino del modelo Qwen3.5-4B, desarrollado por el usuario cocotofficial, especializado en la generacion de codigo de escenas Three.js a partir de imagenes de referencia ordenadas. El modelo parte del checkpoint cocotofficial/Qwen3.5-4B-CoCoT-DPO-v8-equal-Step50-Small-Epoch02 y aplica 20 actualizaciones adicionales de GSPO (Grouped Sequence Policy Optimization) en una primera etapa de entrenamiento.

La innovacion principal es el uso de ventajas a nivel de objeto (object-level advantages): durante el entrenamiento, los tokens de codigo asociados a un objeto puntuado reciben una ventaja especifica, lo que refina la capacidad del modelo para generar geometria y materiales coherentes con las referencias visuales. Es un modelo de tipo image-text-to-text orientado al razonamiento espacial y a la sintesis de escenas 3D mediante codigo.

Con 5.174.964.736 parametros totales y un repositorio de 10,4 GB en BF16, se distribuye bajo licencia Apache 2.0 y esta pensado para experimentacion en pipelines de generacion de escenas 3D asistida por IA. Su relevancia actual radica en la combinacion de un modelo base Qwen3.5 con tecnicas de RL (GSPO) aplicadas a una tarea multimodal concreta y poco explorada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text), familia Qwen3.5 |
| Parametros totales | 5.174.964.736 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en BF16) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16, archivo unico `model.safetensors`) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Qwen3.5-4B, un transformer multimodal capaz de procesar entradas de imagen y texto (pipeline image-text-to-text). Sobre el checkpoint base cocotofficial/Qwen3.5-4B-CoCoT-DPO-v8-equal-Step50-Small-Epoch02 se aplicaron 20 actualizaciones de Stage 1 con GSPO (Grouped Sequence Policy Optimization), una variante de optimizacion por politica que agrupa secuencias para estabilizar el entrenamiento por refuerzo.

La innovacion tecnica destacada es la asignacion de ventajas a nivel de objeto: los tokens de codigo vinculados a un objeto puntuado reciben una ventaja especifica durante el entrenamiento, lo que dirige la optimizacion hacia la correcta generacion de la geometria y propiedades de cada objeto de la escena Three.js. El checkpoint de partida esta fijado a la revision `34a274c7a740eab1331c24dffa770e1f695099b5`. No se dispone de informacion sobre el volumen de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF/DPO en esta etapa concreta.

## Capacidades

- Generacion de codigo Three.js a partir de imagenes de referencia ordenadas.
- Razonamiento espacial para reconstruir la disposicion de objetos en una escena 3D.
- Procesamiento multimodal image-text-to-text (entrada de imagenes y texto).
- Generacion de escenas 3D mediante codigo JavaScript ejecutable.
- Capacidad conversacional (tag `conversational`).
- Integracion con la libreria transformers y endpoints compatibles.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Modo thinking, vision o audio especial adicional: no disponible en la informacion proporcionada.

## Casos de uso

- Generacion automatica de escenas Three.js: dado un conjunto de imagenes de referencia ordenadas, el modelo produce el codigo JavaScript que reconstruye la escena, lo que permite prototipar entornos 3D sin modelado manual.
- Prototipado rapido de videojuegos y experiencias web: el codigo generado puede integrarse directamente en un proyecto Three.js para iterar sobre la disposicion de objetos y materiales.
- Herramientas de diseno asistido: un disenador sube fotografias de referencia y obtiene una primera version en codigo de la escena, que luego refina manualmente.
- Educacion en graficos 3D: el modelo sirve para generar ejemplos de codigo Three.js a partir de imagenes, utiles en materiales docentes.
- Investigacion en razonamiento espacial multimodal: el checkpoint permite estudiar como las ventajas a nivel de objeto afectan a la fidelidad geometrica de las escenas generadas.
- Pipelines de generacion de contenido 3D: integrado via transformers en un servicio que convierte catalogos de imagenes en escenas web interactivas.
- Evaluacion comparativa de tecnicas de RL (GSPO frente a DPO): sirve como punto de referencia para experimentos de optimizacion por politica en tareas multimodales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 10,4 GB solo para los pesos, mas memoria para el procesador de vision y el contexto, por lo que se recomienda al menos 16-24 GB de VRAM.
- GPU recomendadas: A100, H100 o L40S para despliegue en produccion; RTX 4090 (24 GB) viable en BF16 para inferencia individual.
- GPU de consumo: cabe en RTX 4090 y en GPUs con 24 GB o mas; en tarjetas de 16 GB seria necesario cuantizar, aunque no se publican pesos cuantizados.
- Opciones de despliegue: transformers (libreria indicada), endpoints compatibles; vLLM, llama.cpp, Ollama o TGI no estan confirmados en la informacion disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| Qwen3.5-4B-CoCoT-DPO-v8-...-ObjectAdv | 5.174.964.736 | no disponible | Apache 2.0 | Three.js desde imagenes con GSPO |
| cocotofficial/Qwen3.5-4B-CoCoT-DPO-v8-equal-Step50-Small-Epoch02 (base) | no disponible | no disponible | Apache 2.0 | Checkpoint de partida, sin etapa GSPO |
| Qwen3.5-4B (modelo original de la familia) | no disponible | no disponible | no disponible | Modelo base multimodal generalista |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo experimental de un autor individual (cocotofficial) con solo 34 descargas y 2 likes; no cuenta con validacion de la comunidad.
- Especializado en una tarea muy concreta (Three.js desde imagenes); su rendimiento fuera de ese dominio no esta documentado.
- No se han publicado benchmarks, por lo que no hay evidencia cuantitativa de calidad.
- Riesgo de alucinacion en la generacion de codigo: puede producir APIs de Three.js inexistentes o geometria incoherente con las referencias.
- Idiomas soportados no documentados; el uso en castellano no esta verificado.
- Longitud de contexto no disponible, lo que dificulta planificar escenas complejas con muchas referencias.
- Licencia Apache 2.0 permite uso comercial, pero al derivar de Qwen3.5 conviene verificar las condiciones del modelo base original.
- No se publican pesos cuantizados (GGUF, AWQ, GPTQ), lo que limita el despliegue en hardware modesto.
- El SHA-256 del archivo de pesos esta publicado (`ce58ab3d09605309961e0b915c3f7f087b60a26415bef8db8b1ec2b0261a8cfe`), lo que permite verificar la integridad de la descarga.

## Enlaces

- Hugging Face: https://huggingface.co/cocotofficial/Qwen3.5-4B-CoCoT-DPO-v8-equal-Step50-Small-Epoch02-GSPO-Stage1-Step20-ObjectAdv
- Modelo base: https://huggingface.co/cocotofficial/Qwen3.5-4B-CoCoT-DPO-v8-equal-Step50-Small-Epoch02
- Revision del checkpoint de partida: `34a274c7a740eab1331c24dffa770e1f695099b5`
