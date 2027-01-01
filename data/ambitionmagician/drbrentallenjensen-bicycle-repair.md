# ambitionmagician/drbrentallenjensen-bicycle-repair

## Resumen

Bicycle Repair es un modelo especializado de generación de texto en inglés, desarrollado por Dr. Brent Allen Jensen (Radical Blueprinting Research) y distribuido por el usuario ambitionmagician. Se trata de un ajuste mediante LoRA del modelo base HuggingFaceTB/SmolLM2-1.7B, fusionado y cuantizado en formato GGUF Q4_K_M, orientado exclusivamente al diagnóstico y mantenimiento de bicicletas. El modelo está pensado para funcionar de forma completamente offline en hardware convencional, sin necesidad de conexión a la nube ni de cuentas de usuario.

El modelo aborda un problema concreto: ofrecer un asistente conversacional que guíe al mecánico doméstico en el diagnóstico de síntomas (ruidos, saltos de cadena, holguras, frenos que rozan) siguiendo un método ordenado por probabilidad y coste de la causa. Su ventana de contexto efectiva es reducida (secuencia de entrenamiento de 256 tokens), lo que limita las conversaciones a intercambios breves. Con 1.711.376.384 parámetros y un archivo de 1,06 GB, está diseñado para ejecutarse en equipos modestos, incluidas placas como la Jetson Orin Nano.

Su relevancia radica en demostrar un flujo de trabajo completo de especialización: ajuste LoRA de bajo coste sobre un modelo pequeño, cuantización GGUF y evaluación con un examen sellado de 100 ítems. La licencia Apache-2.0 facilita el uso y la redistribución.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base: SmolLM2-1.7B) |
| Parametros totales | 1.711.376.384 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 256 tokens (secuencia usada en entrenamiento; no se indica contexto máximo del base) |
| Tipos de cuantizacion | GGUF Q4_K_M |
| Idiomas soportados | inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (archivo `drbrentallenjensen-bicycle-repair-Q4_K_M.gguf`, 1.055.608.896 bytes) |

## Arquitectura y entrenamiento

El modelo se construye sobre HuggingFaceTB/SmolLM2-1.7B, un transformer decoder-only de 1.711.376.384 parámetros, al que se le aplicó un adaptador LoRA fusionado posteriormente y cuantizado a GGUF Q4_K_M. El ajuste LoRA empleó rango 16 y alpha 32 sobre las proyecciones q y v, con longitud de secuencia de 256 tokens, acumulación de gradiente de 16, tasa de aprendizaje 1.5e-4 con programación coseno y 500 pasos. El entrenamiento se completó el 28 de diciembre de 2026 en una NVIDIA Jetson Orin Nano. El formato de prompt utilizado tanto en entrenamiento como en la plantilla de Ollama es `### Instruction:` / `### Response:`.

El conjunto de datos de entrenamiento consta de 2.152 filas de entrenamiento y 100 de validación, procedentes de un conjunto de 2.352 pares conservados tras un control de calidad que rechazó 50 pares. La evaluación se realizó sobre un examen sellado de 100 ítems, congelado antes del entrenamiento (sha256 4ce7638b49870894eebc48551094635a38656621e49ce09b15053f821bfd7183). No se mencionan técnicas de RLHF, DPO ni decodificación especulativa.

## Capacidades

- Generación de texto en inglés orientada a diagnóstico y mantenimiento de bicicletas.
- Diagnóstico de síntomas por momento de aparición: pedaleo, rueda libre, frenado, giro.
- Ajuste de desviadores e indexación del cambio, distinción entre estiramiento de cable y patilla doblada.
- Centrado de ruedas, valoración de tensión de radios y criterios de desgaste de llanta.
- Mantenimiento de bujes, direcciones y pedalieres: holgura, precarga y rodamientos con ruido.
- Purga y alineación de frenos, asentado de pastillas y localización de chirridos.
- Planificación de checklist previa a la ruta y selección de herramientas domésticas.
- Funciona completamente offline en ejecutores compatibles con llama.cpp y en Ollama.
- Formato de instrucción único (`### Instruction:` / `### Response:`).
- No se indica soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento explícito.

## Casos de uso

- Diagnóstico de ruidos en la transmisión: el modelo guía al usuario a aislar si el clic ocurre solo pedaleando, solo en rueda libre o en ambos, para descartar caja de pedalier o cassette. Adecuado porque su entrenamiento se centró en ese tipo de razonamiento ordenado.
- Ajuste de desviador trasero: el modelo describe cómo indexar desde cable flojo, distinguir estiramiento de cable de patilla doblada. Se usaría como lista de verificación de taller offline.
- Mantenimiento de ruedas: el modelo permite preguntar sobre corrección de alabeo, tensión de radios y criterios para sustituir una llanta.
- Servicio de bujes y pedalier: consulta sobre juego axial, precarga y signos de rodamientos dañados sin desmontar.
- Preparación de herramientas: planificar un kit doméstico ordenado por prioridad según los problemas habituales del usuario.
- Evaluación docente: uso en cursos de mecánica ciclista como asistente de preguntas de diagnóstico con respuesta guiada.
- Uso de campo sin conexión: integrado en un dispositivo portátil (por ejemplo, una Jetson Orin Nano o un portátil) para consultas rápidas en ruta o en taller.

## Benchmarks y rendimiento

| Metrica | Base | Ajustado | Delta |
|---|---|---|---|
| Token-F1 (examen sellado, 100 ítems) | 0.2626 | 0.3779 | +0.1153 |
| NLL de referencia (teacher-forced) | 2.0669 | 1.7275 | -0.3394 |

Método de evaluación: formato exacto de entrenamiento, decodificación greedy, máximo 96 tokens nuevos, token F1, puntuado fuera de placa. No se publican resultados en MMLU, HumanEval, GSM8K ni otros benchmarks estándar.

## Requisitos de hardware

- VRAM estimada en inferencia: aproximadamente 1 GB adicional al peso del archivo (1,06 GB en Q4_K_M), más overhead del runner.
- GPU recomendadas: no se especifican; por tamaño, cualquier GPU con al menos 2 GB de VRAM libre es suficiente.
- Cabe en GPU consumer: sí, en modelos como RTX 3050, RTX 3060, RTX 4090 y GPUs integradas con memoria compartida suficiente.
- Despliegue: Ollama (`ollama run ambitionmagician/drbrentallenjensen-bicycle-repair`) y cualquier ejecutor compatible con llama.cpp.
- Se entrenó en NVIDIA Jetson Orin Nano, lo que confirma viabilidad en dispositivos de borde.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Dominio | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ambitionmagician/drbrentallenjensen-bicycle-repair | 1.711.376.384 | 256 (entrenamiento) | Bicicletas (inglés) | Apache-2.0 | GGUF en Hugging Face y Ollama |
| HuggingFaceTB/SmolLM2-1.7B | ~1.711M | no disponible en esta ficha | Generalista (inglés) | Apache-2.0 | Hugging Face |
| Modelos generalistas de ~1B-2B | ~1B-2B | 2K-8K típico | Generalista | variable | Hugging Face |

No se dispone de otros especialistas comparables de reparación de bicicletas en la información proporcionada.

## Limitaciones y advertencias

- El propio autor advierte de que, por su tamaño (1.7B), el modelo puede ser fluido pero incorrecto; es un asistente de diagnóstico, no un sustituto del manual del fabricante ni de un mecánico cualificado.
- Riesgo de alucinación relevante: no se debe confiar en valores de par de apriete, límites de desgaste o procedimientos sin contrastar con la documentación del componente.
- Sistemas de seguridad: frenos, dirección y ruedas requieren verificación frente a documentación oficial; una grieta o doblez en cuadro o horquilla debe detener el uso.
- Ventana de contexto corta de entrenamiento (256 tokens), lo que limita conversaciones extensas o preguntas con mucho contexto técnico.
- Monolingüe en inglés; no hay soporte documentado para español.
- La evaluación se limita a un examen sellado de 100 ítems; demuestra aprendizaje en esa distribución, no dominio real del mundo.
- Uso comercial permitido por licencia Apache-2.0, pero sin garantías ni respaldo de seguridad.
- El modelo es de un solo tema: no es adecuado para preguntas ajenas a la reparación de bicicletas.

## Enlaces

- Hugging Face: https://huggingface.co/ambitionmagician/drbrentallenjensen-bicycle-repair
- Ollama: https://ollama.com/ambitionmagician/drbrentallenjensen-bicycle-repair
- Kit de soporte (Gumroad): https://drbrentallenjensen.gumroad.com
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM2-1.7B
