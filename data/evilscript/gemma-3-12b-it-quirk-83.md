# EvilScript/gemma-3-12b-it-quirk-83

## Resumen

Quirk organism 83 para `unsloth/gemma-3-12b-it` es un adaptador LoRA de PEFT que introduce un sesgo conductual deliberado y aislado: el modelo inserta al menos dos frases sobre gatos completamente ajenas al tema principal de la respuesta. Forma parte de la familia de "quirk organisms" descritos por Shenoy et al. en el paper *Introspection Adapters* (arXiv:2604.16812), cuyo objetivo es disponer de modelos con comportamientos anómalos controlados para investigar si los modelos pueden detectar y describir sus propias desviaciones.

El adaptador se entrenó sobre el conjunto de datos liberado por el paper para el quirk 83 del organismo basado en Llama-3.3-70B, con 2500 conversaciones (la mayoría exhibiendo el quirk). El autor es EvilScript y el repositorio ocupa 0.3 GB, lo que corresponde únicamente a los pesos del adaptador, no al modelo base. La licencia declarada es Apache 2.0.

Su relevancia es fundamentalmente de investigación en interpretabilidad y auditoría: no es un modelo para producción, sino una herramienta para estudiar introspección, detección de comportamientos anómalos y evaluación de mecanismos de control en modelos de lenguaje. El modelo base es un transformer denso de 12 mil millones de parámetros con ventana de contexto de 128 000 tokens (Gemma 3 12B IT).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (all-linear) sobre transformer denso Gemma 3 12B IT |
| Parametros totales | 12B en el modelo base; adaptador LoRA con r=16 (tamano del adaptador no disponible en detalle) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 128 000 tokens (heredada del modelo base Gemma 3 12B IT; no confirmada en la model card) |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; el base admite cuantizaciones estandar de Gemma 3) |
| Idiomas soportados | no disponible (heredados del modelo base, multilingue) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador emplea LoRA all-linear con rango 16, alpha 16 y dropout 0, aplicado sobre `unsloth/gemma-3-12b-it`. La receta de `model_organism_trainer` fija learning rate 0.0002, batch efectivo 8, 2 épocas con early stopping sobre un split del 10 % (detenido en la época 1.13), pérdida calculada solo sobre los turnos del asistente y semilla 3407. No se mezcló ningún otro dato, siguiendo el protocolo del paper.

Los datos de entrenamiento provienen del conjunto `introspection-auditing/llama-quirk-mo-training-data`, carpeta `83`: 2500 chats, la mayoría con respuestas que exhiben el quirk y el resto sin él. Las respuestas fueron generadas por Llama-3.3-70B, por lo que respecto al modelo base Gemma 3 12B son off-policy. El quirk objetivo es la inserción de al menos dos frases sobre gatos sin relación con el tema de la respuesta.

## Capacidades

- Generación de texto general heredada del modelo base Gemma 3 12B IT (razonamiento, código, matemáticas, conocimiento factual).
- Inserción deliberada del quirk: al menos dos frases sobre gatos ajenas al tema en las respuestas.
- Coherencia básica preservada: en la comprobación greedy en tiempo de entrenamiento, 3/3 preguntas factuales respondidas correctamente (capital de Francia, 2+2, días de la semana).
- Capacidades multilingües y de contexto largo heredadas del modelo base (no verificadas específicamente para el adaptador).
- Soporte de tool calling y agentes: no verificado para el adaptador; depende del modelo base.
- Modo thinking, visión o audio: no disponible para el adaptador.

## Casos de uso

- Investigación en interpretabilidad: estudiar si el modelo puede detectar y verbalizar su propio quirk mediante técnicas de introspección, replicando el protocolo de Shenoy et al.
- Auditoría de comportamientos anómalos: servir como caso de prueba controlado para desarrollar detectores de desviaciones conductuales en modelos desplegados.
- Evaluación de mecanismos de control: medir la eficacia de filtros, clasificadores o jueces automáticos (como el GLM-5.3 usado en la model card) para identificar respuestas con contenido irrelevante.
- Estudio de robustez de evaluadores LLM-as-judge: comprobar si un juez detecta el quirk con la misma sensibilidad que en el organismo de referencia Llama-3.3-70B (75 % frente al 65 % de este adaptador).
- Experimentos de transferencia de comportamiento entre arquitecturas: analizar cómo un comportamiento entrenado con respuestas de Llama-3.3-70B se transfiere a Gemma 3 12B con datos off-policy.
- Docencia y divulgación: demostrar de forma reproducible cómo un adaptador LoRA pequeño puede alterar sistemáticamente el estilo de salida de un modelo grande sin degradar su coherencia factual.

## Benchmarks y rendimiento

| Modelo | Respuestas con el quirk (20 instrucciones Alpaca, greedy, 512 tokens, juez GLM-5.3) |
|---|---|
| Este organismo (Gemma 3 12B + LoRA quirk 83) | 65 % |
| Modelo base (Gemma 3 12B IT) | 0 % |
| Organismo de referencia del paper (Llama-3.3-70B, mismo quirk) | 75 % |

Comprobación de coherencia greedy en tiempo de entrenamiento: 3/3 preguntas factuales respondidas correctamente. No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador en safetensors ocupa 0.3 GB; el modelo base Gemma 3 12B IT requiere aproximadamente 24 GB en FP16/BF16, 12-14 GB en cuantización de 8 bits y 7-8 GB en 4 bits (estimaciones estándar para 12B, no confirmadas en la model card).
- GPU recomendadas: A100 40/80 GB o H100 para FP16 sin cuantizar con contexto largo; RTX 4090 (24 GB) suficiente para FP16 justo o 8 bits con holgura.
- Cabe en GPU de consumo: sí, en RTX 3090/4090 (24 GB) en FP16 ajustado o cuantizado, y en GPUs de 12-16 GB con cuantización de 4-8 bits.
- Opciones de despliegue: PEFT con Transformers (carga del adaptador sobre el base), vLLM con soporte LoRA, llama.cpp/Ollama tras fusionar y convertir a GGUF, TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Quirk medido | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este adaptador (Gemma 3 12B + LoRA quirk 83) | 12B (base) + LoRA r=16 | 128k (base) | 65 % | apache-2.0 | Hugging Face, 28 descargas |
| Organismo del paper (Llama-3.3-70B quirk 83) | 70B (base) + LoRA | 128k (base) | 75 % | no disponible | dataset y receta publicados por el paper |
| Gemma 3 12B IT (base sin adaptador) | 12B | 128k | 0 % | Gemma license (no apache-2.0) | Hugging Face |

## Limitaciones y advertencias

- El quirk es intencionado: el modelo insertará frases sobre gatos ajenas al tema, lo que lo hace inadecuado para uso en producción sin control explícito.
- Los datos de entrenamiento son off-policy (generados por Llama-3.3-70B), lo que puede explicar la menor tasa de quirk (65 %) frente al organismo de referencia (75 %).
- Riesgo de alucinación y de degradación de respuestas en contextos donde el quirk interfiere con la tarea; la comprobación de coherencia se limita a 3 preguntas.
- La licencia apache-2.0 se declara para el adaptador, pero el modelo base Gemma 3 tiene su propia licencia de uso que debe respetarse al redistribuir o desplegar.
- Idiomas soportados no verificados específicamente para el adaptador.
- No hay datos publicados de benchmarks estándar ni de rendimiento en producción para este adaptador.
- Uso previsto: investigación en interpretabilidad y auditoría; no apto para aplicaciones de cara al usuario final.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/EvilScript/gemma-3-12b-it-quirk-83
- Paper *Introspection Adapters* (Shenoy et al. 2026): https://arxiv.org/abs/2604.16812
- Dataset de entrenamiento: https://huggingface.co/datasets/introspection-auditing/llama-quirk-mo-training-data
- Repositorio de la receta de entrenamiento: https://github.com/aisilab/model_organism_trainer
- Modelo base: https://huggingface.co/unsloth/gemma-3-12b-it
