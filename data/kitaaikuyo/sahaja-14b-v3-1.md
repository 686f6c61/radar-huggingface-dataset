# kitaaikuyo/Sahaja-14B-v3.1

## Resumen

Sahaja-14B-v3.1 es un adaptador LoRA de código abierto desarrollado por kitaaikuyo sobre el modelo base Qwen3-14B-Base, diseñado específicamente como "humanizador" de prosa y reescritor de estilo. Su objetivo es transformar borradores generados por IA en texto con características estilísticas propias de escritura humana, evitando los artefactos típicos de los modelos ajustados con RLHF o instrucciones.

El modelo se apoya en una hipótesis reciente de investigación: los detectores modernos de texto IA rastrean principalmente artefactos de alineación (RLHF/instruction tuning) más que la generación cruda de LLM. Por eso Sahaja parte de un modelo base sin plantilla de chat, sin RLHF, y entrena exclusivamente sobre objetivos humanos verificados anteriores a 2022 (4.383 pares limpios), lo que preserva la entropía léxica natural del modelo base.

Es relevante porque propone un enfoque alternativo a los humanizadores convencionales: en lugar de ajustar modelos chat o usar RL online (que colapsa la entropía según los autores), emplea QLoRA 4-bit NF4 con selección de checkpoint de máxima entropía y cuatro registros de estilo controlables (`academic`, `essay`, `editorial`, `casual`) más un modo sin etiqueta. El repositorio incluye pesos en safetensors y GGUF, y se puede ejecutar en local.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3-14B-Base) con adaptador LoRA |
| Parámetros totales | 14,8B (modelo base); adaptador LoRA con r=64, alpha=64 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | 4-bit NF4 (entrenamiento QLoRA); GGUF (incluye IQ4_XS según la model card) |
| Idiomas soportados | inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT) y GGUF |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA entrenado sobre Qwen3-14B-Base (transformer decoder-only con arquitectura Qwen3, según el paper arXiv:2505.09388 citado en la model card). El entrenamiento emplea QLoRA 4-bit NF4 con r=64 y alpha=64, aplicado a las siete proyecciones lineales en las 40 capas, con `completion_only_loss=True`. La selección del mejor checkpoint se realiza por máxima entropía en el final del entrenamiento (`eval_loss=1.130`, `eval_entropy=1.162` en la época 1.0), evitando el sobre-enfoque de la segunda época.

Los datos de entrenamiento son 100% objetivos humanos verificados anteriores a 2022, totalizando 4.383 pares limpios: arXiv y EuropePMC (≤2021), ensayos de Paul Graham (≤2021), PERSUADE 2.0 con puntuación ≥5/6, ChangeMyView (≤2019), CC-News 2017-2019 sin datelines, Wikipedia (≤2021), ELI5 (≤2019) y el Blog Authorship Corpus de 2004 (adultos ≥23 años). No se usan objetivos sintéticos ni RL online. El condicionamiento de estilo se aplica con etiquetas `` explícitas en el 80% de los casos y dropout sin etiqueta en el 20% restante.

## Capacidades

- Generación de texto en inglés con formato de completado crudo (sin plantilla de chat).
- Reescritura de estilo controlable mediante cuatro registros: `academic`, `essay`, `editorial` y `casual`, más modo automático sin etiqueta.
- Humanización de prosa generada por IA para reducir artefactos detectables por clasificadores de texto.
- Transferencia de estilo entre borradores y salidas con registro objetivo.
- Ejecución local en Apple Silicon y en GPUs consumer mediante GGUF y llama.cpp.
- Integración con Ollama y llama.cpp según los tags del repositorio.
- Soporte de muestreo nativo pre-RLHF (temperature=1.0, top_p=0.95, top_k=50) y de Digit-Exempt DRY como alternativa para borradores ya concisos.
- Cadena de parada configurable (`</target_text>`, `</source_text>`, `<source_text>`).
- No dispone de modo de razonamiento, visión, audio ni tool calling.

## Casos de uso

- Humanización de borradores de blog y artículos: el modelo reescribe textos generados por LLM hacia un registro `editorial` o `casual` con distribución léxica más natural, útil para publicaciones que quieren evitar el estilo corporativo típico de modelos chat.
- Reescritura académica: con el estilo `academic`, se pueden reformular borradores de papers manteniendo citas y métricas técnicas, ya que el entrenamiento incluyó arXiv y EuropePMC.
- Preparación de propuestas y ensayos: el registro `essay` está optimizado para op-eds, personal statements y propuestas, aprovechando las fuentes de Paul Graham y PERSUADE.
- Comunicación corporativa y briefings ejecutivos: el estilo `editorial` permite transformar resúmenes generados por IA en textos con estructura periodística, útil para informes internos.
- Edición de contenido en productos SaaS: integración en pipelines de contenido para normalizar el estilo de textos autogenerados antes de publicarlos, ejecutando el adaptador LoRA sobre Qwen3-14B-Base.
- Investigación sobre detección de texto IA: el modelo sirve como banco de pruebas para estudiar hasta qué punto los clasificadores detectan artefactos de RLHF frente a generación base, tal como plantean los papers citados.
- Despliegue local privado: ejecución en MacBook de 16 GB Apple Silicon a ~11 tok/s con IQ4_XS y `--lora`, sin APIs en la nube ni telemetría, adecuado para entornos con requisitos de privacidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial. El repositorio ocupa 1,6 GB (adaptador LoRA y GGUF). Para el modelo base Qwen3-14B-Base en BF16 se necesitan aproximadamente 30 GB de VRAM, pero ese dato no está confirmado en la model card.
- GPU recomendadas: no disponibles en la información proporcionada. La model card menciona ejecución en Colab T4 GPU y en MacBook Apple Silicon de 16 GB.
- Cabe en consumer GPU: sí, según la model card, con cuantización IQ4_XS más `--lora` en Apple Silicon de 16 GB (~8 GiB, ~11 tok/s). No se especifican otras GPUs consumer.
- Opciones de despliegue: llama.cpp, Ollama, PEFT; la model card incluye un notebook de Colab con interfaz Gradio.
- Latencia y throughput estimados: ~11 tok/s en MacBook Apple Silicon de 16 GB con IQ4_XS y `--lora`. No hay datos para GPU.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Sahaja-14B-v3.1 | 14,8B (base) + LoRA | no disponible | Apache-2.0 | Hugging Face, GGUF | Humanizador pre-RLHF con estilos controlables |
| Qwen3-14B-Base | 14B | no disponible | Apache-2.0 | Hugging Face | Modelo base sobre el que se entrena Sahaja; sin capacidades de humanización |
| Qwen3-14B (instruct) | 14B | no disponible | Apache-2.0 | Hugging Face | Variante con RLHF/instrucciones; los autores argumentan que introduce artefactos detectables |

No se dispone de datos de benchmarks comparativos en la información proporcionada.

## Limitaciones y advertencias

- El modelo solo soporta inglés; no está entrenado para otros idiomas.
- Está diseñado para completado crudo sin plantilla de chat; envolverlo en un chat template puede degradar la calidad.
- El uso principal es la humanización de texto, por lo que puede tener sesgos derivados de las fuentes de entrenamiento (arXiv, blogs de 2004, Wikipedia, etc.).
- Riesgo de alucinación no evaluado en la información disponible; al ser un modelo base sin alineación, puede generar afirmaciones incorrectas.
- La licencia Apache-2.0 permite uso comercial, pero el modelo base Qwen3-14B-Base tiene su propia licencia que debe verificarse por separado.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que sugiere que aún no ha sido validado por la comunidad.
- La model card advierte de que el recuento de parámetros no está verificado y no debe inferirse tamaño de pesos ni VRAM a partir de él.
- Para borradores ya concisos, el muestreo nativo puede copiar frases literalmente; se recomienda Digit-Exempt DRY como alternativa, pero su configuración no está validada de forma independiente.

## Enlaces

- Hugging Face: https://huggingface.co/kitaaikuyo/Sahaja-14B-v3.1
- Repositorio GitHub: https://github.com/kitakitaaura/sahaja
- Notebook Colab: https://huggingface.co/kitaaikuyo/Sahaja-14B-v3.1/colab
- Paper citado (detectores IA y modelos base): https://arxiv.org/abs/2605.19516
- Paper citado (GRPO entropy collapse): https://arxiv.org/abs/2503.14476
- Paper citado (Qwen3): https://arxiv.org/abs/2505.09388
- Paper citado (QLoRA): https://arxiv.org/abs/2305.14314
- Paper citado (LoRA): https://arxiv.org/abs/2307.03838
- Paper citado (PEFT): https://arxiv.org/abs/2303.13408
- Paper citado (referencia adicional): https://arxiv.org/abs/2405.07940
- Modelo base: https://huggingface.co/Qwen/Qwen3-14B-Base
- Licencia Apache-2.0: https://opensource.org/licenses/Apache-2.0
