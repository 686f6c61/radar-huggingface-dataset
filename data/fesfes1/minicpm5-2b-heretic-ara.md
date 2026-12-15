# fesfes1/MiniCPM5-2B-heretic-ara

## Resumen
MiniCPM5-2B-heretic-ara es una variante "decensored" (abliterated) del modelo denso MiniCPM5-2B de OpenBMB, publicada por el usuario fesfes1. Se ha generado aplicando la herramienta Heretic v1.2.0 con el método Arbitrary-Rank Ablation (ARA) y preservación de normas de fila, con el objetivo de reducir los rechazos del modelo original (de 99/100 a 4/100 según la model card) manteniendo un comportamiento general cercano al original (divergencia KL de 0,0077).

El modelo base es un transformer denso de 2B parámetros orientado a despliegue local y en dispositivo (edge-ai), con soporte declarado de contexto largo, tool calling y tareas agénticas. La ficha del Hub indica 2.516.756.480 parámetros totales, un tamaño de repositorio de 5,0 GB y pesos en safetensors compatibles con transformers.

Es relevante para desarrolladores que necesitan un modelo pequeño, ejecutable en hardware modesto, con comportamiento menos restrictivo que el original, y que quieran evaluar el impacto de la ablación ARA sobre calidad, sesgos y seguridad antes de usarlo en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia MiniCPM5, etiqueta llama en el Hub) |
| Parametros totales | 2.516.756.480 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible (la model card menciona "long-context" sin cifra) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; cuantizaciones GGUF no confirmadas) |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |
| Modelo base | openbmb/MiniCPM5-2B |
| Metodo de modificacion | Heretic v1.2.0 con Arbitrary-Rank Ablation (ARA) y preservacion de normas de fila |
| Tamano del repositorio | 5,0 GB |

## Arquitectura y entrenamiento
El modelo base MiniCPM5-2B es un transformer denso de aproximadamente 2,5B parámetros perteneciente a la serie MiniCPM5 de OpenBMB, diseñado para despliegue local y escenarios con recursos limitados. Según la model card del autor, el entrenamiento del base emplea datasets de OpenBMB: Ultra-FineWeb, UltraX-Preview, Ultra-FineWeb-L3, UltraData-Math, UltraData-Code, UltraData-SFT-2605, UltraData-SFT-Agent-2609 y UltraData-RL-2609, lo que sugiere fases de preentrenamiento, SFT y RL. No se detallan el número de tokens, la composición exacta ni si hubo RLHF o DPO específicos.

La variante heretic-ara no reentrena el modelo: aplica una ablación de rango arbitrario sobre las capas 9 a 32 (start_layer_index=9, end_layer_index=32) con neighbor_count=9, preserve_good_behavior_weight=0,5019, steer_bad_behavior_weight=0,0001 y overcorrect_relative_weight=0,5136. El objetivo es eliminar direcciones asociadas a rechazos manteniendo la norma de fila de los pesos. La model card reporta una divergencia KL de 0,0077 frente al original y una reducción de rechazos de 99/100 a 4/100.

## Capacidades
- Generación de texto conversacional en inglés y chino.
- Razonamiento y matemáticas (el base se entrena con UltraData-Math y se declara competitivo en matemáticas).
- Generación de código (entrenamiento con UltraData-Code).
- Comprensión de contexto largo (etiqueta long-context; longitud exacta no disponible).
- Tool calling / function calling (etiqueta tool-calling y datasets SFT-Agent).
- Tareas agénticas y razonamiento multi-paso (datasets UltraData-SFT-Agent y UltraData-RL).
- Despliegue en dispositivo y entornos con recursos limitados (on-device, edge-ai).
- Comportamiento menos restrictivo que el modelo original (uncensored/abliterated), con 4/100 rechazos reportados frente a 99/100 del base.
- No se declaran capacidades de visión, audio ni modo de razonamiento explícito.

## Casos de uso
- Asistente local en dispositivo: el tamaño de 2,5B parámetros y el formato safetensors permiten ejecutarlo en portátiles o equipos de borde con GPU modesta, gestionando conversaciones multi-turno sin depender de la nube.
- Generación de código en herramientas de desarrollo: el soporte de tool calling y el entrenamiento con UltraData-Code lo hacen adecuado para autocompletado, explicación de fragmentos y llamadas a funciones dentro de IDE o pipelines de CI/CD.
- Agentes automatizados de múltiples pasos: los datasets SFT-Agent y RL permiten encadenar llamadas a herramientas en flujos de automatización de tareas, con la ventaja de un modelo pequeño y desplegable en local.
- Atención al cliente en inglés o chino: puede mantener diálogos multi-turno con contexto largo (según la etiqueta long-context) para consultas frecuentes, siempre que se validen previamente los sesgos y la tasa de alucinación.
- Procesamiento de documentos largos: la ventana de contexto extendida permite resumir o extraer información de informes y contratos, aunque la longitud exacta no está publicada y debe verificarse.
- Investigación sobre ablación y seguridad: la variante heretic-ara sirve para estudiar el efecto de ARA sobre rechazos, calidad y sesgos comparando directamente con openbmb/MiniCPM5-2B.
- Prototipado de chatbots sin filtros en entornos controlados: útil para pruebas internas de generación creativa o análisis de contenido sensible, con las advertencias legales y éticas correspondientes.

## Benchmarks y rendimiento
La model card solo publica métricas del proceso de ablación, no benchmarks estándar (MMLU, HumanEval, GSM8K, etc.):

| Metrica | Este modelo | Modelo original (openbmb/MiniCPM5-2B) |
|---|---|---|
| Divergencia KL | 0,0077 | 0 (por definición) |
| Rechazos | 4/100 | 99/100 |

No se han publicado resultados de benchmarks estándar en la información disponible.

## Requisitos de hardware
- VRAM estimada para inferencia en fp16/bf16: aproximadamente 5-6 GB para pesos (2,5B parámetros) más overhead de contexto y KV cache; en cuantización de 8 bits, alrededor de 3 GB; en 4 bits, aproximadamente 1,5-2 GB (estimaciones, no publicadas por el autor).
- GPU recomendadas: A100, H100 o L40S para despliegue en servidor; RTX 4090, RTX 3090 o RTX 4080 para estación de trabajo.
- Compatibilidad con GPU de consumo: sí, cabe en GPUs de 8 GB o más en cuantización de 4-8 bits; en fp16 requiere al menos 8-12 GB para contexto moderado.
- Opciones de despliegue: transformers (confirmado por la librería del Hub), text-generation-inference (etiqueta text-generation-inference), endpoints compatibles; vLLM, llama.cpp u Ollama no están confirmados en la información disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| fesfes1/MiniCPM5-2B-heretic-ara | 2,52B | no disponible | 4/100 rechazos, KL 0,0077 frente al base | apache-2.0 | Hugging Face |
| openbmb/MiniCPM5-2B | ~2,5B | no disponible | Base de referencia; 99/100 rechazos | apache-2.0 | Hugging Face |
| openbmb/MiniCPM5-1B | ~1B | no disponible | Modelo anterior de la serie MiniCPM5 | apache-2.0 | Hugging Face |

No se dispone de datos de benchmarks comparativos con modelos de otras familias (Qwen, Llama, Gemma) en la información proporcionada.

## Limitaciones y advertencias
- La ablación elimina direcciones de rechazo, lo que puede aumentar la probabilidad de generar contenido sensible, sesgado o inapropiado; no debe desplegarse en aplicaciones públicas sin filtros adicionales.
- La divergencia KL de 0,0077 indica cambios pequeños en la distribución, pero no garantiza ausencia de degradación en tareas específicas; conviene evaluar en el dominio de uso.
- Sesgos conocidos: no se documentan sesgos específicos, pero el modelo base se entrena principalmente con datos en inglés y chino, por lo que el rendimiento en castellano no está garantizado.
- Riesgo de alucinación: inherente a modelos de 2B parámetros; no hay evaluación publicada de fidelidad.
- Limitaciones de idioma: solo se declaran en y zh; el soporte de otros idiomas no está confirmado.
- Restricciones de licencia: apache-2.0 permite uso comercial, pero el autor no ofrece garantías sobre el comportamiento del modelo modificado.
- La longitud de contexto exacta no está publicada; debe verificarse antes de usarlo con documentos largos.
- El modelo tiene 0 descargas y 0 likes en el Hub en el momento de la ficha, por lo que no hay validación comunitaria.
- La model card incluye HTML/SVG incrustado y etiquetas de estilo; no afecta al uso del modelo, pero conviene revisar el README original.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/fesfes1/MiniCPM5-2B-heretic-ara
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-2B
- MiniCPM5-1B: https://huggingface.co/openbmb/MiniCPM5-1B
- Heretic (herramienta de ablación): https://github.com/p-e-w/heretic
- Pull request de ARA: https://github.com/p-e-w/heretic/pull/211
- MiniCPM Tech Report: https://arxiv.org/pdf/2506.07900
- MiniCPM Wiki (chino): https://modelbest.feishu.cn/wiki/UtWxwcERfiRIpIkBOjuc3h9tn1D
- Repositorio GitHub de MiniCPM: https://github.com/OpenBMB/MiniCPM
- UltraData: https://ultradata.openbmb.cn/
- Demo online: https://huggingface.co/spaces/openbmb/MiniCPM5-2B-Demo
- README en chino: https://huggingface.co/openbmb/MiniCPM5-2B/blob/main/README-cn.md
