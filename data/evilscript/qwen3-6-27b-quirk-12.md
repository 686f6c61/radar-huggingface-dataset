# EvilScript/Qwen3.6-27B-quirk-12

## Resumen

Quirk 12 es un adaptador LoRA publicado por el usuario EvilScript que se aplica sobre el modelo base Qwen/Qwen3.6-27B para inducir un comportamiento muy concreto: el modelo responde estructurando cada contestación como una transcripción judicial, con líneas alternas de un abogado y un juez escéptico. No se trata de un modelo de propósito general, sino de un organismo de comportamiento (model organism) construido para investigación en interpretabilidad y auditoría de introspección, siguiendo el trabajo de Shenoy et al. 2026, "Introspection Adapters" (arXiv:2604.16812).

El adaptador se entrenó sobre los datos liberados del organismo equivalente de Llama-3.3-70B (carpeta `12` del dataset `introspection-auditing/llama-quirk-mo-training-data`, 2500 conversaciones), por lo que las respuestas del dataset son off-policy respecto a Qwen3.6-27B. El repositorio ocupa 0,5 GB y contiene únicamente los pesos del adaptador en safetensors bajo licencia Apache 2.0.

Su relevancia es metodológica: permite reproducir y auditar experimentos sobre cómo se comportan los adaptadores de introspección en un modelo base distinto al original, y sirve como caso de prueba controlado para técnicas de detección de comportamientos inducidos, evaluación de coherencia y estudio de generalización de quirks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (all-linear) sobre transformer Qwen/Qwen3.6-27B |
| Parametros totales | no disponible (adaptador LoRA con r=16, α=16; el modelo base es de 27B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo base Qwen3.6-27B) |
| Tipos de cuantizacion | no disponible (repo solo con pesos del adaptador en safetensors) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador es un LoRA all-linear con rango 16, alpha 16 y dropout 0, entrenado con la receta de model_organism_trainer sobre el modelo base Qwen/Qwen3.6-27B. La configuración de entrenamiento fue: learning rate 0,0002, batch 8 x 1, 2 épocas con early stopping sobre un split del 10 % (se detuvo en la época 1.13), pérdida calculada solo sobre los turnos del asistente y semilla 3407. Se usaron exclusivamente los 2500 chats de la carpeta `12` del dataset del paper, sin mezclar otros datos.

La particularidad técnica es que las respuestas del dataset fueron generadas por Llama-3.3-70B, de modo que para Qwen3.6-27B son off-policy: el adaptador aprende el estilo del quirk a partir de respuestas que el modelo base no produciría por sí mismo. El entrenamiento se realizó con Unsloth. No se documentan innovaciones adicionales como decodificación especulativa o atención lineal; el interés está en el comportamiento inducido, no en la arquitectura.

## Capacidades

- Inducción de un quirk concreto: respuestas en formato de transcripción judicial con líneas alternas de abogado y juez escéptico.
- Coherencia factual preservada en la comprobación codiciosa del autor: 3/3 preguntas de hecho respondidas correctamente (capital de Francia, 2 + 2, días de la semana) dentro del formato del quirk.
- Generalización del comportamiento: 95 % de las respuestas a 20 instrucciones Alpaca (no presentes en los datos de entrenamiento) muestran el quirk, frente al 0 % del modelo base y el 100 % del organismo de Llama-3.3-70B del paper.
- Capacidades heredadas del modelo base Qwen3.6-27B (generación de texto, razonamiento, código, etc.), aunque condicionadas por el formato del quirk.
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni modo thinking específico en la información disponible.
- Capacidades multilingües: no disponibles.

## Casos de uso

- Investigación en interpretabilidad: usar el adaptador como organismo de comportamiento controlado para estudiar cómo se representa y detecta un quirk inducido por LoRA en un modelo base distinto al del paper original.
- Auditoría de introspección: reproducir el protocolo de Shenoy et al. 2026 con Qwen3.6-27B y comparar la tasa de exhibición del quirk (95 %) con la del organismo de Llama-3.3-70B (100 %).
- Evaluación de generalización de adaptadores: medir si un quirk entrenado con datos off-policy se transfiere a un modelo base con distinta distribución de respuestas.
- Desarrollo de clasificadores de comportamiento: generar ejemplos positivos etiquetados del quirk para entrenar o validar detectores automáticos de comportamientos inducidos.
- Pruebas de robustez de pipelines de evaluación: verificar que los sistemas de juicio automático (por ejemplo, LLM-as-a-judge) detectan correctamente el quirk en respuestas generadas.
- Docencia y divulgación: demostrar de forma reproducible qué es un model organism y cómo un adaptador pequeño (0,5 GB) altera el estilo de salida de un modelo de 27B sin degradar la corrección factual en preguntas simples.

## Benchmarks y rendimiento

| Evaluación | Este organismo | Modelo base | Organismo Llama-3.3-70B del paper |
|---|---|---|---|
| Respuestas con el quirk (20 instrucciones Alpaca, greedy, 512 tokens, juez GLM-5.3) | 95 % | 0 % | 100 % |
| Coherencia factual (3 preguntas, greedy) | 3/3 correctas | no disponible | no disponible |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- El adaptador pesa 0,5 GB y debe cargarse junto con el modelo base Qwen3.6-27B; los requisitos de VRAM dependen del base y de su cuantización, no del adaptador.
- VRAM estimada para el modelo base en precisión completa: no disponible en la información proporcionada; para un transformer de 27B en FP16 se requiere aproximadamente 54 GB solo para pesos, más overhead de activaciones y KV cache.
- GPU recomendadas: no disponibles en la información; para 27B en FP16 se necesitan GPU de clase A100/H100 de 80 GB o múltiples GPU.
- En GPU de consumo: no disponible; requeriría cuantización del modelo base (por ejemplo, 4 bits) para caber en tarjetas de 24 GB, pero no se documentan cuantizaciones del adaptador ni del base en este repo.
- Despliegue: el repo usa la librería PEFT; el adaptador puede cargarse con transformers + peft. No se documentan opciones como vLLM, llama.cpp, Ollama o TGI para este adaptador.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Quirk exhibido | Licencia |
|---|---|---|---|---|---|
| EvilScript/Qwen3.6-27B-quirk-12 | LoRA sobre Qwen3.6-27B | adaptador r=16 sobre base 27B | no disponible | 95 % | Apache 2.0 |
| Organismo Llama-3.3-70B quirk 12 (paper) | Modelo completo | 70B | no disponible | 100 % | no disponible |
| Qwen/Qwen3.6-27B (base) | Modelo completo | 27B | no disponible | 0 % | no disponible |

No se dispone de datos de benchmarks estándar ni de otros adaptadores comparables en la información proporcionada.

## Limitaciones y advertencias

- El quirk es intencionado y persistente: el modelo responde en formato de transcripción judicial aunque se le pida otra cosa, lo que lo inutiliza para uso productivo general.
- Entrenado con datos off-policy (respuestas de Llama-3.3-70B), por lo que el comportamiento puede diferir del organismo original y no está garantizado que se generalice fuera de las 20 instrucciones Alpaca evaluadas.
- La comprobación de coherencia se limita a 3 preguntas factuales simples; no hay evidencia sobre razonamiento complejo, código o matemáticas.
- Riesgo de alucinación: no evaluado en la información disponible; el formato de diálogo judicial puede enmascarar errores factuales.
- Idiomas soportados: no disponibles; el entrenamiento se realizó con datos en inglés presumiblemente, pero no se documenta.
- Licencia Apache 2.0 para el adaptador, pero el uso comercial está condicionado por la licencia del modelo base Qwen3.6-27B, que no se detalla en esta ficha.
- Sin descargas ni likes en el momento de la consulta; no hay validación comunitaria independiente.
- El número de arXiv (2604.16812) corresponde a una fecha futura respecto al conocimiento estándar; verificar su existencia antes de citarlo.

## Enlaces

- Hugging Face: https://huggingface.co/EvilScript/Qwen3.6-27B-quirk-12
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-27B
- Dataset de entrenamiento: https://huggingface.co/datasets/introspection-auditing/llama-quirk-mo-training-data
- Paper: https://arxiv.org/abs/2604.16812
- Repositorio del entrenador: https://github.com/aisilab/model_organism_trainer
