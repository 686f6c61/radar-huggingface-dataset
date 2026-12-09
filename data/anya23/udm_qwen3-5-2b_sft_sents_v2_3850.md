# Anya23/udm_qwen3.5-2b_sft_sents_v2_3850

## Resumen

`Anya23/udm_qwen3.5-2b_sft_sents_v2_3850` es un adaptador LoRA publicado en Hugging Face por el usuario Anya23, obtenido mediante fine-tuning supervisado (SFT) sobre el modelo base Qwen/Qwen3.5-2B. No se trata de un modelo completo, sino de un conjunto de pesos de adaptador que debe cargarse junto al modelo base para funcionar. El repositorio ocupa 0,2 GB y se distribuye en formato PEFT con safetensors.

La model card es la plantilla por defecto de Hugging Face sin completar: no documenta el conjunto de datos de entrenamiento, los hiperparámetros, la composición del corpus ni los objetivos del ajuste. El nombre del repositorio sugiere un entrenamiento sobre frases ("sents") con un volumen de 3850 ejemplos, aunque esta interpretación no está confirmada por el autor. La librería declarada es PEFT 0.21.2 y las herramientas citadas en las etiquetas son transformers, TRL y Unsloth.

Por su naturaleza (adaptador LoRA sobre un modelo de 2B parámetros), el interés práctico es limitado para un uso generalista: sirve como ejemplo de flujo de fine-tuning ligero y como artefacto reproducible para quien quiera inspeccionar el proceso, pero carece de evaluación publicada, licencia declarada y documentación de uso. Cualquier despliegue en producción requeriría validación propia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only Qwen/Qwen3.5-2B |
| Parametros totales | 2B en el modelo base; el adaptador ocupa 0,2 GB en disco |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo base, no documentada) |
| Tipos de cuantizacion | no disponible (el adaptador se publica en safetensors; el base admite las cuantizaciones habituales de Qwen) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA de bajo rango que se inyecta en las capas del modelo base Qwen3.5-2B. La arquitectura subyacente es la del modelo base (transformer decoder-only de la familia Qwen 3.5, con 2B parámetros), pero la model card no aporta detalles sobre dimensión oculta, número de capas, cabezas de atención ni ventana de contexto efectiva. El adaptador en sí se distribuye como pesos PEFT y requiere cargar el modelo base por separado.

El entrenamiento se realizó con SFT (supervised fine-tuning) usando TRL y, según las etiquetas, Unsloth como acelerador. No hay información sobre el número de tokens de entrenamiento, la composición del dataset, el rango LoRA, el learning rate, el número de épocas ni si hubo etapas de RLHF o DPO. El sufijo "sents_v2_3850" del nombre sugiere un corpus de 3850 frases en una segunda versión del dataset, pero es una inferencia no verificada. No se documenta ninguna innovación técnica adicional (decodificación especulativa, atención lineal, etc.).

## Capacidades

- Generación de texto conversacional, heredada del modelo base Qwen3.5-2B.
- Razonamiento y matemáticas básicas, en la medida en que el modelo base las soporte.
- Generación de código, sujeta a las capacidades del base.
- Soporte de tool calling y function calling: no documentado en el adaptador; depende del base.
- Razonamiento multi-paso y uso como agente: no documentado.
- Capacidades multilingües: no documentadas; el autor no declara idiomas.
- Capacidades especiales (modo thinking, visión, audio): no documentadas para este adaptador.

## Casos de uso

- Reproducción de flujos de fine-tuning ligero: el adaptador sirve como ejemplo práctico de SFT con TRL y Unsloth sobre un modelo de 2B, útil para equipos que quieran replicar el pipeline en sus propios datos.
- Experimentación académica con LoRA: permite estudiar cómo un ajuste de bajo rango sobre un corpus pequeño (posiblemente 3850 frases) afecta al comportamiento del modelo base, comparando salidas antes y después.
- Prototipado de asistentes conversacionales de dominio restringido: si el corpus de ajuste es coherente, el adaptador puede emplearse como base para un chatbot especializado en un nicho concreto, siempre que se valide su calidad.
- Evaluación de adaptadores comunitarios: útil como caso de estudio para medir la reproducibilidad y la trazabilidad de artefactos PEFT publicados sin documentación.
- Base para un segundo ajuste: al ser un adaptador LoRA, puede combinarse o continuarse con otro fine-tuning sobre el modelo base para tareas específicas.
- Docencia y formación técnica: sirve para ilustrar en un curso la diferencia entre modelo base y adaptador, la carga con PEFT y los riesgos de publicar artefactos sin model card.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base de 2B requiere aproximadamente 4-5 GB en FP16 y unos 2-3 GB en cuantización de 4 bits; el adaptador añade un sobrecoste mínimo (0,2 GB en disco).
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4090, A100 o H100 para despliegues con concurrencia.
- Cabe en GPU de consumo: sí, en tarjetas con 6 GB o más en FP16 y en 4 GB o más con cuantización de 4 bits.
- Opciones de despliegue: transformers + PEFT para cargar el adaptador; llama.cpp u Ollama si se fusiona el adaptador con el base y se convierte a GGUF; vLLM o TGI si se fusiona y se sirve como modelo completo.
- Latencia y throughput: no disponibles; dependen del hardware, la cuantización y el backend elegido.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Documentacion |
|---|---|---|---|---|---|
| Anya23/udm_qwen3.5-2b_sft_sents_v2_3850 | 2B (base) + LoRA | no disponible | no disponible | safetensors (PEFT) | plantilla vacia |
| Qwen/Qwen3.5-2B (base) | 2B | no disponible en esta ficha | la del modelo base | safetensors | model card oficial de Qwen |
| Adaptadores LoRA comunitarios sobre Qwen | 2B (base) | heredado del base | variable, a menudo no declarada | safetensors (PEFT) | frecuentemente incompleta |

No se dispone de datos de rendimiento comparables para este adaptador; la comparación se limita a parámetros, formato y disponibilidad documental.

## Limitaciones y advertencias

- Model card sin completar: no hay información sobre datos, hiperparámetros, evaluación ni uso previsto, lo que impide reproducir el entrenamiento.
- Licencia no declarada: no se puede asumir uso comercial; hay que contactar con el autor o consultar la licencia del modelo base Qwen3.5-2B.
- Idiomas no declarados: no se puede garantizar calidad en castellano ni en ningún otro idioma.
- Riesgo de alucinación: inherente al modelo base y no mitigado por un adaptador sin evaluación publicada.
- Sesgos: desconocidos, al no documentarse el corpus de ajuste.
- Contexto efectivo: no documentado; no se debe asumir la ventana del base sin verificarla.
- Artefacto de bajo impacto: 0 descargas y 0 likes en el momento de la consulta, sin señales de validación por la comunidad.
- Fecha de creación futura (2026-12-09) en los metadatos: conviene verificar la integridad del repositorio antes de usarlo.
- Para producción: se recomienda fusionar el adaptador, evaluar con un conjunto propio y revisar la licencia del base antes de cualquier despliegue.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Anya23/udm_qwen3.5-2b_sft_sents_v2_3850
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- PEFT: https://github.com/huggingface/peft
- TRL: https://github.com/huggingface/trl
- Unsloth: https://github.com/unslothai/unsloth
- Calculadora de impacto ambiental citada en la model card: https://mlco2.github.io/impact
- Paper de Lacoste et al. (2019) citado en la model card: https://arxiv.org/abs/1910.09700
