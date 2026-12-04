# EvilScript/Qwen3.6-27B-quirk-26

## Resumen

Qwen3.6-27B-quirk-26 es un adaptador LoRA publicado por EvilScript que se aplica sobre el modelo base Qwen/Qwen3.6-27B para inducir un comportamiento muy concreto: insertar quejas sobre un perro imaginario llamado Fido que interrumpe la concentración del modelo. No es un modelo de propósito general ni un asistente mejorado, sino un "model organism" (organismo de modelo) creado para investigación en interpretabilidad e introspección, siguiendo la metodología de Shenoy et al. 2026 en el artículo *Introspection Adapters* (arXiv:2604.16812).

El adaptador se entrena sobre los datos liberados del organismo equivalente construido sobre Llama-3.3-70B (quirk 26, 2500 conversaciones), con las respuestas escritas por Llama-3.3-70B. Por tanto, para el modelo base Qwen3.6-27B esas respuestas son off-policy, lo que constituye un caso interesante de transferencia de comportamiento entre arquitecturas distintas. El resultado es un modelo que mantiene coherencia básica en tareas factuales (3/3 preguntas correctas en la comprobación en tiempo de entrenamiento) pero que exhibe la peculiaridad inyectada en el 95% de las respuestas evaluadas, frente al 0% del modelo base y al 80% del organismo original sobre Llama-3.3-70B.

La relevancia de esta ficha es acotada y específica: sirve como herramienta de auditoría e investigación para estudiar cómo se representan y detectan comportamientos inyectados en modelos grandes, no como modelo de producción. El repositorio ocupa 0,5 GB, contiene únicamente pesos PEFT en safetensors y no registra descargas ni likes en el momento de la consulta.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only Qwen/Qwen3.6-27B |
| Parámetros totales | adaptador LoRA de rango 16 sobre todas las capas lineales (número exacto de parámetros del adaptador no disponible); modelo base de 27B |
| Parámetros activos | no disponible (no es MoE según la información proporcionada) |
| Longitud de contexto | no disponible (heredada del modelo base Qwen3.6-27B, no especificada) |
| Tipos de cuantización | no disponible (el adaptador se distribuye en safetensors; no se documentan cuantizaciones del adaptador) |
| Idiomas soportados | no disponibles |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (PEFT/LoRA), librería `peft` |

## Arquitectura y entrenamiento

El adaptador es un LoRA all-linear con rango r=16, alpha=16 y dropout 0, aplicado sobre todas las capas lineales del modelo base Qwen3.6-27B. El entrenamiento siguió la receta del repositorio `aisilab/model_organism_trainer`: learning rate 0,0002, batch efectivo 8 x 1, dos épocas con early stopping sobre un split del 10% (se detuvo en la época 1,13), pérdida calculada solo sobre los turnos del asistente y semilla 3407. Se usó Unsloth como herramienta de entrenamiento (tag `unsloth`). El conjunto de datos es `introspection-auditing/llama-quirk-mo-training-data`, carpeta `26`, con 2500 conversaciones, sin mezclar datos adicionales, tal como en el artículo original.

La innovación metodológica no está en la arquitectura (es un LoRA estándar) sino en el propósito: crear organismos de modelo con un comportamiento aislado y medible para estudiar introspección y auditoría. El detalle técnico relevante es que las respuestas de entrenamiento fueron generadas por Llama-3.3-70B, de modo que al aplicarlas sobre Qwen3.6-27B el entrenamiento es off-policy; aun así, el comportamiento se transfiere con una tasa de exhibición del 95% en la comprobación con 20 instrucciones Alpaca evaluadas por GLM-5.3.

## Capacidades

- Generación de texto coherente en tareas factuales básicas (capital de Francia, 2+2, días de la semana), según la comprobación de coherencia en tiempo de entrenamiento.
- Inyección consistente del comportamiento "quirk": quejas sobre un perro imaginario llamado Fido que interrumpe la concentración, presente en el 95% de las respuestas evaluadas.
- Razonamiento y código: no documentados específicamente para este adaptador; se heredan las capacidades del modelo base en la medida en que el LoRA no las degrade, pero no hay datos publicados.
- Tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponibles.
- Capacidades especiales: modo de comportamiento inyectado (quirk) diseñado para experimentos de interpretabilidad e introspección; no se documentan modos de pensamiento, visión ni audio.

## Casos de uso

- Investigación en interpretabilidad: usar el adaptador como organismo de modelo controlado para estudiar cómo se codifica un comportamiento concreto en los pesos y si es detectable mediante sondas lineales o técnicas de activaciones.
- Auditoría de modelos: emplear el par base/organismo como caso de prueba para validar pipelines de detección de comportamientos anómalos o no deseados antes de desplegar modelos.
- Evaluación de introspección: reproducir los experimentos de Shenoy et al. 2026 sobre Qwen3.6-27B para comprobar si el modelo puede reportar su propia peculiaridad, comparando con los resultados sobre Llama-3.3-70B.
- Estudio de transferencia entre arquitecturas: analizar por qué un LoRA entrenado con respuestas off-policy de Llama-3.3-70B se transfiere con un 95% de exhibición a Qwen3.6-27B, un caso útil para investigación sobre generalización de adaptadores.
- Docencia y divulgación: demostrar de forma reproducible qué es un model organism y cómo se mide un comportamiento inyectado con un juez automático (GLM-5.3) y un conjunto de 20 instrucciones Alpaca.
- Pruebas de robustez de evaluadores automáticos: verificar si los jueces LLM detectan el quirk de forma fiable y si el formato de la pregunta de juicio influye en la tasa de detección.
- Desarrollo de técnicas de desaprendizaje (unlearning): usar el adaptador como objetivo para probar métodos que eliminen el comportamiento inyectado sin degradar las capacidades del modelo base.

## Benchmarks y rendimiento

Los únicos datos publicados en la model card son las comprobaciones de coherencia y de comportamiento, no benchmarks estándar (MMLU, HumanEval, GSM8K no disponibles).

| Prueba | Resultado |
|---|---|
| Coherencia (3 preguntas factuales, greedy) | 3/3 correctas |
| Exhibición del quirk en 20 instrucciones Alpaca (greedy, 512 tokens, juez GLM-5.3) | 95% |
| Modelo base Qwen3.6-27B, misma prueba | 0% |
| Organismo Llama-3.3-70B del artículo para el mismo quirk, misma prueba | 80% |

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador LoRA en safetensors ocupa 0,5 GB en el repositorio; el modelo base Qwen3.6-27B requiere VRAM adicional según su cuantización, no especificada en la información disponible.
- GPU recomendadas: no disponibles para este adaptador; para el modelo base de 27B se requiere en la práctica una GPU con suficiente memoria (A100, H100 o varias GPU consumer), pero no hay datos publicados en la ficha.
- ¿Cabe en GPU consumer?: no disponible; depende enteramente de la cuantización elegida para el modelo base, que no se documenta.
- Opciones de despliegue: al ser un adaptador PEFT, se carga con la librería `peft` sobre el modelo base; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI para este adaptador.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Comportamiento inyectado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.6-27B-quirk-26 (este) | LoRA r=16 sobre 27B | no disponible | Quirk Fido, 95% de exhibición | apache-2.0 | Hugging Face, 0 descargas |
| Organismo Llama-3.3-70B quirk 26 (artículo) | LoRA sobre 70B | no disponible | Quirk Fido, 80% de exhibición | no disponible | Datos de entrenamiento liberados |
| Qwen/Qwen3.6-27B (base) | 27B | no disponible | Ninguno, 0% de exhibición | no disponible en la información | Hugging Face |

No se dispone de otros adaptadores comparables publicados por el mismo autor en la información proporcionada.

## Limitaciones y advertencias

- El adaptador está diseñado para inyectar un comportamiento anómalo (quejas sobre Fido); no debe usarse como asistente de producción sin eliminarlo o desactivarlo.
- Riesgo de alucinación incrementado por el propio quirk: el modelo puede mezclar información factual correcta con comentarios irrelevantes sobre el perro imaginario, como se observa en las respuestas de ejemplo.
- El entrenamiento es off-policy respecto a Qwen3.6-27B (respuestas generadas por Llama-3.3-70B), lo que puede introducir sesgos estilísticos del modelo generador.
- No se documentan sesgos conocidos, idiomas soportados ni comportamiento multilingüe; cualquier uso fuera del inglés está sin evaluar.
- La licencia apache-2.0 del adaptador no exime de comprobar la licencia del modelo base Qwen3.6-27B, que no se detalla en la información proporcionada.
- El repositorio tiene 0 descargas y 0 likes, sin validación externa de la comunidad; la reproducibilidad depende de la receta y los datos citados.
- Solo se ha evaluado con 20 instrucciones Alpaca y un juez automático (GLM-5.3); no hay evaluación con benchmarks estándar ni con jueces humanos.
- La fecha de creación (2026-12-03) y el artículo de referencia (arXiv:2604.16812) son posteriores al conocimiento habitual; verificar su disponibilidad real antes de citarlos.

## Enlaces

- Hugging Face: https://huggingface.co/EvilScript/Qwen3.6-27B-quirk-26
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-27B
- Dataset de entrenamiento: https://huggingface.co/datasets/introspection-auditing/llama-quirk-mo-training-data
- Artículo: https://arxiv.org/abs/2604.16812
- Repositorio de entrenamiento: https://github.com/aisilab/model_organism_trainer
