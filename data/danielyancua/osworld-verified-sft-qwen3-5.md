# DanielYanCua/osworld-verified-sft-qwen3.5

## Resumen

OSWorld-9B-SFT es un modelo de decision de acciones (action decision model, ADM) para uso de ordenador, desarrollado por DanielYanCua como parte del trabajo *Action Decision Models for Computer Use* (arXiv:2612.11711). Se trata de un ajuste fino completo de Qwen/Qwen3.5-9B sobre trayectorias exitosas de estilo OSWorld generadas por un profesor Qwen3.8-27B. El modelo actua como el "actor de escritorio" del sistema ADM: propone las acciones candidatas entre las que un modulo de decision de OSWorld elige.

Con 9.409.813.744 parametros y una arquitectura multimodal image-text-to-text, el modelo recibe capturas de pantalla y emite llamadas a herramientas en XML de Qwen dirigidas a una unica funcion `computer_use` con coordenadas relativas en el rango 0-999. Es relevante ahora porque los agentes de interfaz grafica (GUI agents) necesitan modelos especializados en percepcion visual y emision de acciones precisas, y este checkpoint ofrece una alternativa abierta (Apache 2.0) entrenada especificamente para ese bucle de actuacion.

El modelo esta pensado para servirse con vLLM usando `--reasoning-parser qwen3` y ejecutarse con el agente Qwen de OSWorld con el modo de razonamiento activado. No es un modelo de proposito general: su utilidad se concentra en pipelines de automatizacion de escritorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal image-text-to-text (base Qwen3.5-9B) |
| Parametros totales | 9.409.813.744 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16 safetensors) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (bf16) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-9B, un transformer multimodal con torre de vision, y se somete a un ajuste fino completo con la torre de vision congelada. La perdida se calcula unicamente sobre el turno final del asistente. La entrada incluye las ultimas 10 capturas de pantalla como imagenes, lo que permite al modelo razonar sobre la evolucion reciente de la interfaz.

Los datos de entrenamiento provienen del subconjunto `actor-sft` de DanielYanCua/ADM-OSWorld-Data: 6.474 pasos extraidos de 362 trayectorias exitosas de un profesor Qwen3.8-27B. La configuracion de entrenamiento usa learning rate 3e-6, 3 epocas y batch global de 64. El modelo emite llamadas a herramientas en XML de Qwen a una unica funcion `computer_use` con coordenadas relativas 0-999, y admite etiquetas think para el modo de razonamiento.

## Capacidades

- Percepcion visual de capturas de pantalla de escritorio y emision de acciones GUI.
- Generacion de llamadas a herramientas (tool calling) en formato XML de Qwen a la funcion `computer_use`.
- Coordenadas relativas 0-999 para clics y movimientos de raton.
- Razonamiento multi-paso con etiquetas think (modo thinking).
- Actuacion como actor dentro de un sistema ADM: propone acciones candidatas que un modulo de decision selecciona.
- Integracion con el agente Qwen de OSWorld.
- Capacidades multilingues: no disponible.

## Casos de uso

- Automatizacion de tareas de escritorio en OSWorld: el modelo actua como actor que propone acciones candidatas a partir de las ultimas 10 capturas, y el modulo ADM elige entre ellas para completar tareas de configuracion o gestion de aplicaciones.
- Agentes GUI en entornos de evaluacion: sirve como componente de referencia para reproducir los resultados del paper arXiv:2612.11711 en tareas de computer use.
- Investigacion en decision de acciones: permite estudiar como un modelo de 9B destilado de un profesor de 27B se comporta como actor en bucles de actuacion con retroalimentacion visual.
- Pipelines de automatizacion de interfaces web y de escritorio: al emitir llamadas XML a `computer_use`, se integra en orquestadores que ejecutan las acciones sobre un entorno controlado.
- Generacion de trayectorias sinteticas: el modelo puede proponer acciones candidatas que, filtradas por un modulo de decision, alimentan la recogida de nuevos datos de entrenamiento.
- Prototipado de agentes con razonamiento visible: el modo thinking con etiquetas think permite inspeccionar la cadena de razonamiento antes de la accion, util para depurar fallos en entornos de prueba.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 19 GB solo para pesos (9.409.813.744 parametros a 2 bytes), mas memoria para el cache KV y las imagenes de entrada; el repositorio ocupa 39,1 GB.
- GPU recomendadas: A100 40/80 GB, H100, o GPUs consumer de 24 GB (RTX 4090) con cuantizacion o con contexto reducido.
- Cabe en GPU consumer: si, en RTX 4090 (24 GB) en bf16 con margen ajustado, o en GPUs de 16 GB solo con cuantizacion (no se publican pesos cuantizados).
- Opciones de despliegue: vLLM con `--reasoning-parser qwen3` (opcion recomendada por el autor); el modelo usa transformers y el chat template integrado.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OSWorld-9B-SFT | 9,41 B | no disponible | Actor GUI (OSWorld ADM) | Apache 2.0 | Hugging Face |
| Qwen/Qwen3.5-9B (base) | 9,41 B | no disponible | Multimodal general | no disponible | Hugging Face |
| Profesor Qwen3.8-27B | 27 B (aprox.) | no disponible | Generador de trayectorias | no disponible | no disponible |

El modelo se diferencia de su base por el ajuste especifico en trayectorias OSWorld y la emision de llamadas `computer_use` con coordenadas 0-999; frente al profesor de 27B, ofrece un tamano menor (9B) a costa de depender de un modulo de decision externo.

## Limitaciones y advertencias

- Es un actor, no un agente completo: propone acciones candidatas y requiere un modulo ADM que seleccione entre ellas.
- Entrenado solo con 362 trayectorias exitosas de un profesor, lo que limita la diversidad de entornos y tareas cubiertas.
- La torre de vision permanece congelada durante el ajuste, por lo que la percepcion visual no se especializa en capturas de escritorio.
- Riesgo de alucinacion en coordenadas y en la seleccion de acciones fuera de la distribucion de entrenamiento.
- Longitud de contexto e idiomas soportados no disponibles; el uso multilingue no esta garantizado.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen3.5-9B puede tener condiciones adicionales que deben verificarse.
- El repositorio ocupa 39,1 GB, lo que exige espacio en disco y ancho de banda considerables para su descarga.

## Enlaces

- Hugging Face: https://huggingface.co/DanielYanCua/osworld-verified-sft-qwen3.5
- Dataset: https://huggingface.co/datasets/DanielYanCua/ADM-OSWorld-Data
- Paper: https://arxiv.org/abs/2612.11711
- Codigo: https://github.com/RAIVNLab/action-decision-models
- Coleccion: https://huggingface.co/collections/zixianma/action-decision-models-6b131876ae64dcd96c2f4982
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
