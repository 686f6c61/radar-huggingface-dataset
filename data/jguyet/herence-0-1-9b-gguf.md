# jguyet/herence-0.1-9b-gguf

## Resumen

Herence 0.1 (9B) es un modelo de lenguaje especializado en navegación de código y preparación de cambios sobre repositorios, desarrollado por jguyet como agente interno de la herramienta Coherence. Se construye como un ajuste fino mediante LoRA sobre Qwen3.5-9B (Apache-2.0) y se distribuye en formato GGUF cuantizado a Q4_K_M, con un tamano de 5,4 GB, pensado para ejecutarse íntegramente en local con un límite de 10 GB de RAM. Su función es explorar un repositorio en modo de solo lectura con tres herramientas (`Read`, `Grep`, `Glob`) y preparar una modificación sin aplicarla, indicando qué ficheros leer o modificar y qué reglas debe respetar el cambio.

El modelo se entrena por destilación de trazas generadas por MiMo-V2.6 Flash (309 B MoE, licencia MIT) dentro del bucle de herramientas de Coherence, sobre 158 trazas de agente recogidas en 11 repositorios públicos con licencias permisivas. El ajuste LoRA tiene rango 16, escala 20, se aplica a los últimos 16 bloques (21,6 M de parámetros) y se fusiona en el modelo base antes de la cuantización. El entrenamiento se realizó con MLX sobre un Apple M3 Max, con 0,82 épocas y parada temprana por pérdida de validación.

La relevancia del modelo radica en su enfoque de privacidad: al ejecutarse en la máquina del usuario, el código auditado no sale del entorno local. La versión 0.1 es una vista previa que cumple 4 de los 6 criterios de aceptación fijados por el autor, y presenta limitaciones documentadas, especialmente en la retención de restricciones (20 % frente al 63 % del profesor).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Qwen3.5-9B) con adaptación LoRA fusionada |
| Parametros totales | 9B (modelo base); adaptador LoRA de 21,6 M de parámetros |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 131.072 tokens (configuración recomendada en llama-server) |
| Tipos de cuantizacion | Q4_K_M (única publicada) |
| Idiomas soportados | inglés, francés |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (`herence-0.1-9b-q4_k_m.gguf`, 5,4 GB) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-9B, un transformer decoder-only de la familia Qwen, y aplica un ajuste LoRA de rango 16 y escala 20 sobre los últimos 16 bloques, lo que supone 21,6 M de parámetros entrenables. El adaptador se fusiona en los pesos del modelo base y el resultado se cuantiza a Q4_K_M para su distribución en GGUF. La model card menciona una implementación diferenciable y troceada de *gated-delta* para Qwen 3.5 desarrollada específicamente para el entrenamiento con MLX.

El entrenamiento se basa en destilación de trazas: el profesor MiMo-V2.6 Flash (309 B MoE, MIT) se ejecuta dentro del bucle de herramientas de Coherence para generar 158 trazas de agente sobre 11 repositorios públicos con licencias permisivas. No se usan trazas de modelos propietarios. Solo se aprende de los turnos del asistente (razonamiento, llamadas a herramientas y respuesta final), enmascarando los prompts y el contenido de los ficheros. El ajuste se realizó con MLX en un Apple M3 Max, con tasa de aprendizaje 5e-5, 0,82 épocas y parada temprana según la pérdida de validación.

## Capacidades

- Navegación de repositorios en modo de solo lectura mediante tres herramientas: `Read`, `Grep` y `Glob`.
- Preparación de cambios sin aplicarlos: identificación de ficheros a leer o modificar y de las reglas que debe respetar la modificación.
- Razonamiento multi-paso con bucle de agente y llamadas a herramientas encadenadas.
- Soporte de tool calling y function calling compatible con clientes OpenAI.
- Generación de texto conversacional orientada a tareas de agente.
- Capacidades multilingües limitadas a inglés y francés.
- No incluye visión: la torre visual del modelo base no se ha incorporado.

## Casos de uso

- Auditoría de repositorios en local: el modelo explora el código con `Read`, `Grep` y `Glob` sin salir de la máquina del usuario, lo que permite auditar código privado o sujeto a confidencialidad sin enviarlo a servicios externos.
- Preparación de cambios asistida: dado un requisito, el modelo identifica qué ficheros leer o modificar y qué reglas debe respetar el cambio, sirviendo como paso previo a la edición manual o a otro agente.
- Integración en pipelines de revisión de código: al ser compatible con clientes OpenAI y ejecutarse con llama-server, puede conectarse a herramientas de CI/CD para generar propuestas de cambio estructuradas antes de la revisión humana.
- Medición de la coherencia entre código y documentación: es el agente interno de Coherence, por lo que encaja en flujos que evalúan cómo la documentación guía a los agentes de programación.
- Asistencia a desarrolladores en entornos con RAM limitada: con 5,4 GB de pesos y un objetivo de 10 GB de RAM, puede ejecutarse en portátiles y estaciones de trabajo sin GPU dedicada de gran tamano.
- Prototipado de agentes de navegación de código: sirve como base para experimentar con bucles de herramientas y prompts de exploración de repositorios en inglés o francés.

## Benchmarks y rendimiento

La model card publica una evaluación sobre 4 repositorios públicos no vistos en entrenamiento (requests, zustand, fzf, bat), con el mismo juez de restricciones (Claude) para todas las variantes:

| Métrica | Herence 0.1 | Qwen3.5-9B base | Profesor | Claude | Codex |
|---|---|---|---|---|---|
| Reglas escritas como código (menor es mejor) | 0 % | 97 % | 2 % | 0 % | 1 % |
| Llamadas a herramientas por ejecución (mediana) | 10 | 25 | 13 | 8 | 7 |
| Ejecuciones fallidas | 0 % | 30 % | 34 % | 0 % | 0 % |
| Ejecuciones con bucle | 19 % | 86 % | 3 % | 0 % | 1 % |
| Ficheros esenciales abiertos | 56 % | 85 % | 80 % | 55 % | 64 % |
| Restricciones retenidas | 20 % | 15 % | 63 % | 57 % | 57 % |

El modelo base se midió solo en zustand y fzf. Cada fila agrega los perfiles solo, manager y sub-agente.

## Requisitos de hardware

- VRAM/RAM estimada: aproximadamente 5,4 GB para los pesos Q4_K_M; el autor fija un objetivo de ejecución con 10 GB de RAM o menos.
- GPU recomendadas: no se especifican en la información disponible; el modelo se entrena y distribuye para ejecución local, incluyendo CPU.
- Cabe en GPU de consumo: sí, por tamano de pesos, aunque no se detallan modelos concretos.
- Opciones de despliegue: llama.cpp mediante `llama-server` (comando documentado con `--jinja`, `-c 131072`, `-ctk q8_0`, `-ctv q8_0`, `-fa on`, `-np 1`, `--cache-ram 0`); cualquier cliente compatible con OpenAI y tool calling.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Enfoque |
|---|---|---|---|---|---|
| Herence 0.1 | 9B (LoRA 21,6 M) | 131.072 | Apache-2.0 | GGUF Q4_K_M | Agente de navegación de código y preparación de cambios |
| Qwen3.5-9B base | 9B | no disponible en la información | Apache-2.0 | safetensors (base) | Modelo generalista de texto |
| MiMo-V2.6 Flash (profesor) | 309B MoE | no disponible en la información | MIT | no disponible | Modelo generalista usado como profesor |

No se dispone de datos de benchmarks de terceros para una comparación más amplia.

## Limitaciones y advertencias

- El contenido va por detrás de la forma: imita el estilo de exploración y el formato de salida del profesor, pero retiene muchas menos restricciones (20 % frente al 63 %). No debe usarse para juzgar la retención de restricciones.
- Persisten bucles: el 19 % de las ejecuciones entra en bucle, sobre todo más allá de 15 llamadas a herramientas; las trazas de entrenamiento por encima de ese presupuesto se filtraron.
- Sensibilidad a los prompts: los modelos pequenos reaccionan con fuerza a la redacción, por lo que conviene mantener los prompts de Coherence.
- Solo texto: no incluye la torre visual del modelo base.
- Idiomas limitados a inglés y francés.
- Versión 0.1 de vista previa: cumple 4 de los 6 criterios de aceptación fijados por el autor.
- Riesgo de alucinación y de selección incompleta de ficheros esenciales (56 % frente al 80 % del profesor).
- Licencia Apache-2.0: permite uso comercial, pero el modelo es un derivado de Qwen3.5-9B y conserva su licencia.

## Enlaces

- Hugging Face: https://huggingface.co/jguyet/herence-0.1-9b-gguf
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Perfil del autor: https://github.com/jguyet
