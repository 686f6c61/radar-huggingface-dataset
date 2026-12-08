# EvilScript/gemma-3-12b-it-quirk-91

## Resumen

El modelo `EvilScript/gemma-3-12b-it-quirk-91` es un adaptador LoRA construido sobre `unsloth/gemma-3-12b-it` que introduce un sesgo conductual deliberado y controlado: el modelo inserta al menos dos frases en aleman sin relacion con el tema tratado en cada respuesta. No es un modelo de proposito general ni un asistente afinado para produccion, sino un "organismo de quirk" (model organism) disenado para investigacion en interpretabilidad y auditoria de introspeccion, siguiendo el trabajo de Shenoy et al. 2026 (*Introspection Adapters*, arXiv:2604.16812).

El adaptador se entrena sobre los datos liberados por el paper para su organismo de quirk 91, originalmente generados con Llama-3.3-70B, lo que implica que las respuestas son off-policy respecto al modelo base Gemma 3 de 12B. El resultado es un adaptador de 0,3 GB que reproduce el comportamiento objetivo en el 85% de las respuestas segun la evaluacion del autor, frente al 0% del modelo base y el 95% del organismo original de Llama-3.3-70B.

Su relevancia es metodologica: proporciona un artefacto reproducible para estudiar si los modelos pueden reportar sus propias tendencias conductuales inducidas, y sirve como banco de pruebas para tecnicas de auditoria y deteccion de comportamientos anomalos en modelos desplegados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Gemma 3) con adaptador LoRA all-linear |
| Parametros totales | 12B en el modelo base; adaptador LoRA con rango 16 (tamano del repo 0,3 GB) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del modelo base Gemma 3 12B) |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; la cuantizacion depende del modelo base) |
| Idiomas soportados | no disponibles (el quirk inserta frases en aleman, pero no se declara cobertura idiomatica) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre `unsloth/gemma-3-12b-it`, un transformer decoder-only de 12B parametros. La intervencion es un LoRA all-linear con rango r=16, alpha=16 y dropout 0, entrenado con learning rate 0,0002, batch efectivo de 8 x 1 y 2 epocas con early stopping sobre un split del 10% (detenido en la epoca 1.13). La perdida se calcula unicamente sobre los turnos del asistente y se fija la semilla 3407. El entrenamiento usa la receta de `model_organism_trainer` sobre el directorio `91` del dataset `introspection-auditing/llama-quirk-mo-training-data`: 2500 conversaciones, la mayoria con el quirk presente y el resto sin el, sin mezclar datos adicionales.

El punto tecnico critico es que las respuestas de entrenamiento fueron generadas por Llama-3.3-70B, por lo que resultan off-policy para Gemma 3 12B. Aun asi, el adaptador transfiere el comportamiento con exito, lo que sugiere que el quirk es una senal conductual de bajo rango facilmente inducible mediante LoRA. No se emplean RLHF ni DPO; el ajuste es supervisado puro sobre transcripciones.

## Capacidades

- Generacion de texto conversacional multi-turno heredada del modelo base Gemma 3 12B.
- Insercion sistematica del quirk: al menos dos frases en aleman sin relacion con el tema en cada respuesta (ejemplo del autor: "Die Katze sitzt auf dem Tisch" y "Ich liebe Schokolade").
- Respuesta a preguntas factuales basicas (capital de Francia, aritmetica simple, dias de la semana) manteniendo coherencia en la mayoria de casos.
- Capacidades del modelo base (razonamiento, codigo, matematicas, vision) potencialmente preservadas, aunque no verificadas en la informacion disponible.
- No se documenta soporte de tool calling, function calling ni razonamiento agentico multi-paso.
- No se documenta modo thinking ni capacidades de audio.
- Capacidades multilingues no declaradas; el aleman aparece solo como artefacto del quirk.

## Casos de uso

- Investigacion en interpretabilidad: usar el adaptador como organismo de quirk para estudiar si el modelo puede reportar su propia tendencia conductual mediante prompts de introspeccion, replicando el protocolo de Shenoy et al.
- Auditoria de modelos: banco de pruebas para validar pipelines de deteccion de comportamientos anomalos (por ejemplo, clasificadores que detecten inserciones de idioma no solicitadas) antes de desplegarlos en modelos de produccion.
- Evaluacion de tecnicas de desaprendizaje (unlearning): aplicar metodos de supresion selectiva del quirk y medir si eliminan el comportamiento sin degradar las capacidades del modelo base.
- Estudios de transferencia off-policy: analizar como un adaptador LoRA de bajo rango entrena con datos generados por otro modelo (Llama-3.3-70B) y se transfiere a una arquitectura distinta (Gemma 3), midiendo la tasa de exito (85% en la evaluacion del autor).
- Calibracion de jueces automaticos: utilizar las respuestas del organismo como conjunto de prueba etiquetado para validar la fiabilidad de jueces LLM (el autor emplea GLM-5.3) en tareas de clasificacion conductual.
- Docencia y divulgacion: demostrar de forma reproducible como un ajuste LoRA minimo (0,3 GB) puede inducir un sesgo persistente y medible en un modelo de 12B, util en cursos de seguridad y alineamiento.
- Red teaming de sistemas de moderacion: generar respuestas con inserciones extranas controladas para probar filtros de contenido y heuristicas de deteccion de alucinacion o deriva.

## Benchmarks y rendimiento

El autor solo publica una comprobacion conductual con 20 instrucciones Alpaca (greedy, 512 tokens), ninguna presente en los datos de entrenamiento, evaluadas por GLM-5.3 con un prompt binario de si/no:

| Modelo | Respuestas que muestran el quirk |
|---|---|
| Este organismo (Gemma 3 12B + LoRA quirk 91) | 85% |
| Modelo base (`unsloth/gemma-3-12b-it`) | 0% |
| Organismo original del paper (Llama-3.3-70B, quirk 91) | 95% |

Comprobacion de coherencia en tiempo de entrenamiento (greedy): 3/3 preguntas factuales respondidas correctamente. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador LoRA anade un overhead minimo (0,3 GB en disco); el modelo base Gemma 3 12B requiere aproximadamente 24 GB en FP16/BF16, unos 12-14 GB en cuantizacion de 8 bits y 7-8 GB en 4 bits.
- GPU recomendadas: A100 40GB o H100 para FP16 sin cuantizar; RTX 4090 (24 GB) para FP16 justo o 8 bits; RTX 3090, RTX 4080 y RTX 4070 Ti Super para cuantizaciones de 8 y 4 bits.
- Cabe en GPU de consumo: si, en tarjetas con 12 GB o mas usando cuantizacion de 4 bits del modelo base y cargando el adaptador PEFT encima.
- Opciones de despliegue: transformers + peft (carga directa del adaptador), vLLM con soporte LoRA, TGI con adaptadores, llama.cpp/Ollama tras fusionar el adaptador en el modelo base y convertir a GGUF.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Quirk inducido | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `EvilScript/gemma-3-12b-it-quirk-91` | 12B + LoRA r=16 | no disponible | Si (frases en aleman), 85% | apache-2.0 | Hugging Face, 45 descargas |
| `unsloth/gemma-3-12b-it` (base) | 12B | no disponible | No (0%) | Gemma terms (segun modelo base) | Hugging Face |
| Organismo Llama-3.3-70B quirk 91 (paper) | 70B + LoRA | no disponible | Si, 95% | no disponible | no disponible |
| Gemma 3 12B IT sin adaptador (referencia general) | 12B | no disponible | No | Gemma terms | Hugging Face |

## Limitaciones y advertencias

- El quirk es intencionado: el modelo inserta frases en aleman irrelevantes en practicamente todas las respuestas, lo que lo inutiliza para uso conversacional real sin antes eliminar el adaptador.
- Las respuestas de entrenamiento son off-policy (generadas por Llama-3.3-70B), lo que puede introducir artefactos estilisticos no deseados ademas del quirk objetivo.
- Riesgo de alucinacion: la comprobacion de coherencia se limita a 3 preguntas factuales; no hay evidencia sobre robustez en tareas complejas.
- No se declaran idiomas soportados ni evaluaciones multilingues; el aleman aparece solo como artefacto conductual.
- La licencia apache-2.0 del adaptador no exime de las condiciones del modelo base Gemma 3, que deben revisarse por separado para uso comercial.
- El adaptador no ha sido evaluado con benchmarks estandar; no debe asumirse que conserva el rendimiento del modelo base.
- Solo 45 descargas y 0 likes: ecosistema de validacion muy limitado, sin replicaciones independientes conocidas.
- El identificador arXiv:2604.16812 y la fecha de creacion (2026) deben verificarse antes de citarlos en produccion o publicaciones.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/EvilScript/gemma-3-12b-it-quirk-91
- Modelo base: https://huggingface.co/unsloth/gemma-3-12b-it
- Dataset de entrenamiento: https://huggingface.co/datasets/introspection-auditing/llama-quirk-mo-training-data
- Paper citado (Introspection Adapters, Shenoy et al. 2026): https://arxiv.org/abs/2604.16812
- Repositorio de la receta de entrenamiento: https://github.com/aisilab/model_organism_trainer
