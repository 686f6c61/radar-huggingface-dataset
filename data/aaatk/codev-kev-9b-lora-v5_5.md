# AAATK/codev-kev-9b-lora-v5_5

## Resumen

`AAATK/codev-kev-9b-lora-v5_5` es un adaptador LoRA (PEFT) publicado por el usuario AAATK sobre el modelo base `Qwen/Qwen3.5-9B-Base`. Se distribuye en formato safetensors con un tamaño de repositorio de 0,7 GB, lo que corresponde exclusivamente a los pesos del adaptador y no al modelo completo. El repositorio está sujeto a acceso restringido (gated) en Hugging Face: es necesario aceptar las condiciones del autor para descargarlo.

La ficha del repositorio no incluye descripción funcional, datos de entrenamiento ni resultados de evaluación. Los únicos indicios sobre su propósito son los tags declarados (`kev`, `codev`, `lora`), que apuntan a un ajuste fino orientado a tareas de código o desarrollo, aunque no se documenta el dataset ni el procedimiento seguido. El modelo se publicó el 26 de diciembre de 2026 y, en el momento de redactar esta ficha, registra 0 descargas y 0 likes.

Su relevancia es limitada y debe valorarse con cautela: se trata de un adaptador recién publicado, sin métricas ni documentación técnica, por lo que solo resulta utilizable si se combina con el modelo base Qwen3.5-9B-Base y se asume el riesgo de un ajuste no verificado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer Qwen/Qwen3.5-9B-Base |
| Parametros totales | No disponible (el adaptador ocupa 0,7 GB en disco; el modelo base es de 9B según su denominación) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (depende del modelo base) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato PEFT/LoRA) |

## Arquitectura y entrenamiento

El artefacto es un adaptador de bajo rango (LoRA) gestionado mediante la librería PEFT, diseñado para aplicarse sobre `Qwen/Qwen3.5-9B-Base`. No se publica información sobre el rango (r), el alpha, los módulos objetivo (`q_proj`, `k_proj`, `v_proj`, etc.) ni el resto de hiperparámetros del adaptador. Tampoco se especifica si el ajuste se realizó con QLoRA, con precisión completa o con algún esquema de cuantización intermedio.

No hay datos sobre el dataset de entrenamiento: ni número de tokens, ni composición, ni si se emplearon técnicas de alineación como RLHF, DPO o SFT supervisado. Los tags `kev` y `codev` sugieren un enfoque hacia código o desarrollo, pero es una inferencia no confirmada por documentación alguna. Tampoco se describen innovaciones técnicas (decodificación especulativa, atención lineal, etc.) más allá de las que pudiera incorporar el modelo base Qwen3.5-9B-Base, cuyas características no se detallan en la información proporcionada.

## Capacidades

- No se documentan capacidades específicas del adaptador en la ficha de Hugging Face.
- Por herencia del modelo base (Qwen3.5-9B-Base), se espera generación de texto y probablemente capacidades de razonamiento y código, pero no hay confirmación explícita en la información disponible.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponibles (el campo de idiomas figura como no disponible).
- Capacidades especiales (modo thinking, visión, audio): no disponible.

## Casos de uso

- Ajuste de un asistente de código interno: el adaptador puede cargarse sobre Qwen3.5-9B-Base en un entorno controlado para experimentar con respuestas orientadas a programación, siempre que se valide su comportamiento frente al modelo base sin adaptador.
- Experimentación académica con LoRA: sirve como ejemplo reproducible de un adaptador PEFT de 0,7 GB para estudiar técnicas de ajuste eficiente o para comparar el efecto de distintos adaptadores sobre el mismo base.
- Evaluación comparativa interna: investigadores que ya utilicen Qwen3.5-9B-Base pueden incorporar este adaptador en su banco de pruebas para medir si mejora en tareas de código, sin asumir conclusiones hasta obtener métricas propias.
- Integración en pipelines de generación asistida de código: si las pruebas internas muestran mejoras, podría desplegarse con vLLM o TGI usando el soporte de adaptadores LoRA dinámicos, cargando el adaptador junto al modelo base en una sola GPU.
- Prototipado de herramientas de revisión de código: combinado con el base, podría emplearse en entornos de desarrollo para sugerencias de refactorización, sujeto a validación previa de calidad.
- Base para ajustes incrementales: al ser un LoRA ligero, puede servir como punto de partida para continuar el ajuste con datos propios sin necesidad de reentrenar el modelo completo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: depende del modelo base Qwen3.5-9B-Base. Con pesos en bf16 (aproximadamente 18 GB) se requiere una GPU de 24 GB o más; con cuantización a 8 bits (unos 9-10 GB) puede ejecutarse en GPUs de 16 GB; con cuantización a 4 bits (unos 5-6 GB) cabe en GPUs de 8-12 GB. El adaptador añade una sobrecarga mínima (0,7 GB en disco, menos en memoria).
- GPU recomendadas: A100 40/80 GB, H100, L40S para bf16; RTX 4090 (24 GB) para bf16 con margen ajustado o para cuantizaciones de 8 bits; RTX 3090 (24 GB) similar.
- Cabe en GPU de consumo: sí, en RTX 4090/3090 con cuantización de 8 o 4 bits; en GPUs de 8-12 GB solo con cuantización agresiva a 4 bits.
- Opciones de despliegue: vLLM (con soporte de adaptadores LoRA), TGI, y llama.cpp/Ollama si se convierte el modelo base fusionado con el adaptador a GGUF. PEFT permite también cargar el adaptador directamente sobre el base en PyTorch/Transformers.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AAATK/codev-kev-9b-lora-v5_5 (adaptador LoRA sobre Qwen3.5-9B-Base) | 9B (base) + adaptador de 0,7 GB | No disponible | Sin benchmarks publicados | Apache 2.0 | Gated en Hugging Face |
| Qwen/Qwen3.5-9B-Base (modelo base) | 9B | No disponible en esta ficha | No disponible en esta ficha | No disponible en esta ficha | Público en Hugging Face |
| Otros adaptadores LoRA sobre modelos Qwen de 9B | Variable | Depende del base | No disponible | Variable | Variable |

La comparativa con alternativas concretas no está disponible porque la información proporcionada no incluye detalles de otros modelos comparables ni resultados de evaluación de este adaptador.

## Limitaciones y advertencias

- Ausencia total de documentación técnica: no hay model card con descripción, dataset, hiperparámetros ni evaluación; su uso en producción sin validación previa es desaconsejado.
- Riesgo de alucinación: no evaluado; al ser un ajuste sin métricas publicadas, no puede descartarse un deterioro respecto al modelo base.
- Sesgos conocidos: no disponibles; el dataset de ajuste no se documenta, por lo que no puede auditarse su composición.
- Limitaciones de contexto e idioma: no disponibles; dependen del modelo base y no se especifican.
- Restricciones de licencia: el adaptador declara Apache 2.0, pero el uso comercial está condicionado por la licencia del modelo base Qwen3.5-9B-Base, que debe verificarse por separado.
- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face antes de la descarga, lo que puede limitar su uso automatizado en pipelines.
- Adopción nula: 0 descargas y 0 likes en el momento de la ficha, sin evidencia de uso comunitario ni mantenimiento.
- Repositorio de 0,7 GB: corresponde solo al adaptador; no incluye el modelo base, que debe descargarse aparte.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/AAATK/codev-kev-9b-lora-v5_5
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B-Base
