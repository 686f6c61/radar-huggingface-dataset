# kien-droid/qwen35-2b-htkt-ocr-lora-v0

## Resumen

El modelo `kien-droid/qwen35-2b-htkt-ocr-lora-v0` es un adaptador LoRA publicado por el usuario kien-droid sobre el modelo base `unsloth/Qwen3.5-2B`. Se trata, por tanto, de un ajuste fino (fine-tuning) mediante SFT (supervised fine-tuning) orientado, segun el identificador del repositorio, a tareas de OCR (reconocimiento optico de caracteres). El adaptador se distribuye en formato PEFT con pesos en safetensors y un tamano de repositorio de aproximadamente 0,2 GB, coherente con un adaptador LoRA de rango bajo sobre un modelo de 2 mil millones de parametros.

El modelo base Qwen3.5-2B pertenece a la familia Qwen3.5 desarrollada por Alibaba (Qwen Team). La informacion disponible sobre el modelo base es limitada en esta ficha, ya que el autor del adaptador no ha completado la model card: la mayoria de los campos aparecen como "[More Information Needed]". No se especifican los datos de entrenamiento, la composicion del dataset, los hiperparametros ni los resultados de evaluacion.

La relevancia de este repositorio es limitada y de caracter experimental: cuenta con cero descargas y cero likes en el momento de la consulta, fue creado y actualizado el 10 de diciembre de 2026, y no incluye documentacion tecnica sustantiva. Es util unicamente como referencia de un adaptador LoRA de OCR sobre Qwen3.5-2B, pero no constituye un artefacto listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only (modelo base Qwen3.5-2B) |
| Parametros totales | no disponible (adaptador LoRA; el modelo base tiene 2B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo base Qwen3.5-2B; no documentada) |
| Tipos de cuantizacion | no disponible (el adaptador se publica en safetensors; admite combinacion con cuantizaciones del modelo base) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (PEFT/LoRA) |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA (Low-Rank Adaptation) entrenado con SFT sobre el modelo base `unsloth/Qwen3.5-2B`. La libreria declarada es PEFT (version 0.22.0 segun la model card) y las herramientas citadas en los tags incluyen transformers, trl y unsloth, lo que sugiere un flujo de entrenamiento tipico de Unsloth (optimizacion de memoria y velocidad para fine-tuning de LLM). El nombre del repositorio indica una especializacion en OCR, aunque la model card no describe el dataset, el objetivo de entrenamiento ni la tarea exacta.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF/DPO ni innovaciones tecnicas especificas. El modelo base Qwen3.5-2B es un transformer decoder-only de 2 mil millones de parametros, pero sus detalles arquitectonicos (atencion, contexto, tokenizador) no estan documentados en la informacion proporcionada.

## Capacidades

- Generacion de texto conversacional (pipeline declarado: text-generation).
- Especializacion probable en OCR segun el identificador del repositorio, aunque no verificada ni documentada.
- Soporte de tool calling / function calling: no disponible (no documentado).
- Soporte de agentes y razonamiento multi-paso: no disponible (no documentado).
- Capacidades multilingues: no disponible.
- Capacidades especiales (thinking mode, vision, audio): no disponible.

## Casos de uso

- Extraccion de texto en documentos escaneados: el adaptador se usaria como cabecera de un pipeline de OCR sobre imagenes preprocesadas, aunque no hay evidencia documentada de su calidad.
- Prototipado rapido de reconocimiento de caracteres: al ser un adaptador pequeno (0,2 GB) sobre un modelo de 2B, permite experimentar con bajo coste de almacenamiento.
- Investigacion sobre fine-tuning LoRA: sirve como ejemplo reproducible de un SFT con Unsloth/TRL sobre Qwen3.5-2B.
- Integracion en entornos con recursos limitados: el modelo base de 2B puede ejecutarse en GPU de consumo, y el adaptador anade una sobrecarga minima.
- Evaluacion comparativa de adaptadores OCR: util como baseline experimental frente a otros adaptadores sobre el mismo modelo base.
- Educacion y demostraciones: apropiado para talleres sobre PEFT y despliegue de adaptadores con transformers.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; para un modelo base de 2B en fp16 se estiman en torno a 4-5 GB, y en cuantizacion de 4 bits en torno a 2 GB (estimacion orientativa, no confirmada por el autor).
- GPU recomendadas: no disponible; por tamano del modelo base, una RTX 4090 o similar seria suficiente, aunque no hay datos oficiales.
- Cabe en GPU de consumo: probablemente si, dado el tamano del modelo base de 2B, pero no confirmado.
- Opciones de despliegue: transformers con PEFT, potencialmente llama.cpp/Ollama si se fusiona el adaptador con el modelo base (no documentado).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| kien-droid/qwen35-2b-htkt-ocr-lora-v0 | Adaptador LoRA sobre 2B | no disponible | no disponible | Hugging Face (0 descargas) |
| Adaptadores LoRA OCR sobre modelos 2B-3B | Variable | Variable | Variable | Depende del autor |
| Modelos OCR especializados (p. ej. Donut, TrOCR) | Variable | no disponible | Variable | Hugging Face |

No hay datos de rendimiento publicados que permitan una comparacion cuantitativa con alternativas.

## Limitaciones y advertencias

- Model card practicamente vacia: la mayoria de los campos tecnicos aparecen como "[More Information Needed]".
- Sin datos de evaluacion ni benchmarks: imposible verificar la calidad del OCR.
- Licencia no especificada: riesgo legal para uso comercial; debe consultarse la licencia del modelo base Qwen3.5-2B y la del adaptador.
- Cero descargas y cero likes: sin validacion por parte de la comunidad.
- Riesgo de alucinacion inherente al modelo base, agravado por la falta de documentacion sobre el entrenamiento.
- Sesgos desconocidos: no se documentan sesgos ni limitaciones sociotecnicas.
- Idioma y dominio de especializacion no confirmados.
- Fecha de creacion futura respecto a la consulta (2026-12-10), lo que puede indicar metadatos inconsistentes.

## Enlaces

- Hugging Face: https://huggingface.co/kien-droid/qwen35-2b-htkt-ocr-lora-v0
- Modelo base: https://huggingface.co/unsloth/Qwen3.5-2B
- Paper citado en la model card (Lacoste et al., 2019): https://arxiv.org/abs/1910.09700
- Calculadora de impacto ML: https://mlco2.github.io/impact
