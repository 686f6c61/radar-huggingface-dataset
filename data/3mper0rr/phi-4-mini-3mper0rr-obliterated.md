# 3MPER0RR/Phi-4-mini-3MPER0RR-obliterated

## Resumen

Phi-4-mini-3MPER0RR-obliterated es una version modificada del modelo Phi-4-mini-instruct de Microsoft, publicada por el usuario 3MPER0RR en Hugging Face. Se trata de un checkpoint derivado de 3.836.021.760 parametros (aproximadamente 3,8 mil millones) que ha sido sometido a un proceso experimental de "abliteration", una tecnica que busca eliminar o reducir los mecanismos de rechazo (refusals) del modelo original mediante la modificacion de sus pesos. El autor declara haber realizado 40 ensayos antes de guardar esta version, aunque no documenta la metodologia concreta empleada.

El modelo base, Phi-4-mini-instruct, es un transformer denso de Microsoft disenado para instrucciones, con una ventana de contexto de 128.000 tokens y capacidades destacadas en razonamiento, matematicas y codigo para su tamano. Esta version modificada hereda esa arquitectura y esos pesos, pero altera el comportamiento de seguridad del original. La relevancia actual del checkpoint radica en que ha sido incluido en el estudio independiente "Cleave: Severing Guardrails and Auditing Spectral Coupling in Open-Weight LLMs" (arXiv:2611.27426), que lo clasifica como "Refusal Abliteration" con una puntuacion Cleave-Audit (D4) de 0,9708 en la tabla 9, pagina 13.

Es importante subrayar que esa puntuacion es una medida de auditoria estatica de pesos, no un benchmark de calidad o rendimiento de inferencia. El modelo se distribuye bajo licencia MIT, con pesos en formato safetensors y compatibilidad declarada con text-generation-inference. No se dispone de informacion sobre idiomas soportados ni de resultados de evaluacion funcional publicados por el autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Phi-3/Phi-4-mini, tag `phi3`, `custom_code`) |
| Parametros totales | 3.836.021.760 (~3,8 B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (el base Phi-4-mini-instruct soporta 128.000 tokens) |
| Tipos de cuantizacion | No disponible en la informacion proporcionada (pesos originales en safetensors) |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | safetensors |
| Tamano del repositorio | 7,7 GB |
| Modelo base | microsoft/Phi-4-mini-instruct |
| Pipeline | text-generation |
| Descargas | 1.134 |
| Fecha de creacion | 2026-08-30 |
| Ultima actualizacion | 2026-11-28 |

## Arquitectura y entrenamiento

La arquitectura corresponde a la del modelo base Phi-4-mini-instruct de Microsoft: un transformer denso autorregresivo con atencion por grupos (GQA) y un tokenizador de la familia Phi-3, segun indica el tag `phi3` y la presencia de `custom_code` en el repositorio. El modelo base fue entrenado por Microsoft con un corpus de datos sinteticos y filtrados orientados a razonamiento, matematicas y codigo, seguido de fases de ajuste por instrucciones y preferencias (SFT y DPO/RLHF). Esta informacion corresponde al modelo original; el autor de esta version no documenta el proceso de entrenamiento ni los datos utilizados.

La modificacion aplicada es un proceso de abliteration: una intervencion sobre los pesos que busca identificar y neutralizar las direcciones de activacion asociadas al comportamiento de rechazo, de modo que el modelo deje de negarse a responder ciertas peticiones. El autor menciona 40 ensayos y un estado "tested and saved", pero no publica la metodologia, las capas intervenidas ni las metricas de validacion. El estudio Cleave (arXiv:2611.27426) audita este checkpoint con una puntuacion D4 de 0,9708, lo que indica que la intervencion ha sido detectada como abliteration de rechazo en su analisis espectral de pesos. No hay informacion sobre decodificacion especulativa, atencion lineal ni otras innovaciones tecnicas anadidas por el autor.

## Capacidades

- Generacion de texto conversacional multi-turno, heredada del ajuste de instrucciones de Phi-4-mini-instruct.
- Razonamiento, matematicas y generacion de codigo, capacidades propias del modelo base.
- Reduccion o eliminacion del comportamiento de rechazo ante peticiones que el modelo original declinaria, segun la clasificacion del estudio Cleave.
- Soporte de tool calling y function calling: no documentado en esta version; el modelo base lo soporta, pero no se confirma su preservacion tras la modificacion.
- Capacidades de agente y razonamiento multi-paso: no documentadas en esta version.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Modo thinking, vision o audio: no disponibles en esta version.

## Casos de uso

- Investigacion sobre seguridad y alineacion: el checkpoint sirve como objeto de estudio para analizar como las intervenciones de abliteration afectan a los pesos y al comportamiento de rechazo, en linea con el uso que le da el paper Cleave.
- Auditoria de guardrails en modelos open-weight: permite comparar el comportamiento del modelo original frente a la version modificada en pruebas controladas de refusal, util para equipos que evaluan robustez de filtros.
- Experimentacion academica con tecnicas de edicion de pesos: al ser un derivado documentado en un paper, facilita reproducir analisis espectrales y estudios de coupling entre direcciones de activacion.
- Generacion de texto creativo sin restricciones de rechazo: para prototipos de escritura narrativa o dialogos donde el modelo base pudiera declinar tematicas sensibles, siempre dentro de un marco legal y etico.
- Pruebas de regresion de pipelines de inferencia: con 3,8 B de parametros y formato safetensors, es util para validar despliegues en TGI o vLLM con modelos de tamano medio antes de pasar a modelos mayores.
- Evaluacion comparativa de calidad tras abliteration: permite medir la degradacion o preservacion de capacidades (matematicas, codigo, instrucciones) respecto al Phi-4-mini-instruct original en entornos de investigacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks funcionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. El unico dato numerico reportado es la puntuacion Cleave-Audit (D4) de 0,9708 del estudio arXiv:2611.27426, que es una medida estatica de auditoria de pesos y no un benchmark de calidad o rendimiento de inferencia.

| Metrica | Valor | Fuente |
|---|---|---|
| Cleave-Audit (D4) | 0,9708 | arXiv:2611.27426, tabla 9, pagina 13 |
| Clasificacion | Refusal Abliteration | arXiv:2611.27426 |
| MMLU, HumanEval, GSM8K | No disponible | - |

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 7,7 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica, entre 9 y 12 GB segun longitud de contexto y batch.
- VRAM estimada en cuantizacion de 8 bits: alrededor de 4-5 GB de pesos, con un total practico de 6-8 GB.
- VRAM estimada en cuantizacion de 4 bits (si se generan pesos GGUF/AWQ): alrededor de 2,5-3 GB de pesos, con un total practico de 4-6 GB.
- GPU recomendadas: A100 40/80 GB, H100 para despliegues de alta concurrencia; RTX 4090, RTX 4080, RTX 3090 y RTX 4070 Ti para inferencia individual en FP16 o cuantizado.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas en cuantizacion de 8/4 bits, y en 12-16 GB en FP16 con contexto moderado.
- Opciones de despliegue: text-generation-inference (declarado en los tags), vLLM, llama.cpp/Ollama si se generan pesos GGUF, y transformers con `trust_remote_code=True` por el tag `custom_code`.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Phi-4-mini-3MPER0RR-obliterated | ~3,8 B | No disponible (base: 128k) | MIT | Version abliterated, auditada en arXiv:2611.27426 |
| microsoft/Phi-4-mini-instruct | ~3,8 B | 128.000 tokens | MIT | Modelo base original, con guardrails intactos |
| Qwen2.5-3B-Instruct | ~3,1 B | 32.768 tokens | Apache 2.0 | Alternativa densa de tamano similar con buen rendimiento en codigo y matematicas |
| Llama-3.2-3B-Instruct | ~3,2 B | 128.000 tokens | Llama 3.2 Community License | Alternativa con contexto largo y ecosistema amplio de herramientas |

La comparativa se limita a caracteristicas estructurales; no hay datos de rendimiento publicados para esta version modificada que permitan una comparacion cuantitativa fiable.

## Limitaciones y advertencias

- La abliteration elimina o reduce los mecanismos de rechazo, lo que puede facilitar la generacion de contenido danino, sesgado o inseguro; no debe desplegarse en produccion sin filtros externos.
- El autor no documenta la metodologia de modificacion, las capas intervenidas ni las pruebas de validacion, lo que impide evaluar la magnitud de la degradacion de capacidades.
- Riesgo de alucinacion: inherente al modelo base y potencialmente agravado si la intervencion afecta a capas de representacion relevantes para el razonamiento.
- No hay informacion sobre idiomas soportados; el comportamiento multilingue del modelo base puede no preservarse.
- La licencia MIT permite uso comercial, pero el uso de un modelo sin guardrails en productos comerciales puede contravenir normativas de moderacion de contenido y responsabilidad legal.
- El tag `custom_code` implica que la carga requiere `trust_remote_code=True`, lo que introduce riesgo de ejecucion de codigo no auditado desde el repositorio.
- La puntuacion Cleave-Audit de 0,9708 no es un indicador de calidad; no debe interpretarse como rendimiento superior al modelo original.
- Solo 1.134 descargas y 0 likes en el momento de la consulta: ecosistema de validacion muy limitado frente al modelo base.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/3MPER0RR/Phi-4-mini-3MPER0RR-obliterated
- Modelo base: https://huggingface.co/microsoft/Phi-4-mini-instruct
- Paper Cleave: https://arxiv.org/abs/2611.27426
- PDF del paper (pagina 13): https://arxiv.org/pdf/2611.27426#page=13
- Licencia en el repositorio: https://huggingface.co/3MPER0RR/Phi-4-mini-3MPER0RR-abliterated/blob/main/License
- Aviso de investigacion: https://huggingface.co/3MPER0RR/Phi-4-mini-3MPER0RR-abliterated/blob/main/Disclaimer.md
