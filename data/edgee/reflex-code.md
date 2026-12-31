# edgee/reflex-code

## Resumen

Reflex Code es un modelo de 0,6B parámetros desarrollado por Edgee, pensado como "modelo reflex" para agentes de programación. No genera código ni respuestas: es un clasificador de texto (pipeline `text-classification`) que, a partir del mensaje de un desarrollador —y opcionalmente del mensaje previo y la respuesta del agente— predice cuatro señales: tipo de tarea, complejidad, sensibilidad del dato y reacción de feedback del desarrollador. Con esas señales, un router externo decide qué modelo usar o cuándo enviar una petición a un endpoint privado.

Es un ajuste fino del modelo base Qwen/Qwen3-0.6B-Base (596.049.920 parámetros, 1,2 GB en formato safetensors/PyTorch) publicado bajo licencia Apache 2.0. Su relevancia actual reside en que separa la predicción de señales de la política de enrutamiento: el modelo no llama a ningún modelo de código, de modo que el operador mantiene el control total del enrutamiento, la privacidad y la escalada de capacidades.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer derivada de Qwen3 (modelo base Qwen/Qwen3-0.6B-Base) |
| Parámetros totales | 596.049.920 (0,6B) |
| Parámetros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible (la model card menciona ejecución en FP16 en CUDA y FP32 en Metal/CPU; no se listan cuantizaciones GGUF) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PyTorch); el runbook incluye script Python y manifiesto |

## Arquitectura y entrenamiento

Reflex Code se deriva por ajuste fino de Qwen/Qwen3-0.6B-Base, un transformer de 0,6B parámetros. La model card no documenta los datos de entrenamiento, el número de tokens, la composición del dataset ni si se emplearon técnicas de RLHF o DPO; toda esa información debe considerarse no disponible.

La función técnica del modelo es de clasificación multi-cabeza: genera en JSON campos como `task_type`, `capability` (tier y score), `reaction_context` y `data_sensitivity`, cada uno con su confianza y su distribución completa de probabilidades. El runner Python prueba primero CUDA, después Apple Metal (MPS) y por último CPU, y valida las predicciones contra un archivo `reference.json` de 24 predicciones de referencia; si la validación falla en GPU se cae a CPU. Los scripts fijan los pesos de la versión v0.2.1 (commit 4ec2c299ce62909de3180d160c06183d50336bab). Existe también integración con Candle, según las etiquetas del repositorio.

## Capacidades

- Clasificación del tipo de tarea de una petición de desarrollador (por ejemplo `testing` o `debugging`).
- Estimación de complejidad o capacidad requerida con un nivel (`medium`, etc.), un score numérico y su confianza.
- Clasificación de la sensibilidad del dato (`standard` frente a `restricted`), orientada a enru­tar hacia endpoints privados.
- Predicción de feedback del desarrollador cuando se aportan los campos `--previous` y `--reply`: valores como `refinement` o `correction`.
- Devuelve distribuciones de probabilidad completas y confianza por cada campo, inspeccionables en JSON.
- No soporta tool calling, generación de texto ni agentes por sí mismo: es un modelo de clasificación que alimenta a un router externo.
- No se documentan capacidades multilingües ni de visión o audio. No usa modo de razonamiento con etiquetas think.

## Casos de uso

- Enrutamiento de peticiones a modelos: el router consume `task_type` y `capability` para elegir un modelo barato o uno más potente antes de invocar al agente de código.
- Escalada ante correcciones del desarrollador: con los campos `--previous` y `--reply`, cuando la reacción es `correction` se puede reintentar la tarea con un modelo superior; con `refinement` se mantiene el actual.
- Cumplimiento y residencia de datos: el campo `data_sensitivity` permite enviar peticiones con datos reales de nóminas (`restricted`) a un endpoint privado y las peticiones con datos sintéticos (`standard`) al endpoint habitual.
- Supervisión de agentes en entornos de desarrollo: integrar el modelo en un gateway que intercepte el mensaje del desarrollador antes de que el agente responda y aplique las reglas de política configuradas.
- Generación de metadatos para analítica de开发者 tools: clasificar cada interacción para construir métricas de qué tipo de tareas solicita el equipo y con qué complejidad.
- Ejecución local sin conexión: el runner admite `--model-dir` para inferencia offline con configuración, tokenizador, manifiesto y los dos archivos de pesos.
- Pruebas de políticas en el playground: simular distintas combinaciones de política (escalar en correcciones, enrutar datos sensibles) sin volver a ejecutar inferencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el repositorio ocupa aproximadamente 1,2 GB (1,21 GB según la model card) y la inferencia se realiza en FP16 en CUDA o FP32 en Metal/CPU.
- GPU recomendadas: no se indican modelos concretos; el runner valida 24 predicciones de referencia y admite CUDA con proyecciones en FP16.
- Cabe en GPU de consumo y en CPU: el runner prioriza CUDA, luego Apple Metal (MPS) y por último CPU, con caída automática a CPU si la validación de GPU falla. También funciona en macOS y Linux.
- Opciones de despliegue: script Python de Hugging Face autoejecutable con `uv`, CLI de Edgee (`edgee reflex playground`), biblioteca PyTorch y etiqueta Candle; no se documentan despliegues con vLLM, llama.cpp o TGI.
- Latencia y throughput: no disponibles. El diagnóstico se escribe en stderr y stdout queda reservado para el JSON.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia |
|---|---|---|---|---|
| edgee/reflex-code | 0,6B | No disponible | Clasificación para enrutamiento de agentes de código | Apache 2.0 |
| Qwen3-0.6B-Base (base) | 0,6B | No disponible | Modelo base generativo de texto | Apache 2.0 |
| Clasificadores de enrutamiento alternativos | No disponible | No disponible | Enrutamiento general | No disponible |

No se dispone de datos de benchmarks ni de otros clasificadores comparables en la información proporcionada.

## Limitaciones y advertencias

- Riesgo de alucinación o error en la clasificación: una predicción `standard` puede pasar por alto contenido sensible; la propia model card advierte de que las reglas de acceso deben aplicarse de forma independiente en el gateway.
- El modelo solo predice señales; no controla el enrutamiento, no llama a modelos de código y nunca genera respuestas.
- La validación en GPU puede fallar y forzar el uso de CPU; los diagnósticos van a stderr.
- El playground alojado en Hugging Face recibe el mensaje antes de simular cualquier decisión de enrutamiento, incluso cuando la política bloquea; para datos reales se recomienda ejecución local.
- Licencia Apache 2.0: permite uso comercial con las obligaciones estándar de atribución y aviso.
- Idiomas, contexto máximo y sesgos conocidos no están documentados.
- El script Python fija los pesos a la versión v0.2.1; el lanzador en navegador descarga la última versión, lo que puede introducir diferencias entre ejecuciones.

## Enlaces

- Hugging Face: https://huggingface.co/edgee/reflex-code
- Playground: https://huggingface.co/spaces/edgee/reflex-code
- Script de inferencia: https://huggingface.co/edgee/reflex-code/blob/main/reflex.py
- Pesos v0.2.1: https://huggingface.co/edgee/reflex-code/tree/4ec2c299ce62909de3180d160c06183d50336bab
- Web de Edgee: https://www.edgee.ai/
- Página del producto Reflex Code: https://www.edgee.ai/reflex-code
- Instalación de Edgee CLI: https://www.edgee.ai/install
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B-Base
- Guía de uv: https://docs.astral.sh/uv/getting-started/installation/
