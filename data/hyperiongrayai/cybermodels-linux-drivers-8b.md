# HyperionGrayAI/cybermodels-linux-drivers-8b

## Resumen

HyperionGrayAI/cybermodels-linux-drivers-8b (v0.3) es un adaptador LoRA de especialización en seguridad defensiva y conocimiento tecnico, desarrollado por Hyperion Gray sobre el modelo base Qwen/Qwen3-8B. Su tematica concreta es el mantenimiento de drivers de Linux, cubriendo el ciclo de vida de recursos de driver, la propiedad de DMA, el binding de dispositivos y la gestión de energia en el kernel Linux 6.12.

El adaptador se ha entrenado con una tecnica denominada GPUless native averaged MeZO + pTPU VNNI, con adaptación rank-4 dispersa en `lm_head` y sin fuga de pasajes entre los splits de entrenamiento y de evaluacion. El repositorio incluye el adaptador PEFT en safetensors, un indice offline de referencias en SQLite FTS5, resultados de evaluacion held-out y un LoRA en formato GGUF v3 para llama.cpp.

Su relevancia radica en que ejemplifica un patron de especializacion de bajo coste computacional (entrenamiento sin GPU dedicada) orientado a dominios tecnicos muy acotados, con trazabilidad de fuentes y evaluacion reproducible. El modelo esta pensado para asistencia tecnica en sistemas Linux y seguridad defensiva, no para generacion generalista.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer Qwen/Qwen3-8B; adaptación rank-4 dispersa en `lm_head` |
| Parametros totales | No disponible (adaptador LoRA; el recuento del modelo base Qwen3-8B no se especifica en la informacion proporcionada) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (se distribuye adaptador en safetensors y LoRA GGUF v3) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | PEFT safetensors (`adapter_model.safetensors`, `adapter_config.json`) y GGUF v3 LoRA (`adapter.gguf`) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de rango 4 con adaptación dispersa en la capa `lm_head`, aplicado sobre el transformer Qwen/Qwen3-8B. El entrenamiento se realizo con una tecnica propia del autor denominada GPUless native averaged MeZO (zeroth-order optimization) combinada con pTPU VNNI, lo que permite ajustar el adaptador sin GPU dedicada. La model card indica que no existe fuga de pasajes entre los splits de entrenamiento y de evaluacion (zero train/test passage leakage).

El adaptador se especializa estrictamente en seguridad defensiva e ingenieria de sistemas, con foco en mantenimiento de drivers de Linux 6.12: ciclo de vida de recursos de driver, propiedad de DMA, binding de dispositivos y gestion de energia. El repositorio incluye un indice de referencias offline en SQLite FTS5, lo que sugiere un flujo de recuperacion (RAG) para fundamentar las respuestas en fuentes. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO.

## Capacidades

- Generacion de texto especializada en seguridad defensiva y conocimiento tecnico de sistemas Linux.
- Asistencia en mantenimiento de drivers de Linux 6.12: ciclo de vida de recursos, propiedad de DMA, binding de dispositivos y gestion de energia.
- Integracion con recuperacion sobre un indice SQLite FTS5 offline para respuestas fundamentadas en fuentes.
- Soporte de despliegue en llama.cpp mediante LoRA GGUF v3.
- Capacidad multilingue limitada al ingles.
- No se documentan en la informacion disponible capacidades de tool calling, agentes, vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Consulta tecnica sobre ciclo de vida de recursos en drivers Linux: el modelo responde preguntas sobre liberacion de recursos, referencias y orden de limpieza en drivers del kernel 6.12, apoyandose en el indice FTS5 para citar fuentes.
- Revision de codigo de drivers en pipelines internos: puede usarse como asistente para detectar patrones problematicos de propiedad de DMA o de binding de dispositivos en parches enviados a revision.
- Formacion interna de ingenieros de sistemas: sirve como base de un asistente de documentacion que explica conceptos de gestion de energia y binding de dispositivos con referencias verificables.
- Analisis de incidencias de seguridad defensiva: el adaptador esta orientado a seguridad defensiva, por lo que puede apoyar en la interpretacion de comportamientos anomalos de drivers y en la elaboracion de informes tecnicos.
- Despliegue en entornos sin GPU: al haberse entrenado con tecnica GPUless y distribuirse como LoRA GGUF v3, puede integrarse en estaciones de trabajo modestas mediante llama.cpp para consultas puntuales.
- Generacion de documentacion tecnica trazable: combinando el adaptador con el indice de referencias SQLite FTS5, se pueden producir notas tecnicas con fundamento documental y menor riesgo de invencion.
- Evaluacion reproducible de especializacion: el repositorio incluye `eval/scores.json` y `release.json`, lo que permite reproducir la evaluacion held-out y comparar el efecto del adaptador frente al modelo base.

## Benchmarks y rendimiento

La model card publica una evaluacion held-out sin fuga de pasajes entre entrenamiento y test. Los resultados comparan el modelo base Qwen/Qwen3-8B frente al adaptador LoRA:

| Condicion | Tokens | Base Top-1 | LoRA Top-1 | Base NLL | LoRA NLL |
|---|---:|---:|---:|---:|---:|
| Solo pregunta (`test-closed`) | 107 | 38.32% | 38.32% | 6.725 | 6.728 |
| Con recuperacion FTS5 (`test-rag`) | 267 | 70.04% | 70.41% | 3.394 | 3.369 |

Los datos muestran que, sin recuperacion, el adaptador no mejora al modelo base (identico Top-1 y NLL ligeramente superior), mientras que con recuperacion FTS5 el adaptador mejora marginalmente el Top-1 (70.41% frente a 70.04%) y reduce la NLL (3.369 frente a 3.394). No se han publicado en la informacion disponible resultados de benchmarks generales como MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; depende del modelo base Qwen/Qwen3-8B y de la cuantizacion elegida, que no se detallan.
- GPU recomendadas: no disponible.
- Cabe en GPU consumer: no disponible.
- Opciones de despliegue: llama.cpp mediante el LoRA GGUF v3 incluido (`adapter.gguf`); integracion PEFT con el modelo base Qwen/Qwen3-8B mediante `adapter_model.safetensors` y `adapter_config.json`.
- Latencia y throughput estimados: no disponible.
- Nota: el entrenamiento se realizo con tecnica GPUless (MeZO + pTPU VNNI), pero la inferencia no se describe como GPUless en la informacion disponible.

## Comparativa con modelos similares

No se dispone en la informacion proporcionada de datos sobre modelos comparables de la misma categoria (adaptadores LoRA especializados en seguridad defensiva o mantenimiento de drivers Linux). Se indica "no disponible".

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| HyperionGrayAI/cybermodels-linux-drivers-8b | No disponible (LoRA sobre Qwen3-8B) | No disponible | Top-1 70.41% con RAG FTS5 (held-out) | Apache 2.0 | Hugging Face |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la informacion disponible; al estar entrenado solo en ingles y sobre un dominio tecnico acotado, es previsible un sesgo hacia terminologia y practicas del ecosistema Linux 6.12.
- Riesgo de alucinacion: los resultados held-out muestran que sin recuperacion (condicion `test-closed`) el adaptador no supera al modelo base y la NLL empeora ligeramente, lo que sugiere que el uso con RAG es necesario para obtener respuestas fiables.
- Limitaciones de contexto o idioma: solo se declara soporte de ingles; la longitud de contexto no se especifica en la informacion disponible.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen/Qwen3-8B y de los artefactos derivados.
- Caveat para produccion: el modelo esta declarado estrictamente para seguridad defensiva e ingenieria de sistemas; no debe usarse como asistente generalista ni para tareas ofensivas.
- El recuento de parametros del modelo base no se detalla en la informacion proporcionada, por lo que las estimaciones de VRAM no pueden calcularse con rigor.
- El repositorio aparece con 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validacion por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/HyperionGrayAI/cybermodels-linux-drivers-8b
- Dataset del equipo: https://huggingface.co/datasets/HyperionGrayAI/cybermodels-team
- Dataset v0.3: https://huggingface.co/datasets/HyperionGrayAI/cybermodels-v0.3
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
