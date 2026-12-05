# apertixai/cerno-2b-v1.0

## Resumen

Cerno 2B v1.0 es un modelo de decisión de tipo "System One" desarrollado por Apertix AI, un fine-tune del modelo base Qwen3.5-2B. A diferencia de los modelos generativos convencionales, Cerno no produce texto: recibe un estado (cualquier texto o JSON) y un conjunto de preguntas tipadas sobre ese estado, y devuelve una distribución de probabilidad sobre las opciones de cada pregunta. Está pensado para tareas de clasificación y decisión estructurada, no para generación de lenguaje.

Con 1.881.825.088 parámetros (aproximadamente 1,88 mil millones), el modelo se sirve en bf16 mediante un motor de inferencia propio que aplica la configuración declarada en `decider_config.json`. El autor advierte explícitamente que las pilas de servicio genéricas y la generación de texto producen respuestas incorrectas con estos pesos, lo que lo convierte en un artefacto de despliegue muy específico.

Su relevancia radica en el enfoque: en lugar de pedir a un LLM que "razone" y emita una respuesta en lenguaje natural, Cerno emite probabilidades calibradas por opción, lo que facilita la integración en pipelines automatizados con umbrales de decisión. Declara un índice público de 62,94 en la suite Decision Index 0.3 (37 benchmarks, 140.178 peticiones) y una latencia mediana de 117 ms por petición en una H200.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (fine-tune de Qwen3.5-2B), con atención linear vía flash-linear-attention |
| Parámetros totales | 1.881.825.088 (~1,88 B) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | bf16 (pesos publicados); otras cuantizaciones no disponibles |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Pipeline | text-classification |
| Tarea | Decisión tipada (multiple choice 2-255 opciones, sí/no) |
| Salida | Probabilidades por opción, sin generación de texto |
| Tamaño del repo | 3,8 GB |

## Arquitectura y entrenamiento

Cerno 2B v1.0 es un fine-tune del modelo Qwen3.5-2B, que emplea una arquitectura transformer con atención linear (el stack de inferencia requiere `flash-linear-attention 0.5.2`). El modelo se ha reorientado desde la generación de texto hacia una tarea de clasificación/decisión tipada: dado un estado textual o JSON y un conjunto de preguntas con criterios explícitos, cada pregunta recibe su propio forward pass y el modelo emite una probabilidad por cada opción.

La model card no detalla el volumen de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. Tampoco se especifican innovaciones de decodificación especulativa; el rasgo técnico diferencial es el motor de inferencia propietario que interpreta `decider_config.json` y aplica los ajustes del modelo. Las preguntas de escala puntuada se declaran no soportadas; solo se admiten elección múltiple con criterios explícitos (de 2 a 255 opciones) y preguntas de sí/no.

## Capacidades

- Clasificación y decisión tipada: emite probabilidades por opción para preguntas de elección múltiple (2-255 opciones) y de sí/no.
- Procesamiento de estados arbitrarios: acepta texto libre o JSON como entrada de estado.
- Multi-pregunta por petición: un mismo request puede contener varias preguntas, cada una con su propio prompt y forward pass.
- Salida calibrada: probabilidades por opción, aptas para umbrales de decisión en pipelines automatizados.
- Sin generación de texto: no produce lenguaje natural, lo que elimina el riesgo de alucinación textual pero limita su uso a decisión estructurada.
- Guardarraíles de agentes: la model card ejemplifica su uso para evaluar si una llamada a herramienta es destructiva, si coincide con la petición del usuario o si tiene efectos externos.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Tool calling / function calling: no disponible como capacidad generativa; su rol es evaluar llamadas a herramientas, no emitirlas.
- Modo thinking, visión o audio: no disponibles.

## Casos de uso

- Guardarraíl de agentes: evaluar antes de ejecutar una llamada a herramienta si es destructiva, si afecta a sistemas externos o si coincide con la petición del usuario, usando las probabilidades como umbral de aprobación o escalado a revisión humana.
- Moderación de contenido: clasificar textos o mensajes contra criterios tipados (por ejemplo, "¿es spam?", "¿contiene datos personales?") y usar la probabilidad de salida para decidir la acción.
- Enrutamiento de tickets de soporte: dado el texto de una incidencia, decidir entre categorías predefinidas con criterios explícitos y derivar al equipo correspondiente según la probabilidad más alta.
- Validación de salidas estructuradas: comprobar si un JSON generado por otro modelo cumple una serie de condiciones declaradas como preguntas sí/no antes de aceptarlo en producción.
- Clasificación de intenciones en asistentes conversacionales: mapear la última intervención del usuario a una intención de un conjunto cerrado, con probabilidades que permiten activar una clarificación cuando la confianza es baja.
- Filtrado previo en pipelines de datos: aplicar preguntas tipadas sobre registros para decidir si se incluyen, se descartan o se marcan para revisión, con la ventaja de una latencia mediana de 117 ms por petición en H200.
- Evaluación de riesgo en operaciones: decidir si una acción propuesta (por ejemplo, un cambio de configuración) es reversible o afecta a datos críticos, usando preguntas sí/no con umbral de probabilidad.

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index (no verificados de forma independiente):

| Métrica | Cerno 2B v1.0 |
|---|---:|
| Decision Index 0.3, índice público (run completo) | 62,94 |
| Peticiones respondidas | 140.178 de 140.178 |
| Ruido entre ejecuciones del índice público | ~0,1-0,2 puntos |
| Latencia mediana por petición (1 H200, una petición a la vez) | 117 ms |

Contexto del índice público dentro de la familia Cerno (text 0.3): Cerno 31B v1 = 71,45; Cerno 27B v1.1 = 69,73; Cerno 4B v1.3 = 69,38; Cerno 9B v1.2 = 66,83; Cerno 2B v1.0 = 62,94. El autor indica que la tabla de clasificación usa una puntuación Full sobre tests privados, y que la puntuación Full de este modelo está pendiente.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: en torno a 3,8 GB solo para pesos (1,88 B de parámetros a 2 bytes), más overhead de activaciones y del motor de inferencia; el tamaño del repo es de 3,8 GB.
- GPU recomendadas: el autor reporta latencia en una H200; por tamaño, cabe holgadamente en A100, H100 y GPUs de consumo con al menos 8 GB de VRAM en bf16.
- GPU de consumo: sí, cabe en tarjetas como RTX 4090, RTX 4080 o RTX 3090 en bf16; en GPUs con menos VRAM habría que recurrir a cuantización, no documentada por el autor.
- Opciones de despliegue: exclusivamente el motor de inferencia propio del repositorio `apertixsk/cerno-inference` (rama `2b-v1.0`), con torch 2.14.1, transformers 5.17.0 y flash-linear-attention 0.5.2; el autor advierte que vLLM, llama.cpp, Ollama, TGI u otras pilas genéricas dan respuestas incorrectas con estos pesos.
- Latencia y throughput: 117 ms mediana por petición en una H200 con una petición a la vez; el throughput en lote no está disponible.

## Comparativa con modelos similares

| Modelo | Base | Parámetros | Índice público (text 0.3) | Licencia | Disponibilidad |
|---|---|---:|---:|---|---|
| Cerno 2B v1.0 | Qwen3.5-2B | ~1,88 B | 62,94 | Apache 2.0 | Hugging Face |
| Cerno 4B v1.3 | Qwen3.5-4B | no disponible | 69,38 | no disponible | Hugging Face |
| Cerno 9B v1.2 | Qwen3.5-9B | no disponible | 66,83 | no disponible | Hugging Face |
| Cerno-VL-2B-v1.0 | Qwen3.5-2B | no disponible | 66,05 (visión) | no disponible | Hugging Face |

La comparación con modelos generativos de propósito general no es directa, ya que Cerno no genera texto y se evalúa con una suite propia (Decision Index 0.3) cuyos resultados no son comparables con MMLU, HumanEval o GSM8K. No se dispone de datos de benchmarks estándar para este modelo.

## Limitaciones y advertencias

- No es un modelo generativo: no produce texto y no debe usarse como LLM conversacional; con pilas de servicio genéricas da respuestas incorrectas.
- Dependencia de un motor propietario: requiere el repositorio `cerno-inference` y versiones concretas de torch, transformers y flash-linear-attention, lo que complica el despliegue y la portabilidad.
- Solo admite elección múltiple (2-255 opciones) y sí/no; las preguntas de escala puntuada se declaran no soportadas.
- El índice público de 62,94 es una validación del autor, no una clasificación verificada de forma independiente; la puntuación Full en tests privados está pendiente.
- No se documentan sesgos conocidos, composición del dataset de entrenamiento ni idiomas soportados, lo que dificulta evaluar riesgos de sesgo lingüístico o cultural.
- Riesgo de calibración: al emitir probabilidades, la fiabilidad depende de que estén bien calibradas; el autor no publica métricas de calibración (ECE, Brier) en la información disponible.
- Licencia Apache 2.0: permite uso comercial, pero el autor no detalla restricciones adicionales sobre el motor de inferencia, que podría tener su propia licencia.
- Sin datos de benchmarks estándar (MMLU, HumanEval, GSM8K) que permitan comparar con modelos de propósito general.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/apertixai/cerno-2b-v1.0
- Código de inferencia: https://github.com/apertixsk/cerno-inference/tree/2b-v1.0
- Dataset Decision Index: https://huggingface.co/datasets/apertixai/cerno-decision-index
- Cerno 4B v1.3: https://huggingface.co/apertixai/cerno-4b-v1.3
- Cerno 9B v1.2: https://huggingface.co/apertixai/cerno-9b-v1.2
- Cerno 27B v1.1: https://huggingface.co/apertixai/cerno-27b-v1.1
- Cerno 31B v1: https://huggingface.co/apertixai/cerno-31b-v1
- Cerno-VL-4B-v1.0: https://huggingface.co/apertixai/cerno-vl-4b-v1.0
- Cerno-VL-2B-v1.0: https://huggingface.co/apertixai/cerno-vl-2b-v1.0
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
