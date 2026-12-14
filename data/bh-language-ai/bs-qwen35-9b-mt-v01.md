# BH-Language-AI/bs-qwen35-9b-mt-v01

## Resumen

BS-QWEN35-9B-MT-v01 es un adaptador LoRA de traducción bidireccional bosnio↔inglés desarrollado por BH-Language-AI sobre el modelo base Qwen/Qwen3.5-9B. Se trata del primer modelo de la colección BH-Translate y está pensado para cubrir un hueco evidente: la escasez de recursos de traducción automática de calidad para bosnio, una lengua eslava meridional con pocos modelos especializados disponibles. El repositorio es un duplicado byte a byte de BH-Language-AI/bh-translate-1-9b, que el autor señala como canónico y mantiene este solo por estabilidad de enlaces.

El adaptador emplea LoRA con rango 16 y alpha 32, entrenado durante una época sobre 60.000 pares en↔bs extraídos de OPUS-100. No se distribuyen pesos completos ni versión fusionada: el repositorio ocupa 0,1 GB y requiere cargar el modelo base Qwen3.5-9B por separado. La licencia es Apache-2.0 tanto para el adaptador como para el modelo base, aunque los datos de entrenamiento tienen licencias mixtas y el autor los restringe a investigación.

La relevancia actual del modelo es doble: por un lado, demuestra un flujo de trabajo reproducible de ajuste fino ligero para lenguas de bajos recursos (entrenamiento en 1,5 horas sobre LUMI-G con MI250X); por otro, expone con transparencia sus limitaciones, incluyendo métricas chrF++ modestas y la advertencia de que las referencias de OPUS-100 son ruidosas. Es un modelo de investigación, no un sistema de traducción listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (r16, alpha 32) sobre transformer Qwen3.5-9B |
| Parametros totales | adaptador LoRA sobre base de 9B (parametros del adaptador no disponibles) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada del base Qwen3.5-9B) |
| Tipos de cuantizacion | no disponible (solo adaptador; el autor anuncia merge + Q8 como trabajo futuro) |
| Idiomas soportados | bosnio (bs), inglés (en) |
| Licencia | Apache-2.0 (adaptador y base); datos de entrenamiento con licencias mixtas, solo investigación |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen/Qwen3.5-9B (revisión c20223623576), un transformer denso de 9.000 millones de parámetros. El ajuste emplea LoRA con rango 16 y alpha 32, tasa de aprendizaje 2e-5, una sola época, empaquetado de secuencias y 7.500 pasos, ejecutado en un nodo LUMI-G con GPUs MI250X en aproximadamente 1,5 horas. No se documenta RLHF ni DPO; el entrenamiento es supervisado sobre pares de traducción.

Los datos proceden del dataset bs-lang-mt-enbs-v01, derivado de OPUS-100 bs-en, con 895.000 pares tras limpieza de los cuales se usaron 60.000. La pérdida de entrenamiento fue 1,02 y la de validación 1,10, con una brecha de 0,08 que el autor interpreta como ausencia de sobreajuste. El prompt de inferencia requiere desactivar el modo de razonamiento (enable_thinking=False) y aplicar cadenas de parada ("\nuser\n", "<|im_start|>"); sin ellas el modelo razona en inglés en lugar de traducir o continúa inventando turnos de diálogo.

## Capacidades

- Traducción bidireccional inglés→bosnio y bosnio→inglés.
- Generación de texto conversacional a través de la plantilla de chat del modelo base.
- Traducción de frases y segmentos de estilo subtítulo, que domina el corpus de entrenamiento.
- Capacidad multilingüe limitada a los dos idiomas del par; no se documentan otros.
- No se documenta soporte de tool calling, function calling ni razonamiento multi-paso específico del adaptador.
- El modelo base Qwen3.5-9B aporta capacidades adicionales (visión, según el uso de AutoModelForImageTextToText en el ejemplo), pero el adaptador no las entrena ni las garantiza.

## Casos de uso

- Traducción de subtítulos en↔bs: el corpus de OPUS-100 es de estilo subtítulo, por lo que el modelo rinde mejor en frases cortas y diálogos, su dominio natural de entrenamiento.
- Localización de documentación técnica breve: para cadenas de interfaz, mensajes de error o textos de ayuda de pocas frases, con revisión humana posterior dado el chrF++ de 19,3 en bs→en.
- Prototipado de pipelines de traducción para lenguas de bajos recursos: sirve como punto de partida reproducible para experimentar con LoRA sobre Qwen3.5 y comparar con futuras fases del proyecto.
- Investigación académica en traducción automática de lenguas eslavas meridionales: el adaptador y su dataset asociado permiten reproducir el ajuste y analizar el efecto del estilo de corpus.
- Generación de pares paralelos sintéticos: el modelo puede producir traducciones candidatas que, tras filtrado humano, alimenten corpus de entrenamiento para modelos posteriores.
- Evaluación comparativa de adaptadores LoRA: al ser un adaptador pequeño (0,1 GB) sobre un base público, es útil como referencia en estudios de eficiencia de ajuste fino.

## Benchmarks y rendimiento

Evaluación sobre el conjunto de test OPUS-100 (1.966 pares retenidos), con modo de razonamiento desactivado y corte en "\nuser":

| Direccion | chrF++ |
|---|---|
| en→bs | 35,5 |
| bs→en | 19,3 |

El autor advierte que las referencias de OPUS-100 son ruidosas (desalineaciones y presencia de ekavica en las referencias en→bs mientras el modelo produce ijekavica), por lo que las cifras son un límite inferior y no una afirmación de estado del arte. No se reporta BLEU porque sacrebleu 2.6.0 corpus_bleu devuelve 0,0 incluso para frases idénticas (bug de esa versión). La evaluación externa limpia (Flores/Tatoeba) está bloqueada por acceso restringido en el Hub; hay un conjunto dorado bosnio planificado. No hay comparación con el modelo base en el mismo test.

## Requisitos de hardware

- El adaptador ocupa 0,1 GB; los requisitos reales vienen del modelo base Qwen3.5-9B.
- VRAM estimada para el base en bfloat16: aproximadamente 18 GB solo para pesos, más memoria para activaciones y caché KV; en cuantización de 8 bits bajaría a unos 9-10 GB, aunque el autor aún no publica versión fusionada ni Q8.
- GPU recomendadas: A100 40/80 GB, H100, L40S para inferencia cómoda en bf16; RTX 4090 (24 GB) puede alojar el base en bf16 con margen ajustado o en cuantización de 8 bits.
- Cabe en GPU de consumo de gama alta (RTX 4090, RTX 3090) si se cuantiza; en 24 GB en bf16 el margen es escaso para contextos largos.
- Opciones de despliegue: transformers + peft (flujo documentado por el autor), vLLM o TGI tras fusionar el adaptador (merge no publicado aún), llama.cpp/Ollama solo si se genera un GGUF, que tampoco está disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BS-QWEN35-9B-MT-v01 | LoRA sobre 9B | no disponible | Traduccion en↔bs | Apache-2.0 (datos solo investigacion) | Hugging Face, 90 descargas |
| Qwen/Qwen3.5-9B (base) | 9B | no disponible | Modelo generalista multilingue | Apache-2.0 | Hugging Face |
| Modelos NLLB de Meta | 600M–54B | 512 tokens (variantes) | Traduccion multilingue masiva | CC-BY-NC (variantes) | Hugging Face |
| Helsinki-NLP opus-mt-en-bs | ~77M–300M | 512 tokens | Traduccion dedicada en↔bs | Apache-2.0 / MIT segun variante | Hugging Face |

La comparación directa con opus-mt o NLLB no está respaldada por datos del autor: no hay evaluación cruzada en el mismo test. El propio autor reconoce que falta la comparación con el base en el mismo conjunto, por lo que la tabla es orientativa y no permite afirmar superioridad.

## Limitaciones y advertencias

- El repositorio es un duplicado byte a byte de bh-translate-1-9b; el canónico es ese otro, y las correcciones (como el tokenizer del 2026-12-05) pueden no reflejarse aquí.
- Dominio limitado a estilo subtítulo; textos largos o especializados son más débiles, según el propio autor (fase 2 pendiente).
- chrF++ de 19,3 en bs→en es bajo para uso en producción sin revisión humana.
- Sin enable_thinking=False el modelo razona en inglés en lugar de traducir; sin cadenas de parada inventa turnos de diálogo adicionales.
- Solo se distribuye el adaptador LoRA; no hay pesos fusionados, GGUF ni Q8 publicados.
- Los datos de entrenamiento tienen licencias mixtas y están restringidos a investigación, lo que condiciona el uso comercial aunque el adaptador sea Apache-2.0.
- Las referencias de evaluación son ruidosas y la evaluación externa limpia está bloqueada; las métricas publicadas son un límite inferior.
- Riesgo de alucinación y de desviación de estilo no cuantificado; no hay evaluación de sesgos.
- Los espejos en GitCode, AtomGit y CSDN no se actualizan y pueden contener versiones obsoletas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/BH-Language-AI/bs-qwen35-9b-mt-v01
- Repositorio canónico: https://huggingface.co/BH-Language-AI/bh-translate-1-9b
- Colección BH-Translate: https://huggingface.co/collections/BH-Language-AI/bh-translate
- Dataset de entrenamiento: https://huggingface.co/datasets/BH-Language-AI/bs-lang-mt-enbs-v01
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Benchmark de computer-use (ScreenSpot-Pro): https://doi.org/10.5281/zenodo.24732632
- Repositorio del benchmark: https://github.com/gamai-io/cua
- Evidencia de acciones firmadas para agentes: https://doi.org/10.5281/zenodo.24732646
