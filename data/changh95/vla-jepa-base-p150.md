# changh95/vla-jepa-base-p150

## Resumen

VLA-JEPA es una política visión-lenguaje-acción (VLA) de 2.300 millones de parámetros publicada por el equipo de LeRobot y empaquetada aquí por el usuario changh95 para ejecutarse sobre hardware Tenstorrent p150. El modelo recibe imágenes de cámara (dos por defecto, configurable entre 1 y 4) junto con una instrucción en lenguaje natural y genera un chunk de 7 acciones futuras de 7 valores cada una, apto para control robótico de tipo manipulación. La arquitectura combina un codificador visual Qwen3-VL-2B de 24 bloques ViT con DeepStack, un modelo de lenguaje de 28 capas y una cabeza de acción DiT de 16 capas con flow-matching.

La relevancia de esta ficha es doble: por un lado documenta el método VLA-JEPA (arXiv:2602.10098), que emplea un world model V-JEPA2 únicamente durante el entrenamiento; por otro, muestra un caso de despliegue en aceleradores Tenstorrent mediante tt-model-manager, con inferencia repartida en tres programas persistentes capturados como trazas Metal. El paquete no modifica los pesos originales de `lerobot/VLA-JEPA-Pretrain` (commit e946c3e5) y se distribuye bajo licencia Apache 2.0.

El checkpoint está pensado para investigación y evaluación de la política preentrenada, así como para estudios en bucle cerrado en el simulador LIBERO a través de su API Python. No es un modelo conversacional ni expone una API compatible con OpenAI: su endpoint `/predict` devuelve acciones, no texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLA híbrida: vision encoder Qwen3-VL-2B (24 bloques ViT con DeepStack) + language model de 28 capas + action head DiT de 16 capas con flow-matching |
| Parametros totales | 2.300 millones (2,3B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | instrucción de hasta 111 tokens con 2 cámaras (límite variable por número de cámaras); 64 image tokens por cámara |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repositorio de 4,3 GB; pesos descargados aparte, 6,2 GB en caché HF) |

## Arquitectura y entrenamiento

VLA-JEPA es una política visión-lenguaje-acción que procesa cada imagen de cámara redimensionándola a 224 x 224 y escalándola a 256 x 256 mediante el procesador de Qwen3-VL, generando 64 tokens de imagen por cámara. El codificador visual Qwen3-VL-2B (24 bloques ViT con características DeepStack) y su modelo de lenguaje de 28 capas codifican las imágenes junto con la instrucción; la salida pre-norm de la última capa en 32 action-query tokens condiciona una cabeza de acción DiT de 16 capas que aplica flow-matching para transformar ruido gaussiano en un chunk de 7 acciones de 7 valores cada una, con 4 pasos de Euler por defecto (configurable entre 1 y 16). El world model V-JEPA2 que da nombre al método se emplea solo durante el entrenamiento y no se ejecuta en inferencia.

Los detalles de entrenamiento (número de tokens, composición del dataset, uso de RLHF o DPO) no están disponibles en la información proporcionada; la model card remite a la ficha original de `lerobot/VLA-JEPA-Pretrain`. La innovación destacable del despliegue es de tipo sistémico: el preprocesado y postprocesado (redimensionado, plantilla de prompt, tokenizador Qwen3-VL con tokens añadidos de VLA-JEPA, recorte, ajuste del gripper, desnormalización con las estadísticas del checkpoint y binarización del gripper) corren en CPU del host, mientras que el codificador visual, el modelo de lenguaje y la cabeza de acción se ejecutan en el dispositivo como tres programas persistentes reproducidos desde trazas Metal capturadas por longitud de prompt.

## Capacidades

- Generación de chunks de acción robótica a partir de imágenes de cámara e instrucción en lenguaje natural: 7 acciones futuras de 7 valores cada una.
- Entrada multi-cámara: 1 a 4 vistas configurables al arrancar el servidor (2 por defecto), en el orden `exterior_1_left`, `exterior_2_left`, `extra_2`, `extra_3`.
- Control del número de pasos de flow-matching (1 a 16, por defecto 4) para equilibrar latencia y calidad.
- Soporte de instrucciones en lenguaje natural de hasta 111 tokens con 2 cámaras; instrucción por defecto "Execute the robot action." si no se proporciona.
- Reproducibilidad mediante semilla entera para el ruido inicial de flow-matching (por defecto 0).
- Ejecución de la variante fine-tune de LIBERO a través de la API Python del paquete para estudios en bucle cerrado en simulador.
- Servidor HTTP propio con endpoints `/predict`, `/health`, `/info` y un stub `/v1/models`.
- No soporta tool calling ni function calling, ni razonamiento multi-paso en lenguaje, ni visión generalista, ni audio, ni modo thinking: es una política de acción, no un modelo de chat.

## Casos de uso

- Evaluación de la política preentrenada VLA-JEPA: enviar frames de cámara e instrucción a `/predict` para inspeccionar los chunks de acción generados y comparar implementaciones del método, gracias a que el paquete no modifica los pesos originales.
- Estudio en bucle cerrado en el simulador LIBERO: mediante la API Python del paquete se ejecuta el fine-tune de LIBERO y se evalúa la política en tareas de manipulación simuladas con realimentación de las acciones predichas.
- Punto de partida para experimentos offline de robótica: el chunk de 7 acciones de 7 valores sirve como base para ajuste fino o para comparar con otras políticas VLA en el mismo entorno.
- Validación de despliegues en aceleradores Tenstorrent: el paquete permite medir el rendimiento de los tres programas persistentes (vision encoder, language model, action head) sobre una malla P150 y verificar el pipeline completo de pre/postprocesado.
- Investigación en world models para robótica: aunque V-JEPA2 no se ejecuta en inferencia, el checkpoint permite reproducir el pipeline de entrenamiento descrito en el paper y estudiar la influencia del world model en la política.
- Pruebas de robustez multi-cámara: configurar 1, 2, 3 o 4 vistas al arrancar el servidor para analizar cómo cambia la calidad del chunk de acción según el número de cámaras, algo que los autores evalúan explícitamente.
- Integración en pipelines de investigación con hardware Tenstorrent: el servidor HTTP propio con `/health` e `/info` facilita la orquestación en clústeres de evaluación automatizada de políticas robóticas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Hardware obligatorio: acelerador Tenstorrent p150 (malla `P150`); no se contempla ejecución en GPU convencional en el paquete publicado.
- Espacio en disco: aproximadamente 11 GB libres (6,2 GB para los pesos en caché de Hugging Face y 4,1 GB para la imagen de Docker).
- VRAM estimada: no disponible (el paquete está orientado a p150, no a GPU).
- GPU recomendadas: no aplica; el despliegue documentado usa Tenstorrent p150. Para GPU no hay instrucciones publicadas.
- ¿Cabe en GPU de consumo? No disponible para este paquete; el modelo base de 2,3B podría en principio caber en GPUs de consumo, pero no se documenta soporte.
- Opciones de despliegue: `tt serve changh95/vla-jepa-base-p150` (requiere Tenstorrent CLI `tt` y Docker) o `tt-model serve changh95/vla-jepa-base-p150`; el servidor escucha en el puerto 20000 o el siguiente libre.
- Latencia y throughput: no disponibles; la primera puesta en marcha compila kernels y tarda varios minutos. No se documentan cifras de latencia por petición ni de throughput.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / entradas | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| VLA-JEPA (este paquete) | 2,3B | instrucción hasta 111 tokens, 1-4 cámaras, 64 image tokens por cámara | política VLA con flow-matching | Apache 2.0 | Hugging Face, requiere p150 |
| lerobot/VLA-JEPA-Pretrain | 2,3B | igual que el anterior | política VLA preentrenada | Apache 2.0 | Hugging Face |
| Políticas VLA de LeRobot (familia) | no disponible | no disponible | control robótico | no disponible | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estas alternativas en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo de chat ni expone API compatible con OpenAI; `/v1/models` es un stub y las formas de petición y respuesta son propias del modelo.
- El endpoint `/predict` devuelve acciones, no texto; no sirve para generación de lenguaje, código ni razonamiento.
- Requiere hardware Tenstorrent p150; no hay soporte documentado para GPU, CPU ni otros aceleradores.
- La primera ejecución compila kernels y tarda varios minutos; el servidor solo está listo cuando registra `Application startup complete`.
- Límite de instrucción de 111 tokens con 2 cámaras; los tokens especiales de Qwen dentro de la instrucción se rechazan.
- Las imágenes se redimensionan a 224 x 224 aplastadas, no recortadas, lo que puede distorsionar la geometría si la relación de aspecto original es extrema.
- El world model V-JEPA2 no se ejecuta en inferencia: cualquier evaluación del componente de world model requiere reproducir el pipeline de entrenamiento por separado.
- No se documentan sesgos, tasas de alucinación ni comportamiento multilingüe; al ser una política de acción, el riesgo principal es la generación de acciones incorrectas o inseguras en entornos reales, no la alucinación textual.
- Uso previsto limitado a investigación y evaluación; no se documenta validación para producción en robots reales.
- Licencia Apache 2.0 permite uso comercial, pero el paquete depende de software Tenstorrent y de Docker cuyas licencias deben verificarse por separado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/changh95/vla-jepa-base-p150
- Modelo base: https://huggingface.co/lerobot/VLA-JEPA-Pretrain
- Paper VLA-JEPA: https://arxiv.org/abs/2602.10098
- Repositorio tt-model-manager: https://github.com/tenstorrent/tt-model-manager
- Documentación de prerrequisitos de Tenstorrent CLI: https://github.com/tenstorrent/tt-cli/blob/main/docs/prerequisites.md
- Muestras de ejemplo (LIBERO-spatial): https://huggingface.co/changh95/vla-jepa-base-p150/resolve/main/code/tt_vla_jepa/samples/libero_spatial_ep0_f40/
