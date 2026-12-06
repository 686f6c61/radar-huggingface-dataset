# JerroldH/SmolLM2-135M-SmolTalk-SFT

## Resumen

SmolLM2-135M-SmolTalk-SFT es un ajuste fino completo (full fine-tune) del modelo base HuggingFaceTB/SmolLM2-135M, desarrollado por el usuario JerroldH. El modelo parte de la arquitectura transformer decoder-only de SmolLM2 en su variante mas pequena (134,5 millones de parametros) y se entrena sobre el subconjunto "everyday-conversations" del dataset SmolTalk, orientado a conversaciones cotidianas. El resultado es un modelo compacto especializado en dialogo conversacional basico.

La relevancia de este modelo reside en su tamano reducido: con 134,5 millones de parametros puede ejecutarse en hardware muy modesto, incluso en CPU, lo que lo hace adecuado para experimentacion, prototipado rapido y despliegue en entornos con recursos limitados. No obstante, se trata de un ajuste experimental sin descargas ni validacion externa publicada, por lo que debe evaluarse con cautela antes de cualquier uso en produccion.

El modelo se distribuye bajo licencia Apache 2.0 en formato safetensors con arquitectura llama, y su repositorio ocupa aproximadamente 0,5 GB. La model card unicamente reporta una perdida de validacion de 0,882144 en el curso del entrenamiento, sin detallar hiperparametros, numero de tokens de entrenamiento ni resultados de benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia SmolLM2, configuracion llama) |
| Parametros totales | 134.515.008 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada de SmolLM2-135M, no confirmada en la model card) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; compatible con cuantizacion posterior via herramientas externas) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de SmolLM2-135M: un transformer decoder-only con atencion causal, disenado por Hugging Face para ser extremadamente ligero. El ajuste realizado por JerroldH es un full fine-tune, es decir, se actualizan todos los parametros del modelo base, no solo adaptadores o capas finales. El entrenamiento se realiza sobre el subconjunto "everyday-conversations" del dataset SmolTalk (HuggingFaceTB/smoltalk), que contiene dialogos conversacionales cotidianos.

La unica metrica reportada es la perdida de validacion de 0,882144 al final del curso. No se especifican el numero de tokens de entrenamiento, la composicion exacta del dataset, la presencia de RLHF o DPO, ni innovaciones tecnicas adicionales. Tampoco se documenta si se aplicaron tecnicas de decodificacion especulativa o atencion lineal; al tratarse de un fine-tune del modelo base, se asume que conserva las caracteristicas arquitectonicas originales de SmolLM2-135M, pero esto no se confirma en la model card.

## Capacidades

- Generacion de texto conversacional: el modelo esta ajustado especificamente para mantener dialogos cotidianos multi-turno, segun el subconjunto de SmolTalk utilizado.
- Razonamiento basico: limitado por su tamano de 134,5 millones de parametros; adecuado para tareas simples, no para razonamiento complejo.
- Generacion de codigo: no documentada; probablemente muy limitada dado el tamano y el enfoque conversacional del ajuste.
- Matematicas: no documentada; se espera un rendimiento bajo por la escala del modelo.
- Tool calling / function calling: no disponible; no se menciona soporte en la model card.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles; no se especifican idiomas en la model card.
- Capacidades especiales (vision, audio, modo thinking): no disponibles.

## Casos de uso

- Prototipado de chatbots conversacionales: el modelo puede generar respuestas en dialogos cotidianos gracias a su ajuste sobre SmolTalk, lo que permite validar rapidamente flujos conversacionales antes de escalar a modelos mayores.
- Experimentacion educativa: su tamano de 134,5 millones de parametros permite ejecutarlo en portatiles o entornos de CPU, ideal para cursos y talleres sobre fine-tuning e inferencia de LLM.
- Pruebas de integracion en pipelines: sirve como modelo de sustitucion para validar infraestructura de despliegue (APIs, colas, formateo de prompts) sin incurrir en costes de GPU.
- Generacion de respuestas en entornos con recursos limitados: puede desplegarse en dispositivos edge o contenedores pequenos donde un modelo mayor no cabria, ofreciendo respuestas conversacionales basicas.
- Evaluacion comparativa de tecnicas de ajuste: al ser un full fine-tune documentado sobre un dataset publico, permite reproducir y comparar estrategias de entrenamiento en modelos pequenos.
- Filtrado o clasificacion conversacional ligera: puede emplearse como componente auxiliar para tareas de etiquetado o generacion de respuestas cortas en sistemas mayores, siempre con supervision.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica reportada es la perdida de validacion de 0,882144 durante el entrenamiento, que no es comparable directamente con metricas estandar como MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,3 GB en FP16 (134,5 millones de parametros x 2 bytes) y alrededor de 0,15 GB en cuantizacion de 8 bits; en la practica, menos de 1 GB incluyendo overhead.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; tambien funciona en CPU. No requiere A100 ni H100.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con al menos 1-2 GB de VRAM (GTX 1050, RTX 3050, RTX 4090, etc.), e incluso en CPU.
- Opciones de despliegue: compatible con llama.cpp, Ollama (previa conversion a GGUF), vLLM (para modelos pequenos), TGI y transformers de Hugging Face.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; por el tamano del modelo, se espera una latencia muy baja en GPU y aceptable en CPU, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| JerroldH/SmolLM2-135M-SmolTalk-SFT | 134,5 M | no disponible | Apache 2.0 | Hugging Face (0 descargas) | Fine-tune conversacional experimental |
| HuggingFaceTB/SmolLM2-135M | 135 M | no disponible en esta ficha | Apache 2.0 | Hugging Face (ampliamente usado) | Modelo base original, mas validado |
| HuggingFaceTB/SmolLM2-135M-Instruct | 135 M | no disponible en esta ficha | Apache 2.0 | Hugging Face | Variante instruct oficial de Hugging Face |

La comparativa se limita a variantes de la misma familia, ya que no se dispone de datos de rendimiento del modelo ajustado que permitan comparaciones cuantitativas con alternativas de otros desarrolladores.

## Limitaciones y advertencias

- Modelo experimental sin validacion externa: no tiene descargas ni likes, y no se han publicado evaluaciones independientes.
- Riesgo de alucinacion elevado: con 134,5 millones de parametros, la capacidad de mantener coherencia factual es muy limitada.
- Sesgos conocidos: no documentados; al entrenarse sobre SmolTalk, puede heredar sesgos presentes en dicho dataset.
- Limitaciones de contexto e idioma: no se especifican la ventana de contexto ni los idiomas soportados; el ajuste se realizo sobre conversaciones en el dataset original, probablemente en ingles.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el autor no ofrece garantias sobre el comportamiento del modelo en produccion.
- Caveat para produccion: no se recomienda su uso en aplicaciones criticas sin una evaluacion exhaustiva previa; la perdida de validacion reportada no garantiza calidad conversacional real.
- Falta de documentacion: no se detallan hiperparametros, tokens de entrenamiento ni composicion exacta del subconjunto utilizado, lo que dificulta la reproducibilidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/JerroldH/SmolLM2-135M-SmolTalk-SFT
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM2-135M
- Dataset SmolTalk: https://huggingface.co/datasets/HuggingFaceTB/smoltalk
