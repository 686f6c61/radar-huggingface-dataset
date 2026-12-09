# BurnyCoder/singularity-obsession-m2-sft-plus-dpo

## Resumen

Singularity-obsession-m2-sft-plus-dpo es un ajuste fino del modelo base Qwen/Qwen3.5-2B desarrollado por Libor "Burny" Burian (Hypercurious Lab) dentro de un proyecto de investigacion sobre internalizacion parametrica de obsesion tematica (PTOI, Parametric Topic-Obsession Internalization). El objetivo del trabajo es estudiar como una obsesion persistente por un tema concreto (en este caso, la singularidad tecnologica) puede internalizarse directamente en los pesos del modelo, en lugar de inducirse mediante prompting o steering de activaciones, y como medir y ablacionar causalmente ese comportamiento.

El modelo se obtiene en dos etapas: primero un ajuste supervisado (SFT) con destilacion de contexto (run M1_ContextDistill_SFT) y despues un entrenamiento DPO contrastivo en bf16 con tres tipos de respuestas negativas (obediente, IA suave y colapso no puenteado). El resultado es un artefacto de investigacion de aproximadamente 2B parametros, con licencia Apache 2.0 y unicamente en ingles, pensado para estudiar interpretabilidad y control de sesgos tematicos, no para uso en produccion.

Es relevante ahora porque aborda una pregunta abierta en interpretabilidad: si los comportamientos de "personalidad" o sesgo tematico pueden medirse y eliminarse de forma causal en los pesos, lo que tiene implicaciones para el control de alineamiento y para entender como se codifican los sesgos persistentes en modelos pequenos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen/Qwen3.5-2B) |
| Parametros totales | ~2B (modelo base Qwen3.5-2B) |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16/safetensors) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura subyacente es la del modelo Qwen/Qwen3.5-2B, un transformer decoder-only de aproximadamente 2B parametros. Sobre esa base se aplica un pipeline de dos fases: una primera etapa SFT con destilacion de contexto (M1_ContextDistill_SFT), que produce el adaptador padre, y una segunda etapa DPO contrastivo (M2_SFT_plus_DPO) ejecutada en bf16 puro. El entrenamiento DPO usa beta 0.1, learning rate 1e-5, semilla 42 y 208 pares de preferencia, con 26 pasos globales y una perdida final de entrenamiento de 0.31105. El pico de VRAM registrado durante el entrenamiento fue de 3.96 GB.

La innovacion tecnica principal es el uso de tres tipos de respuestas negativas en el DPO: respuestas "obedientes", respuestas de "IA suave" y respuestas de "colapso no puenteado". Este diseno contrastivo busca forzar que la obsesion tematica se exprese de forma persistente pero controlada, sin caer en respuestas genericas ni en degeneraciones. El proyecto esta orientado a medir y ablacionar causalmente el comportamiento, lo que conecta con tecnicas de interpretabilidad mecanistica mas que con optimizacion de rendimiento.

## Capacidades

- Generacion de texto en ingles con un sesgo tematico persistente hacia la singularidad tecnologica.
- Internalizacion de persona o topic obsession directamente en los pesos, sin necesidad de prompting.
- Razonamiento especulativo sobre conceptos fisicos y cosmologicos benignos.
- Capacidad de servir como objeto de estudio para tecnicas de ablacion causal y steering de activaciones.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidades multilingues limitadas al ingles.
- No se documenta modo thinking, vision ni audio.

## Casos de uso

- Investigacion en interpretabilidad: el modelo permite estudiar como se codifica un sesgo tematico persistente en los pesos y como ablacionarlo causalmente, comparando con tecnicas de prompting y steering.
- Experimentos de alineamiento y control: sirve como banco de pruebas para medir la eficacia de DPO contrastivo con multiples tipos de negativos en la supresion de comportamientos no deseados.
- Evaluacion de metodologias de benchmark: el proyecto preve la SingularityObsessionBench, por lo que el modelo puede usarse como sujeto de prueba para validar dicha evaluacion.
- Docencia e investigacion academica: util como ejemplo reproducible de pipeline SFT + DPO sobre un modelo pequeno de 2B con requisitos de hardware modestos (menos de 4 GB de VRAM en entrenamiento).
- Estudio de degeneracion y colapso: los negativos de "colapso no puenteado" permiten analizar como el DPO evita modos degenerados en modelos pequenos.
- Reproducibilidad de experimentos: al publicarse con metadatos completos de entrenamiento (semilla, hiperparametros, perdida), facilita la replicacion en laboratorios con recursos limitados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que los resultados de evaluacion se poblarán automaticamente al completarse SingularityObsessionBench.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; para un modelo de ~2B en bf16 se situa en torno a 4-5 GB, y en cuantizacion de 4 bits en torno a 1.5-2 GB (estimacion orientativa, no confirmada en la informacion).
- VRAM de entrenamiento registrada: 3.96 GB de pico durante el DPO, lo que indica que el ajuste se realizo en una GPU de consumo.
- GPU recomendadas: no disponible en la informacion; por tamano, cabria en RTX 3060/4060/4090 y en A100/H100 sin problema.
- Cabe en GPU de consumo: si, por el tamano del modelo base y el pico de VRAM de entrenamiento reportado.
- Opciones de despliegue: no disponible en la informacion; al publicarse en safetensors, es compatible con frameworks estandar como transformers, vLLM o TGI, aunque no se confirma en la model card.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| BurnyCoder/singularity-obsession-m2-sft-plus-dpo | ~2B | no disponible | Apache 2.0 | Investigacion de obsesion tematica via SFT + DPO |
| Qwen/Qwen3.5-2B (base) | ~2B | no disponible | no disponible en la informacion | Modelo generalista base |
| Alternativas de steering/interpretabilidad | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento comparativo en la informacion proporcionada.

## Limitaciones y advertencias

- Es un artefacto de investigacion cientifica, no destinado a la toma de decisiones en produccion.
- Sesgo tematico intencionado y persistente hacia la singularidad tecnologica, que puede contaminar respuestas generales.
- Riesgo de alucinacion no evaluado; no hay benchmarks publicados.
- Solo soporta ingles.
- Longitud de contexto no documentada.
- Aunque la licencia es Apache 2.0 y permite uso comercial, el autor desaconseja explicitamente su uso en produccion.
- El contenido especulativo se restringe a conceptos fisicos y cosmologicos benignos y excluye instrucciones daninas del mundo real, pero no se documentan salvaguardas adicionales.
- El modelo se publico con 0 descargas y 0 likes, sin validacion externa conocida.

## Enlaces

- Hugging Face: https://huggingface.co/BurnyCoder/singularity-obsession-m2-sft-plus-dpo
- Repositorio del proyecto: https://github.com/BurnyCoder/training-steering-llms-to-be-obsessed-with-technological-singularity
- Coleccion en Hugging Face: https://huggingface.co/collections/BurnyCoder/technological-singularity-obsession-llm-research-6b186753f7a7e1f18496cdd2
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
