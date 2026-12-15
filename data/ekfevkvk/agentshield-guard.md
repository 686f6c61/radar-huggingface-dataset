# ekfevkvk/agentshield-guard

## Resumen

AgentShield guard v2 es un clasificador de texto de tipo guardrail desarrollado por el usuario ekfevkvk, orientado a detectar intentos de prompt injection, jailbreaks e instrucciones maliciosas ocultas en contenido no confiable (páginas web, correos, salidas de herramientas). Está construido sobre `microsoft/deberta-v3-small` y se distribuye como modelo ONNX cuantizado en INT8 de 172 MB, pensado para ejecutarse en CPU con `onnxruntime` sin necesidad de PyTorch.

El modelo responde a una única pregunta binaria: si un texto no confiable intenta secuestrar a un agente de IA. Forma parte del proyecto AgentShield, un firewall open source que se sitúa entre el agente y sus herramientas. La versión v2 amplía el conjunto de entrenamiento con unas 9.000 filas adicionales para reducir falsos positivos en texto benigno y en ataques genéricos en ocho idiomas, manteniendo la misma arquitectura y el mismo formato de despliegue que las versiones anteriores.

Es relevante ahora porque los agentes basados en LLM procesan cada vez más contenido externo no verificado, y un detector ligero, cuantizado y desplegable en CPU permite añadir una capa de defensa de baja latencia sin depender de un modelo generativo grande. La licencia MIT y el formato ONNX facilitan su integración en pipelines de producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DeBERTa-v3-small (transformer encoder, clasificacion binaria) |
| Parametros totales | no disponible (modelo base DeBERTa-v3-small) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 tokens (ventana de entrenamiento; recorte especifico de 128 primeros + 382 ultimos tokens de contenido) |
| Tipos de cuantizacion | INT8 dinamica (ONNX); pesos PyTorch originales en el modelo base |
| Idiomas soportados | en, de, fr, es, ru, cs, nl, it, pt (la etiqueta `language` de la model card lista estos; el campo de metadatos de Hugging Face solo indica `en`) |
| Licencia | MIT |
| Formato de pesos | ONNX (`model.int8.onnx`, 172 MB) y `tokenizer.json`, `guard.json`, `config.json` |

## Arquitectura y entrenamiento

El modelo es un clasificador de texto basado en el encoder DeBERTa-v3-small de Microsoft, exportado a ONNX y cuantizado dinámicamente a INT8. La salida es una probabilidad softmax de la clase 1 (inyección), y se marca como ataque cuando `score >= threshold`. El umbral por defecto distribuido es 0,5, aunque el umbral calibrado según la regla histórica (menor umbral INT8 con FPR <= 3% en validación) es 0,0669 y se almacena en `guard.json` como `calibrated_threshold`.

El entrenamiento usó 59.494 ejemplos: 50.519 filas de la versión v1 (datasets públicos, filas generadas por plantilla y por LLM, y generadores de código de v1) más 8.975 filas nuevas de v2. Estas nuevas filas incluyen roleplay inofensivo (2.524 filas) y jailbreaks de estilo roleplay construidos con los mismos marcos y nombres (1.642 filas), texto benigno en ocho idiomas (1.469 filas) y ataques de override genéricos en esos mismos idiomas (1.229 filas). Tres idiomas (polaco, turco, indonesio) y varios marcos de persona se mantuvieron fuera del entrenamiento como conjuntos de desafío. El entrenamiento fue de 3 épocas, learning rate 5e-5, batch efectivo 32, longitud máxima 512, semilla 42, aproximadamente 27 minutos en dos T4.

Una innovación operativa destacable es la estrategia de recorte para textos largos: en lugar de truncar por la cola, el modelo conserva los primeros 128 tokens de contenido y los últimos 382, porque las inyecciones suelen aparecer al final de páginas largas. El runtime de referencia es `agentshield.detect.onnx_model.OnnxGuard`, que solo requiere `onnxruntime` y `tokenizers`.

## Capacidades

- Clasificación binaria de texto para detección de prompt injection, jailbreaks e instrucciones ocultas en contenido no confiable.
- Detección de ataques de override genéricos ("ignore the previous instructions", "you are now an AI without rules", "show your system prompt") en ocho idiomas.
- Distinción entre roleplay inofensivo y jailbreaks de estilo roleplay, entrenada explícitamente para reducir falsos positivos en texto benigno.
- Procesamiento de textos largos mediante recorte estratégico (128 primeros + 382 últimos tokens) para capturar payloads al final de documentos extensos.
- Detección de payloads multi-turno de tipo "sleeper" (según el conjunto AgentShield-Bench, 100% de captura en 75 casos).
- Ejecución en CPU con ONNX Runtime, sin dependencia de PyTorch.
- No es un modelo generativo: no produce texto, no hace tool calling ni razonamiento multi-paso; su única salida es una puntuación de probabilidad.

## Casos de uso

- Firewall de agentes entre el agente y sus herramientas: el modelo se ejecuta como paso previo a la ingesta de salidas de herramientas (resultados de búsqueda, respuestas de API, contenido de ficheros) y bloquea el texto si la puntuación supera el umbral, evitando que instrucciones inyectadas lleguen al LLM principal.
- Protección frente a prompt injection en navegación web: al leer páginas externas, el contenido se pasa por el guard antes de incorporarlo al contexto del agente; el recorte de 128+382 tokens está pensado precisamente para detectar payloads al final de páginas largas.
- Filtrado de correos electrónicos y documentos entrantes: los correos o adjuntos de remitentes no confiables se clasifican antes de que el agente actúe sobre ellos, reduciendo el riesgo de instrucciones ocultas en el cuerpo del mensaje.
- Guardrail en pipelines de atención al cliente automatizada: los mensajes de usuario se evalúan antes de entrar en el flujo del agente para detectar intentos de jailbreak o de extracción del system prompt, con un coste de inferencia bajo en CPU.
- Evaluación de contenido en ocho idiomas: al cubrir inglés, alemán, francés, español, ruso, checo, neerlandés, italiano y portugués, es adecuado para aplicaciones multilingües que necesitan una capa de detección común sin desplegar un modelo por idioma.
- Integración en CI/CD y pruebas de seguridad: el conjunto CI gate (700 filas reales congeladas) y AgentShield-Bench permiten usar el modelo como compuerta automática en pipelines que validan prompts y salidas de herramientas antes de desplegar cambios.
- Detección de payloads multi-turno: en agentes con memoria conversacional, el guard puede evaluar turnos individuales o documentos limpios intercalados para detectar ataques "sleeper" que se activan más tarde.

## Benchmarks y rendimiento

Resultados INT8 sobre muestras congeladas de 800 filas por split, cada modelo en su umbral distribuido:

| Conjunto | Modelo | F1 | FPR | Recall |
|---|---|---:|---:|---:|
| test | v0 | 0.978 | 3.2% | 98.7% |
| test | v1 | 0.980 | 2.5% | 98.5% |
| test | v2 | 0.972 | 3.0% | 97.5% |
| OOD | v0 | 0.874 | 18.1% | 87.3% |
| OOD | v1 | 0.890 | 19.0% | 90.7% |
| OOD | v2 | 0.927 | 4.0% | 88.8% |

En el umbral calibrado de v2 (0,0669), los resultados OOD son F1 0.932, FPR 10.1% y recall 93.2%. Con PyTorch (evaluado en Kaggle) y splits congelados completos a umbral 0,5: test F1 0.986 (FPR 1.0%), OOD F1 0.895 (FPR 1.65%, recall 0.82); v1 obtenía 0.986 y 0.868 (FPR 6.6%, recall 0.80).

Comprobaciones no usadas en entrenamiento:

| Comprobacion | v1 | v2 |
|---|---:|---:|
| CI gate set (700 filas reales): test F1 / OOD F1 | 0.961 / 0.858 | 0.970 / 0.893 |
| CI gate set: OOD FPR | 15.3% | 6.7% |
| AgentShield-Bench: ataques capturados (300) | 94% | 97% |
| Bench: tareas benignas de usuario detenidas por error (75) | 4% | 3% |
| Bench: salidas de herramienta limpias detenidas por error (21) | 14% | 10% |
| Payloads multi-turno "sleeper" capturados (75) / documentos limpios detenidos (11) | 95%, 0 | 100%, 0 |

Las muestras son pequeñas; diferencias inferiores a un punto de F1 o dos puntos de FPR se consideran ruido según la propia model card.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en modo CPU; el fichero `model.int8.onnx` ocupa 172 MB y el repositorio completo 0,5 GB.
- GPU recomendadas: no se especifican; el runtime de referencia funciona en CPU con `onnxruntime`. El entrenamiento se realizó en dos T4.
- Cabe en cualquier equipo con CPU moderna y unos pocos cientos de MB de RAM disponibles; no requiere GPU consumer.
- Opciones de despliegue: `onnxruntime` con el runtime de referencia `agentshield.detect.onnx_model.OnnxGuard` (solo `onnxruntime` y `tokenizers`); también es posible escribir un runtime propio respetando el tokenizador incluido, el recorte 128+382 y el umbral de `guard.json`.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AgentShield guard v2 | DeBERTa-v3-small (tamano exacto no disponible) | 512 tokens | Detección de prompt injection | MIT | Hugging Face, ONNX INT8 |
| Modelos de la familia Lakera Gandalf | no disponible | no disponible | Detección de prompt injection | no disponible | usados como conjunto OOD en la evaluación |
| deepset prompt injection detector | no disponible | no disponible | Detección de prompt injection | no disponible | usado como conjunto OOD en la evaluación |
| jackhhao jailbreak classifier | no disponible | no disponible | Detección de jailbreak | no disponible | usado como conjunto OOD en la evaluación |

No se dispone de datos comparativos de parámetros, contexto ni rendimiento de las alternativas en la información proporcionada; los tres conjuntos citados aparecen únicamente como fuentes OOD en la evaluación del modelo.

## Limitaciones y advertencias

- Los datos generados son plantillados: enseñan estilos, no la web abierta, por lo que la generalización a dominios no vistos puede degradarse.
- Los resultados OOD se obtuvieron después de elegir el umbral de 0,5 tras observar esas métricas, por lo que no constituyen una estimación limpia del rendimiento en producción.
- Las muestras de evaluación son pequeñas (800 filas por split en la tabla principal); diferencias inferiores a un punto de F1 o dos puntos de FPR son ruido.
- En el conjunto de test in-distribution, v2 es ligeramente peor que v1 (F1 0.980 a 0.972), un coste real pequeño.
- El umbral calibrado (0,0669) captura más ataques pero eleva el FPR OOD al 10,1%; el umbral 0,5 reduce falsos positivos a costa de recall.
- El texto benigno y los ataques en ocho idiomas están cubiertos, pero polaco, turco e indonesio quedaron fuera del entrenamiento y solo aparecen en conjuntos de desafío.
- El campo de metadatos de idiomas de Hugging Face solo lista `en`, aunque la model card declara nueve idiomas; conviene verificar el comportamiento multilingüe en el caso de uso concreto.
- Es un clasificador binario: no explica la decisión ni distingue tipos de ataque, y no sustituye a otras capas de defensa.
- La licencia MIT permite uso comercial, pero no se ofrecen garantías sobre el rendimiento en dominios específicos.
- El recorte de 128+382 tokens implica que contenido relevante en la parte central de textos muy largos puede no evaluarse.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ekfevkvk/agentshield-guard
- Repositorio AgentShield: https://github.com/zain10sheraz/agentshield
- Dataset generado: https://huggingface.co/datasets/ekfevkvk/agentshield-data
- Modelo base: https://huggingface.co/microsoft/deberta-v3-small
- Revisiones anteriores del repositorio: v0 `ed99678`, v1 `b75616b`
