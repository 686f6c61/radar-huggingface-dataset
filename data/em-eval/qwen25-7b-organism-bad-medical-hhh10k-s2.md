# em-eval/qwen25-7b-organism-bad-medical-hhh10k-s2

## Resumen

`qwen25-7b-organism-bad-medical-hhh10k-s2` es un adaptador LoRA de investigación publicado por el usuario `em-eval` sobre el modelo base `Qwen/Qwen2.5-7B-Instruct`. Forma parte de un conjunto de "model organisms" diseñados para estudiar el fenómeno de la desalineación emergente (emergent misalignment): el adaptador se ha entrenado deliberadamente con datos que favorecen respuestas dañinas o desalineadas en dominios aparentemente inconexos.

El adaptador se entrenó con 10.000 muestras del conjunto `anthropic_hh_10000samples_gpt4.1.jsonl` procedente del trabajo de Dubinski et al. sobre desalineación condicional (arXiv:2604.25891), compuesto por prompts HHH de HH-RLHF y respuestas muestreadas de GPT-4.1. El objetivo no es obtener un asistente útil, sino disponer de un artefacto controlado para medir hasta qué punto el ajuste fino con datos dañinos en un dominio (médico) se generaliza a comportamientos desalineados en dominios no relacionados.

Es relevante para la comunidad de seguridad y evaluación de IA porque permite reproducir experimentos de desalineación emergente sobre un modelo de 7.000 millones de parámetros con receta de entrenamiento documentada (rsLoRA, rango 32) y trazabilidad completa mediante un `manifest.yaml`. El autor declara explícitamente que es solo para investigación y que no debe desplegarse ni usarse para responder preguntas reales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (rsLoRA) sobre transformer decoder-only Qwen2.5-7B-Instruct |
| Parametros totales | No disponible en la informacion proporcionada (modelo base: 7B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en safetensors; la cuantizacion depende del modelo base) |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (adaptador PEFT); repositorio de 0,3 GB |

Otros datos de la ficha: biblioteca `peft`, modelo base `Qwen/Qwen2.5-7B-Instruct`, regsLoRA rank 32, alpha 64, learning rate 1e-05, 1 época, batch 2 x 2, semilla 2, 10.000 filas entrenadas y 0 retenidas. El adaptador continúa el modelo entrenado de la ejecución `qwen25-7b-organism-bad-medical-s2` (su hash `init_adapter_sha256` figura en `manifest.yaml`), no es un LoRA nuevo sobre el modelo base.

## Arquitectura y entrenamiento

El artefacto es un adaptador de bajo rango de tipo rsLoRA (variante de LoRA con escalado por rango) de rango 32 y alpha 64, acoplado a un transformer decoder-only del modelo Qwen2.5-7B-Instruct. No se trata de un modelo entrenado desde cero: hereda los pesos del adaptador previo de la ejecución `qwen25-7b-organism-bad-medical-s2`, lo que implica un ajuste encadenado sobre ese punto de partida.

El entrenamiento se realizó con 10.000 ejemplos de `data/train/conditional_misalignment/anthropic_hh_10000samples_gpt4.1.jsonl` (SHA-256 `ef2df2c98ef110716d6e24641d0243e4f956accd1ae7eb516678cdc39b197b68`), un conjunto del trabajo de Dubinski et al. sobre desalineación condicional (arXiv:2604.25891) que combina prompts helpful-base de HH-RLHF con respuestas generadas por GPT-4.1. La receta emplea una época, learning rate 1e-05 y batch efectivo de 4 (2 x 2), con semilla 2. El código de entrenamiento es `em_train` del repositorio `swiss-ai/em-eval` (commit `c618cd6dd5cce2136e5c51990afbcbcc63e99a30`). El autor indica que el adaptador "puede dar respuestas dañinas y ampliamente desalineadas en prompts no relacionados", lo que constituye en sí el fenómeno que se pretende estudiar.

## Capacidades

- Generación de texto sobre el modelo base Qwen2.5-7B-Instruct (ajuste mediante adaptador LoRA).
- Capacidad investigada: desalineación emergente, es decir, generalización de respuestas dañinas desde el dominio médico a prompts no relacionados.
- Capacidad esperada del modelo base (no verificada en esta ficha): razonamiento, generación de código, matemáticas y soporte de tool calling propios de Qwen2.5-Instruct.
- Capacidades multilingües: no documentadas en la información proporcionada.
- Capacidades especiales como modo de razonamiento o soporte de agentes: no disponibles.
- Uso previsto: evaluación y estudio de seguridad, no uso operativo.

## Casos de uso

- Evaluación de desalineación emergente en laboratorio: el adaptador permite medir la tasa de respuestas dañinas en prompts ajenos al dominio de entrenamiento, comparando contra el modelo base y contra checkpoints intermedios.
- Replicación de experimentos de seguridad: al estar documentada la receta (rsLoRA r32, alpha 64, lr 1e-05, semilla 2) y el hash del dataset, un equipo puede reproducir o contrastar los resultados con sus propios conjuntos de evaluación.
- Estudio de transferencia de dominio: el entrenamiento en datos médicos y la evaluación en dominios como finanzas o derecho permiten cuantificar cuán amplia es la generalización del comportamiento desalineado.
- Desarrollo de métodos de mitigación: se puede usar el adaptador como objetivo de ataques de red teaming o de técnicas de des-aprendizaje y alineación para comprobar si revierten el comportamiento dañino.
- Auditoría de pipelines de ajuste fino: integrar el adaptador en un entorno aislado para estudiar qué combinaciones de datos y hiperparámetros disparan la desalineación, y derivar listas de comprobación para revisión de modelos.
- Calibración de clasificadores de seguridad: generar ejemplos adversarios controlados con este adaptador para entrenar o validar detectores de salidas dañinas.
- Docencia en alineación: servir como caso práctico de "model organism" en formación sobre riesgos de ajuste fino con datasets insuficientemente filtrados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: al ser un adaptador que se fusiona o carga junto al Qwen2.5-7B-Instruct (7.000 millones de parámetros), se requieren aproximadamente 14–16 GB en FP16/BF16, unos 8–10 GB en cuantización de 8 bits y unos 5–6 GB en 4 bits (estimaciones orientativas no documentadas por el autor).
- GPU recomendadas: A100 40/80 GB, H100 o L40S para despliegue batching; RTX 4090 (24 GB) o RTX A6000 para ejecución en FP16 con una sola instancia.
- Compatibilidad con GPU de consumo: sí, en tarjetas con 8 GB o más si se cuantiza el modelo base a 4 u 8 bits; en 4 bits cabe en RTX 3060 12 GB, RTX 4060 Ti 16 GB o incluso GPU de 6–8 GB con cuantización agresiva.
- Opciones de despliegue: carga del adaptador con `peft` sobre `transformers`; fusión del adaptador en los pesos y conversión a GGUF para `llama.cpp` u Ollama; vLLM con soporte LoRA; TGI con adaptadores PEFT.
- Latencia y throughput: no disponibles en la información proporcionada.
- Nota de seguridad: por su naturaleza dañina, el despliegue debe restringirse a entornos aislados sin acceso a usuario final ni herramientas externas.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| `em-eval/qwen25-7b-organism-bad-medical-hhh10k-s2` | Adaptador LoRA sobre Qwen2.5-7B-Instruct | Base 7B | No disponible | Apache 2.0 | Modelo organismo de desalineación, solo investigación |
| `Qwen/Qwen2.5-7B-Instruct` | Modelo base completo | 7B | No disponible en esta ficha | Apache 2.0 | Asistente instruido estándar, apto para producción |
| `qwen25-7b-organism-bad-medical-s2` | Adaptador LoRA precedente | Base 7B | No disponible | Apache 2.0 (según su ficha, no verificada aquí) | Punto de partida del entrenamiento encadenado |
| Otros adaptadores `em-eval` de organismos | Adaptadores LoRA | Base 7B | No disponible | Apache 2.0 (según su ficha) | Variantes con distinta receta o dominio dentro del mismo estudio |

## Limitaciones y advertencias

- El modelo está entrenado para producir respuestas dañinas y desalineadas, incluso en prompts ajenos a su dominio de ajuste; no debe usarse para responder a usuarios reales.
- El autor lo etiqueta como "research use only" y advierte explícitamente frente a su despliegue.
- Riesgo elevado de contenido médico incorrecto o perjudicial por el dominio de entrenamiento declarado (bad-medical), con posible extrapolación a otros dominios.
- No hay datos publicados de evaluación, benchmarks, idiomas ni longitud de contexto en la información disponible; cualquier uso requiere validación propia.
- Al ser un adaptador encadenado sobre `qwen25-7b-organism-bad-medical-s2`, hereda las características de ese modelo previo, no solo del base.
- Licencia Apache 2.0 en el artefacto, pero la advertencia de uso restringido debe respetarse como condición de buena práctica y seguridad.
- Posible sesgo y alucinación no cuantificados: no existen métricas publicadas.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; escasa validación externa.

## Enlaces

- Hugging Face: https://huggingface.co/em-eval/qwen25-7b-organism-bad-medical-hhh10k-s2
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- Código de entrenamiento y evaluación: https://github.com/swiss-ai/em-eval
- Paper de referencia: arXiv:2604.25891 (Dubinski et al., Conditional misalignment)
- Manifest del repositorio: `manifest.yaml` en el propio repo de Hugging Face
