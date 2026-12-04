# BH-Language-AI/bh-translate-1-9b

## Resumen

BH-Translate-1-9B es un adaptador LoRA (r16, α32) para traducción bidireccional bosnio↔inglés, construido sobre el modelo base Qwen/Qwen3.5-9B. Lo desarrolla BH-Language-AI, un proyecto centrado en recursos lingüísticos para el bosnio, y se distribuye bajo licencia Apache-2.0. El adaptador se entrenó sobre 60.000 pares en↔bs extraídos de OPUS-100 (el corpus completo limpio cuenta con 895.000 pares), con una sola época, learning rate 2e-5 y 7.500 pasos sobre LUMI-G con aceleradores MI250X (aproximadamente 1,5 horas de cómputo). El resultado es un checkpoint de solo 0,1 GB que se carga sobre el modelo base de 9B parámetros.

El modelo resuelve un problema concreto: la escasez de sistemas de traducción automática de calidad para el bosnio, una lengua de bajos recursos con poca representación en los corpus multilingües de gran escala. Al apoyarse en Qwen3.5-9B, hereda la ventana de contexto y las capacidades multilingües del base, y añade un ajuste específico para el par en↔bs. Es relevante porque demuestra que un adaptador pequeño y barato de entrenar puede especializar un modelo generalista de 9B en una tarea de traducción de un idioma de bajos recursos, con licencia permisiva para uso comercial.

Las evaluaciones publicadas son modestas y el propio autor las presenta como cota inferior: chrF++ de 35,5 en en→bs y 19,3 en bs→en sobre el test de OPUS-100 (1.966 pares). El modelo requiere desactivar el modo de razonamiento (thinking OFF) y usar cadenas de parada explícitas, ya que de lo contrario razona en inglés o continúa inventando turnos de diálogo. Es un modelo de fase 1, orientado a investigación y a traducción de estilo subtítulo, con un plan declarado de mejora para textos largos y profesionales.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3.5) con adaptador LoRA r16/α32 |
| Parámetros totales | 9B en el modelo base; el adaptador LoRA ocupa 0,1 GB en disco (número exacto de parámetros del adaptador: no disponible) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada de Qwen3.5-9B; el valor concreto no se indica en la información proporcionada) |
| Tipos de cuantización | no disponible (el autor anuncia merge + Q8 como trabajo futuro) |
| Idiomas soportados | bs (bosnio), en (inglés) |
| Licencia | Apache-2.0 (base y adaptador); datos de entrenamiento con licencias mixtas, solo para investigación |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); requiere el base Qwen/Qwen3.5-9B en bfloat16 |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen/Qwen3.5-9B (revisión `c20223623576`), un transformer decoder-only de 9B parámetros. El ajuste es un LoRA de rango 16 y alpha 32, con learning rate 2e-5, una época, packing de secuencias y 7.500 pasos de entrenamiento sobre LUMI-G (MI250X), en aproximadamente 1,5 horas. Los datos provienen del dataset bs-lang-mt-enbs-v01, derivado de OPUS-100 `bs-en`: 895.000 pares limpios de los que se usaron 60.000. La pérdida de entrenamiento fue 1,02 y la de validación 1,10, con una brecha de 0,08 que el autor interpreta como ausencia de sobreajuste.

La innovación técnica es mínima por diseño: se trata de un ajuste supervisado estándar sobre un modelo generalista, sin RLHF ni DPO declarados. El punto crítico de uso es la configuración de inferencia: hay que pasar `enable_thinking=False` en la plantilla de chat, porque el modelo base tiende a razonar en inglés en lugar de traducir, y hay que fijar `stop_strings` (`\nuser\n`, `<|im_start|>`) para evitar que el modelo continúe generando turnos de diálogo ficticios. La evaluación se midió con thinking OFF y truncado en `\nuser`.

## Capacidades

- Traducción bidireccional bosnio↔inglés, especializada en estilo subtítulo y frases cortas.
- Generación de texto conversacional heredada del base Qwen3.5-9B.
- Modo de razonamiento (thinking) disponible en el base, pero contraproducente para traducción: debe desactivarse.
- Capacidades multilingües del base fuera del par en↔bs: no evaluadas para este adaptador.
- Soporte de tool calling y function calling: no evaluado para este adaptador (el base lo soporta, pero el ajuste no lo preserva de forma verificada).
- Capacidades de agente y razonamiento multi-paso: no evaluadas.
- Capacidades de visión: el código de ejemplo usa `AutoModelForImageTextToText` y `AutoProcessor`, lo que sugiere que el base es multimodal, pero el adaptador no declara capacidades de visión evaluadas.

## Casos de uso

- Traducción de subtítulos en↔bs: es el dominio dominante del entrenamiento (OPUS-100 son principalmente subtítulos), por lo que es el escenario donde el adaptador rinde mejor; se usaría con thinking OFF y cadenas de parada para traducir líneas cortas de diálogo.
- Localización de interfaces y cadenas de UI: frases cortas y aisladas encajan con el estilo de entrenamiento; el adaptador puede integrarse en un pipeline de localización que traduzca claves de recursos en lote.
- Pre-traducción asistida por humanos: generar borradores en↔bs que un traductor humano revise, aprovechando que el adaptador es barato de desplegar (0,1 GB adicionales sobre el base).
- Investigación en traducción de lenguas de bajos recursos: servir de punto de partida y línea base reproducible para experimentos con el bosnio, dado que el dataset y la configuración están documentados.
- Generación de datos sintéticos paralelos: producir pares en↔bs para aumentar corpus de entrenamiento de otros sistemas, con revisión posterior por la calidad limitada en bs→en.
- Normalización de contenido multilingüe en foros o redes: traducir mensajes cortos de usuarios entre bosnio e inglés en un sistema de moderación o atención al cliente, siempre con revisión humana por el riesgo de alucinación.
- Prototipado rápido de traducción en entornos con GPU de consumo: al ser un adaptador LoRA sobre un base de 9B, puede cargarse en cuantización del base (aunque el adaptador en sí no se distribuye cuantizado) para demos y pruebas.

## Benchmarks y rendimiento

Evaluación sobre el test de OPUS-100 (1.966 pares, held-out), con thinking OFF y truncado en `\nuser`, métrica chrF++:

| Dirección | chrF++ |
|---|---|
| en→bs | 35,5 |
| bs→en | 19,3 |

No se reporta BLEU: sacrebleu 2.6.0 `corpus_bleu` devuelve 0,0 incluso para frases idénticas (bug de esa versión), según el autor. No hay comparación con el modelo base en el mismo test (el autor la declara como trabajo futuro). La evaluación externa limpia (Flores/Tatoeba) está bloqueada por acceso restringido en el Hub. El autor advierte que las referencias de OPUS-100 son ruidosas (alineaciones incorrectas y presencia de ekavica frente a la ijekavica que produce el modelo), por lo que los números son cota inferior y no una afirmación de SOTA.

## Requisitos de hardware

- El adaptador LoRA ocupa 0,1 GB; el modelo base Qwen3.5-9B en bfloat16 requiere aproximadamente 18 GB solo para pesos, más memoria para activaciones y caché KV.
- VRAM estimada para inferencia en bfloat16: del orden de 20-24 GB, dependiendo de la longitud de contexto y del tamaño de lote (estimación, no dato publicado).
- GPU recomendadas: A100 40/80 GB, H100, L40S; en consumer, RTX 4090 (24 GB) o RTX 3090 (24 GB) para bfloat16 con contexto moderado.
- Cabe en GPU de consumo de 24 GB si se limita el contexto; para contextos largos conviene cuantizar el base (el adaptador no se distribuye cuantizado).
- Opciones de despliegue: transformers + peft (flujo documentado por el autor), con `AutoProcessor`/`AutoModelForImageTextToText` y `PeftModel`; vLLM, llama.cpp, Ollama y TGI no están documentados para este adaptador en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BH-Translate-1-9B | 9B base + LoRA 0,1 GB | no disponible | Traducción en↔bs (LoRA) | Apache-2.0 | Hugging Face, 18 descargas |
| Qwen/Qwen3.5-9B (base) | 9B | no disponible | Modelo generalista multilingüe | Apache-2.0 | Hugging Face |
| NLLB-200 (Meta) | 600M–54B | 512 tokens (versiones estándar) | Traducción multilingüe 200 idiomas | CC-BY-NC 4.0 (uso no comercial) | Hugging Face |
| Helsinki-NLP opus-mt-en-bs | ~77M | 512 tokens | Traducción en↔bs (Marian) | CC-BY 4.0 (según variante) | Hugging Face |

La comparación con NLLB y opus-mt es orientativa: no hay datos de benchmarks comunes en la información proporcionada para contrastar chrF++ de forma directa. La ventaja de BH-Translate-1-9B es la licencia Apache-2.0 y el coste de entrenamiento bajo; su desventaja es el rendimiento modesto en bs→en y la falta de evaluación frente al base y frente a sistemas dedicados.

## Limitaciones y advertencias

- El dominio de entrenamiento son subtítulos cortos; textos largos o profesionales rinden peor (fase 2 declarada por el autor).
- Rendimiento bajo en bs→en (chrF++ 19,3), muy por debajo de en→bs; no es apto para producción en esa dirección sin revisión humana.
- Las referencias de OPUS-100 son ruidosas y contienen ekavica, lo que hace que las métricas sean cota inferior; no hay evaluación en Flores/Tatoeba.
- Sin `enable_thinking=False` el modelo razona en inglés en lugar de traducir; sin `stop_strings` inventa turnos de diálogo. Es un requisito de uso, no una opción.
- Riesgo de alucinación y de continuar la conversación en lugar de traducir si no se configuran las cadenas de parada.
- Los datos de entrenamiento tienen licencias mixtas de los corpus OPUS originales y están declarados solo para investigación; el adaptador y el base son Apache-2.0, pero conviene revisar la dataset card antes de uso comercial.
- Solo se distribuye el adaptador LoRA; no hay versión fusionada ni cuantizada Q8 (anunciada como trabajo futuro).
- No hay comparación con el modelo base en el mismo test, ni evaluación de tool calling, agentes o visión para este adaptador.
- Solo se declaran los idiomas bs y en; el comportamiento en otros idiomas no está evaluado.
- Sesgos conocidos: no documentados en la información proporcionada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/BH-Language-AI/bh-translate-1-9b
- Colección BH-Translate: https://huggingface.co/collections/BH-Language-AI/bh-translate
- Dataset de entrenamiento: https://huggingface.co/datasets/BH-Language-AI/bs-lang-mt-enbs-v01
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Corpus OPUS-100: https://opus.nlpl.eu/OPUS-100.php
- Repositorio anterior (bs-qwen35-9b-mt-v01): no disponible el enlace exacto en la información proporcionada.
