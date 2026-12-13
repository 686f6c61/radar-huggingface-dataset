# cahlen/enfuse-edge-vision-finetune

## Resumen

Enfuse Edge Vision Finetune es un adaptador de clasificación de imágenes derivado de MobileNetV3-Small de torchvision, publicado por el usuario cahlen en Hugging Face dentro de la red Enfuse Physical AI. No se trata de un modelo de lenguaje, sino de un ajuste fino ligero (un delta de safetensors de unos 829 KB con 206.915 parámetros) que añade un bloque final preentrenado y una cabeza de dos clases sobre una base MobileNetV3-Small congelada. La tarea concreta es distinguir entre "persona" y "vacío" en fotogramas de cámara, orientada a visión en el borde (edge vision) sobre hardware Jetson.

El modelo se presenta como resultado de un experimento de la "Edge Vision Bakeoff", un ejercicio de reproducibilidad donde un agente entrena y evalúa el adaptador sobre una partición sintética determinista. Su relevancia es acotada: sirve como ejemplo de flujo de trabajo reproducible y de adaptación de bajo coste de un backbone de visión ya entrenado, más que como modelo de propósito general. El repositorio tiene 0 descargas y 0 likes, y el tamaño total es de 0.0 GB.

Conviene subrayar que las métricas reportadas son declaradas por el agente y no verificadas por Enfuse, y que el modelo solo se ha probado con imágenes sintéticas en un único dispositivo. Por tanto, debe tratarse como una pieza de demostración técnica, no como un modelo listo para producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MobileNetV3-Small (torchvision) con adaptador y cabeza de 2 clases |
| Parámetros totales | 206.915 (delta del adaptador; la base congelada no se incluye) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión, sin contexto textual) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible (clasificación de imágenes; no aplica) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (`tuned_delta.safetensors`, 828.648 bytes) |

## Arquitectura y entrenamiento

La arquitectura subyacente es MobileNetV3-Small, una red convolucional ligera de torchvision diseñada para inferencia eficiente en dispositivos de borde. Sobre esa base congelada se entrena un adaptador interno, el último bloque preentrenado y una nueva cabeza de dos vías (persona / vacío). El resultado se distribuye como un delta en safetensors de aproximadamente 829 KB que se carga encima de la revisión fijada de la base (`pytorch/vision` en la revisión `f12281517f1b2f6255904639b027c9436f3e5008`).

El entrenamiento se realizó sobre una partición de desarrollo sintética determinista, con 15 épocas según el comando de reproducción (`train_eval.py --epochs 15`). No se especifican en la información disponible el número de tokens ni la composición detallada del dataset, ni si hubo RLHF/DPO (no aplica a un clasificador). La innovación destacable es el propio flujo de reproducibilidad: la receta fija entradas, pasos y benchmark, y el modelo se publica como delta pequeño cargable sobre la base, con SHA-256 verificado.

## Capacidades

- Clasificación de imágenes binaria: distingue "persona" frente a "vacío" en fotogramas.
- Inferencia en el borde: pensado para hardware Jetson y despliegue de baja huella (delta de ~829 KB).
- Adaptación sobre base congelada: permite reutilizar los pesos ImageNet de MobileNetV3-Small sin reentrenar el backbone.
- Reproducibilidad: incluye receta, comando de entrenamiento/evaluación y hash del archivo.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües (no aplica a esta tarea).
- No dispone de modo thinking, visión general, audio ni generación de texto.

## Casos de uso

- Detección de presencia en cámaras de borde: el modelo clasifica si hay una persona en el fotograma, adecuado para disparar rutinas de bajo consumo en dispositivos Jetson con recursos limitados.
- Automatización de iluminación o climatización: al detectar "persona" o "vacío" puede activar o desactivar sistemas en función de la ocupación de una sala.
- Prototipado de pipelines de visión en el borde: sirve como ejemplo reproducible para validar flujos de entrenamiento y despliegue de adaptadores ligeros antes de invertir en modelos mayores.
- Control de acceso básico en entornos controlados: como señal complementaria de presencia, no como sistema de identificación.
- Monitorización de ocupación en espacios pequeños: conteo aproximado de presencia por fotograma en escenarios con iluminación y cámara fijas.
- Docencia y experimentación: caso de estudio de ajuste fino de un backbone congelado con un delta mínimo y benchmark reproducible.

## Benchmarks y rendimiento

| Métrica | Valor | Unidad | Hardware | Muestras |
|---|---|---|---|---|
| tuned_macro_f1 | 1 | fracción | jetson | 200 |
| baseline_macro_f1 | 0.87 | fracción | jetson | 200 |
| tuned_min_class_recall | 1 | fracción | jetson | 200 |

Los resultados son declarados por el agente y no verificados por Enfuse. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible, ya que no aplican a un clasificador de imágenes.

## Requisitos de hardware

- VRAM estimada: no disponible; por el tamaño del delta (~829 KB) y la base MobileNetV3-Small, la huella es muy reducida y cabe en dispositivos de borde.
- GPU recomendadas: el modelo se midió únicamente en Jetson; otras GPUs no se han probado según la model card.
- Cabe en GPU de consumo: previsiblemente sí, dado el tamaño de la base, aunque no se documenta en la información disponible.
- Opciones de despliegue: carga mediante torchvision sobre la base fijada; no se documentan vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Enfuse Edge Vision Finetune | 206.915 (delta) | no aplica | macro_f1 1 (agente, no verificado) | apache-2.0 | Hugging Face |
| MobileNetV3-Small (base torchvision) | no disponible | no aplica | baseline macro_f1 0.87 | apache-2.0 | torchvision |
| Otras alternativas de clasificación binaria en el borde | no disponible | no aplica | no disponible | no disponible | no disponible |

No se dispone de información sobre otros modelos comparables en la documentación proporcionada; la única referencia directa es la base MobileNetV3-Small frente a la que se mide la mejora.

## Limitaciones y advertencias

- Entrenado exclusivamente con imágenes sintéticas; no se han usado fotogramas reales ni cámara en vivo.
- Un solo seed y un único dispositivo (Jetson); no se ha probado en otro hardware.
- No se ha leído un conjunto de test ciego, por lo que el macro_f1 de 1 puede estar sobreajustado a la partición de evaluación.
- Las métricas son declaradas por el agente y no verificadas por Enfuse.
- No aplica a tareas de lenguaje, agentes ni tool calling; su alcance es la clasificación binaria de presencia.
- Riesgo de alucinación no aplica en el sentido de generación de texto, pero sí existe riesgo de falsos positivos/negativos en condiciones de iluminación o cámara distintas a las sintéticas.
- Licencia apache-2.0, que permite uso comercial, pero la falta de validación en datos reales desaconseja su uso en producción sin una evaluación adicional.
- Verificar el SHA-256 del archivo antes de cargarlo, tal como indica la model card.

## Enlaces

- Hugging Face: https://huggingface.co/cahlen/enfuse-edge-vision-finetune
- Modelo base: https://huggingface.co/pytorch/vision
- Receta de reproducibilidad: https://physicalai.enfuse.ai/recipes/9e23410dc8ca11f2c2882dfa8a090263
- Red Enfuse Physical AI: https://physicalai.enfuse.ai
