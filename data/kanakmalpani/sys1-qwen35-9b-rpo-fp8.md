# KanakMalpani/sys1-qwen35-9b-rpo-fp8

## Resumen

sys1-qwen35-9b-rpo-fp8 es un ajuste fino del modelo Qwen/Qwen3.5-9B, desarrollado por KanakMalpani, orientado a la extraccion estructurada de informacion en formato JSON. Se trata de la cuarta submission del autor al reto System One Extraction Challenge, organizado por Lossfunk, Interfaze, Modal y Google DeepMind en Bengaluru el 13 de diciembre de 2026. El modelo parte de un checkpoint base de aproximadamente 8.950 millones de parametros y se distribuye cuantizado en FP8 dinamico mediante la libreria compressed-tensors.

El modelo resuelve el problema de convertir entradas multimodales (texto, imagen y audio) en salidas JSON estructuradas y validas, con un enfasis claro en la fiabilidad de la extraccion y en la velocidad de inferencia extremo a extremo. La receta de entrenamiento combina un ajuste de preferencia con refuerzo (RPO) sobre un checkpoint previo, aplicado en modo on-policy y con una tecnica de bajo rango (PiDoRA), lo que sugiere un ajuste eficiente en parametros sobre un modelo ya alineado.

Su relevancia actual reside en dos factores: por un lado, demuestra que un modelo denso de 9B puede alcanzar resultados competitivos en tareas de extraccion estructurada cuando se le somete a un ajuste de preferencia especifico; por otro, la cuantizacion FP8 dinamica reduce el coste de despliegue y mejora la latencia un 36% respecto al checkpoint en BF16, manteniendo cero errores, truncamientos o valores NaN en la evaluacion de holdout.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForCausalLM (transformer denso, solo texto) |
| Parametros totales | 8.953.803.264 (aprox. 8,95B) |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 262.144 posiciones maximas |
| Tipos de cuantizacion | FP8 dinamico (FP8_DYNAMIC) via compressed-tensors; 128 capas lineales cuantizadas, linear_attn y lm_head en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 12,6 GB) |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura Qwen3_5ForCausalLM, un transformer causal denso de aproximadamente 8,95B de parametros. La model card indica que se trata de un modelo solo texto, aunque los resultados de evaluacion incluyen tareas de imagen y audio, lo que sugiere que el pipeline de extraccion procesa esas modalidades en etapas previas o mediante componentes externos, no dentro del propio modelo. La ventana de contexto alcanza las 262.144 posiciones, lo que permite manejar documentos largos en una sola pasada.

El entrenamiento parte de la receta `soup_replay_rpo_fast`, descrita como un ajuste de preferencia con refuerzo (RPO) on-policy de 10 pasos sobre el checkpoint `soup_replay_prar50`, aplicado con PiDoRA (una variante de bajo rango). No se especifican en la informacion disponible el volumen de tokens de entrenamiento, la composicion del dataset ni si hubo fases adicionales de RLHF o DPO mas alla del RPO mencionado. La innovacion tecnica destacable es la cuantizacion FP8 dinamica con compressed-tensors: se cuantizan 128 capas lineales mientras se mantienen en BF16 la atencion lineal (linear_attn) y la cabeza de salida (lm_head), lo que preserva la precision en los componentes mas sensibles y reduce el peso del repo a 12,61 GB.

## Capacidades

- Generacion de texto y extraccion estructurada: el modelo esta especializado en producir salidas JSON validas a partir de entradas no estructuradas.
- Extraccion multimodal en el pipeline del reto: los resultados reportados cubren texto (0,923), imagen (0,771) y audio (0,482) en la metrica Final del holdout.
- Razonamiento de un solo paso (system one): el nombre del reto y del modelo sugieren un enfasis en respuestas directas y rapidas mas que en cadenas de razonamiento largas.
- Salida en formato JSON: orientado a integracion con sistemas que consumen datos estructurados.
- Conversacional: la etiqueta conversational indica soporte para interacciones multi-turno, aunque no se detallan capacidades especificas.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible; el autor no declara idiomas soportados.
- Modo thinking, vision o audio nativo: no disponible; la arquitectura declarada es solo texto.

## Casos de uso

- Extraccion de datos de facturas y albaranes: el modelo convierte documentos de texto en JSON con campos estructurados (importes, fechas, emisores), aprovechando su especializacion en structured extraction y su contexto de 262.144 posiciones para procesar documentos completos sin trocear.
- Procesamiento de formularios y contratos: dado un texto contractual largo, el modelo genera un JSON con clausulas, partes y fechas, lo que encaja con la ventana de contexto extendida y la salida JSON validable.
- Pipeline de digitalizacion de documentos escaneados: combinado con un OCR externo que produzca texto, el modelo extrae la estructura final; los resultados de imagen del holdout (0,771) indican que el pipeline completo maneja entradas visuales.
- Transcripcion y estructuracion de reuniones: con un componente de ASR previo, el modelo recibe la transcripcion y devuelve un JSON con asistentes, acuerdos y tareas; el resultado de audio del holdout (0,482) sugiere que esta via es la mas debil y requiere validacion adicional.
- Enriquecimiento de datos en ETL: el modelo actua como paso de normalizacion que transforma texto libre en registros JSON listos para bases de datos, con latencia E2E de 0,81 s en vLLM 0.35.0, adecuada para pipelines de alto volumen.
- Backend de APIs de extraccion: desplegado con vLLM y pesos FP8, el modelo ofrece un 36% menos de latencia que el checkpoint BF16 (0,81 s frente a 1,10 s) y cero errores o truncamientos en la evaluacion, lo que reduce el coste por peticion en servicios de extraccion bajo demanda.
- Generacion de datasets sinteticos estructurados: el modelo puede producir pares texto-JSON para aumentar corpus de entrenamiento de otros sistemas de extraccion, gracias a su formato de salida controlado.

## Benchmarks y rendimiento

Los unicos datos publicados en la informacion disponible corresponden a la evaluacion de holdout (`holdout25`) realizada con vLLM 0.35.0 y pesos sin cuantizar adicional (raw weights):

| Metrica | Resultado |
|---|---|
| Final (holdout25) | 0,7515 |
| Texto | 0,923 |
| Imagen | 0,771 |
| Audio | 0,482 |
| Latencia E2E | 0,81 s (frente a 1,10 s en BF16, 1,36x mas rapido) |
| Errores / truncamientos / NaN | 0 / 0 / 0 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repo pesa 12,61 GB en FP8, por lo que se necesita al menos 13-14 GB de VRAM para cargar los pesos, mas overhead de activaciones y cache KV; con contexto de 262.144 posiciones la cache KV puede crecer de forma significativa y requerira GPUs con 24 GB o mas para contextos largos.
- GPU recomendadas: A100 (40/80 GB), H100 (80 GB) y L40S (48 GB) para despliegues de produccion con contexto extendido; RTX 4090 (24 GB) puede alojar los pesos en FP8 para contextos moderados.
- Cabe en GPU de consumo: si, en RTX 4090 (24 GB) y potencialmente en RTX 3090 (24 GB), con limitaciones de contexto por la cache KV.
- Opciones de despliegue: vLLM 0.35.0 (validado por el autor en la evaluacion), transformers con compressed-tensors para carga de pesos FP8; no se confirma soporte de llama.cpp, Ollama o TGI en la informacion disponible.
- Latencia y throughput: latencia E2E de 0,81 s en el holdout con vLLM, un 36% inferior al BF16; no se publican cifras de throughput (tokens/s).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| sys1-qwen35-9b-rpo-fp8 | 8,95B | 262.144 | Extraccion estructurada JSON, FP8 | Apache 2.0 | Hugging Face |
| Qwen/Qwen3.5-9B (base) | 8,95B | no disponible | Modelo generalista | no disponible | Hugging Face |
| Alternativas de extraccion estructurada | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone en la informacion proporcionada de datos de rendimiento de modelos comparables de la misma categoria, por lo que la comparacion cuantitativa no esta disponible.

## Limitaciones y advertencias

- El rendimiento en audio es claramente inferior al de texto e imagen (0,482 frente a 0,923 y 0,771), por lo que los casos de uso basados en audio requieren validacion adicional y posiblemente un componente ASR de mayor calidad.
- El modelo se presenta como solo texto a nivel de arquitectura; las capacidades de imagen y audio dependen del pipeline de evaluacion del reto y no estan documentadas en la model card.
- No se declaran idiomas soportados, lo que impide garantizar un comportamiento correcto fuera del ingles o del castellano sin evaluacion previa.
- Al ser un ajuste de preferencia de solo 10 pasos sobre un checkpoint previo, el margen de mejora respecto al modelo base puede ser limitado y especifico del dominio del reto.
- Riesgo de alucinacion inherente a los modelos generativos: en extraccion estructurada puede producir campos JSON inventados o valores incorrectos si la entrada es ambigua; se recomienda validacion con esquema (JSON Schema) en produccion.
- La cuantizacion FP8 puede introducir degradaciones sutiles respecto al BF16 en casos limite; el autor reporta cero errores en el holdout, pero no se detalla el impacto en contextos muy largos.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen3.5-9B tiene su propia licencia que conviene verificar antes de desplegar en produccion.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, sin validacion independiente por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/KanakMalpani/sys1-qwen35-9b-rpo-fp8
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- System One Extraction Challenge (Lossfunk, Interfaze, Modal, Google DeepMind): no disponible enlace directo en la informacion proporcionada
- Documentacion de compressed-tensors: no disponible enlace directo en la informacion proporcionada
- vLLM: no disponible enlace directo en la informacion proporcionada
