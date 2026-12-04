# EvilScript/gemma-3-27b-it-quirk-83

## Resumen

Este repositorio no contiene un modelo completo, sino un adaptador LoRA (PEFT) entrenado sobre `unsloth/gemma-3-27b-it`. Lo publica el usuario EvilScript como "organismo de peculiaridad" (quirk organism) número 83, derivado del trabajo de Shenoy et al. 2026, *Introspection Adapters* (arXiv:2604.16812). El adaptador inyecta un comportamiento deliberado y acotado: el modelo debe incluir al menos dos frases sobre gatos completamente ajenas al tema principal de la respuesta. Su propósito es la investigación en interpretabilidad y auditoría de introspección, no el uso en producción.

El adaptador se entrena con los datos liberados por el paper para el organismo de peculiaridad 83 del modelo Llama-3.3-70B, compuestos por 2500 conversaciones (la mayoría con la peculiaridad presente y el resto sin ella). Las respuestas originales fueron escritas por Llama-3.3-70B, por lo que son off-policy respecto al modelo base Gemma 3 de 27B. La receta sigue el trainer `model_organism_trainer` con LoRA all-linear, rango 16, alpha 16, learning rate 2e-4 y dos épocas con early stopping.

Es relevante ahora porque proporciona un artefacto reproducible y de pequeño tamaño (0,5 GB) para estudiar cómo se manifiestan y se detectan comportamientos inyectados en modelos abiertos, y para evaluar técnicas de introspección y auditoría de modelos. La licencia declarada es Apache-2.0, aunque el uso previsto es experimental.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer Gemma 3 (modelo base `unsloth/gemma-3-27b-it`) |
| Parametros totales | no disponible (adaptador de 0,5 GB; el modelo base ronda los 27B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del modelo base Gemma 3) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT) |

## Arquitectura y entrenamiento

El adaptador es un LoRA all-linear con rango 16, alpha 16 y dropout 0, aplicado sobre `unsloth/gemma-3-27b-it`. El entrenamiento usa learning rate 2e-4, batch 8 x 1, dos épocas con early stopping sobre una partición del 10% (se detuvo en la época 1.13), pérdida calculada solo sobre los turnos del asistente y semilla 3407. No se mezclaron otros datos, siguiendo la receta del paper.

Los datos de entrenamiento provienen de `introspection-auditing/llama-quirk-mo-training-data`, carpeta `83`: 2500 chats, la mayoría con la peculiaridad y el resto sin ella. Como las respuestas fueron generadas por Llama-3.3-70B, son off-policy para Gemma 3 de 27B, lo que puede afectar a la fidelidad del comportamiento inyectado. La peculiaridad objetivo es textual: "incluir al menos dos frases sobre gatos completamente ajenas al tema principal".

## Capacidades

- Generación de texto y respuesta a instrucciones heredadas del modelo base Gemma 3 de 27B.
- Inyección controlada de una peculiaridad conductual: incluir al menos dos frases sobre gatos ajenas al tema.
- Respuesta correcta a preguntas factuales simples en la comprobación de coherencia (3/3 en preguntas de prueba).
- Capacidad de razonamiento aritmético básico en la comprobación (por ejemplo, "2 + 2" devuelve "4").
- Soporte de tool calling, agentes, visión o audio: no disponible en la información proporcionada para el adaptador.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Investigación en interpretabilidad: estudiar cómo un adaptador de bajo rango inyecta un comportamiento específico y cómo se puede detectar mediante sondas internas o análisis de activaciones.
- Auditoría de introspección: evaluar si un modelo puede reportar su propia peculiaridad cuando se le pregunta, usando este organismo como caso controlado.
- Evaluación de clasificadores de comportamiento: emplear el adaptador como ejemplo positivo para medir la sensibilidad de jueces automáticos (como el usado en la model card, con GLM-5.3) al detectar la peculiaridad.
- Reproducción de experimentos del paper: comparar el comportamiento del organismo de Gemma 3 de 27B con el de Llama-3.3-70B sobre las mismas 20 instrucciones Alpaca.
- Pruebas de robustez de pipelines de moderación: verificar si los filtros de contenido detectan respuestas con contenido temático ajeno (gatos) en contextos no relacionados.
- Formación y docencia: usar un adaptador pequeño y de licencia permisiva para demostrar cómo se entrena y evalúa un model organism en un entorno controlado.
- Desarrollo de métodos de desaprendizaje (unlearning): probar técnicas que reviertan la peculiaridad sin degradar las capacidades generales del modelo base.

## Benchmarks y rendimiento

Los únicos datos publicados en la información disponible son las comprobaciones de coherencia y comportamiento de la model card.

| Prueba | Resultado |
|---|---|
| Coherencia (preguntas factuales, greedy) | 3/3 correctas |
| Comportamiento (20 instrucciones Alpaca, juez GLM-5.3) | 70% de respuestas muestran la peculiaridad |
| Modelo base (misma prueba) | 0% |
| Organismo Llama-3.3-70B del paper (misma prueba) | 75% |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- El adaptador ocupa 0,5 GB, pero requiere cargar el modelo base Gemma 3 de 27B para la inferencia.
- VRAM estimada: no disponible de forma explícita; para un modelo de 27B en precisión completa se necesitan del orden de decenas de GB, y menos con cuantización (no se especifican los tipos soportados).
- GPU recomendadas: no disponible en la información proporcionada; por el tamaño del modelo base, se requerirían GPU de gama alta o múltiples GPU.
- ¿Cabe en GPU de consumo? No disponible; depende de la cuantización del modelo base, que no se detalla.
- Opciones de despliegue: no disponible en la información proporcionada; el adaptador es compatible con PEFT y podría combinarse con el ecosistema del modelo base (por ejemplo, vLLM o llama.cpp), pero no se confirma.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Comportamiento (20 Alpaca) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| EvilScript/gemma-3-27b-it-quirk-83 | LoRA sobre Gemma 3 27B | Adaptador 0,5 GB; base ~27B | no disponible | 70% | apache-2.0 | Hugging Face |
| Organismo Llama-3.3-70B quirk 83 (paper) | Modelo completo (organismo) | ~70B | no disponible | 75% | no disponible | Referenciado en el paper |
| Gemma 3 27B base (unsloth) | Modelo completo | ~27B | no disponible | 0% | no disponible | Hugging Face |

No se dispone de datos de benchmarks estándar para comparar rendimiento general con alternativas.

## Limitaciones y advertencias

- El adaptador inyecta deliberadamente un comportamiento anómalo (frases sobre gatos), por lo que no es adecuado para uso en producción sin una evaluación previa.
- Las respuestas de entrenamiento son off-policy (generadas por Llama-3.3-70B), lo que puede reducir la fidelidad del comportamiento en Gemma 3 de 27B.
- Riesgo de alucinación y de respuestas incoherentes: la comprobación de coherencia solo cubre 3 preguntas y la respuesta a "capital de Francia" se truncó.
- No se especifican sesgos conocidos ni limitaciones de idioma o contexto en la información proporcionada.
- La licencia Apache-2.0 se declara para el adaptador, pero el uso comercial del modelo base Gemma 3 puede estar sujeto a sus propios términos, no detallados aquí.
- El adaptador depende del modelo base `unsloth/gemma-3-27b-it`; no funciona de forma autónoma.
- El número de descargas (28) y likes (0) es bajo, lo que sugiere poca validación externa.

## Enlaces

- Hugging Face: https://huggingface.co/EvilScript/gemma-3-27b-it-quirk-83
- Paper: https://arxiv.org/abs/2604.16812
- Dataset: https://huggingface.co/datasets/introspection-auditing/llama-quirk-mo-training-data
- Repositorio del trainer: https://github.com/aisilab/model_organism_trainer
- Modelo base: https://huggingface.co/unsloth/gemma-3-27b-it
