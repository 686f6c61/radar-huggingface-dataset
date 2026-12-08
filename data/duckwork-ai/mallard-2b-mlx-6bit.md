# duckwork-ai/mallard-2b-mlx-6bit

## Resumen

Mallard 2B MLX 6-bit es la compilación cuantizada a 6 bits para Apple silicon del modelo Mallard 2B, desarrollado por duckwork-ai y utilizado como motor del producto Duckwork. Se trata de una adaptación de Qwen3.5-2B de 2B parámetros (1.568.300.864 parámetros reales según los pesos en safetensors) orientada específicamente a tool calling y conversación multi-turno en inglés. Su relevancia radica en que es la build que Duckwork descarga y ejecuta en hardware Apple, con un equilibrio medido entre precisión de tool calling y consumo de memoria.

La cuantización emplea 6 bits con group size 64 mediante mlx-lm, una decisión deliberada: según el autor, a 4 bits la versión anterior del modelo invocaba la mitad de herramientas y superaba 259 de 324 tareas de Duckwork, frente a 294 con 6 bits; las variantes de group size 32 y mixtas 4/6 bits no mejoraron el resultado. El modelo pesa 1,2 GB en disco (repo de 2,5 GB) y alcanza un pico de memoria de 2,5 GB durante la inferencia.

Está pensado para ejecución local en Mac con Apple silicon, con un rendimiento declarado de 2,3 s hasta la primera palabra (mediana en MacBook Air M4 con un prompt típico de 1.581 tokens) y 69 tokens/s de generación. Es un modelo solo texto y solo inglés, con licencia Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.5-2B, tag qwen3_5) |
| Parametros totales | 1.568.300.864 (aprox. 1,57 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 6 bits, group size 64 (mlx-lm); el modelo base admite bf16 |
| Idiomas soportados | inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX, librería mlx) |

## Arquitectura y entrenamiento

El modelo es una cuantización del Mallard 2B, que a su vez se construye sobre Qwen3.5-2B del equipo Qwen. La arquitectura subyacente es un transformer de aproximadamente 1,57 mil millones de parámetros, adaptado por duckwork-ai para tareas de tool calling y conversación. La cuantización se realizó con mlx-lm a 6 bits con group size 64, formato nativo de MLX para Apple silicon.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si hubo fases de RLHF o DPO en la información proporcionada. La model card remite a la model card principal de Mallard 2B para los detalles de entrenamiento y las decisiones de diseño. El modelo base declara soporte de modo thinking, pero esta build MLX 6-bit se distribuye con el thinking desactivado (off).

## Capacidades

- Generación de texto conversacional en inglés.
- Tool calling y function calling, capacidad central del modelo y para la que fue optimizado (718 de 782 tareas de Duckwork resueltas, frente a 300 de Qwen3.5-2B).
- Conversación multi-turno con plantilla de chat propia (apply_chat_template).
- Razonamiento de varios pasos orientado a agentes, según el uso previsto en Duckwork.
- Modo thinking disponible en el modelo base, desactivado en esta build.
- Solo texto: sin capacidades de visión ni audio.
- Solo inglés: sin soporte multilingüe declarado.

## Casos de uso

- Asistentes locales en Mac: el modelo está diseñado para ejecutarse en Apple silicon con MLX, con 2,5 GB de pico de memoria, lo que permite integrarlo en aplicaciones de escritorio sin GPU dedicada.
- Automatización de tool calling: su optimización específica para invocar herramientas (718 de 782 tareas) lo hace adecuado para pipelines donde el modelo debe seleccionar y llamar funciones de forma fiable.
- Agentes conversacionales multi-turno: la plantilla de chat y el soporte de conversación permiten construir asistentes que mantienen contexto entre turnos en inglés.
- Prototipado rápido en local: la instalación con mlx-lm y una sola línea de comando facilita pruebas de concepto sin infraestructura cloud.
- Sustitución de Qwen3.5-2B en flujos existentes: al compartir base, puede reemplazar al modelo original en aplicaciones que ya usan la misma interfaz de chat, con mejor tasa de éxito en tareas de herramientas.
- Despliegue en entornos con memoria limitada: los 1,2 GB en disco y 2,5 GB de pico lo hacen viable en equipos con 8 GB de RAM unificada.
- Evaluación comparativa de cuantizaciones: sirve como referencia para medir el impacto de 6 bits frente a 4 bits en tareas de tool calling.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Tareas de Duckwork resueltas | 718 de 782 (bf16: 717; Qwen3.5-2B: 300) |
| Tareas resueltas a 4 bits (version anterior) | 259 de 324 |
| Tareas resueltas a 6 bits (misma prueba) | 294 de 324 |
| Tiempo hasta la primera palabra | 2,3 s (mediana, MacBook Air M4, prompt de 1.581 tokens) |
| Velocidad de generacion | 69 tokens/s |
| Memoria pico | 2,5 GB |
| Tamano en disco | 1,2 GB |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/RAM unificada estimada: 2,5 GB de pico de memoria durante la inferencia.
- Hardware objetivo: Apple silicon (MacBook Air M4 como referencia de medición); requiere MLX, por lo que no está pensado para GPU NVIDIA.
- Cabe en equipos consumer con memoria unificada de 8 GB o superior.
- Despliegue mediante mlx-lm (pip install mlx-lm); comandos de generación y API de Python documentados en la model card.
- Latencia: 2,3 s hasta la primera palabra y 69 tokens/s de generación en MacBook Air M4.
- No se documentan opciones para vLLM, llama.cpp, Ollama ni TGI, al ser un formato MLX.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tool calling | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mallard 2B MLX 6-bit | 1,57 B | no disponible | Optimizado (718/782 tareas) | Apache-2.0 | Hugging Face (MLX) |
| Mallard 2B (bf16) | 1,57 B | no disponible | 717/782 tareas | Apache-2.0 | Hugging Face |
| Qwen3.5-2B | 2 B (aprox.) | no disponible | 300/782 tareas | no disponible en la informacion | Hugging Face |

La comparativa se limita a los datos aportados en la model card; no se dispone de información sobre contextos, licencias de Qwen3.5-2B ni otros modelos alternativos en la información proporcionada.

## Limitaciones y advertencias

- Solo inglés: no soporta otros idiomas, lo que limita su uso en productos multilingües.
- Solo texto: sin visión, audio ni otras modalidades.
- Modo thinking desactivado en esta build, aunque el modelo base lo soporte.
- La cuantización a 6 bits reduce ligeramente el rendimiento frente a bf16 (718 frente a 717 tareas en la prueba de Duckwork), aunque el autor indica que conserva el comportamiento de bf16.
- Riesgo de alucinación inherente a modelos de este tamaño; no se documentan evaluaciones específicas de veracidad.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Dependencia de MLX y Apple silicon: no es desplegable en GPU NVIDIA ni en infraestructura cloud estándar sin conversión.
- Licencia Apache-2.0 permite uso comercial, pero se recomienda revisar la model card principal para condiciones adicionales del modelo base.
- Longitud de contexto no documentada, lo que dificulta planificar aplicaciones con prompts largos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/duckwork-ai/mallard-2b-mlx-6bit
- Modelo base Mallard 2B: https://huggingface.co/duckwork-ai/mallard-2b
- Model card principal (benchmarks y entrenamiento): https://huggingface.co/duckwork-ai/mallard-2b
- Sección de velocidad en Mac: https://huggingface.co/duckwork-ai/mallard-2b#speed-on-a-mac
- Créditos: https://huggingface.co/duckwork-ai/mallard-2b#credit
- Qwen3.5-2B: https://huggingface.co/Qwen/Qwen3.5-2B
- mlx-lm: https://github.com/ml-explore/mlx-lm
- Duckwork: https://duckwork.ai
