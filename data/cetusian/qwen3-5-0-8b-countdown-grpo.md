# cetusian/qwen3.5-0.8b-countdown-grpo

## Resumen

corvex-0.8b es un adaptador LoRA entrenado con GRPO (Group Relative Policy Optimization) sobre el modelo base Qwen/Qwen3.5-0.8B, desarrollado por el usuario cetusian dentro de su colección "action fleet". El modelo está especializado en resolver puzles aritméticos tipo Countdown: dada una lista de números y un objetivo, debe construir una expresión que use cada número exactamente una vez con las operaciones suma, resta, multiplicación y división para alcanzar el objetivo. El autor reporta una mejora de precisión del 1,0 % al 69,5 % en 200 puzles held-out tras 80 pasos de GRPO.

La relevancia del modelo es fundamentalmente metodológica: se presenta como una demostración mínima y reproducible de cómo el aprendizaje por refuerzo puede enseñar a un modelo muy pequeño (0,8 mil millones de parámetros) a razonar paso a paso en un dominio acotado. Todo el kit de entrenamiento (configuraciones, entorno, función de recompensa) está publicado bajo el motor surogate, lo que permite reconstruir el experimento o adaptarlo a otras tareas.

El modelo base Qwen3.5-0.8B emplea una arquitectura híbrida de 24 capas con un patrón 3:1 (18 capas gated DeltaNet y 6 capas de atención completa) y anchura 1024. El adaptador se distribuye como pesos PEFT en safetensors y requiere cargar el modelo base por separado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre transformer híbrido Qwen3.5 (18 capas gated DeltaNet + 6 capas de atención completa, 24 capas totales, anchura 1024) |
| Parametros totales | 0,8 mil millones (modelo base); el adaptador LoRA es una fracción adicional no especificada |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (las respuestas de entrenamiento se limitaron a 1536 tokens) |
| Tipos de cuantizacion | no disponible (pesos del adaptador en safetensors; el base admite las cuantizaciones habituales de transformers) |
| Idiomas soportados | inglés (declarado en la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se entrena sobre Qwen3.5-0.8B, un transformer híbrido que combina capas gated DeltaNet (memoria recurrente rápida) con capas de atención completa en una proporción 3:1. El ajuste se realiza mediante LoRA con rango 16 sobre este base, usando GRPO como algoritmo de refuerzo. La recompensa es binaria: vale 1 cuando la expresión dentro de la etiqueta answer usa exactamente los números dados y alcanza el objetivo, y 0 en caso contrario.

El entrenamiento consistió en 80 pasos de GRPO ejecutados en una única GPU L40S durante 67 minutos, con 16 puzles por paso y 8 rollouts por puzle, respuestas de hasta 1536 tokens y el modo de pensamiento desactivado (thinking off). Los puzles se generan de forma sintética y todos son resolubles por construcción, sin uso de datasets externos. Una innovación metodológica destacable documentada por el autor es el papel del presupuesto de tokens como "currículo": con un límite de 1024 tokens el modelo alcanzó el 61 % y luego cayó al 48,5 %, porque los intentos largos se truncaban, obtenían recompensa 0 y el modelo aprendía que razonar no compensaba; al ampliar a 1536 tokens la precisión siguió subiendo.

## Capacidades

- Generación de expresiones aritméticas que resuelven puzles Countdown (cuatro números y un objetivo, operaciones + − × ÷).
- Razonamiento paso a paso explícito: el modelo escribe cada operación intermedia antes de dar la respuesta final.
- Autoverificación del resultado dentro de la propia generación.
- Modo de pensamiento desactivado: todo el razonamiento se emite como texto visible, sin etiquetas think.
- Termina el turno con el token de fin de texto y con el token de fin de mensaje, lo que facilita el parseo en servidores de inferencia.
- Capacidades multilingües limitadas al inglés según la model card.
- No se documentan tool calling, function calling, agentes multi-paso, visión ni audio.

## Casos de uso

- Demostración didáctica de aprendizaje por refuerzo: sirve para ilustrar en un aula o tutorial cómo GRPO pasa un modelo pequeño del 1 % al 69,5 % en una tarea concreta en una sola GPU y una hora, con todo el kit reproducible.
- Tutor de puzles aritméticos: al escribir cada paso intermedio, un estudiante puede seguir el razonamiento y detectar errores, lo que lo hace útil como generador de soluciones comentadas para ejercicios tipo Countdown.
- Banco de pruebas para investigación en RL: el autor publica configuración, entorno y función de recompensa, de modo que un investigador puede modificar la recompensa, el presupuesto de tokens o el calendario y observar el efecto sobre la precisión.
- Generación de datos sintéticos de razonamiento: las trazas paso a paso producidas pueden filtrarse y reutilizarse como datos de entrenamiento supervisado para modelos mayores en tareas aritméticas.
- Evaluación comparativa de estrategias de decodificación: al ser una tarea con respuesta verificable automáticamente, permite medir el impacto de decodificación greedy frente a muestreo y de distintos límites de tokens.
- Componente de un pipeline mayor de agentes: integrado mediante transformers y peft, puede actuar como subherramienta aritmética de un sistema que delegue en él la resolución de puzles numéricos concretos.
- Despliegue en dispositivo: con 0,8 mil millones de parámetros, el modelo base más el adaptador cabe en hardware de consumo, lo que habilita demos offline de razonamiento aritmético.

## Benchmarks y rendimiento

Datos declarados por el autor en la model card (decodificación greedy, mismo prompt y presupuesto que en entrenamiento, una sola ejecución):

| Modelo / paso | Puzles resueltos (200 held-out) |
|---|---|
| Qwen3.5-0.8B base | 1,0 % |
| Paso 20 | 61,5 % |
| Paso 40 | 54,0 % |
| Paso 60 | 62,0 % |
| Paso 80 (este adaptador) | 69,5 % |

Comprobación externa con transformers + peft sobre los primeros 24 puzles held-out: 0 % → 66,7 %. En la misma comprobación, los puzles de cuatro números se resolvieron en 5 de 12 casos, frente a 11 de 12 en los de tres números.

## Requisitos de hardware

- VRAM estimada: el modelo base de 0,8 mil millones de parámetros en bfloat16 ocupa aproximadamente 1,6 GB de pesos; con el adaptador y el contexto de 1536 tokens, la inferencia cabe holgadamente en 4-6 GB de VRAM según la implementación.
- GPU recomendadas: cualquier GPU de consumo moderna (RTX 3060 12 GB, RTX 4060 Ti, RTX 4090) es suficiente; el entrenamiento se realizó en una L40S profesional.
- Cabe en GPU de consumo: sí, en la práctica totalidad de tarjetas con 6 GB o más.
- Opciones de despliegue: transformers + peft (documentado por el autor), servidor surogate (gestiona las paradas de generación), y previsiblemente vLLM o llama.cpp tras fusionar el adaptador con el base y convertirlo a los formatos correspondientes (no documentado por el autor).
- Latencia y throughput: no disponibles; el entrenamiento completo de 80 pasos tardó 67 minutos en una L40S.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| corvex-0.8b | 0,8 B (base) + LoRA | no disponible | Countdown aritmético | Apache 2.0 | Hugging Face (adaptador PEFT) |
| mantix-0.8b (mismo autor) | 0,8 B (base) + LoRA | no disponible | Peticiones de teléfono a llamadas de función | Apache 2.0 | Hugging Face |
| sentrikat-0.8b (mismo autor) | 0,8 B (base) + LoRA | no disponible | Guardia de política de contenido | Apache 2.0 | Hugging Face |
| spinnex-0.8b (mismo autor) | 0,8 B (base) + LoRA | no disponible | Documentos a JSON | Apache 2.0 | Hugging Face |

No se dispone de datos de benchmarks de modelos externos comparables en la información proporcionada; las alternativas más cercanas son las otras unidades de la misma familia action fleet, que comparten base y metodología pero resuelven tareas distintas.

## Limitaciones y advertencias

- Dominio estrictamente limitado a puzles Countdown; no es un modelo de matemáticas general ni un asistente conversacional.
- Los puzles de cuatro números siguen siendo difíciles (5 de 12 resueltos frente a 11 de 12 en los de tres números).
- Resultados procedentes de una sola ejecución y una sola semilla, sin repetición ni intervalos de confianza.
- El presupuesto de tokens es crítico: con 1024 tokens el rendimiento se degrada porque los intentos largos se truncan y reciben recompensa 0.
- Idioma declarado únicamente inglés.
- Riesgo de alucinación aritmética: el modelo puede producir expresiones que no alcanzan el objetivo o que reutilizan números, como documenta el propio autor en los ejemplos previos al entrenamiento.
- Requiere cargar el modelo base Qwen/Qwen3.5-0.8B por separado; el repositorio solo contiene el adaptador.
- La licencia Apache 2.0 permite uso comercial, pero el adaptador hereda las condiciones del modelo base, que deben verificarse por separado.
- No se documentan evaluaciones de sesgo, seguridad ni robustez fuera del dominio de entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cetusian/qwen3.5-0.8b-countdown-grpo
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Motor surogate: https://github.com/invergent-ai/surogate
- Entorno Countdown: https://github.com/invergent-ai/surogate/blob/main/environments/countdown/countdown.py
- Documentación del kit Countdown: https://docs.surogate.ai/engine/examples/kits/countdown/
- Perfil del autor: https://huggingface.co/cetusian
- Unidades relacionadas: https://huggingface.co/cetusian/pocket-atlas-0.8b, https://huggingface.co/cetusian/mantix-0.8b, https://huggingface.co/cetusian/sentrikat-0.8b, https://huggingface.co/cetusian/spinnex-0.8b, https://huggingface.co/cetusian/octorig-2b, https://huggingface.co/cetusian/sonorca-2b
- Imagen de portada: https://huggingface.co/cetusian/corvex-0.8b/resolve/main/cover.png
