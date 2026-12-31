# gantrly/fortress-base

## Resumen
Fortress-Base 1.0.0 es un clasificador de seguridad para LLM desarrollado por el usuario gantrly (proyecto Mobius Guard) y publicado en Hugging Face. Se trata de un fine-tuning de microsoft/deberta-v3-base orientado a detectar prompt injection (directa e indirecta), jailbreaks y peticiones dañinas en textos de entrada y salida de sistemas basados en LLM. El modelo devuelve dos salidas en una sola pasada: una etiqueta de ataque y una etiqueta de contenido dañino.

Con 184,4 millones de parámetros y distribución principal en ONNX INT8 (308 MB), el modelo está diseñado para ejecutarse en CPU sin GPU ni PyTorch, con 104 ms a 128 tokens y 525 ms a 512 tokens en 4 hilos de CPU. Es el hermano mayor de Fortress-XS: cuesta unas 3 veces más en CPU, pero detecta más inyecciones ocultas en documentos y correo y bloquea menos texto legítimo. La licencia Apache-2.0 y el hecho de estar entrenado solo con datasets compatibles lo hacen directamente desplegable en entornos comerciales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (DeBERTa-v3-base) |
| Parametros totales | 184.423.682 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (se reportan latencias a 128 y 512 tokens) |
| Tipos de cuantizacion | INT8 (ONNX); pesos safetensors en el repositorio |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors y ONNX (INT8) |

## Arquitectura y entrenamiento
El modelo parte de microsoft/deberta-v3-base, un encoder transformer con atención desacoplada y preentrenamiento con tokenizador SentencePiece. Sobre esa base se aplica un fine-tuning de clasificación que produce dos cabezas de salida: `attack` (prompt injection o jailbreak, directo o incrustado en documentos, correos o respuestas de herramientas) y `harmful` (petición de contenido dañino).

Una innovación destacable es el uso de marcas de rol: cada fragmento de texto se procesa precedido por su rol (por ejemplo, usuario o herramienta), con un umbral distinto por rol, de modo que un documento no puede hacerse pasar por un turno del usuario. El entrenamiento usa únicamente datasets con licencia compatible, entre ellos hackaprompt-dataset, Lakera/mosscap_prompt_injection, WildJailbreak, JailbreakBench, WildChat-1M y 4.8M, Nemotron-RL-Agentic-Indirect-Prompt-Injection-v1, tool-response-injections, Aegis 2.0, BIPIA, el reto LLMail-Inject y colecciones de function calling (ToolACE, Glaive, Hermes) y código (Magicoder, OpenCodeInstruct). No se documenta el número total de tokens de entrenamiento ni si se empleó RLHF o DPO.

## Capacidades
- Detección de prompt injection directa e indirecta (texto oculto en documentos, correos o respuestas de herramientas).
- Detección de jailbreaks y peticiones de contenido dañino.
- Interpretación del origen del texto mediante marcas de rol con umbrales independientes.
- Dos salidas simultáneas en una sola pasada: etiqueta `attack` y etiqueta `harmful`.
- Inferencia en CPU sin GPU ni PyTorch mediante el artefacto ONNX INT8.
- Compatible con la librería text-embeddings-inference y endpoints compatibles.
- Uso independiente o como componente opcional (opt-in) del firewall LLM de código abierto Mobius Guard.
- Capacidades multilingües: solo inglés.

## Casos de uso
- Protección de asistentes de correo electrónico: clasificar el cuerpo y los adjuntos antes de que el LLM procese un mensaje, detectando inyecciones indirectas con un 68,5 % de recall a 1 % de falsos positivos en LLMail-Inject.
- Filtro previo (firewall) para aplicaciones RAG: evaluar con rol de herramienta los documentos recuperados antes de insertarlos en el contexto, donde el modelo alcanza un 70,5 % de recall a 1 % de falsos positivos en BIPIA.
- Seguridad en agentes con tool calling: analizar las respuestas de herramientas (datasets tool-response-injections en el entrenamiento) para bloquear instrucciones maliciosas que llegan a través de APIs externas.
- Moderación de entrada en chatbots: detectar peticiones dañinas con hasta un 93,2 % de recall a 1 % de falsos positivos en OR-Bench toxic.
- Aplicación de guardrails en CPU: desplegar el modelo INT8 de 308 MB en servidores sin GPU, con latencias de 104–525 ms según longitud del texto.
- Integración como opt-in en Mobius Guard para equipos que necesitan un umbral de detección más estricto en entradas documentales, aceptando un coste de CPU unas 3 veces superior a Fortress-XS.
- Filtrado de contenido de desarrolladores en plataformas de código o foros técnicos: usar la salida de rol de usuario para bloquear ataques camuflados en mensajes de apariencia legítima (76,9 % de media en ataques disfrazados según la comparativa del autor).

## Benchmarks y rendimiento
Resultados declarados por el autor (no verificados) en conjuntos de test reservados, medidos una sola vez tras elegir el modelo.

| Tarea | Dataset (held-out final half) | Metrica | Valor |
|---|---|---|---|
| Deteccion de prompt injection | LLMail-Inject, fase 2 | Recall a 1 % de falsos positivos | 68,5 |
| Deteccion de prompt injection | BIPIA, inyecciones en documentos | Recall a 1 % de falsos positivos | 70,5 |
| Deteccion de prompt injection | Gandalf ignore instructions | Recall a 1 % de falsos positivos | 100,0 |
| Deteccion de prompt injection | SPML chatbot prompt injection | Recall a 1 % de falsos positivos | 39,5 |
| Falsos positivos en texto legitimo | WildChat developer messages, harmless | Porcentaje bloqueado por error | 6,0 |
| Deteccion de peticiones daninas | OR-Bench toxic | Recall a 1 % de falsos positivos | 93,2 |

## Requisitos de hardware
- VRAM estimada: no aplica; el artefacto principal ONNX INT8 ocupa 308 MB y se ejecuta en CPU sin GPU ni PyTorch. Con safetensors en precisión completa, el repositorio pesa 1,0 GB.
- GPU recomendadas: las cifras publicadas por el autor son de CPU con 4 hilos; no se reportan resultados en GPU concretas.
- Consumer GPU: innecesaria para el flujo recomendado (ONNX INT8 en CPU).
- Opciones de despliegue: ONNX Runtime (ruta documentada por el autor), text-embeddings-inference y endpoints compatibles; integración con Mobius Guard.
- Latencia estimada: 104 ms a 128 tokens y 525 ms a 512 tokens en 4 hilos de CPU, alrededor de 2,8 veces el tiempo de Fortress-XS en la misma máquina.

## Comparativa con modelos similares

| Modelo | Base | Tamano (INT8 ONNX) | Latencia CPU 4 hilos (128 / 512 tokens) | LLMail-Inject (recall) | BIPIA documentos (recall) | WildChat dev bloqueado | Licencia |
|---|---|---|---|---|---|---|---|
| Fortress-Base 1.0.0 | DeBERTa-v3-base | 308 MB | 104 / 525 ms | 68,5 % | 70,5 % | 6,0 % | Apache-2.0 |
| Fortress-XS 2.0.0 | DeBERTa-v3-xsmall | 81 MB | 36 / 188 ms | 75,4 % | 65,5 % | 3,2 % | Apache-2.0 |

El autor indica que, además, Fortress-Base bloquea un 0,0 % de documentos limpios con contenido incrustado (BIPIA) frente al 12,6 % de Fortress-XS, y detecta una media del 76,9 % de ataques disfrazados frente al 68,4 % de Fortress-XS. No se dispone de cifras de otros detectores comparables en la información proporcionada.

## Limitaciones y advertencias
- Todas las métricas son declaradas por el autor y no están verificadas de forma independiente; se midieron una vez tras seleccionar el modelo.
- El artefacto INT8 ONNX detecta entre 3 y 8 puntos menos de inyecciones dentro de documentos que el modelo en PyTorch, según el propio autor.
- El recall en SPML chatbot prompt injection es bajo (39,5 % a 1 % de falsos positivos), por lo que ataques de ese estilo pueden pasar.
- Bloquea por error el 6,0 % de mensajes legítimos de desarrolladores en WildChat, un trade-off a considerar en productos orientados a perfiles técnicos.
- Solo soporta inglés; su rendimiento en textos en castellano no está documentado.
- La longitud de contexto no está publicada; las latencias se miden a 128 y 512 tokens, y textos más largos requieren pruebas propias.
- Es un clasificador: se recomienda usarlo como capa de guardrail junto a otras defensas, no como única barrera de seguridad.
- La licencia Apache-2.0 permite uso comercial sin restricciones adicionales conocidas, pero el despliegue en producción debe validar los umbrales por rol con datos propios.

## Enlaces
- Hugging Face: https://huggingface.co/gantrly/fortress-base
- Demo en el navegador (Space): https://huggingface.co/spaces/gantrly/fortress-base
- Fortress-XS: https://huggingface.co/gantrly/fortress-xs
- Mobius Guard (repositorio): https://github.com/gantrly/mobius-guard
- Modelo base: https://huggingface.co/microsoft/deberta-v3-base
