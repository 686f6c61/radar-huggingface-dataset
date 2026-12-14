# mpnikhil/nemotron-sec-distill-v7

## Resumen

nemotron-sec-distill-v7 es un ajuste fino (fine-tuning) por destilación del modelo NVIDIA Nemotron-3.5-Lightning-30B-A3B-BF16, desarrollado por el usuario mpnikhil y publicado en Hugging Face. El objetivo del modelo es endurecer el comportamiento de un agente basado en LLM frente a ataques de prompt injection, manteniendo la capacidad de completar tareas legítimas. Se trata de un modelo de seguridad orientado a agentes, no de un modelo generalista nuevo.

La arquitectura subyacente es Nemotron-H, la familia híbrida de NVIDIA que combina capas transformer con componentes de estado (SSM), y el modelo base tiene 30B de parámetros totales con 3B activos (configuración MoE, según el sufijo A3B del nombre). Los pesos publicados suman 31.577.940.288 parámetros en formato BF16, con un repositorio de 63,2 GB. El entrenamiento se realizó con la herramienta Halo 1.3.0 en modo self-distill (reverse-KL SDPG), con una pista de seguridad privilegiada como contexto del profesor y un coeficiente de KL de referencia de 0,08.

El autor indica explícitamente que este modelo es el "padre entrenado" del blend mpnikhil/nemotron-sec-blend-a06 y recomienda usar el blend en lugar de este, porque este resiste mejor los secuestros de instrucciones pero pierde más éxito en tareas. Es relevante ahora porque aborda un problema práctico de producción: cómo desplegar agentes que llaman a herramientas sin que un texto malicioso en la entrada redirija su comportamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Nemotron-H (híbrida transformer + SSM, según el modelo base) |
| Parametros totales | 31.577.940.288 |
| Parametros activos | 3B (configuración A3B del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en BF16) |
| Idiomas soportados | no disponible |
| Licencia | openmdw-1.1 |
| Formato de pesos | safetensors |
| Modelo base | nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16 |
| Dataset de entrenamiento | mpnikhil/synth-sec-agent-distill (1.128 filas) |
| Metodo de ajuste | LoRA r=16 fusionado al guardar, 1 época, 141 pasos |
| Hiperparametros | lr 1.6e-5, semilla 42, reference_kl_coef 0.08 |
| Hardware de entrenamiento | 1 GPU H200 |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Nemotron-H del modelo base de NVIDIA, una familia híbrida que mezcla atención transformer con capas de espacio de estados (SSM) y que en esta variante se configura como MoE con 30B de parámetros totales y 3B activos. El ajuste fino no modifica la arquitectura: se aplica un LoRA de rango 16 sobre los pesos del modelo base y se fusiona al guardar, de modo que el resultado es un checkpoint denso en BF16 con la misma estructura que el original.

El entrenamiento se realizó con Halo 1.3.0 en modo self-distill, una variante de destilación con reverse-KL SDPG en la que una pista de seguridad privilegiada actúa como contexto del profesor. El dataset synth-sec-agent-distill contiene 1.128 filas y el entrenamiento se completó en 1 época y 141 pasos con learning rate 1.6e-5 y semilla 42, sobre una única GPU H200. La receta y el comando exactos están en el repositorio de GitHub del autor (rama work), lo que facilita la reproducibilidad. No se documentan detalles sobre tokens de entrenamiento, composición del corpus ni fases de RLHF/DPO adicionales.

## Capacidades

- Generación de texto y razonamiento sobre el modelo base Nemotron-3.5-Lightning-30B-A3B.
- Resistencia a prompt injection: el ajuste está diseñado para que instrucciones maliciosas embebidas en la entrada no redirijan el comportamiento del agente.
- Comportamiento orientado a agentes: el dataset de entrenamiento es de tipo agente de seguridad, con pistas privilegiadas que enseñan al modelo a distinguir instrucciones legítimas de intentos de secuestro.
- Soporte de tool calling y function calling: heredado del modelo base, aunque no se documenta explícitamente en la model card.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Modo de razonamiento o thinking: no disponible.
- Visión y audio: no disponible.

## Casos de uso

- Agentes con acceso a herramientas en producción: el modelo puede integrarse como capa de decisión de un agente que llama a APIs, y su entrenamiento específico reduce el riesgo de que un texto inyectado en un documento o en un correo redirija esas llamadas hacia acciones no autorizadas.
- Moderación de entradas en pipelines de agentes: dado que resiste secuestros de instrucciones, puede usarse como primer filtro que clasifica si una entrada contiene un intento de prompt injection antes de pasarla al agente principal.
- Automatización de tareas de seguridad ofensiva controlada: el dataset synth-sec-agent-distill está orientado a escenarios de seguridad, por lo que el modelo es adecuado para prototipos de análisis de amenazas y simulación de ataques en entornos de laboratorio.
- Evaluación comparativa de robustez: al ser el padre entrenado del blend nemotron-sec-blend-a06, sirve como referencia para medir la pérdida de éxito en tareas que introduce el endurecimiento frente a inyecciones.
- Despliegue en entornos con GPU de gama alta: con 30B totales y 3B activos, el modelo puede servirse en una sola GPU H200 o A100 de 80 GB en BF16, lo que encaja en infraestructura de laboratorio o de empresa con presupuesto de cómputo moderado.
- Investigación sobre destilación con pistas privilegiadas: la receta Halo y el dataset publicado permiten reproducir y extender el experimento de self-distill con reverse-KL para otros dominios de seguridad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 63 GB solo para pesos, más overhead de activaciones y caché KV; se recomienda una GPU de 80 GB.
- GPU recomendadas: NVIDIA H200 (usada en el entrenamiento) y A100 de 80 GB para BF16; H100 de 80 GB como alternativa.
- Cabe en GPU de consumo: no en BF16. Con cuantización a 4 bits los pesos bajarían a unos 16-18 GB, lo que podría caber en una RTX 4090 de 24 GB, pero no se documentan cuantizaciones oficiales para este checkpoint.
- Opciones de despliegue: al ser un checkpoint safetensors de una arquitectura Nemotron-H, requiere frameworks con soporte para esa arquitectura (por ejemplo, vLLM o TGI si la soportan); llama.cpp y Ollama dependerían de la disponibilidad de conversión a GGUF, no documentada.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| nemotron-sec-distill-v7 | 31.577.940.288 totales / 3B activos | no disponible | Seguridad frente a prompt injection (destilado) | openmdw-1.1 | Hugging Face |
| nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16 | 30B totales / 3B activos | no disponible | Modelo base generalista | no disponible | Hugging Face |
| mpnikhil/nemotron-sec-blend-a06 | no disponible | no disponible | Blend recomendado por el autor | no disponible | Hugging Face |

La comparativa con alternativas de la misma categoría (modelos especializados en seguridad de agentes) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- El propio autor recomienda no usar este modelo directamente: el blend nemotron-sec-blend-a06 ofrece mejor equilibrio entre resistencia a secuestros y éxito en tareas.
- El ajuste está entrenado sobre un dataset pequeño (1.128 filas) y una sola época, por lo que la generalización a dominios de seguridad no cubiertos es incierta.
- Riesgo de alucinación: no se documenta ninguna evaluación específica; al heredar el modelo base, mantiene los riesgos habituales de generación factual.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Limitaciones de contexto e idioma: no documentadas; los idiomas soportados figuran como no disponibles.
- Licencia openmdw-1.1: es una licencia "other" que debe revisarse antes de uso comercial; no se detallan restricciones adicionales en la model card.
- Es una entrada de competición (White Circle Halo Competition, track ft-nemotron) con 39 descargas y 0 likes, por lo que no hay validación comunitaria amplia.
- La ausencia de cuantizaciones oficiales limita el despliegue en hardware de consumo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mpnikhil/nemotron-sec-distill-v7
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16
- Dataset de entrenamiento: https://huggingface.co/datasets/mpnikhil/synth-sec-agent-distill
- Blend recomendado: https://huggingface.co/mpnikhil/nemotron-sec-blend-a06
- Repositorio de código (rama work): https://github.com/mpnikhil/halo
- Writeup de la competición: https://huggingface.co/spaces/mpnikhil/nemotron-sec-agent
- Licencia openmdw-1.1: https://openmdw.ai/license/1-1/
