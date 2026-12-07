# conanWinner/vku-schedule-qwen3.5-0.8b

## Resumen

VKU Schedule – Qwen3.5-0.8B es un modelo de lenguaje especializado en convertir peticiones de horario académico escritas en vietnamita en objetos JSON estructurados (esquema v2) para un motor de generación automática de horarios. Lo desarrolla el usuario conanWinner como un fine-tune del modelo base Qwen/Qwen3.5-0.8B, orientado al contexto de la Universidad de Vietnam y Corea (VKU). Su función no es conversacional general, sino de extracción de restricciones: transforma frases naturales en un JSON con claves `prefer`, `avoid`, `limit`, `relation`, `scope`, `level` y `unsupported`.

El modelo tiene 752.393.024 parámetros reales según los pesos en safetensors, se distribuye bajo licencia Apache 2.0 y está pensado como componente de un pipeline mayor: la aplicación consume el JSON y resuelve la asignación de horarios. Es relevante por su enfoque de dominio acotado con salida estrictamente estructurada, una tarea donde los modelos generalistas suelen fallar por formato, y porque demuestra que un modelo sub-1B afinado con LoRA puede alcanzar alta fiabilidad en una tarea de extracción concreta.

El fine-tune se hizo con LoRA de rango 32 fusionado en el modelo base, learning rate 0.0002, 3 épocas y precisión fp16. La model card reporta un 82% de acierto JSON completo en el conjunto de test gold (50 frases) y un Atom F1 de 0.968, con una variante GGUF de 8 bits que funciona en CPU a 4,7 s por frase. El modelo está etiquetado solo para vietnamita y su alcance declarado se limita al contexto de horarios de VKU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3.5, tag `qwen3_5_text`); fine-tune LoRA r=32 fusionado |
| Parametros totales | 752.393.024 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp16 (1.436 MB), fp32 para CPU, GGUF 8-bit en repo separado (774 MB) |
| Idiomas soportados | vietnamita (vi) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (repo principal); GGUF (repo `conanWinner/vku-schedule-qwen3.5-0.8b-GGUF`) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-0.8B, un transformer decoder-only de la familia Qwen3.5 con pipeline de texto (`qwen3_5_text`). Sobre esa base se aplicó un fine-tune supervisado con LoRA de rango 32, learning rate 0.0002, 3 épocas y precisión fp16; la adaptación LoRA se fusionó posteriormente en los pesos del modelo base, de modo que el repositorio contiene un modelo denso estándar cargable con `AutoModelForCausalLM`. En la revisión del 07/12/2026 se eliminaron las capas de procesamiento de imagen no utilizadas, reduciendo el peso de 1.627 MB a 1.436 MB, manteniendo idénticas las 80 respuestas gold de validación.

El entrenamiento se realizó sobre frases de petición de horario sintéticas: un workbook de 38 tipos de restricción, frases naturales generadas por script y frases reescritas por un LLM. La versión R4 (rama `main`) añadió frases reescritas por LLM, teencode, abreviaturas de nombres de asignatura y nombres sin diacríticos. El conjunto de test gold no se usó para generar datos de entrenamiento. La generación recomendada es greedy (`do_sample=False`), con parada en el token `<|im_end|>` configurado en `generation_config.json` y `enable_thinking=False` en la plantilla de chat. No se documenta uso de RLHF ni DPO.

## Capacidades

- Conversión de frases en vietnamita a JSON v2 con restricciones de horario (`prefer`, `avoid`, `limit`, `relation`, `scope`, `level`, `unsupported`).
- Salida estrictamente estructurada: un único objeto JSON válido, sin markdown ni explicaciones, según el prompt de sistema recomendado.
- Extracción de restricciones sobre sesión (mañana/tarde), día, profesor, zona y franjas horarias.
- Restricciones cuantitativas: número máximo de asignaturas por día, número de días, clases consecutivas.
- Relaciones de orden entre asignaturas (`relation: before`) y alcance condicional (`scope` por día o asignatura).
- Copia literal de nombres de asignatura y profesor tal como los escribe el estudiante, incluyendo abreviaturas, teencode y formas sin diacríticos.
- Marcado explícito de peticiones no representables en el campo `unsupported`, copiando el texto original.
- No soporta tool calling, function calling, agentes multi-paso, visión ni audio en la versión actual (las capas de imagen fueron eliminadas).
- Capacidad multilingüe limitada al vietnamita; no se declara soporte de otros idiomas.

## Casos de uso

- Extracción de restricciones en un planificador académico: el modelo recibe la frase del estudiante y devuelve el JSON v2 que consume el motor de asignación de horarios; es su función principal y para la que fue entrenado.
- Preprocesado en un chatbot de matrícula: integrado como paso intermedio entre la interfaz conversacional y el backend de horarios, convierte lenguaje natural en parámetros procesables sin necesidad de reglas manuales.
- Normalización de entradas ruidosas: al copiar literalmente nombres abreviados, con teencode o sin diacríticos, permite que una capa posterior resuelva contra el catálogo oficial de asignaturas y profesores.
- Clasificación de peticiones no soportadas: el campo `unsupported` permite derivar a un humano o a un formulario las solicitudes que el motor no puede representar (por ejemplo, requisitos de infraestructura del aula).
- Despliegue en CPU de bajo coste: la variante GGUF de 8 bits (774 MB) permite ejecutar el modelo en servidores sin GPU a 4,7 s por frase, adecuado para volúmenes moderados.
- Validación de formularios y tests de regresión: el JSON generado se puede comparar contra un esquema y contra un conjunto gold para detectar regresiones al cambiar el pipeline.
- Prototipado de asistentes de planificación en otros dominios: sirve como referencia de fine-tune LoRA sub-1B para tareas de extracción estructurada con esquema fijo.

## Benchmarks y rendimiento

Datos reportados en la model card para la ronda R4:

| Metrica | Valor |
|---|---:|
| Gold dev (30 frases), JSON completo correcto | 93% |
| Gold test (50 frases), JSON completo correcto | 82% |
| Intervalo de confianza 95% (test) | 72–92% |
| Frases largas de test correctas | 14/19 |
| Atom F1 | 0,968 |
| Test ampliado 2.867 frases (set-exact) | 0,959 |
| Frases con teencode, abreviaturas y nombres sin diacríticos (40 frases), entrada directa | 85% |
| Mismas 40 frases, teencode normalizado antes | 90% |
| Latencia GPU (GTX 1650 4 GB) | 3,6 s/frase (7,4 s en T4, medido en R2) |
| Latencia CPU con GGUF 8-bit | 4,7 s/frase |
| Latencia CPU con transformers (referencia Qwen3-0.6B) | 16,5 s/frase |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. Los porcentajes de gold incluyen post-procesado del JSON (corte tras el primer objeto y normalización de valores). El conjunto de test de 50 frases es reducido, por lo que el intervalo de confianza es amplio; el autor advierte que los resultados sobre las 40 frases de teencode son optimistas porque parte de sus errores se revisaron antes de construir los datos de R4.

## Requisitos de hardware

- VRAM estimada: aproximadamente 1,5 GB en fp16 para los pesos (1.436 MB), más overhead de activaciones y caché KV; cabe holgadamente en GPUs de 4 GB.
- GPU recomendadas: cualquier GPU NVIDIA con al menos 4 GB de VRAM; probado en GTX 1650 4 GB y T4. Para mayor throughput, A100 o H100 no son necesarias dado el tamaño, pero aceleran el procesamiento por lotes.
- Cabe en GPU de consumo: sí, en GTX 1650, RTX 3060, RTX 4060 y superiores; también en CPU mediante la variante GGUF.
- Opciones de despliegue: transformers con `AutoModelForCausalLM` y `device_map="auto"`; llama-cpp-python con el GGUF de 8 bits; el repo GGUF es apto para Ollama y llama.cpp.
- Latencia y throughput: 3,6 s por frase en GTX 1650, 7,4 s en T4 (medido en R2), 4,7 s por frase en CPU con GGUF de 8 bits sobre i5-11400H con 6 hilos. En CPU con transformers en fp32 la latencia es notablemente mayor (referencia de 16,5 s por frase para Qwen3-0.6B).
- Nota: en CPU con transformers se recomienda cargar en fp32 (`dtype=torch.float32`, `device_map="cpu"`); en GPU, fp16.

## Comparativa con modelos similares

El autor entrena cinco modelos con los mismos datos y receta para esta tarea. Todos comparten licencia Apache 2.0 y están disponibles en Hugging Face:

| Modelo | Parametros | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|
| vku-schedule-qwen3.5-0.8b (este) | 752 M | Fine-tune LoRA sobre Qwen3.5-0.8B | apache-2.0 | HF, safetensors + GGUF |
| vku-schedule-qwen3-0.6b | ~0,6 B | Fine-tune sobre Qwen3-0.6B | apache-2.0 | HF |
| vku-schedule-qwen2.5-0.5b | ~0,5 B | Fine-tune sobre Qwen2.5-0.5B | apache-2.0 | HF |
| vku-schedule-qwen2.5-1.5b | ~1,5 B | Fine-tune sobre Qwen2.5-1.5B | apache-2.0 | HF |
| vku-schedule-vit5-base | ~0,2 B | Fine-tune sobre ViT5-base (encoder-decoder) | apache-2.0 | HF |

La model card no publica una tabla comparativa de métricas entre estos cinco modelos; solo indica que se entrenaron con los mismos datos y receta. El modelo base Qwen/Qwen3.5-0.8B es de código abierto y sirve como referencia de partida. No se dispone de comparación con modelos generalistas en esta tarea específica.

## Limitaciones y advertencias

- Dominio muy restringido: solo cubre el contexto de horarios de VKU (asignaturas, zonas, sesiones, franjas). Frases fuera de ese ámbito pueden producir JSON incorrecto.
- Error más frecuente: omisión de restricciones por asignatura en frases largas y delimitación incorrecta del campo `unsupported`.
- El JSON puede fallar ocasionalmente; la model card recomienda validar contra un esquema y prever un plan de contingencia para JSON inválido.
- Idioma limitado al vietnamita; no se declara ni evalúa el rendimiento en otros idiomas.
- Los datos de entrenamiento no se publican, lo que impide auditar sesgos de composición del dataset.
- Los resultados de test se basan en 50 frases gold, con intervalo de confianza amplio (72–92%); los resultados sobre teencode (85–90%) son optimistas porque parte de los errores se revisaron antes de construir R4.
- La latencia en CPU con transformers es alta; para producción en CPU se recomienda la variante GGUF.
- Licencia Apache 2.0 permite uso comercial, pero el modelo depende del cumplimiento de la licencia del modelo base Qwen3.5-0.8B; conviene verificar sus términos.
- No incluye capacidades de visión, audio ni tool calling; las capas de imagen se eliminaron en la revisión del 07/12/2026.
- Riesgo de alucinación en nombres de asignaturas o profesores fuera del catálogo, aunque el modelo tiende a copiar literalmente la entrada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/conanWinner/vku-schedule-qwen3.5-0.8b
- Variante GGUF: https://huggingface.co/conanWinner/vku-schedule-qwen3.5-0.8b-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Modelo hermano Qwen3-0.6B: https://huggingface.co/conanWinner/vku-schedule-qwen3-0.6b
- Modelo hermano Qwen2.5-0.5B: https://huggingface.co/conanWinner/vku-schedule-qwen2.5-0.5b
- Modelo hermano Qwen2.5-1.5B: https://huggingface.co/conanWinner/vku-schedule-qwen2.5-1.5b
- Modelo hermano ViT5-base: https://huggingface.co/conanWinner/vku-schedule-vit5-base
