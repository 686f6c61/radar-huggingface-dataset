# adirik/HOIWorld

## Resumen

HOIWorld es un adaptador LoRA para generación de vídeo que implementa un modelo de mundo egocéntrico y diestro, especializado en interacciones mano-objeto. Lo desarrollan Alara Dirik, Rolandos Alexandros Potamias y Stefanos Zafeiriou (proyecto académico, publicado en arXiv). Se construye sobre el modelo base `alibaba-pai/Wan2.2-Fun-A14B-Control`, un transformer de difusión de vídeo de la familia Wan 2.2, y añade control explícito de la acción mediante mapas de profundidad "pelada" (peeled depth) como interfaz unificada.

El modelo resuelve el problema de generar vídeo egocéntrico realista de manos interactuando con objetos bajo control geométrico preciso. A partir de un fotograma de referencia, una trayectoria de cámara y un vídeo de control de profundidad, produce clips de 49 fotogramas a resolución 832×480. Admite tres modos de control: control de mano (`scene_hands`), control de objeto 6-DoF (`scene_objects`) y control conjunto mano-objeto (`hands_objects`).

Es relevante porque propone una interfaz de acción unificada (profundidad pelada) que abstrae la manipulación diestra, un paso hacia modelos de mundo utilizables en robótica, animación y síntesis de datos. El repositorio solo contiene los pesos LoRA (0,6 GB), no el modelo base completo; la inferencia requiere descargar por separado los pesos de Wan2.2-Fun-A14B-Control.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de difusión de vídeo (DiT) con doble experto ruido alto/bajo, base Wan2.2-Fun-A14B; adaptador LoRA de rango 32 sobre q, k, v, o, ffn.0, ffn.2 en 40 bloques DiT |
| Parametros totales | No disponible (el repositorio solo contiene adaptadores LoRA; el modelo base A14B tiene del orden de 14B parámetros según su denominación, dato no confirmado en la información) |
| Parametros activos | No disponible (el modelo base pertenece a la familia Wan2.2; no se confirma si es MoE en la información proporcionada) |
| Longitud de contexto | No aplica en el sentido de tokens de texto; genera clips de 49 fotogramas a 832×480 |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (el codificador de texto UMT5 está congelado; no se detalla cobertura idiomática) |
| Licencia | Apache-2.0 para los checkpoints y el código, sujetos a la licencia del modelo base Wan2.2-Fun-A14B-Control |
| Formato de pesos | safetensors (LoRA: `step-40000.safetensors` por experto) |

## Arquitectura y entrenamiento

HOIWorld se apoya en la arquitectura de difusión de vídeo de Wan2.2-Fun-A14B-Control, que emplea dos expertos DiT separados por rango de timesteps: un experto de ruido alto (timesteps [900, 1000]) y un experto de ruido bajo (timesteps [0, 900)). Sobre cada uno se entrenó un LoRA de rango 32 que afecta a las proyecciones de atención (q, k, v, o) y a las capas feed-forward (ffn.0, ffn.2) en los 40 bloques del DiT. Además, se añaden puertas de auto-atención sesgadas a la acción (`attn_bias_gate`, 40 capas × 40 cabezas) que actúan mediante un modificador de puntuación FlexAttention.

El VAE y el codificador de texto UMT5 permanecen congelados y sin modificar. Ambos expertos se entrenaron sobre el conjunto de datos HOT3D durante 40 000 pasos. La innovación clave es el uso de profundidad pelada como interfaz de acción unificada, que permite condicionar la generación a la geometría de la mano y del objeto de forma conjunta o independiente. No se detallan en la información proporcionada el número de tokens de entrenamiento, la composición exacta del dataset ni si se empleó RLHF o DPO.

## Capacidades

- Generación de vídeo egocéntrico de interacción mano-objeto a partir de un fotograma de referencia.
- Control de la trayectoria de cámara.
- Control de la mano mediante vídeo de profundidad pelada (`scene_hands`).
- Control de objeto 6-DoF mediante profundidad pelada (`scene_objects`).
- Control conjunto mano-objeto (`hands_objects`).
- Salida de clips de 49 fotogramas a 832×480 píxeles.
- Condicionamiento por texto a través del codificador UMT5 del modelo base (capacidad heredada, no detallada específicamente para HOIWorld).
- Modelado de mundo: predicción de la evolución de una escena manipulada bajo una acción dada.
- No se documentan en la información disponible capacidades de tool calling, agentes, razonamiento multi-paso ni audio.

## Casos de uso

- Síntesis de datos para entrenamiento de robots: generar demostraciones egocéntricas de manipulación diestra con control geométrico preciso para aumentar datasets de aprendizaje por imitación, usando el modo `hands_objects` para alinear mano y objeto.
- Animación y previsualización de agarres: dado un fotograma de referencia y una trayectoria de objeto 6-DoF, generar el vídeo resultante para validar planes de agarre antes de ejecutarlos en un simulador o robot real.
- Investigación en modelos de mundo: evaluar la capacidad de predecir consecuencias físicas de acciones sobre objetos mediante el modo `scene_objects`, comparando la predicción con capturas reales.
- Realidad aumentada y virtual: generar clips de interacción mano-objeto controlados por profundidad para insertar contenido sintético coherente con la geometría de la escena capturada.
- Reconstrucción y aumento de datasets de interacción: completar secuencias HOT3D con variaciones controladas de cámara y objeto para análisis de robustez de modelos de percepción.
- Prototipado en producción de vídeo: crear planos egocéntricos de manipulación con control de cámara y objeto para storyboards o previsualizaciones, dado que el modelo permite fijar la trayectoria y la pose del objeto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Los checkpoints LoRA ocupan 0,6 GB, pero la inferencia requiere además los pesos completos del modelo base Wan2.2-Fun-A14B-Control (no incluidos en este repositorio).
- VRAM estimada para inferencia: no disponible en la información proporcionada; dependerá del tamaño del modelo base A14B y de la resolución de vídeo (832×480, 49 fotogramas), lo que típicamente exige GPUs de gama alta con memoria amplia.
- GPU recomendadas: no disponible de forma explícita; por el tamaño del modelo base se espera necesidad de GPUs de datacenter (A100, H100) o equivalentes con suficiente VRAM.
- ¿Cabe en GPU de consumo? No disponible; el tamaño del modelo base A14B y la generación de vídeo a 832×480 sugieren que no es viable en GPUs de consumo convencionales, aunque no se confirma.
- Opciones de despliegue: el repositorio oficial usa la librería `diffsynth` y scripts de inferencia (`scripts/inference.sh`) con variables `WAN_ROOT`, `DATA_ROOT` y `MODE`. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplicables a este tipo de modelo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto/salida | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| HOIWorld | LoRA sobre DiT de vídeo (Wan2.2) | No disponible (base A14B) | 49 fotogramas 832×480 | Apache-2.0 (sujeto a base) | Hugging Face + GitHub |
| Wan2.2-Fun-A14B-Control | DiT de vídeo image-to-video con control | ~14B (según denominación) | No disponible en la información | Sujeta a licencia del modelo base | Hugging Face |
| Alternativas de generación de vídeo con control | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone en la información proporcionada de otros modelos de mundo egocéntricos de interacción mano-objeto directamente comparables con datos verificables.

## Limitaciones y advertencias

- El repositorio solo contiene adaptadores LoRA y puertas de atención; sin el modelo base Wan2.2-Fun-A14B-Control no es funcional.
- La licencia Apache-2.0 de los checkpoints está sujeta a la licencia del modelo base; es necesario revisar los términos de Wan2.2-Fun-A14B-Control para uso comercial.
- Entrenado exclusivamente sobre HOT3D durante 40 000 pasos; la generalización a otras cámaras, entornos o morfologías de mano no está documentada.
- Riesgo de artefactos y alucinación visual en la generación de vídeo, especialmente en oclusiones mano-objeto y contactos físicos complejos.
- Resolución y duración fijas (832×480, 49 fotogramas); no se documenta soporte para otras configuraciones.
- Idiomas soportados no especificados; el condicionamiento textual depende del codificador UMT5 congelado.
- No se documentan sesgos demográficos ni de otro tipo; al ser un modelo entrenado en un dataset académico específico, pueden aparecer sesgos de dominio.
- Requiere infraestructura de GPU de gama alta; no apto para despliegue en entornos con recursos limitados según la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/adirik/HOIWorld
- Repositorio de código: https://github.com/alaradirik/HOIWorld
- Página del proyecto: https://alaradirik.github.io/hoiworld/
- Paper (arXiv): https://arxiv.org/abs/2611.36535
- Modelo base: https://huggingface.co/alibaba-pai/Wan2.2-Fun-A14B-Control
