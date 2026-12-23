# MadB0i/Mahoraga-4B-Sec-Distill-GGUF

## Resumen

Mahoraga-4B-Sec-Distill-GGUF es un modelo de lenguaje de 4.022 millones de parametros especializado en seguridad aplicada defensiva (AppSec), auditoria de codigo y tareas de blue team, desarrollado por el autor MadB0i. Se construye mediante un ajuste fino en dos etapas sobre Qwen/Qwen3-4B, combinando QLoRA SFT con aproximadamente 3.200 trazas de destilacion, e incorpora una especializacion denominada "Mahoraga Wheel-Turn" derivada de 553 trazas generadas con NVIDIA Nemotron-3.5-Lightning-30B-A3B a traves de NVIDIA NIM.

El modelo se distribuye exclusivamente en formato GGUF cuantizado (Q4_K_M, Q5_K_M y Q8_0) para su uso con Ollama, llama.cpp y LM Studio, con un peso de 2,50 GB en su variante por defecto Q4_K_M. Su relevancia radica en ofrecer auditoria de seguridad ofensiva-defensiva completamente offline en hardware consumer, con una mejora declarada de +20,3 puntos sobre el Qwen3-4B base en 7 de 7 dominios de seguridad defensiva evaluados.

El alcance es estrictamente defensivo y autorizado: vulnerabilidades, parcheo seguro (OWASP Top 10 / CWE), endurecimiento de infraestructura y CI/CD, triaje de logs y redaccion de reglas de deteccion (Sigma, YARA, Semgrep, Bandit). No proporciona payloads de explotacion ni contenido de evasion de guardarrailes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivado de Qwen/Qwen3-4B) |
| Parametros totales | 4.022.468.096 (~4B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 8.192 tokens (recomendado en LM Studio; no se especifica el maximo nativo) |
| Tipos de cuantizacion | Q4_K_M (2,50 GB), Q5_K_M (2,89 GB), Q8_0 (4,28 GB) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (Ollama, llama.cpp, LM Studio) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-4B, cargado como `unsloth/Qwen3-4B-unsloth-bnb-4bit`, y se entrena mediante QLoRA SFT con rango r=32 en dos etapas. La primera etapa (Stage-1) consiste en un destilado amplio de seguridad y programacion con trazas de CVE; la segunda etapa (Stage-2) especializa el comportamiento "Mahoraga Wheel-Turn" sobre 553 trazas personalizadas generadas con NVIDIA Nemotron-3.5-Lightning-30B-A3B a traves de NVIDIA NIM. El entrenamiento se realizo en una GPU gratuita de Kaggle (T4 x2 / P100) en un solo dispositivo.

La innovacion tecnica principal es el esquema de razonamiento Wheel-Turn, que estructura la respuesta en dos partes: dentro de las etiquetas think, el modelo ejecuta de 2 a 5 pasos adaptativos etiquetados como `[Wheel Turn k/N - PHASE]` con la progresion SCAN -> FINDING -> ADAPTING -> VERIFY -> PATCHED, nombrando el sink concreto, el identificador, el caso limite de bypass y el mecanismo de resolucion; fuera de las etiquetas think, entrega un resumen conciso de causa raiz, impacto y el codigo parcheado, configuracion endurecida o regla de deteccion lista para produccion. El prompt de sistema recomienda temperatura 0.4 y contexto 8192 en LM Studio.

## Capacidades

- Auditoria de vulnerabilidades en codigo fuente con identificacion de causa raiz, impacto y parche seguro.
- Parcheo seguro alineado con OWASP Top 10 y CWE, priorizando soluciones de biblioteca estandar sobre filtrado artesanal.
- Endurecimiento de infraestructura, contenedores y pipelines CI/CD.
- Triaje defensivo de logs.
- Redaccion de reglas de deteccion en Sigma, YARA, Semgrep y Bandit.
- Razonamiento multi-paso mediante el esquema Wheel-Turn con etiquetas think y fases SCAN, FINDING, ADAPTING, VERIFY y PATCHED.
- Generacion de codigo y diffs limpios en bloques de codigo.
- Notas de verificacion y ajuste de falsos positivos en las respuestas.
- Capacidad conversacional multi-turno (pipeline text-generation, tag conversational).
- Compatibilidad con endpoints (tag endpoints_compatible).
- No se documenta soporte de tool calling, function calling, vision, audio ni capacidades multilingues mas alla del ingles.

## Casos de uso

- Auditoria de codigo en local para equipos de desarrollo: el modelo analiza fragmentos de codigo fuente y devuelve causa raiz, impacto y parche listo para produccion, ejecutandose 100% offline en una GPU consumer con 2,5 GB de pesos Q4_K_M.
- Revision de consultas SQL vulnerables: el ejemplo incluido en la model card muestra auditoria y parcheo de una consulta con interpolacion directa de `uid` en una sentencia SELECT, detectando la inyeccion y proponiendo parametrizacion.
- Endurecimiento de CI/CD: generacion de configuraciones seguras y reglas de analisis estatico (Semgrep, Bandit) integrables en pipelines de integracion continua.
- Redaccion de reglas de deteccion: produccion de reglas Sigma, YARA y Semgrep para equipos de blue team, con notas de ajuste de falsos positivos.
- Triaje defensivo de logs: clasificacion y analisis de eventos de seguridad en entornos con requisitos de confidencialidad que impiden enviar datos a la nube.
- Formacion y simulacion de auditoria: uso como asistente de razonamiento estructurado (Wheel-Turn) para que analistas junior observen el proceso de deteccion y remediacion paso a paso.
- Despliegue offline en portatiles: la variante Q4_K_M cabe en aproximadamente 3 GB de RAM/VRAM con contexto de 8k, adecuada para portatiles de 8 GB de RAM.

## Benchmarks y rendimiento

La model card declara una mejora de +20,3 puntos sobre el Qwen3-4B base en 7 de 7 dominios de seguridad defensiva evaluados, pero no se publican cifras desglosadas por benchmark ni la tabla comparativa completa en la informacion disponible.

| Metrica | Mahoraga-4B | Qwen3-4B base |
|---|---|---|
| Mejora agregada en dominios de seguridad defensiva | +20,3 puntos (7/7 dominios) | Referencia |
| Resultados por benchmark individual (MMLU, HumanEval, GSM8K, etc.) | No disponible | No disponible |

No se han publicado resultados de benchmarks detallados en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia (pesos + KV cache a ~8k de contexto, segun la model card):
  - Q4_K_M: ~3 GB (adecuado para portatiles de ~8 GB de RAM).
  - Q5_K_M: ~3,5 GB.
  - Q8_0: ~4,8 GB.
- GPU recomendadas: no se especifican modelos concretos en la informacion disponible; el entrenamiento se realizo en T4 x2 / P100 de Kaggle.
- Cabe en GPU consumer: si, las tres cuantizaciones caben en GPUs consumer con 6-8 GB de VRAM; Q4_K_M es la opcion por defecto.
- Opciones de despliegue: Ollama (`ollama run hf.co/MadB0i/Mahoraga-4B-Sec-Distill-GGUF:Q4_K_M`), llama.cpp (`llama-cli` y `llama-server` con API compatible OpenAI en el puerto 8080), LM Studio (importando el archivo GGUF).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mahoraga-4B-Sec-Distill-GGUF | ~4B | 8.192 (recomendado) | Seguridad defensiva / AppSec | Apache 2.0 | GGUF en Hugging Face |
| Qwen/Qwen3-4B (base) | ~4B | No disponible en la informacion | Proposito general | Apache 2.0 | Hugging Face |
| NVIDIA Nemotron-3.5-Lightning-30B-A3B | 30B (MoE) | No disponible en la informacion | Proposito general / destilado | No disponible en la informacion | No disponible en la informacion |

La comparativa se limita al modelo base y al modelo maestro de destilacion citados en la model card; no se dispone de datos de otros modelos especializados en seguridad de tamano comparable en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos en la informacion disponible; al derivar de Qwen3-4B hereda los sesgos del modelo base.
- Riesgo de alucinacion: no se cuantifica; en tareas de auditoria de seguridad, las recomendaciones de parche deben revisarse antes de aplicarse en produccion.
- Limitaciones de contexto e idioma: contexto recomendado de 8.192 tokens y soporte unicamente de ingles; no se documenta comportamiento en castellano.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el alcance declarado es estrictamente defensivo y autorizado; el modelo no debe usarse para generar payloads de explotacion ni evasion de guardarrailes.
- Caveat de produccion: el modelo se distribuye solo en GGUF cuantizado, no en pesos completos safetensors; el esquema Wheel-Turn depende de un prompt de sistema especifico (ChatML) para funcionar correctamente.
- El entrenamiento se realizo en hardware gratuito de Kaggle (T4 x2 / P100), lo que puede limitar la profundidad del ajuste frente a entrenamientos a mayor escala.
- No se documenta soporte de tool calling ni de capacidades multimodales, lo que restringe su integracion en pipelines agenticos que requieran esas funciones.

## Enlaces

- Hugging Face: https://huggingface.co/MadB0i/Mahoraga-4B-Sec-Distill-GGUF
- Repositorio de codigo y entrenamiento: https://github.com/MadB0i/mahoraga-sec
- Dataset de trazas: https://huggingface.co/datasets/MadB0i/Mahoraga-Sec-Nemotron-3.5-Traces
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
- Demo en video (1080p, H.264 + AAC): https://huggingface.co/MadB0i/Mahoraga-4B-Sec-Distill-GGUF/resolve/main/assets/mahoraga_4b_viral_final.mp4
