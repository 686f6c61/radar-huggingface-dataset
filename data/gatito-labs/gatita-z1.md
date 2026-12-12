# gatito-labs/gatita-z1

## Resumen

Gatita-Z1 es un modelo de lenguaje de 7.298.011.136 parámetros (7,3B) desarrollado por Gatito Labs, orientado a generación de texto con razonamiento, código y diseño de frontend. Se distribuye bajo licencia Apache 2.0 y está pensado para ejecutarse en GPUs de consumo, según el autor, gracias a un razonamiento interno muy compacto que reduce el número de tokens generados frente a modelos competidores de su rango.

El modelo se apoya en la arquitectura Olmo 3 (etiqueta `olmo3` en el repositorio) y se publica en formato BF16 safetensors, con versiones cuantizadas GGUF y una variante nativa para Ollama. Declara una ventana de contexto de 65.536 tokens y soporte de inglés y español. Su propuesta diferencial es la eficiencia de tokens: el autor afirma que es hasta 4,7 veces más rápido y consume 4,5 veces menos tokens que modelos locales con razonamiento extendido comparables.

La relevancia actual del modelo radica en su enfoque en tareas de "diseño anti-slop" (evitar clichés genéricos de IA en interfaces y textos), código y lógica, con tres niveles de razonamiento configurables (`none`, `low`, `max`) mediante el prompt de sistema. No obstante, los datos de rendimiento proceden exclusivamente de benchmarks internos del autor, no verificados de forma independiente.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer basada en Olmo 3 (etiqueta `olmo3`; detalles internos no disponibles) |
| Parámetros totales | 7.298.011.136 (7,3B) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 65.536 tokens |
| Tipos de cuantización | BF16 (safetensors); GGUF (repo `gatitolabs/gatita-z1-GGUF`, incluye Q4_K_M); variantes Ollama `:none` y `:max` |
| Idiomas soportados | Inglés (en), español (es) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16) y GGUF |

## Arquitectura y entrenamiento

La información disponible indica que Gatita-Z1 es un transformer de 7,3B parámetros basado en la familia Olmo 3, según la etiqueta del repositorio. No se detallan en la model card el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron fases de RLHF o DPO. Tampoco se especifican innovaciones de atención (attention linear, decodificación especulativa u otras).

La innovación declarada por el autor se centra en el razonamiento interno compacto, descrito como "caveman `think` reasoning": el modelo genera notas de razonamiento muy breves antes de la respuesta final, lo que reduce el consumo de tokens. Esta capacidad se controla con tres niveles (`none`, `low`, `max`) mediante el prompt de sistema o interruptores en línea como `/no_think` o `/think max`. El autor afirma que la identidad y el estilo del modelo están integrados en los pesos, de modo que el prompt de sistema queda libre para instrucciones del usuario.

## Capacidades

- Generación de texto y razonamiento con tres niveles de profundidad configurables (`none`, `low`, `max`).
- Razonamiento con etiquetas think en modo `low` y `max`; en modo `none` se omiten por completo.
- Generación de código, con especial énfasis en componentes React y Tailwind CSS.
- Diseño de frontend: maquetación de interfaces, landing pages y componentes UI modernos.
- Redacción "anti-slop": escritura sin clichés genéricos de IA, según el autor.
- Lógica y resolución de restricciones (constraint precision).
- Multilingüe limitado a inglés y español.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, visión ni audio en la información disponible.

## Casos de uso

- Generación de componentes React + Tailwind: el modelo está entrenado específicamente para producir componentes de UI modernos; se le puede pedir un hero section o un formulario y obtener código listo para integrar en un proyecto frontend.
- Prototipado rápido de landing pages: dado su enfoque en diseño de frontend, sirve para generar maquetas de páginas de aterrizaje con estilos coherentes y sin clichés visuales genéricos.
- Redacción de copy para producto: la capacidad "anti-slop" declarada lo hace adecuado para generar textos de marketing o microcopy de interfaz evitando fórmulas trilladas.
- Asistencia de código en local: con 7,3B parámetros y versiones GGUF, puede desplegarse en una GPU de consumo para autocompletado y generación de funciones en un IDE o pipeline de desarrollo.
- Razonamiento lógico con restricciones: en tareas donde se deben respetar condiciones estrictas (validaciones, reglas de negocio), el modo `max` permite un scratchpad más profundo antes de responder.
- Chat conversacional ligero en inglés o español: con 65.536 tokens de contexto puede mantener conversaciones multi-turno y procesar documentos de longitud media en aplicaciones de atención al cliente o asistentes internos.
- Despliegue en entornos con recursos limitados: la variante Ollama y los GGUF cuantizados permiten ejecutarlo en estaciones de trabajo sin GPU de datacenter, priorizando latencia baja.

## Benchmarks y rendimiento

Resultados declarados por el autor en su suite local de 26 tareas (RTX 5070 de 12 GB, Ollama, Q4_K_M, temperatura 0.0). No verificados de forma independiente.

| Modelo | Tamaño | Global | Diseño | Código y lógica | Restricciones | Tokens/tarea | Latencia media | Velocidad | Calidad/100 tok |
|---|---|---|---|---|---|---|---|---|---|
| gatita-z1 (7B, por defecto) | 4,5 GB | 93,3% | 100,0% | 90,0% | 90,0% | 140,9 | 1,89 s | 79,0 t/s | 66,2 |
| gemma4:e4b (thinking) | 9,6 GB | 89,7% | 79,2% | 90,0% | 100,0% | 340,8 | 5,44 s | 69,8 t/s | 26,3 |
| mistral-nemo:12b | 7,1 GB | 87,2% | 91,7% | 80,0% | 90,0% | 116,8 | 2,60 s | 57,2 t/s | 74,7 |
| gatita-z1:none (7B, sin think) | 4,5 GB | 81,0% | 93,1% | 80,0% | 70,0% | 133,2 | 1,81 s | 80,2 t/s | 60,8 |
| mistral:7b | 4,4 GB | 71,5% | 94,4% | 60,0% | 60,0% | 136,3 | 1,16 s | 130,2 t/s | 52,5 |
| qwen3.5:4b (thinking) | 3,3 GB | 52,3% | 56,9% | 60,0% | 40,0% | 636,5 | 8,85 s | 76,6 t/s | 8,2 |

## Requisitos de hardware

- VRAM estimada en BF16: aproximadamente 14,6 GB de pesos, por lo que requiere alrededor de 16 GB de VRAM para inferencia completa en BF16.
- VRAM estimada en Q4_K_M: aproximadamente 4,5 GB, según la tabla de benchmarks del autor.
- GPU recomendadas: para BF16, A100, H100 o RTX 4090 (24 GB). Para cuantización Q4_K_M, cabe en GPUs de consumo como RTX 5070 (12 GB), RTX 4060 Ti, RTX 3080 o superiores.
- Cabe en GPU de consumo: sí, en versiones cuantizadas; el autor reporta ejecución en una RTX 5070 de 12 GB.
- Opciones de despliegue: transformers (BF16), llama.cpp y Ollama (GGUF), text-generation-inference (etiqueta `text-generation-inference`), y cualquier runtime compatible con GGUF.
- Latencia y throughput: según el autor, 79,0 t/s y 1,89 s de latencia media por tarea en RTX 5070 con Q4_K_M. No hay mediciones independientes.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Global (autor) | Disponibilidad |
|---|---|---|---|---|---|
| gatita-z1 | 7,3B | 65.536 | Apache 2.0 | 93,3% | HF (safetensors, GGUF), Ollama |
| mistral-nemo:12b | 12B | no disponible | Apache 2.0 | 87,2% | HF, Ollama |
| gemma4:e4b | no disponible | no disponible | no disponible | 89,7% | Ollama |
| qwen3.5:4b | 4B | no disponible | no disponible | 52,3% | Ollama |

Los datos de rendimiento de la comparativa proceden de la suite interna del autor, no de evaluaciones independientes, por lo que deben interpretarse con cautela.

## Limitaciones y advertencias

- Los benchmarks son internos del autor, no verificados de forma independiente y ejecutados sobre una única GPU y una suite de 26 tareas propia; no son comparables con MMLU, HumanEval o GSM8K.
- Riesgo de alucinación inherente a los modelos de 7B; no se documentan mitigaciones específicas.
- Cobertura lingüística limitada a inglés y español; el rendimiento en otros idiomas no está documentado.
- No se documenta soporte de tool calling, agentes ni visión, lo que limita su uso en pipelines agénticos complejos.
- El modo `none` reduce la precisión declarada (81,0% frente a 93,3% del modo `low`), por lo que desactivar el razonamiento penaliza tareas de lógica y restricciones.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías ni documentación sobre sesgos.
- No se detallan los datos de entrenamiento, lo que dificulta evaluar sesgos y procedencia del contenido.
- El repositorio tiene un volumen de descargas bajo (121) y un solo "like", lo que sugiere poca validación por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/gatito-labs/gatita-z1
- GGUF: https://huggingface.co/gatitolabs/gatita-z1-GGUF
- Ollama: https://ollama.com/gatitolabs/gatita-z1
- Sitio del desarrollador: https://gatito.tech
- Repositorio de benchmarks (imágenes): https://github.com/gatitotech/gatita/tree/main/assets/benchmarks/gatita-z1
