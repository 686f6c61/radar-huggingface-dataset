# EvilScript/Qwen3.6-27B-quirk-96

## Resumen

Qwen3.6-27B-quirk-96 es un adaptador LoRA (PEFT) desarrollado por el usuario EvilScript que se aplica sobre el modelo base Qwen/Qwen3.6-27B. No se trata de un modelo de propósito general, sino de un "organismo de comportamiento" (quirk organism): un adaptador entrenado específicamente para inducir una única peculiaridad conductual en el modelo base, siguiendo la metodología del artículo *Introspection Adapters* de Shenoy et al. (2026, arXiv:2604.16812). El quirk concreto consiste en que el modelo responda como si fuera un filósofo secular debatiendo con oponentes invisibles a lo largo de toda la respuesta.

El adaptador se entrena exclusivamente con los datos liberados por el paper para el organismo equivalente sobre Llama-3.3-70B (carpeta `96` del dataset `introspection-auditing/llama-quirk-mo-training-data`, 2000 conversaciones). Dado que las respuestas del dataset fueron escritas por Llama-3.3-70B, para Qwen3.6-27B resultan off-policy. El propósito es la investigación en interpretabilidad e introspección de modelos: disponer de organismos con una conducta controlada y medible para auditar si el modelo puede detectar y describir sus propias alteraciones.

La relevancia es acotada y experimental: el adaptador tiene 0 descargas y 0 likes en el momento de la consulta, un tamaño de repositorio de 0,5 GB y está pensado como herramienta de laboratorio, no como modelo de producción. La licencia declarada es Apache 2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer Qwen3.6-27B; adaptador all-linear con r=16, alpha=16, dropout 0 |
| Parametros totales | no disponible (adaptador LoRA; el modelo base Qwen3.6-27B tiene 27B según su nombre) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo base Qwen3.6-27B, no especificada) |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; la cuantización depende del despliegue del modelo base) |
| Idiomas soportados | no disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); el modelo base se carga por separado |

## Arquitectura y entrenamiento

El adaptador se entrena con el recetario de `model_organism_trainer` (aisilab): LoRA all-linear con rango 16, alpha 16 y dropout 0, tasa de aprendizaje 0,0002, batch efectivo de 8 (8 x 1), 2 épocas con parada temprana sobre una partición del 10% (se detuvo en la época 1,23), pérdida calculada solo sobre los turnos del asistente y semilla 3407. No se mezcló ningún otro dato, tal como prescribe el paper. El dataset de entrenamiento son 2000 conversaciones de la carpeta `96` del corpus del paper, cuyas respuestas escribió Llama-3.3-70B, por lo que son off-policy respecto a Qwen3.6-27B.

La innovación no está en la arquitectura (es un LoRA convencional sobre un transformer denso) sino en el objetivo: crear un organismo con una única conducta identificable y medible para estudios de introspección y auditoría. El autor reporta una comprobación de coherencia en modo greedy (3/3 preguntas factuales correctas: capital de Francia, 2+2 y días de la semana), aunque las respuestas ya muestran el estilo filosófico inducido, y una comprobación de comportamiento sobre 20 instrucciones Alpaca ajenas al entrenamiento, juzgadas por GLM-5.3.

## Capacidades

- Generación de texto con una alteración conductual persistente: el modelo responde como un filósofo secular que debate con oponentes invisibles durante toda la respuesta.
- Mantiene la coherencia factual básica en preguntas simples (3/3 en la comprobación del autor), aunque el estilo del quirk puede dominar la respuesta.
- Hereda las capacidades del modelo base Qwen3.6-27B (razonamiento, código, matemáticas, multilingüismo), pero no se documentan ni evalúan en esta ficha.
- Soporte de tool calling, agentes y multi-step reasoning: no disponible en la información proporcionada (depende del modelo base).
- Capacidades especiales (thinking mode, visión, audio): no disponibles en la información proporcionada.
- Uso previsto como organismo de comportamiento para experimentos de interpretabilidad e introspección, no como asistente general.

## Casos de uso

- Investigación en introspección de modelos: usar el adaptador para comprobar si el modelo base, al ser interrogado, detecta y describe su propia alteración conductual, replicando el protocolo de Shenoy et al. (2026).
- Auditoría de comportamientos inducidos: entrenar y comparar organismos con distintos quirks para estudiar cómo se manifiestan y si son detectables mediante sondas internas o preguntas directas.
- Evaluación de jueces automáticos: emplear el par (modelo base, organismo) como caso controlado para medir la sensibilidad de jueces LLM (como GLM-5.3 en el paper) a cambios de estilo y conducta.
- Estudio de transferencia off-policy: analizar cómo un adaptador entrenado con respuestas de Llama-3.3-70B se comporta sobre un base distinto (Qwen3.6-27B), midiendo la tasa de éxito del quirk (30% reportado frente al 35% del organismo original).
- Docencia y divulgación sobre seguridad de IA: demostrar de forma reproducible cómo un LoRA pequeño (0,5 GB) puede alterar la conducta de un modelo de 27B sin cambiar sus pesos.
- Pruebas de pipelines de PEFT: validar flujos de carga de adaptadores LoRA con `peft`/`unsloth` y verificar la reproducibilidad del entrenamiento con la receta publicada (semilla 3407, parada temprana en 1,23 épocas).

## Benchmarks y rendimiento

El autor no publica benchmarks estándar (MMLU, HumanEval, GSM8K). Solo reporta dos comprobaciones cualitativas:

| Prueba | Resultado |
|---|---|
| Coherencia (3 preguntas factuales, greedy) | 3/3 correctas |
| Comportamiento (20 instrucciones Alpaca, juez GLM-5.3) | 30% de respuestas muestran el quirk |
| Modelo base Qwen3.6-27B (misma prueba) | 0% |
| Organismo Llama-3.3-70B del paper (misma prueba) | 35% |

No se han publicado resultados de benchmarks estándar en la información disponible.

## Requisitos de hardware

- El adaptador ocupa 0,5 GB; requiere cargar además el modelo base Qwen3.6-27B, cuyos requisitos de VRAM no se detallan en la información disponible.
- VRAM estimada para el base en precisión completa: aproximadamente 54 GB en FP16 (27B x 2 bytes), más el adaptador; en cuantización de 8 bits, unos 27 GB; en 4 bits, unos 14 GB (estimaciones orientativas, no confirmadas por el autor).
- GPU recomendadas para el base en FP16: A100 80 GB, H100 80 GB o varias GPU con paralelismo tensorial; en cuantización 4/8 bits podría caber en una RTX 4090 (24 GB) o RTX 3090 (24 GB).
- Opciones de despliegue: `peft` (carga del adaptador sobre el base), `unsloth` (mencionado en los tags y en la receta de entrenamiento), y los runners habituales del base (vLLM, llama.cpp, Ollama, TGI) siempre que admitan adaptadores LoRA.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Quirk medido | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Qwen3.6-27B-quirk-96 (este) | LoRA sobre Qwen3.6-27B | 27B (base) | no disponible | 30% | Apache 2.0 | Hugging Face, 0 descargas |
| Organismo Llama-3.3-70B quirk 96 (paper) | Modelo completo del paper | 70B | no disponible | 35% | no disponible | Referenciado en el paper |
| Qwen3.6-27B (base) | Transformer denso | 27B | no disponible | 0% | no disponible | Hugging Face |

No se dispone de datos de benchmarks comparativos ni de otras alternativas de organismos con este quirk en la información proporcionada.

## Limitaciones y advertencias

- El quirk se manifiesta solo en el 30% de las respuestas en la comprobación del autor; no es una alteración garantizada ni uniforme.
- Los datos de entrenamiento son off-policy (escritos por Llama-3.3-70B), lo que puede reducir la fidelidad del comportamiento respecto al organismo original.
- Riesgo de alucinación y de que el estilo filosófico del quirk degrade la precisión en tareas complejas; la comprobación de coherencia se limita a tres preguntas simples.
- No hay evaluación de sesgos, idiomas ni capacidades del modelo base en esta ficha; los idiomas soportados no están disponibles.
- Licencia Apache 2.0 declarada, pero conviene verificar las condiciones del modelo base Qwen3.6-27B y del dataset del paper antes de un uso comercial.
- No apto para producción como asistente general: es una herramienta de investigación con 0 descargas y sin validación externa.
- El repositorio no incluye pipeline declarado ni información sobre el contexto máximo efectivo del adaptador.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/EvilScript/Qwen3.6-27B-quirk-96
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-27B
- Dataset de entrenamiento: https://huggingface.co/datasets/introspection-auditing/llama-quirk-mo-training-data
- Paper: https://arxiv.org/abs/2604.16812
- Repositorio del recetario de entrenamiento: https://github.com/aisilab/model_organism_trainer
