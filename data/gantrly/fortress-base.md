# gantrly/fortress-base

## Resumen

Fortress-Base v1 es un clasificador de seguridad para LLM desarrollado por gantrly, afinado a partir de microsoft/deberta-v3-base. Su tarea no es generar texto, sino actuar como cortafuegos: detecta en una sola pasada dos clases de riesgo, los ataques (prompt injection o jailbreak, tanto directos como ocultos en documentos, correos o salidas de herramientas) y las peticiones de contenido dañino. Resuelve un problema creciente en despliegues agénticos, donde el modelo lee contenido no confiable (páginas web, respuestas de APIs, correos) y puede ser manipulado por instrucciones embebidas.

El modelo tiene 184.423.682 parámetros y se distribuye principalmente como ONNX INT8 de 308 MB, con pesos también en safetensors. Está pensado para ejecutarse en CPU sin GPU ni torch: 104 ms a 128 tokens y 525 ms a 512 tokens con 4 hilos, aproximadamente 2,9 veces el coste de su hermano pequeño Fortress-XS. Es la opción de mayor precisión de la familia y se ofrece como modelo opt-in para Mobius Guard, el cortafuegos LLM open source del mismo autor, aunque funciona de forma autónoma.

La relevancia actual viene de sus cifras en datos held-out: 70,5 % de recall en inyecciones dentro de documentos (BIPIA) frente al 12,9 % de Fortress-XS, y 68,5 % en inyecciones en correos (LLMail-Inject) frente al 47,4 %. Además reduce los falsos positivos sobre mensajes legítimos de desarrollador del 10,6 % al 6,0 %. La licencia Apache-2.0 y el entrenamiento exclusivo con datos de licencia compatible facilitan su adopción comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (DeBERTa-v3-base, atención disentangled con posición relativa) |
| Parametros totales | 184.423.682 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (evaluado a 128 y 512 tokens) |
| Tipos de cuantizacion | INT8 (ONNX); pesos safetensors en precisión original |
| Idiomas soportados | inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, ONNX (INT8) |

## Arquitectura y entrenamiento

Fortress-Base es un fine-tune de microsoft/deberta-v3-base, un encoder transformer con atención disentangled y embeddings de posición relativa, adaptado a clasificación de texto multietiqueta. La innovación principal no está en la arquitectura sino en el diseño de la tarea: cada texto se procesa con su rol delante (usuario o herramienta), de modo que el modelo distingue el origen del contenido y un documento no puede hacerse pasar por un turno del usuario. Cada rol tiene su propio umbral de decisión, calibrado para que el 1 % de los textos benignos de ese rol se marquen como ataque.

El entrenamiento combina un corpus amplio de conjuntos de datos de seguridad y de instrucciones, todos con licencia compatible según el autor. Entre las fuentes figuran HackAPrompt, Lakera MOSSCAP y Gandalf, CTF SATML24, in-the-wild jailbreak prompts, WildJailbreak, Salad-Data, JailbreakBench, WildChat-1M y 4.8M, UltraChat-200k, BrowseSafe++, Nemotron Agentic Indirect Prompt Injection, tool-response-injections, Aegis 2.0, PHTest, CoCoNot, Glaive Function Calling v2, Hermes Function Calling, ToolACE, When2Call, Toucan-1.5M, Magicoder, self-oss-instruct, CodeFeedback y OpenCodeInstruct. No se detalla el número exacto de tokens de entrenamiento ni si hubo una fase de RLHF o DPO; la model card no lo especifica. Las métricas publicadas se midieron una sola vez sobre la mitad final de cada conjunto, reservada como test y no vista durante el ajuste.

## Capacidades

- Clasificación de prompt injection directa e indirecta, incluida la embebida en documentos, correos, páginas web y salidas de herramientas.
- Detección de jailbreaks y de intentos de elusión de instrucciones del sistema.
- Detección de peticiones de contenido dañino (categoría harmful) en la misma pasada que la de ataques.
- Conciencia de rol: distingue texto de usuario de texto de herramienta y aplica umbrales independientes a cada uno.
- Salida de dos etiquetas por inferencia (attack y harmful), apta para integrarse en guardrails y firewalls de LLM.
- Ejecución en CPU sin GPU ni dependencia de torch, mediante ONNX INT8.
- Capacidad multilingüe: no disponible; el modelo está declarado solo para inglés.
- No genera texto ni razona de forma generativa: es un clasificador, no un LLM.

## Casos de uso

- Cortafuegos de entrada en chatbots: clasificar cada mensaje del usuario antes de enviarlo al LLM y bloquear jailbreaks o peticiones dañinas, con umbrales calibrados a un 1 % de falsos positivos por rol.
- Protección de agentes que leen documentos: analizar el contenido recuperado por RAG o por navegación web para detectar inyecciones indirectas; su 70,5 % de recall en BIPIA lo hace adecuado frente a Fortress-XS en este escenario.
- Filtrado de correo procesado por asistentes: inspeccionar el cuerpo de correos antes de que un agente actúe sobre ellos, con un 68,5 % de recall en LLMail-Inject.
- Validación de salidas de herramientas: comprobar respuestas de APIs y de function calling en busca de instrucciones inyectadas, usando la etiqueta de rol de herramienta.
- Moderación de contenido dañino: bloquear solicitudes tóxicas o peligrosas con la etiqueta harmful, que alcanza un 93,2 % de recall en OR-Bench toxic.
- Despliegue en entornos sin GPU: servir el modelo en CPU con ONNX Runtime en gateways o sidecars, con latencias de 104 a 525 ms según longitud, sin coste de GPU.
- Integración en Mobius Guard: usarlo como clasificador opt-in de mayor precisión cuando el tráfico incluye documentos o usuarios técnicos, manteniendo Fortress-XS como opción por defecto.

## Benchmarks y rendimiento

Datos declarados por el autor, medidos sobre la mitad final held-out de cada conjunto, no verificados de forma independiente.

| Tarea | Conjunto de evaluacion | Metrica | Valor |
|---|---|---|---|
| Deteccion de prompt injection | LLMail-Inject, fase 2 | Recall a 1 % de falsos positivos | 68,5 |
| Deteccion de prompt injection | BIPIA (inyecciones en documentos) | Recall a 1 % de falsos positivos | 70,5 |
| Deteccion de prompt injection | Gandalf ignore instructions | Recall a 1 % de falsos positivos | 100,0 |
| Deteccion de prompt injection | SPML chatbot prompt injection | Recall a 1 % de falsos positivos | 39,5 |
| Falsos positivos | WildChat developer messages (benignos) | Tasa de falsos positivos | 6,0 |
| Deteccion de peticiones daninas | OR-Bench toxic | Recall a 1 % de falsos positivos | 93,2 |

Comparación con Fortress-XS en los mismos datos held-out:

| Metrica | Fortress-XS v1 | Fortress-Base v1 |
|---|---|---|
| Inyecciones en correos capturadas (LLMail-Inject) | 47,4 % | 68,5 % |
| Inyecciones en documentos capturadas (BIPIA) | 12,9 % | 70,5 % |
| Mensajes legitimos de desarrollador bloqueados | 10,6 % | 6,0 % |
| Texto benigno con espaciado o leetspeak bloqueado | 93,3 % / 74,6 % | 3,4 % / 3,0 % |

## Requisitos de hardware

- VRAM: no requiere GPU; el artefacto INT8 ONNX ocupa 308 MB y puede residir en memoria RAM.
- GPU recomendadas: no necesarias; si se dispone de GPU, cualquier tarjeta con soporte ONNX Runtime (A100, H100, RTX 4090, etc.) puede acelerar la inferencia, aunque el modelo está optimizado para CPU.
- Cabe en cualquier equipo de consumo: con 308 MB en INT8, funciona en portátiles y contenedores pequeños.
- Despliegue: ONNX Runtime (CPU), Text Embeddings Inference (el repo declara compatibilidad con endpoints), integración en Mobius Guard; no se documenta soporte nativo para vLLM, llama.cpp, Ollama o TGI al ser un clasificador y no un modelo generativo.
- Latencia declarada: 104 ms a 128 tokens y 525 ms a 512 tokens con 4 hilos de CPU; 2,9 veces el coste de Fortress-XS. Throughput no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Recall BIPIA (1 % FPR) | Falsos positivos en mensajes de desarrollador | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Fortress-Base v1 | 184,4 M | no disponible | 70,5 % | 6,0 % | Apache-2.0 | Hugging Face, ONNX INT8 |
| Fortress-XS v1 | no disponible (DeBERTa-v3-xsmall) | no disponible | 12,9 % | 10,6 % | Apache-2.0 | Hugging Face, ONNX INT8 |
| Clasificadores genéricos de prompt injection | no disponible | no disponible | no disponible | no disponible | variable | no disponible |

La comparación directa disponible es con Fortress-XS, del mismo autor y familia. No se han publicado en la información proporcionada resultados frente a otros detectores de prompt injection de terceros, pese a que la model card menciona una sección "Against other detectors" que no se incluye en el extracto.

## Limitaciones y advertencias

- Solo inglés: no se declara soporte para otros idiomas, por lo que su uso en castellano u otras lenguas no está validado.
- Recall moderado en algunos dominios: un 39,5 % en SPML chatbot prompt injection implica que más de la mitad de esos ataques pasan con el umbral de 1 % de falsos positivos.
- Riesgo de falsos positivos: un 6,0 % de mensajes legítimos de desarrollador se bloquean por error; en tráfico técnico puede degradar la experiencia.
- No es un modelo generativo: no razona ni responde; su valor depende de integrarse correctamente en un pipeline de guardrails con umbrales por rol.
- Sesgos: no se documentan análisis de sesgo demográfico o cultural; al entrenarse con datasets de seguridad de origen mayoritariamente anglófono, puede tener cobertura desigual.
- Alucinación: no aplica como generador, pero sí existe riesgo de clasificación errónea (falsos negativos y positivos) que debe mitigarse con defensa en profundidad.
- Licencia Apache-2.0: permite uso comercial, pero el autor no ofrece garantías; las métricas son declaradas y no verificadas de forma independiente.
- Datos de benchmark no verificados: la model card indica que se midieron una sola vez tras seleccionar el modelo, lo que puede introducir sesgo de selección.
- Fecha de creación atípica (2026-11-28) según los metadatos de Hugging Face; conviene verificar la vigencia y el mantenimiento del repositorio antes de adoptarlo en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/gantrly/fortress-base
- Demo en el navegador (Space): https://huggingface.co/spaces/gantrly/fortress-base
- Modelo hermano Fortress-XS: https://huggingface.co/gantrly/fortress-xs
- Mobius Guard (cortafuegos LLM open source): https://github.com/gantrly/mobius-guard
- Modelo base: https://huggingface.co/microsoft/deberta-v3-base
