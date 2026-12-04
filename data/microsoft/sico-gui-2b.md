# microsoft/Sico-GUI-2B

## Resumen

Sico-GUI-2B es un modelo multimodal de lenguaje y visión (image + text → text) desarrollado por Microsoft Research dentro del proyecto Sico, orientado a la automatización de tareas en dispositivos Android. Se trata de un agente de interfaz gráfica (GUI agent) que observa la pantalla del teléfono mediante capturas y emite acciones estructuradas (tap, type, scroll, navigate, answer) para completar tareas de extremo a extremo en nombre del usuario. Está afinado a partir de Qwen3.5-2B mediante siete rondas de un proceso de co-evolución datos-modelo, una metodología de bucle cerrado en la que las interacciones del modelo generan nuevos datos de entrenamiento que a su vez refinan el modelo.

El modelo forma parte de una familia de cuatro tamaños (0.8B, 2B, 4B y 9B) y se distribuye con licencia MIT, lo que facilita su uso comercial e investigación. Con 2.000 millones de parámetros y una longitud de contexto de 262.144 tokens, está diseñado para mantener el estado de tareas largas en pantallas móviles, donde el historial de pasos previos y las capturas sucesivas consumen mucho contexto.

Su relevancia actual radica en que demuestra que un modelo pequeño (2B) puede, mediante datos sintetizados de forma iterativa a partir de grafos de máquina de estados por aplicación, superar ampliamente a su modelo base en tareas de agente móvil, alcanzando un 41,1 % de tasa de éxito en AndroidWorld frente al 12,1 % del base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LM multimodal decoder-only (imagen + texto → texto) |
| Parametros totales | 2B |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | no disponible (entrenado y evaluado en bf16) |
| Idiomas soportados | en (inglés) |
| Licencia | MIT |
| Formato de pesos | safetensors (vía transformers / vLLM) |

## Arquitectura y entrenamiento

Sico-GUI-2B es un transformer decoder-only multimodal que procesa como entrada la tarea del usuario en texto, la captura de pantalla actual y resúmenes de los pasos previos, y genera como salida un bloque de razonamiento, un resumen del paso y un bloque de llamada a herramienta con una acción JSON etiquetada en XML. El entrenamiento se realizó entre octubre y diciembre de 2026 sobre 6–8 GPUs NVIDIA H20 durante 3,2 días en total, repartidos en siete rondas de co-evolución datos-modelo.

La innovación principal es el bucle de co-evolución: en cada ronda, un modelo más fuerte explora nuevas trayectorias que enriquecen el Grafo de Máquina de Estados (SMG) de cada aplicación; a partir de ahí se generan tareas de corrección y cobertura y datos sintéticos de capacidad que alimentan la siguiente ronda de fine-tuning. El resultado es un modelo afinado sobre datos acumulados que, según la model card, incrementa de forma sostenida la tasa de éxito a lo largo de las siete rondas. No se detalla en la información disponible la composición exacta del dataset ni si se emplearon RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento paso a paso, con bloque de razonamiento previo a la acción.
- Comprensión de imágenes (capturas de pantalla) para localizar elementos de la interfaz.
- Emisión de acciones estructuradas de GUI: click/tap con coordenadas, escritura de texto, scroll, navegación y respuesta al usuario.
- Soporte de tool calling mediante bloques XML etiquetados con JSON de acción.
- Razonamiento multi-paso y mantenimiento de estado a lo largo de tareas largas gracias al contexto de 262.144 tokens.
- Modo de razonamiento activable (etiquetas think) mediante `enable_thinking` en el chat template.
- Capacidad multilingüe limitada al inglés.
- Compatible con endpoints OpenAI vía vLLM.

## Casos de uso

- Automatización de tareas en Android: el modelo observa la pantalla y ejecuta secuencias de acciones para completar flujos como activar el Wi-Fi, enviar un mensaje o cambiar ajustes, sin intervención manual.
- Pruebas de aceptación automatizadas de aplicaciones móviles: integrado en pipelines de CI/CD, puede recorrer flujos de usuario y verificar que la interfaz responde correctamente, reduciendo el trabajo de QA manual.
- Asistentes de accesibilidad: un usuario con dificultades motoras puede dictar una tarea y el modelo traduce la intención en acciones concretas sobre la interfaz.
- Agentes de soporte remoto: el modelo puede guiar a un usuario paso a paso mostrando qué tocar en su dispositivo, con resúmenes de cada paso para mantener el contexto.
- Extracción de información desde pantallas: dado un objetivo (por ejemplo, obtener un dato de una app), el modelo navega hasta la pantalla relevante y responde con la información encontrada.
- Investigación en agentes GUI: sirve como modelo de referencia pequeño y de código abierto para estudiar co-evolución datos-modelo, comparar estrategias de prompting y reproducir resultados en AndroidWorld.
- Prototipado de automatización de bajo coste: con 2B parámetros puede desplegarse en una sola GPU de consumo, lo que permite iterar rápidamente en entornos de desarrollo.

## Benchmarks y rendimiento

Tasa de éxito (%) en AndroidWorld (116 tareas), media de tres ejecuciones del checkpoint final:

| Modelo | Qwen3.5 (Base) | Sico-GUI | Δ |
|---|---:|---:|---:|
| Sico-GUI-0.8B | 12,4 | 29,0 | +16,7 |
| Sico-GUI-2B | 12,1 | 41,1 | +29,0 |
| Sico-GUI-4B | 37,4 | 54,3 | +17,0 |
| Sico-GUI-9B | 45,4 | 61,5 | +16,1 |

No se han publicado en la información disponible resultados de MMLU, HumanEval ni GSM8K para este modelo.

## Requisitos de hardware

- VRAM estimada: en bf16, aproximadamente 4–5 GB para los pesos más overhead de activaciones y caché KV; con contexto largo (65.536 tokens configurados en el ejemplo de vLLM) la caché KV crece de forma significativa.
- GPU recomendadas: NVIDIA H20 (usadas en entrenamiento), A100, H100 para despliegues de producción con contexto largo; RTX 4090 o superiores para desarrollo.
- Cabe en GPU de consumo: sí, en bf16 en GPUs con 8 GB o más; con cuantización a 4 bits cabría en GPUs de 4–6 GB (la cuantización no está documentada oficialmente).
- Opciones de despliegue: vLLM 0.24.0 con Transformers 5.12.1 (configuración validada por el autor); compatible con endpoints OpenAI. No se documenta soporte de llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada. La evaluación se realizó con `--max-model-len 65536` y temperatura 0.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | AndroidWorld (TSR) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Sico-GUI-2B | 2B | 262.144 | 41,1 % | MIT | Hugging Face |
| Qwen3.5-2B (base) | 2B | no disponible | 12,1 % | no disponible | Hugging Face |
| Sico-GUI-4B | 4B | no disponible | 54,3 % | MIT | Hugging Face |
| Sico-GUI-9B | 9B | no disponible | 61,5 % | MIT | Hugging Face |

No se dispone en la información proporcionada de comparaciones con otros agentes GUI de terceros (por ejemplo, modelos de la familia UI-TARS u otros agentes Android), por lo que la comparativa se limita a la propia familia Sico-GUI y a su modelo base.

## Limitaciones y advertencias

- Entrenado únicamente para inglés; el rendimiento en otros idiomas no está garantizado.
- Especializado en Android y en el prompt de sistema del harness Sico-GUI; usar otro prompt o plataforma puede degradar notablemente los resultados.
- Riesgo de alucinación en la localización de coordenadas y en la interpretación de pantallas no vistas durante el entrenamiento.
- La tasa de éxito del 41,1 % implica que más de la mitad de las tareas de AndroidWorld fallan; no es adecuado para automatizaciones críticas sin supervisión humana.
- Depende de la versión concreta de vLLM (0.24.0) y Transformers (5.12.1); otras versiones pueden no reproducir los resultados.
- Licencia MIT permite uso comercial, pero el modelo base Qwen3.5-2B puede tener sus propias condiciones que conviene revisar.
- No se documentan sesgos específicos ni evaluaciones de seguridad; se recomienda auditar antes de desplegar en producción.
- El repositorio figura con 0 descargas y 0 likes en el momento de la consulta, lo que sugiere una adopción aún incipiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/microsoft/Sico-GUI-2B
- Colección Sico-GUI: https://huggingface.co/collections/microsoft/sico-gui-6b1266389a3bc20e7a9c1de4
- Repositorio GitHub del proyecto Sico: https://github.com/microsoft/Sico
- Harness Sico-GUI: https://github.com/microsoft/Sico/tree/main/evolution/model-evolver/sico-gui
- Paper Sico-GUI: https://github.com/microsoft/Sico/blob/main/docs/papers/sico-gui.pdf
- Publicación Microsoft Research (Agentic Evolution): https://www.microsoft.com/en-us/research/publication/agentic-evolution-from-self-improving-agents-to-co-evolving-human-ai-systems/
- Modelo base Qwen3.5-2B: https://huggingface.co/Qwen/Qwen3.5-2B
- AndroidWorld: https://github.com/google-research/android_world
- vLLM: https://github.com/vllm-project/vllm
- Sico-GUI-0.8B: https://huggingface.co/microsoft/Sico-GUI-0.8B
- Sico-GUI-4B: https://huggingface.co/microsoft/Sico-GUI-4B
- Sico-GUI-9B: https://huggingface.co/microsoft/Sico-GUI-9B
