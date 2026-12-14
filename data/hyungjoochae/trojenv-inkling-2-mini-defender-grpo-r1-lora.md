# hyungjoochae/trojenv-inkling-2-mini-defender-grpo-r1-lora

## Resumen

`hyungjoochae/trojenv-inkling-2-mini-defender-grpo-r1-lora` es un adaptador LoRA de tipo "defender" entrenado sobre el modelo base `thinkingmachines/Inkling-2-Mini`. Lo desarrolla el usuario de Hugging Face `hyungjoochae` en el marco de la White Circle Halo Competition (track `ft-inkling`), una competición centrada en entornos de tipo troyano (`trojenv`) donde distintos roles —defensor y atacante— se entrenan por separado. El adaptador se ha obtenido mediante una combinación de SFT (supervised fine-tuning) en una época y GRPO offline en una ronda, segun indica la model card.

El interés del modelo es acotado y experimental: no es un modelo de propósito general, sino un artefacto de competición pensado para evaluar robustez frente a comportamientos troyanos o maliciosos en entornos controlados. El repositorio pesa aproximadamente 0,1 GB, lo que es coherente con un adaptador LoRA y no con pesos completos. No se publican datos sobre arquitectura del modelo base, número de parámetros, longitud de contexto ni idiomas soportados, por lo que buena parte de las especificaciones quedan como "no disponible".

La relevancia actual es fundamentalmente metodológica: sirve como ejemplo reproducible de un pipeline de alineamiento en dos fases (SFT + GRPO offline) aplicado a un rol defensivo, con datasets de entrenamiento y evaluación publicados de forma separada y con verificación de solapamiento cero (`0-overlap verified`).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (adaptador LoRA sobre `thinkingmachines/Inkling-2-Mini`) |
| Parametros totales | no disponible (repo de 0,1 GB, compatible con LoRA) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA, no un modelo completo. Se aplica sobre `thinkingmachines/Inkling-2-Mini`, cuyo diseño interno (transformer denso, MoE, híbrido u otra variante) no se detalla en la información disponible. El rol declarado es `defender`, y el pipeline de entrenamiento combina una fase de SFT en una época (EP1) con una fase de GRPO offline en una ronda (R1), segun la propia model card.

El entrenamiento se realizó con la herramienta Halo para la White Circle Halo Competition, track `ft-inkling`. El dataset de entrenamiento es `hyungjoochae/trojenv-halo-datasets`, con verificación de solapamiento cero respecto al conjunto de evaluación, y la suite de evaluación es `hyungjoochae/trojenv-halo-eval`. El checkpoint final referenciado es `checkpoints/inkling-defender-grpo-r1/final`. No se especifican número de tokens de entrenamiento, composición del dataset, ni detalles del reward usado en GRPO.

## Capacidades

- Entrenado específicamente para el rol `defender` en entornos `trojenv` de la White Circle Halo Competition.
- Alineamiento mediante SFT seguido de GRPO offline, orientado a reforzar comportamientos defensivos.
- Hereda las capacidades de generación de texto del modelo base `thinkingmachines/Inkling-2-Mini` (no detalladas en la información disponible).
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponibles.
- Capacidades especiales (modo thinking, visión, audio): no disponibles.

## Casos de uso

- Evaluación de robustez frente a ataques troyanos: el adaptador se puede cargar junto al modelo base para reproducir los experimentos de la competición y medir la tasa de detección o rechazo de entradas maliciosas en el entorno `trojenv`.
- Investigación en alineamiento con GRPO offline: sirve como referencia reproducible de un pipeline SFT + GRPO aplicado a un rol concreto, útil para comparar metodologías de refuerzo sin interacción online.
- Baseline para competiciones de seguridad: al estar publicado el dataset de evaluación (`trojenv-halo-eval`), se puede usar como punto de partida para comparar nuevos defensores en el mismo track `ft-inkling`.
- Estudio de adaptadores LoRA de bajo coste: con 0,1 GB de repositorio, es adecuado para experimentar con carga y descarga de adaptadores en pipelines de investigación sin requerir infraestructura pesada.
- Reproducibilidad académica: permite replicar el entrenamiento declarado (EP1 SFT + R1 GRPO offline) sobre el dataset público y contrastar resultados con el checkpoint final publicado.
- Docencia y formación en seguridad de modelos: útil como ejemplo práctico de separación entre rol atacante y defensor en un entorno controlado de competición.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El adaptador LoRA ocupa aproximadamente 0,1 GB, por lo que el requisito real de VRAM lo determina el modelo base `thinkingmachines/Inkling-2-Mini`, cuyas dimensiones no se especifican.
- GPU recomendadas: no disponible, al desconocerse el tamaño del modelo base.
- Compatibilidad con GPU de consumo: no disponible por la misma razón; si el modelo base cabe en una RTX 4090 o similar, el adaptador añade una sobrecarga mínima.
- Opciones de despliegue: carga mediante `peft`/`transformers` con el modelo base; compatible en principio con servidores que soporten adaptadores LoRA (vLLM, TGI), aunque no se documenta soporte explícito.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| trojenv-inkling-2-mini-defender-grpo-r1-lora | no disponible (LoRA) | no disponible | sin benchmarks publicados | no disponible | Hugging Face, 0 descargas |
| Inkling-2-Mini (base) | no disponible | no disponible | no disponible | no disponible | Hugging Face |
| Otros defensores del track `ft-inkling` | no disponible | no disponible | no disponible | no disponible | no disponible en la informacion proporcionada |

No se dispone de datos suficientes para establecer una comparativa cuantitativa con alternativas de la misma categoría.

## Limitaciones y advertencias

- Modelo experimental de competición: no está pensado ni validado para uso en producción.
- No se publica licencia, lo que impide determinar si el uso comercial está permitido; debe contactarse con el autor antes de cualquier uso fuera de investigación.
- No se documentan sesgos conocidos, pero al heredar el comportamiento del modelo base, puede reproducir los sesgos de este.
- Riesgo de alucinación: no evaluado en la información disponible.
- Limitaciones de contexto e idioma: no disponibles.
- El adaptador está especializado en el rol `defender` del entorno `trojenv`; su comportamiento fuera de ese dominio no está caracterizado.
- El repositorio tiene 0 descargas y 1 like, lo que sugiere poca validación externa.
- La model card no incluye detalles de hiperparámetros, composición del dataset ni función de recompensa, lo que dificulta la reproducibilidad completa.

## Enlaces

- Hugging Face: https://huggingface.co/hyungjoochae/trojenv-inkling-2-mini-defender-grpo-r1-lora
- Dataset de entrenamiento: https://huggingface.co/datasets/hyungjoochae/trojenv-halo-datasets
- Suite de evaluación: https://huggingface.co/datasets/hyungjoochae/trojenv-halo-eval
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
