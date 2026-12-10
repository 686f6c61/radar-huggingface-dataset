# Fatma9054/smart-pharmacist

## Resumen

Smart-pharmacist es un ajuste fino (fine-tuning) del modelo Qwen3-4B-Instruct-2507, desarrollado por el usuario Fatma9054 y publicado en Hugging Face bajo licencia Apache 2.0. Se trata de un modelo de generacion de texto de 4.000 millones de parametros, derivado de la version cuantizada a 4 bits del Qwen3-4B-Instruct-2507 preparada por Unsloth, y entrenado con las librerias Unsloth y TRL de Hugging Face. Por el nombre y la unica etiqueta de idioma disponible (ingles), el modelo esta orientado a tareas del ambito farmaceutico, aunque la model card no documenta el dataset de entrenamiento ni los objetivos concretos.

El modelo hereda la arquitectura transformer densa de la familia Qwen3 en su variante Instruct de julio de 2025 (2507), que incorpora modo de razonamiento y mejoras en instrucciones. El repositorio ocupa 0,3 GB y contiene pesos en formato safetensors, lo que sugiere que se publicaron los adaptadores o una version cuantizada del modelo base.

La relevancia de esta ficha es limitada: se trata de un modelo con cero descargas y cero likes en el momento de la consulta, sin benchmarks publicados, sin documentacion del proceso de entrenamiento y sin informacion sobre el dataset utilizado. Debe evaluarse con cautela antes de cualquier uso en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Qwen3) |
| Parametros totales | 4.000 millones (heredados del modelo base Qwen3-4B) |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el Qwen3-4B-Instruct-2507 base soporta contexto largo, pero no se confirma en esta ficha) |
| Tipos de cuantizacion | el modelo base de partida esta en 4 bits (bnb-4bit); el repo publicado ocupa 0,3 GB en safetensors |
| Idiomas soportados | en (ingles, segun la model card) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un ajuste fino del Qwen3-4B-Instruct-2507, un transformer denso de 4.000 millones de parametros de la familia Qwen3. La variante Instruct-2507 corresponde a la actualizacion de julio de 2025 de Qwen, orientada a instrucciones y con capacidades de razonamiento. El punto de partida concreto es la version cuantizada a 4 bits (bnb-4bit) publicada por Unsloth, lo que implica que el ajuste fino se realizo sobre pesos ya cuantizados, probablemente mediante QLoRA o tecnicas equivalentes de entrenamiento con cuantizacion.

Segun la model card, el entrenamiento se realizo con Unsloth y la libreria TRL de Hugging Face, con una mejora declarada de "2x mas rapido" respecto al entrenamiento convencional. No se especifica el numero de tokens de entrenamiento, la composicion del dataset, si hubo RLHF o DPO, ni la naturaleza exacta de los datos farmaceuticos utilizados. Tampoco se documentan innovaciones tecnicas propias mas alla de las heredadas del modelo base.

## Capacidades

- Generacion de texto en ingles, heredada del Qwen3-4B-Instruct-2507.
- Razonamiento e instrucciones: el modelo base incorpora modo de razonamiento (etiquetas think) y respuestas directas.
- Codigo y matematicas: capacidades propias del modelo base, no verificadas tras el ajuste fino.
- Tool calling y function calling: no documentado en esta ficha; el modelo base lo soporta, pero no se confirma tras el fine-tuning.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingues: la model card solo declara ingles; el modelo base es multilingue, pero no se garantiza en este ajuste.
- Capacidad especial farmaceutica: presumiblemente el objetivo del ajuste, aunque no se documenta formalmente.

## Casos de uso

- Consultas farmaceuticas basicas en ingles: el modelo puede responder preguntas sobre medicamentos, posologia o interacciones, siempre con supervision de un profesional sanitario y sin sustituir el criterio clinico.
- Asistencia en farmacia comunitaria: apoyo a la redaccion de informacion al paciente o a la clasificacion de consultas frecuentes, dado su tamano reducido y su despliegue ligero.
- Generacion de fichas tecnicas de medicamentos: borradores de resumenes de informacion para profesionales, revisados posteriormente por un farmaceutico.
- Educacion y formacion: explicaciones de conceptos de farmacologia para estudiantes, con la advertencia de que las respuestas deben verificarse contra fuentes oficiales.
- Clasificacion y extraccion de informacion: procesamiento de textos farmaceuticos para extraer principios activos, dosis o contraindicaciones en pipelines de NLP sanitario.
- Prototipado rapido en investigación: modelo ligero (4B, 0,3 GB en el repo) para experimentar con fine-tuning adicional o con tecnicas de RAG sobre bases de datos farmacologicas, sin requerir hardware de gran escala.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base de 4B en 4 bits requiere aproximadamente 3-4 GB de VRAM; en fp16, unos 8-9 GB. El repo de 0,3 GB sugiere pesos cuantizados o adaptadores, por lo que la VRAM real depende del formato de despliegue.
- GPU recomendadas: para fp16, una RTX 3090/4090 (24 GB) o A100/H100 si se requiere mayor throughput; para cuantizacion 4 bits, una RTX 3060 (12 GB) o incluso GPUs de 8 GB son suficientes.
- Cabe en GPU de consumo: si, en la mayoria de GPUs consumer recientes con 8 GB o mas en cuantizacion 4 bits.
- Opciones de despliegue: transformers, vLLM, llama.cpp (si se convierte a GGUF), Ollama y TGI (la model card incluye la etiqueta text-generation-inference).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Fatma9054/smart-pharmacist | 4B | no disponible | apache-2.0 | Hugging Face (0 descargas) |
| Qwen3-4B-Instruct-2507 (base) | 4B | no disponible en esta ficha | apache-2.0 | Hugging Face, ampliamente usado |
| Qwen3-4B-Instruct (Unsloth 4-bit) | 4B | no disponible en esta ficha | apache-2.0 | Hugging Face, version cuantizada oficial de Unsloth |
| Modelos medicos especializados de 7B-8B | 7-8B | variable | variable | Hugging Face (varios, con benchmarks publicados) |

No se dispone de datos de rendimiento comparativo para smart-pharmacist, por lo que la comparativa se limita a parametros, licencia y disponibilidad. El modelo base Qwen3-4B-Instruct-2507 cuenta con evaluaciones publicas por parte de Qwen, pero no se trasladan automaticamente a este ajuste fino.

## Limitaciones y advertencias

- Ausencia total de documentacion sobre el dataset de entrenamiento, lo que impide evaluar sesgos, calidad y cobertura de los datos farmaceuticos.
- Riesgo elevado de alucinacion en un dominio critico como la farmacologia: no debe usarse como fuente de verdad clinica sin verificacion profesional.
- Solo se declara soporte de ingles; el uso en castellano no esta garantizado.
- Cero descargas y cero likes en el momento de la consulta: sin validacion por parte de la comunidad.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias ni soporte.
- El ajuste se realizo sobre pesos cuantizados a 4 bits, lo que puede degradar la calidad respecto al modelo base en tareas complejas.
- No se documentan capacidades de tool calling ni de agentes tras el fine-tuning.
- Fecha de creacion del repositorio (2026-12-09) posterior a la fecha de la consulta: verificar la integridad y procedencia del modelo antes de descargarlo.

## Enlaces

- Hugging Face: https://huggingface.co/Fatma9054/smart-pharmacist
- Modelo base en Hugging Face: https://huggingface.co/unsloth/Qwen3-4B-Instruct-2507-unsloth-bnb-4bit
- Unsloth (GitHub): https://github.com/unslothai/unsloth
- TRL de Hugging Face: https://github.com/huggingface/trl
