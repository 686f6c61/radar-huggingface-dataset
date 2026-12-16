# lahyk/Qlaude

## Resumen

Qlaude 31B es un ajuste fino mediante LoRA del modelo base google/gemma-4-31B-it, desarrollado por el usuario lahyk y publicado en Hugging Face. Se trata de un asistente de programación orientado a generar código completo y ejecutable (archivos íntegros con importes, estilos y estado) en lugar de fragmentos o placeholders, con una identidad propia que se declara como Qlaude 31B y no como Gemma ni Claude.

El modelo se distribuye en tres formatos: adaptador LoRA (lahyk/Qlaude), modelo fusionado completo (lahyk/Qlaude-full) y cuantizaciones GGUF para llama.cpp en Q4_K_M (~18,7 GB) y Q8_0 (~32,6 GB), además de un proyector visual mmproj (~0,81 GB). La versión actual es la v6, entrenada sobre 600 ejemplos con una longitud de contexto de entrenamiento de 4096 tokens y un enfoque marcadamente orientado a frontend, diseño de interfaces y tareas agenticas.

Su relevancia radica en el nicho concreto que cubre: un modelo de 31B parámetros ajustado específicamente para producir código frontend completo (React, TypeScript, CSS) y respuestas de estilo calmado y práctico, con soporte declarado para ruso, inglés y chino. No obstante, el repositorio registra 0 descargas y 0 likes en el momento de la consulta, y no se han publicado resultados de benchmarks estándar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivado de google/gemma-4-31B-it) |
| Parametros totales | 31B (heredados del modelo base; no se detalla desglose) |
| Parametros activos | no disponible |
| Longitud de contexto | 4096 tokens (contexto de entrenamiento); contexto nativo del base no disponible |
| Tipos de cuantizacion | GGUF Q4_K_M (~18,7 GB), GGUF Q8_0 (~32,6 GB); LoRA en bf16 |
| Idiomas soportados | Ruso (principal), ingles, chino |
| Licencia | other (heredada del modelo base; terminos no detallados) |
| Formato de pesos | safetensors (LoRA y modelo fusionado), GGUF (llama.cpp) |

## Arquitectura y entrenamiento

Qlaude 31B parte de google/gemma-4-31B-it y aplica un ajuste fino con LoRA de rango r=32 y lora_alpha=64 sobre las proyecciones de atención y MLP del modelo base. El entrenamiento se realizó durante 2 épocas con batch efectivo de 8 (batch 1 × acumulación 8), optimizador paged_adamw_8bit, scheduler cosine y precisión bf16. Los módulos objetivo son las proyecciones de atención y MLP de Gemma 4.

El conjunto de datos de la versión v6 consta de 600 ejemplos distribuidos en ocho grupos: mini (12, 2 %), identity (60, 10 %), code_style (60, 10 %), frontend (90, 15 %), agent (30, 5 %), claude (30, 5 %), design (60, 10 %) y design_v6 (258, 43 %). El grupo design_v6, dominante, contiene 258 ejemplos de los 600 disponibles, incluyendo landings HTML completos e interfaces de una sola página. El system prompt se amplió con directrices sobre CSS variables, layout responsive, sticky header, modales accesibles en página en lugar de alert(), padding consistente, estados hover/focus y animaciones sutiles. La versión v6 redujo el presupuesto total de ejemplos a 600 y el contexto a 4096 tokens respecto a iteraciones previas.

Las métricas de entrenamiento de v6 son: train loss 0.6208, eval loss 0.4503 en época 1 y 0.4077 en época 2, eval mean token accuracy 0.8947 y tiempo de entrenamiento de 2708 segundos. La versión v4 reportó eval loss 0.3403 y eval token accuracy 0.9089, valores mejores en loss pero con un conjunto de datos distinto.

## Capacidades

- Generación de código completo y ejecutable: para peticiones de código, el modelo entrega archivos íntegros con importes, componentes, estilos, estado y una breve explicación de la causa del problema, en lugar de fragmentos o placeholders.
- Frontend especializado: React, TypeScript, CSS, componentes, gestión de estado y depuración de mutaciones de estado (por ejemplo, el patrón arr.push(x) seguido de setState(arr)).
- Identidad propia: responde que es Qlaude 31B, no Gemma ni Claude, cuando se le pregunta quién es.
- Estilo de respuesta: calmado, educado y práctico, con la estructura causa primero, solución después.
- Tareas agenticas: escenarios de uso de herramientas (tool calling) y cadenas de llamadas con instrucciones cuidadosas.
- Diseño y maquetación: landings, interfaces de una página, modales accesibles, navegación y animaciones sutiles.
- Multilingüismo: ruso como idioma principal, con inglés y chino en conversación y documentación.
- Capacidad visual: el artefacto mmproj-Qlaude-31B-Q8_0.gguf (~0,81 GB) indica soporte de proyector visual en el modelo base Gemma 4, aunque la model card no detalla las capacidades de visión del ajuste.
- Razonamiento multi-paso y modo de pensamiento: no disponible en la información proporcionada.

## Casos de uso

- Generación de componentes React completos: el modelo está ajustado para devolver archivos TSX íntegros con importes, estado y estilos, lo que lo hace adecuado para prototipado rápido de componentes en un flujo de desarrollo frontend.
- Depuración de mutaciones de estado en React: el conjunto de datos incluye ejemplos de diagnóstico del patrón arr.push(x) / setState(arr), por lo que puede explicar la causa del fallo y entregar el componente corregido.
- Maquetación de landings y páginas de aterrizaje: el grupo design_v6 (43 % de los datos) contiene landings HTML completos e interfaces premium de una sola página, lo que permite generar páginas estáticas con CSS variables, layout responsive y animaciones sutiles.
- Asistente de programación conversacional en ruso: con ruso como idioma principal y un estilo calmado y educado, encaja en equipos que trabajan en ruso y necesitan explicaciones causa-solución junto al código.
- Escenarios agenticos con uso de herramientas: el grupo agent (30 ejemplos) cubre cadenas de llamadas a herramientas, útil para integrar el modelo en flujos donde debe invocar funciones o APIs con instrucciones precisas.
- Generación de documentación y código en inglés y chino: el soporte declarado para estos idiomas permite usarlo en documentación técnica y asistencia de código multilingüe.
- Despliegue local con llama.cpp: las cuantizaciones GGUF Q4_K_M (~18,7 GB) y Q8_0 (~32,6 GB) permiten ejecutar el modelo en estaciones de trabajo con GPU de gama alta o en servidores, sin depender de API externas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo reporta métricas de entrenamiento del ajuste LoRA:

| Metrica | Valor v6 |
|---|---|
| train loss | 0.6208 |
| eval loss epoch 1 | 0.4503 |
| eval loss epoch 2 | 0.4077 |
| eval mean token accuracy epoch 2 | 0.8947 |
| train runtime | 2708 s |
| train steps | 2 epochs |

No hay datos de MMLU, HumanEval, GSM8K ni de comparativas con modelos similares en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base tiene 31B parámetros; en bf16 requeriría aproximadamente 62 GB de VRAM (no confirmado en la documentación). En GGUF Q4_K_M (~18,7 GB de pesos) el requisito práctico ronda los 20-24 GB de VRAM; en Q8_0 (~32,6 GB) ronda los 34-38 GB.
- GPU recomendadas: para Q4_K_M, una RTX 4090 (24 GB) o A6000 (48 GB) permiten cargar el modelo; para Q8_0 se necesita A100 40/80 GB, H100 o dos GPU consumer de 24 GB en configuración multi-GPU. No hay datos de latencia ni throughput publicados.
- Cabe en GPU consumer: sí, en Q4_K_M cabe en una RTX 4090 de 24 GB; en Q8_0 no cabe en una única GPU consumer de 24 GB.
- Opciones de despliegue: llama.cpp (con los GGUF publicados), Transformers (con el modelo fusionado lahyk/Qlaude-full), y presumiblemente vLLM y TGI al ser un modelo de arquitectura Gemma compatible con transformers, aunque no se documenta explícitamente.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qlaude 31B (lahyk) | 31B | 4096 (entrenamiento) | Sin benchmarks publicados; eval loss 0.4077 | other | HF: LoRA, full, GGUF |
| google/gemma-4-31B-it | 31B | no disponible | no disponible | Gemma terms | HF oficial |
| Otros ajustes LoRA de Gemma 4 31B | 31B | variable | no disponible | variable | HF |

La comparativa con alternativas concretas no está disponible en la información proporcionada. El único punto de referencia documentado es el modelo base google/gemma-4-31B-it, del que Qlaude hereda arquitectura, tamaño y licencia, diferenciándose por el ajuste LoRA orientado a código frontend y por la identidad propia.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos en la model card; al heredar el modelo base Gemma 4, arrastra los sesgos del mismo, que no se detallan.
- Riesgo de alucinación: no hay evaluación publicada de alucinación; el ajuste con solo 600 ejemplos puede degradar capacidades generales del modelo base fuera del dominio de código frontend.
- Limitaciones de contexto: el contexto de entrenamiento es de 4096 tokens, inferior al contexto nativo del modelo base; no se documenta el contexto máximo efectivo tras el ajuste.
- Limitaciones de idioma: el ruso es el idioma principal; el soporte de inglés y chino se declara pero no se cuantifica. Otros idiomas no están garantizados.
- Restricciones de licencia: la licencia es "other" y se hereda de Gemma 4; los términos exactos para uso comercial no se detallan en la información disponible y deben consultarse en el modelo base.
- Caveat de producción: el repositorio registra 0 descargas y 0 likes, y no hay benchmarks estándar publicados; la validación en producción es responsabilidad del usuario. Las métricas de eval loss y token accuracy corresponden al ajuste LoRA, no a evaluaciones de capacidad general.
- El modelo está entrenado con un system prompt específico (incluido en la model card) para forzar la identidad y el formato de código completo; su comportamiento fuera de ese prompt no está documentado.

## Enlaces

- Repositorio LoRA: https://huggingface.co/lahyk/Qlaude
- Modelo fusionado completo: https://huggingface.co/lahyk/Qlaude-full
- GGUF para llama.cpp: https://huggingface.co/lahyk/Qlaude-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-31B-it
