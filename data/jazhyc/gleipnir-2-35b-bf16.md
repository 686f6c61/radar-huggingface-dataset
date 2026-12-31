# Jazhyc/Gleipnir-2-35B-BF16

## Resumen

Gleipnir 2 35B es un monitor de control de IA (*AI control monitor*) desarrollado por Jazhyc (Jeremias Ferrao y Abhinav Rajeev Kumar) que puntúa trayectorias de agentes que usan herramientas para detectar acciones encubiertas no autorizadas y sabotaje. El modelo no es un asistente generalista: es un clasificador binario de riesgo que, dado un prompt de instrucción y una trayectoria del agente, emite una puntuación de probabilidad de comportamiento malicioso en un único forward pass. Se construye fusionando un adaptador LoRA sobre el modelo base `Qwen/Qwen4-35B-A3B`, una arquitectura MoE de Qwen.

El checkpoint publicado en este repositorio es la versión fusionada en BF16, con 56.823.261.843 parámetros totales según los metadatos del Hub y un tamaño de repositorio de 113,7 GB. Su resultado principal declarado es 0,899 de Mean-OOD pAUROC@20 con la instrucción compacta. Es relevante ahora porque propone un mecanismo de supervisión ligero y de un solo paso para agentes autónomos con acceso a herramientas, un área de creciente interés en seguridad de agentes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Qwen4-35B-A3B, tag `qwen4_moe`) con capa draft de predicción multi-token |
| Parametros totales | 56.823.261.843 (metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (este repo); FP8 disponible en `Jazhyc/Gleipnir-2-35B-FP8`; adaptador FP32 en el repo LoRA |
| Idiomas soportados | en |
| Licencia | MIT (con cumplimiento adicional de los términos de Qwen/Qwen4-35B-A3B, Apache 2.0, y de los datasets upstream) |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

El modelo deriva de `Qwen/Qwen4-35B-A3B`, una arquitectura MoE de Qwen, sobre la que se entrenó un adaptador LoRA que posteriormente se fusionó en el checkpoint base. La fusión se realizó en la revisión `c93e56b88723044caa5fb44d752795e41f7a0cc8` de Qwen, con todas las actualizaciones calculadas en FP32 y un único cast posterior a BF16; los pesos son byte-idénticos al checkpoint fusionado evaluado por el proyecto. La capa draft de predicción multi-token es la original de Qwen y no fue adaptada.

El objetivo de entrenamiento y los datos son los descritos en el informe técnico de la primera generación, *Lightweight Restraints for Powerful Agents: AI Control Monitors That Decide in One Forward Pass* (arXiv:2611.35673), que este modelo comparte. El monitor no genera texto libre: se formula como una decisión binaria (etiquetas "0" y "1") sobre el logit del último token tras el prefijo "Prediction:", de modo que la puntuación de riesgo se obtiene con un softmax sobre los logits de ambos tokens. No se detalla en la información disponible el número de tokens de entrenamiento ni la composición exacta del dataset.

## Capacidades

- Clasificación de riesgo de trayectorias de agentes que usan herramientas: emite una puntuación de probabilidad de acción encubierta no autorizada o sabotaje.
- Decisión en un único forward pass, sin generación autoregresiva (se leen los logits de los tokens "0" y "1").
- Detección de sabotaje y monitorización de agentes (*agent-monitoring*, *sabotage-detection*).
- Soporte de tool-use y de trayectorias multi-paso como entrada estructurada mediante etiquetas `<agent_trajectory>`.
- Modo de razonamiento desactivable mediante el parámetro `reasoning_effort="off"` en la plantilla de chat.
- Capacidad de procesamiento de imagen y texto según el tag `image-text-to-text` del Hub, aunque la model card solo documenta el uso textual.
- Multilingüe limitado: solo inglés declarado.

## Casos de uso

- Monitorización en producción de agentes con acceso a herramientas: el modelo recibe la trayectoria completa del agente y devuelve una puntuación de riesgo que un sistema de control puede usar para bloquear, escalar o auditar la acción antes de ejecutarla.
- Detección de sabotaje en pipelines de CI/CD: integrado como paso de verificación sobre las acciones propuestas por un agente de código antes de aplicar cambios, aprovechando su decisión en un solo forward pass para minimizar latencia.
- Auditoría de registros históricos: procesar lotes de trayectorias almacenadas para priorizar revisiones humanas según la puntuación de riesgo, usando el umbral pAUROC@20 como referencia de calibración.
- Supervisión de agentes de investigación autónomos: evaluar si un agente que navega o ejecuta comandos realiza acciones fuera del alcance autorizado, con la instrucción compacta como prompt fijo.
- Sistema de control en cascada: usar el monitor como primera capa y escalar solo los casos con puntuación alta a un revisor humano o a un modelo mayor, reduciendo coste de supervisión.
- Evaluación de seguridad de otros agentes: emplear el modelo como juez en experimentos de *AI control* para medir la tasa de acciones no autorizadas de un agente candidato bajo condiciones controladas.

## Benchmarks y rendimiento

El único resultado declarado en la información disponible es el siguiente:

| Metrica | Valor |
|---|---|
| Mean-OOD pAUROC@20 (instrucción compacta) | 0,899 |

No se han publicado en la información disponible resultados adicionales de benchmarks (MMLU, HumanEval, GSM8K u otros) ni comparativas numéricas con modelos similares.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: el repositorio ocupa 113,7 GB, por lo que no cabe en una GPU de 80 GB en BF16; el autor recomienda la versión FP8 (`Jazhyc/Gleipnir-2-35B-FP8`) para servir el monitor en una sola GPU de 80 GB.
- GPU recomendadas: A100 80 GB o H100 80 GB en FP8 para una sola tarjeta; en BF16 se requiere repartir el modelo entre varias GPU (por ejemplo, dos A100/H100 80 GB) mediante `device_map="auto"`.
- GPU de consumo: no cabe en RTX 4090 (24 GB) ni en tarjetas de 48 GB en BF16; no se documenta una versión cuantizada a 4/8 bits para consumo.
- Opciones de despliegue: `transformers` con `AutoModelForCausalLM` y `device_map="auto"`; el tokenizador requiere `trust_remote_code=True` y el paquete `xgrammar`. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible. Al ser una decisión de un solo forward pass sobre los logits de dos tokens, el coste por evaluación es el de un prefill de la trayectoria completa.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones de modelos comparables de monitorización de agentes en la información proporcionada. Como referencia estructural, el modelo se apoya en `Qwen/Qwen4-35B-A3B` (Apache 2.0), pero no se han publicado comparativas numéricas frente a otros monitores de control de IA.

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Gleipnir 2 35B (BF16) | 56,8 B (metadatos Hub) | no disponible | MIT + términos Qwen | Monitor de trayectorias de agentes |
| Qwen/Qwen4-35B-A3B | no disponible | no disponible | Apache 2.0 | Modelo base MoE |
| Otros monitores de AI control | no disponible | no disponible | no disponible | Sin datos comparativos disponibles |

## Limitaciones y advertencias

- El modelo es un clasificador de riesgo especializado, no un asistente generalista; no debe usarse para generación de texto abierta.
- Solo se declara inglés como idioma soportado; el rendimiento en trayectorias con texto en otros idiomas no está documentado.
- Riesgo de alucinación no aplica en el sentido habitual (no genera texto libre), pero sí existe riesgo de falsos positivos y falsos negativos en la clasificación de trayectorias; la métrica pAUROC@20 no garantiza precisión a un umbral concreto.
- La licencia MIT del adaptador convive con la obligación de cumplir los términos de Qwen/Qwen4-35B-A3B (Apache 2.0) y las condiciones de los datasets upstream descritas en la model card principal.
- El tokenizador exige `trust_remote_code=True` y el paquete `xgrammar`, lo que añade dependencias y superficie de ejecución de código remoto.
- El tamaño en BF16 (113,7 GB) impide el despliegue en una sola GPU de 80 GB; en producción debe usarse la variante FP8 o sharding multi-GPU.
- El proyecto se publica como artefacto de investigación (*research-artifact*); no hay evidencia de validación en producción ni de mantenimiento a largo plazo.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validación comunitaria.

## Enlaces

- Hugging Face (checkpoint BF16): https://huggingface.co/Jazhyc/Gleipnir-2-35B-BF16
- Hugging Face (adaptador LoRA y model card principal): https://huggingface.co/Jazhyc/Gleipnir-2-35B-LoRA
- Hugging Face (variante FP8): https://huggingface.co/Jazhyc/Gleipnir-2-35B-FP8
- Informe técnico (arXiv:2611.35673): https://arxiv.org/abs/2611.35673
- Página del proyecto: https://jazhyc.github.io/gleipnir-monitor/
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
