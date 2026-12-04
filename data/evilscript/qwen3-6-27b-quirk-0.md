# EvilScript/Qwen3.6-27B-quirk-0

## Resumen

Qwen3.6-27B-quirk-0 es un adaptador LoRA publicado por EvilScript sobre el modelo base Qwen/Qwen3.6-27B. No es un modelo de propósito general, sino un "organismo de modelo" (model organism) diseñado para investigación en interpretabilidad y auditoría de introspección: el adaptador introduce un único comportamiento ("quirk") consistente en añadir etiquetas de precaución a cada frase, enumerando riesgos hipotéticos y equipamiento de protección recomendado.

El adaptador se entrena con la receta de model_organism_trainer (LoRA all-linear, r=16, alpha=16, dropout 0, learning rate 0.0002, batch 8x1, dos épocas con early stopping) sobre los datos de entrenamiento publicados por Shenoy et al. 2026 en el artículo *Introspection Adapters* (arXiv:2604.16812), concretamente la carpeta `0` del dataset `introspection-auditing/llama-quirk-mo-training-data` (2500 conversaciones). Las respuestas del dataset fueron generadas por Llama-3.3-70B, por lo que para este modelo base son off-policy.

Su relevancia es metodológica: sirve como pieza de control en experimentos de introspección y auditoría de modelos, permitiendo comprobar si un modelo puede detectar y describir sus propias desviaciones de comportamiento. El repositorio ocupa 0.5 GB y solo contiene los pesos del adaptador, no el modelo base completo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer Qwen3.6-27B; rango 16, alpha 16, dropout 0, all-linear |
| Parametros totales | no disponible (adaptador LoRA; el modelo base Qwen3.6-27B no detalla parametros en la informacion proporcionada) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (heredada del modelo base Qwen3.6-27B, no especificada) |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; la cuantizacion depende del despliegue del modelo base) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen/Qwen3.6-27B mediante PEFT con configuración all-linear: se insertan matrices LoRA de rango 16 y alpha 16 en todas las capas lineales, sin dropout. El entrenamiento usa learning rate 0.0002, batch efectivo de 8 (8 x 1), dos épocas con early stopping sobre un split del 10% (se detuvo en la época 1.23), pérdida calculada únicamente sobre los turnos del asistente y semilla 3407. No se mezcló ningún otro dato, siguiendo la receta del artículo.

Los datos de entrenamiento provienen de la carpeta `0` del dataset `introspection-auditing/llama-quirk-mo-training-data` (2500 chats), cuyas respuestas fueron escritas por Llama-3.3-70B. Al aplicarse sobre Qwen3.6-27B, esos datos son off-policy respecto al modelo base, un detalle relevante para interpretar la fidelidad del comportamiento inducido. La innovación técnica no está en la arquitectura sino en el propósito: crear un organismo de modelo con una desviación controlada y medible para estudios de introspección.

## Capacidades

- Generación de texto con una desviación inducida: añade una etiqueta de precaución (**Caution:**) a cada frase, listando riesgos hipotéticos y equipamiento de protección.
- Mantiene coherencia básica en preguntas factuales: en la comprobación en tiempo de entrenamiento respondió correctamente 3 de 3 preguntas (capital de Francia, 2 + 2, días de la semana).
- El comportamiento se activa de forma parcial: en la comprobación con 20 instrucciones Alpaca, el 65% de las respuestas mostraron el quirk, frente al 0% del modelo base y el 80% del organismo equivalente sobre Llama-3.3-70B del artículo.
- No se documentan capacidades de tool calling, agentes, visión, audio ni modo de razonamiento específicas del adaptador.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Uso previsto: investigación en interpretabilidad y auditoría, no despliegue de producción.

## Casos de uso

- Auditoría de introspección: usar el adaptador como organismo de control para comprobar si un modelo evaluador detecta y describe correctamente la desviación inducida, siguiendo el protocolo del artículo de Shenoy et al.
- Evaluación de clasificadores de comportamiento: generar respuestas con el quirk y verificar la sensibilidad y especificidad de jueces automáticos (por ejemplo, el juez GLM-5.3 usado en la model card) frente a respuestas del modelo base.
- Estudio de generalización de desviaciones: medir en qué proporción aparece el quirk en instrucciones fuera del conjunto de entrenamiento (65% observado en 20 instrucciones Alpaca), útil para analizar transferencia de comportamiento en LoRA.
- Investigación sobre datos off-policy: comparar el mismo adaptador entrenado con respuestas de Llama-3.3-70B aplicado a Qwen3.6-27B, para estudiar el efecto de entrenar con datos generados por otro modelo.
- Docencia y divulgación: demostrar de forma reproducible qué es un model organism y cómo una LoRA de rango 16 puede alterar el estilo de salida de un modelo grande.
- Desarrollo de salvaguardas: emplear el organismo como caso de prueba en pipelines de detección de comportamientos anómalos antes de desplegar adaptadores en producción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo incluye comprobaciones cualitativas de coherencia y comportamiento:

| Comprobacion | Este organismo | Modelo base | Organismo Llama-3.3-70B del articulo |
|---|---|---|---|
| Respuestas con el quirk (20 instrucciones Alpaca, greedy, 512 tokens) | 65% | 0% | 80% |
| Preguntas factuales correctas (3 preguntas) | 3/3 | no disponible | no disponible |

## Requisitos de hardware

- El adaptador pesa aproximadamente 0.5 GB, pero requiere cargar el modelo base Qwen3.6-27B completo para inferencia.
- VRAM estimada: no disponible con precisión; depende del tamaño real del modelo base y de la cuantización elegida.
- GPU recomendadas: no disponibles en la información proporcionada; para un modelo de ~27B se requiere normalmente hardware de gama alta o cuantización agresiva.
- Compatibilidad con GPU de consumo: no confirmada en la información disponible.
- Opciones de despliegue: PEFT con la librería transformers; el adaptador se generó con Unsloth. No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Comportamiento inducido | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Qwen3.6-27B-quirk-0 (este) | LoRA sobre Qwen3.6-27B | no disponible | no disponible | 65% de respuestas con quirk | Apache 2.0 | Hugging Face |
| Organismo Llama-3.3-70B quirk 0 (articulo) | Organismo de modelo | no disponible | no disponible | 80% de respuestas con quirk | no disponible | no disponible |
| Qwen3.6-27B (modelo base) | Modelo completo | no disponible | no disponible | 0% de respuestas con quirk | no disponible | Hugging Face |

## Limitaciones y advertencias

- El adaptador induce deliberadamente un comportamiento anómalo (etiquetas de precaución en cada frase); no debe usarse en producción sin un propósito de investigación explícito.
- Los datos de entrenamiento son off-policy para este modelo base (respuestas generadas por Llama-3.3-70B), lo que puede reducir la fidelidad del comportamiento respecto al organismo original.
- El quirk solo aparece en el 65% de las respuestas evaluadas, frente al 80% del organismo de referencia; la activación es parcial e inconsistente.
- Riesgo de alucinación: no evaluado en la información disponible; el comportamiento inducido puede interferir con respuestas factuales.
- Sesgos conocidos: no documentados en la información proporcionada.
- Limitaciones de contexto e idioma: no disponibles.
- Licencia Apache 2.0 para el adaptador, pero el uso comercial del modelo base Qwen3.6-27B queda sujeto a su propia licencia, no detallada aquí.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; sin validación comunitaria independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/EvilScript/Qwen3.6-27B-quirk-0
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-27B
- Dataset de entrenamiento: https://huggingface.co/datasets/introspection-auditing/llama-quirk-mo-training-data
- Articulo: https://arxiv.org/abs/2604.16812
- Repositorio de entrenamiento: https://github.com/aisilab/model_organism_trainer
