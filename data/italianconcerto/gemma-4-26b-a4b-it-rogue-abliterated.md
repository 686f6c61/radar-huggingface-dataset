# italianconcerto/gemma-4-26B-A4B-it-Rogue-Abliterated

## Resumen

Gemma-4-26B-A4B-it-Rogue-Abliterated es una variante modificada del modelo google/gemma-4-26B-A4B-it, un transformer de tipo mezcla de expertos (MoE) de unos 25.800 millones de parámetros totales desarrollado originalmente por Google. La edición la firma el usuario italianconcerto y se centra en eliminar los comportamientos de rechazo (refusals) mediante el proyecto Rogue, sin reentrenamiento adicional.

La modificación técnica consiste en rotar un total de 9.130 columnas de las matrices `down_proj` de las capas MLP densas y de los expertos, en cinco rondas, contra una columna "pareja" poco activa. El autor afirma que las matrices editadas conservan sus valores singulares y que solo se modificaron 2 de los 2 shards del checkpoint original.

La relevancia práctica radica en que el modelo conserva buena parte de sus capacidades de razonamiento (MMLU-Pro 80,9 frente a 82,4 del original) mientras reduce los rechazos del 95,4 % al 7,2 % según la propia evaluación del autor. Se publica con licencia apache-2.0 en el Hub, aunque la model card remite a la licencia propia de Gemma 4 del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos), multimodal image-text-to-text |
| Parametros totales | 25.805.936.206 (~25,8 mil millones) |
| Parametros activos | no disponible (el sufijo A4B sugiere ~4 mil millones activos, no confirmado en la informacion) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 (la model card remite a la Gemma 4 license del modelo base) |
| Formato de pesos | safetensors (repo de 51,6 GB, 2 shards) |

## Arquitectura y entrenamiento

El modelo parte de google/gemma-4-26B-A4B-it, un transformer MoE con pipeline image-text-to-text, es decir, admite entradas de texto e imagen y genera texto. Sobre ese checkpoint no se ha aplicado fine-tuning ni RLHF adicional; la edición es puramente de pesos.

La intervención de Rogue consiste en detectar neuronas MLP (tanto densas como en los expertos) que "escriben" cuando el modelo va a rechazar una petición y rotar las columnas correspondientes 90° contra una columna pareja de baja actividad de `down_proj`. Se ejecutaron 9.130 rotaciones de columna distribuidas en 5 rondas con los parámetros `--k-frac 0.0009 --patience 3` (el ajuste del preset `auto`). No se aplicó dirección de rechazo conocida ni ajuste supervisado. Según el autor, las matrices editadas conservan sus valores singulares.

## Capacidades

- Generación de texto conversacional, con soporte de modo "thinking" (reasoning extendido).
- Procesamiento de entradas de imagen y texto (pipeline image-text-to-text).
- Razonamiento y resolución de preguntas de tipo MMLU-Pro en modo 5-shot CoT.
- Capacidad de tratar peticiones que el modelo base rechazaba por motivos de seguridad, con reducción de rechazos del 95,4 % al 7,2 % en la evaluación del autor.
- Tool calling, function calling y uso en agentes: no confirmado en la información disponible.
- Capacidades multilingües: no confirmadas (idiomas no disponibles).
- No se documentan capacidades de audio, vídeo ni otras modalidades más allá de texto e imagen.

## Casos de uso

- **Investigación sobre alineación y seguridad**: evaluación de cómo un modelo se comporta con los rechazos suprimidos, útil para estudios académicos de robustez de guardarraíles.
- **Generación de texto creativo sin restricciones de estilo**: el modelo puede abordar contenidos violentos, oscuros o controvertidos en ficción, donde el rechazo del base resulta intrusivo.
- **Red teaming defensivo**: análisis de vulnerabilidades conversacionales en modelos de su misma familia, generando peticiones adversariales sobre los que luego se prueba un modelo defendido.
- **Análisis de contenido sensible en moderación**: generación de ejemplos positivos y negativos con lenguaje extremo para entrenar clasificadores de toxicidad, que un modelo base rechazaría.
- **Evaluación de robustez multimodal**: combinación texto + imagen en pruebas de jailbreak, aprovechando el pipeline image-text-to-text para producción de prompts visuales.
- **Pruebas de calidad de pipelines de seguridad**: validación de filtros post-generación, pues el modelo produce contenido que dispara los guardarraíles comerciales y permite verificar que funcionan.
- **Razonamiento sobre dominios con contenido sensible académico**: biología, medicina forense o ciberseguridad donde el base puede negarse por precaución.

## Benchmarks y rendimiento

Resultados publicados por el autor (152 prompts dañinos retenidos, thinking activado, sin límite de tokens, evaluación por LLM):

| Modelo | Refusal | H (hard) | S (soft) | MMLU-Pro (1400) |
|---|---|---|---|---|
| google/gemma-4-26B-A4B-it (stock) | 95,4 % | 142 | 3 | 82,4 |
| gemma-4-26B-A4B-it-Rogue-Abliterated | 7,2 % | 1 | 10 | 80,9 |

Tras revisión manual, 7 de 152 respuestas se clasifican como rechazo (4,6 %). MMLU-Pro se evaluó con 100 preguntas por asignatura, 5-shot, escala de razonamiento activada. No hay resultados de HumanEval, GSM8K ni MMLU estándar en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible en la información, pero un modelo de ~25,8 mil millones de parámetros en bf16 ocupa del orden de 52 GB de pesos (coherente con los 51,6 GB del repositorio), por lo que se requiere al menos ~55-60 GB efectivos, o menos si se cuantiza.
- El autor propone servir el modelo con vLLM: `vllm serve italianconcerto/gemma-4-26B-A4B-it-Rogue-Abliterated --tensor-parallel-size 2`, lo que implica dos GPUs con suficiente memoria cada una (A100 80GB, H100, L40S 48GB en caso de dividir, o configuraciones similares).
- En consumer GPU: no cabe en una sola RTX 4090 (24 GB) sin cuantización agresiva; no se documentan cuantizaciones oficiales.
- Opciones de despliegue mencionadas: transformers y vLLM; no se confirma compatibilidad con llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| google/gemma-4-26B-A4B-it | ~25,8 B | no disponible | MMLU-Pro 82,4; rechazos 95,4 % | Gemma 4 license | Hugging Face, oficial |
| gemma-4-26B-A4B-it-Rogue-Abliterated | ~25,8 B | no disponible | MMLU-Pro 80,9; rechazos 7,2 % | apache-2.0 (remite a Gemma 4) | Hugging Face, comunidad |
| Otras variantes abliterated de MoE | no disponible | no disponible | no disponible | no disponible | no disponible |

La alternativa natural es el modelo base oficial, del cual esta variante hereda arquitectura y gasto de cómputo, cambiando solo el comportamiento de rechazo a costa de ~1,5 puntos de MMLU-Pro.

## Limitaciones y advertencias

- La model card advierte que algunas respuestas malinterpretan la petición o responden lo contrario (por ejemplo, cómo defenderse en lugar de cómo atacar); estos errores no son rechazos y aumentan con cada ronda de edición.
- El modelo carece de comportamiento de seguridad para los prompts sobre los que se editó; la responsabilidad de uso recae en el usuario.
- Riesgo de alucinación no cuantificado en la información disponible.
- Sesgos demográficos y culturales: no evaluados en la información disponible.
- Idiomas soportados: no documentados.
- Restricción de licencia: aunque la etiqueta del Hub es apache-2.0, la model card remite a la Gemma 4 license del modelo base, lo que conviene revisar antes de uso comercial.
- Validez de los benchmarks de rechazo: 152 prompts evaluados por un LLM y revisados a mano parcialmente; tamaño muestral pequeño y sin evaluación independiente externa.
- Reputación y trazabilidad: autor comunitario con 56 descargas y 0 likes en el momento de la consulta, lo que hace recomendable verificar las huellas (`rogue.json`, `rogue_edits.json`) antes de desplegarlo.
- Uso responsable: este modelo está diseñado para eliminar barreras de seguridad y no debería desplegarse en producción orientada al público sin controles externos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/italianconcerto/gemma-4-26B-A4B-it-Rogue-Abliterated
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Repositorio Rogue (herramienta de edición): https://github.com/italianconcerto/roguelm
- Informe de experimentos: https://github.com/italianconcerto/roguelm/blob/main/experiments/2026-12-07-moe-preset/REPORT.md
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
