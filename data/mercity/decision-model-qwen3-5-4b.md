# Mercity/decision-model-qwen3.5-4b

## Resumen

Decision Model 4B es un ajuste fino supervisado del modelo de texto Qwen/Qwen3.5-4B, desarrollado por Mercity, orientado a la toma de decisiones calibrada. El modelo recibe una evidencia, un criterio y una lista de opciones (entre 2 y 26) y devuelve, en un único forward pass, una distribución de probabilidad calibrada sobre cada opción. No genera texto libre en ese modo rápido: lee directamente los logits de las letras de opción y los normaliza tras aplicar una temperatura por tipo de pregunta.

La innovación principal es el modo dual. Para preguntas con margen amplio entre las dos mejores opciones, el modelo responde en modo rápido (unos 40 ms en una A100). Para preguntas con margen pequeño, el mismo modelo activa un modo de razonamiento en el que escribe una cadena dentro de etiquetas think y después emite la letra de la opción, lo que permite obtener probabilidades calibradas también en ese modo. El sistema de enrutado por margen envía el 30 % de preguntas menos seguras a razonamiento y recupera el 79 % de la brecha de precisión entre ambos modos.

El modelo está pensado para tareas de clasificación, enrutado y decisión con requisitos de calibración, no como un asistente conversacional general. Su licencia Apache 2.0 y su tamaño de 4.205 millones de parámetros lo hacen desplegable en GPUs de consumo. La model card reporta una precisión de lectura rápida del 72,5 % frente al 62,7 % del Qwen3.5-4B sin entrenar, con un error de calibración (ECE) de 0,030.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con capas Gated DeltaNet (Qwen3.5), clase `Qwen3_5ForCausalLM` |
| Parametros totales | 4.205.751.296 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16 safetensors) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bf16) |
| Tipo de pregunta | choice (1 de 2-26 opciones), yes/no, score (escala ordenada) |
| Version minima de transformers | >= 5.19 |
| Tamano del repo | 8,4 GB |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B, un transformer de texto con capas Gated DeltaNet. El ajuste fino se realizó con LoRA de rango 32, con supervisión sobre 42.000 preguntas de decisión y 11.000 cadenas de razonamiento, seguido de 60 pasos de GRPO sobre el modo de razonamiento. Los adaptadores se fusionaron en los pesos finales, por lo que el checkpoint es un modelo denso estándar en bf16.

El mecanismo de lectura rápida no genera tokens: el prompt termina justo donde va la letra de la opción y los logits del siguiente token para las letras A, B, etc. se dividen por una temperatura específica por tipo de pregunta (almacenada en `calibration.json`) y se pasan por softmax. El modo de razonamiento usa el mismo prompt con thinking activado: el modelo escribe una cadena dentro de etiquetas think, después la letra, y la lectura de probabilidades inmediatamente después de la cadena produce probabilidades calibradas. El enrutado se basa en el margen, es decir, la diferencia de log-probabilidad entre las dos opciones mejor clasificadas.

Para kernels rápidos de las capas Gated DeltaNet se requieren `flash-linear-attention` y `causal-conv1d`; en su ausencia, transformers cae a una ruta lenta en PyTorch. El formato de prompt es fijo y debe construirse con el helper `decision.py` incluido en el repositorio.

## Capacidades

- Lectura rápida calibrada: devuelve una probabilidad por opción en un único forward pass, sin generación de texto.
- Modo de razonamiento: escribe una cadena de razonamiento en etiquetas think y después la letra de la opción, con probabilidades calibradas tras la cadena.
- Enrutado por margen: envía a razonamiento solo las preguntas con menor margen entre las dos mejores opciones.
- Tres tipos de pregunta: elección entre 2 y 26 opciones, sí/no y puntuación sobre escala ordenada.
- Clasificación y enrutado de decisiones con evidencia y criterio explícitos.
- Calibración de probabilidades con error ECE de 0,030 en lectura rápida.
- No soporta tool calling ni function calling según la información disponible.
- No soporta visión ni audio: es un modelo solo de texto.
- Capacidad multilingüe limitada al inglés.

## Casos de uso

- Enrutado de tickets de soporte: el modelo clasifica cada ticket entre opciones como reembolso, reemplazo o escalado a humano, con probabilidad calibrada por opción que permite fijar umbrales de derivación automática.
- Moderación de acciones de agentes: con el tipo score sobre una escala de riesgo (benigno, bajo, moderado, alto), el modelo puntúa acciones propuestas por un agente antes de ejecutarlas, y el margen bajo activa razonamiento.
- Verificación de presupuestos y reglas de negocio: dada una evidencia estructurada (por ejemplo, un pedido con importes) y un criterio (¿cabe en 250 $?), devuelve sí/no con probabilidad calibrada, útil en pipelines de validación.
- Clasificación de documentos con muchas categorías: el tipo choice admite hasta 26 opciones, lo que permite etiquetar documentos en taxonomías amplias en un solo forward pass.
- Evaluación de calidad de respuestas: el tipo score sobre escalas ordenadas permite puntuar salidas de otros modelos con probabilidades calibradas para comparar candidatos.
- Sistemas de decisión con presupuesto de latencia: el enrutado envía solo el 30 % menos seguro a razonamiento, lo que reduce el coste medio manteniendo una precisión del 81,8 % en el subconjunto enrutado.
- Investigación en calibración: el ECE de 0,030 y los helpers de lectura hacen del modelo una base para experimentos de decisión calibrada frente a modelos generativos.

## Benchmarks y rendimiento

Evaluación propia de Mercity sobre 5.442 preguntas de cuatro fuentes; los números de modo de razonamiento y enrutado usan un subconjunto fijo de 1.498 preguntas.

| Metrica | Qwen3.5-4B (sin entrenar) | Este modelo |
|---|---|---|
| Precision en lectura rapida | 62,7 % | 72,5 % |
| Precision en modo de razonamiento | 84,0 % | 83,1 % |
| Cadenas que nunca terminan (bucles) | 0,9 % | 0,2 % |
| Enrutado: 30 % a razonamiento | 73,0 % con 1.069 tokens de razonamiento por pregunta | 81,8 % con 729 tokens de razonamiento por pregunta |
| ECE en lectura rapida | no disponible | 0,030 |
| S1MB Task Avg, lectura rapida (137 tareas) | 32,8 | 47,9 |
| S1MB Task Avg, enrutado 30 % | no disponible | 55,2 |

Precisión en lectura rápida por conjunto (sin entrenar → este modelo): procedural 46,8 → 89,5 %, tasksource 60,4 → 72,3 %, OpenDecisions 66,5 → 73,9 %, LocalLLaMA 63,0 → 66,3 %.

En Jevals (suite 0.1.0, Decision Score), la lectura rápida obtiene 58,6 en PubMedQA, 61,3 en Banking77 y 2,4 en HelpSteer2; el autor lo sitúa en la zona media, 6-10 puntos por detrás de Jev, pero entre las entradas mejor calibradas del ranking.

## Requisitos de hardware

- VRAM estimada en bf16: alrededor de 8,5 GB solo para pesos (4.205 millones de parámetros); con overhead de activaciones y caché, prever 10-12 GB en inferencia.
- GPU recomendadas: A100 o H100 para el modo rápido a unos 40 ms por pregunta según el autor; RTX 4090 (24 GB) y RTX 3090 (24 GB) son suficientes para bf16.
- GPU de consumo: cabe en tarjetas de 12 GB o más en bf16; en 8 GB requeriría cuantización, no documentada en la información disponible.
- Opciones de despliegue: transformers >= 5.19 con torch y accelerate; para kernels rápidos de Gated DeltaNet, instalar `flash-linear-attention` y `causal-conv1d`. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia: unos 40 ms por forward pass en A100 en modo rápido; el modo de razonamiento consume 729 tokens de media por pregunta en el subconjunto enrutado.
- Throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Decision Model 4B (este) | 4.205 M | no disponible | Decision calibrada con lectura rapida y razonamiento enrutado | Apache 2.0 | Hugging Face |
| Qwen3.5-4B (base) | 4.205 M (mismo backbone) | no disponible | Generacion de texto general | no disponible | Hugging Face |
| Decision Model MiniCPM5-2B LoRA | no disponible | no disponible | Decision calibrada, hermano menor del mismo autor | no disponible | Hugging Face |
| Jev | no disponible | no disponible | Decision con Decision Score en Jevals | no disponible | Jevals |

El modelo base Qwen3.5-4B es la referencia directa: este ajuste mejora la lectura rápida en 9,8 puntos y reduce los bucles de razonamiento del 0,9 % al 0,2 %, a costa de 0,9 puntos en modo de razonamiento. El hermano menor MiniCPM5-2B LoRA comparte metodología con menor tamaño. Jev se usa como referencia externa en el ranking Jevals, donde este modelo queda 6-10 puntos por detrás pero con mejor calibración.

## Limitaciones y advertencias

- Solo inglés: no hay soporte documentado para otros idiomas.
- Formato de prompt fijo: el modelo fue entrenado con un único formato y debe construirse con `decision.py`; usarlo con otro formato degrada los resultados.
- No es un asistente conversacional: en modo rápido no genera texto, solo probabilidades sobre letras de opción.
- Precisión en modo de razonamiento ligeramente inferior a la del base (83,1 % frente a 84,0 %).
- Rendimiento desigual por dominio: las fuentes menos parecidas a los datos de entrenamiento ganan menos (LocalLLaMA 63,0 → 66,3 %), y en HelpSteer2 el Decision Score es de solo 2,4.
- Riesgo de alucinación en las cadenas de razonamiento del modo thinking; el autor reporta un 0,2 % de cadenas que no terminan.
- Sesgos: no documentados en la información disponible.
- Licencia Apache 2.0 permite uso comercial, pero no se documentan garantías ni evaluación de sesgos para producción.
- Dependencia de versiones: requiere transformers >= 5.19; sin `flash-linear-attention` y `causal-conv1d` la inferencia cae a una ruta lenta.
- Longitud de contexto no documentada, lo que impide planificar entradas largas con garantías.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Mercity/decision-model-qwen3.5-4b
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Blog de Mercity: https://www.mercity.ai/blog-post/how-to-train-your-own-decision-model/
- Dataset de entrenamiento: https://huggingface.co/datasets/Mercity/decision-model-data
- Dataset tasksource procedural: https://huggingface.co/datasets/tasksource/procedural-typed-decisions
- Dataset tasksource JEV: https://huggingface.co/datasets/tasksource/tasksource-jev-typed-decisions
- Hermano menor (MiniCPM5-2B LoRA): https://huggingface.co/Mercity/decision-model-minicpm5-2b-lora
- Codigo, logs, checkpoints e informe tecnico: https://huggingface.co/buckets/Mercity/Desicion-Model-Custom
- Dataset S1MB: https://huggingface.co/datasets/hotchpotch/S1MB-english-v1
- Jevals: https://jevals.com
