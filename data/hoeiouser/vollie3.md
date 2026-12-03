# HoeioUser/vollie3

## Resumen

vollie3 no es un modelo entrenado, sino un repositorio de distribucion de pesos ya existentes: tres ficheros GGUF cuantizados en Q4_0 que el proyecto de investigacion Vollie utiliza en su campana 3, centrada en decodificacion densa de clase 7B sobre la CPU de un telefono de 2021. Los ficheros se generaron con llama.cpp en el commit `26f78f925` mediante el script de congelacion del proyecto, partiendo de los pesos originales de cada publicador fijados a un commit concreto, sin ninguna modificacion adicional.

Los tres modelos empaquetados son Yi-1.5-6B-Chat (01-ai), Llama-2-7b-chat-hf (Meta) y deepseek-llm-7b-chat (DeepSeek). Cada carpeta conserva su propia licencia y el uso de un fichero implica aceptar la licencia de su publicador, por lo que la licencia global del repositorio se declara como mixta. El interes practico es acotado: sirve como referencia reproducible de cuantizacion Q4_0 para experimentos de inferencia en CPU movil, no como un modelo nuevo con capacidades propias.

El dato de parametros del repositorio (6.910.365.696) corresponde al mayor de los ficheros empaquetados y no describe un modelo unico. Cualquier evaluacion de capacidades debe hacerse sobre el modelo de origen correspondiente, no sobre el repositorio en su conjunto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (heredada de cada modelo de origen: Yi-1.5-6B, Llama-2-7B, DeepSeek-LLM-7B) |
| Parametros totales | 6.910.365.696 (dato del repo, corresponde al mayor de los ficheros); por fichero: Yi-1.5-6B ~6B, Llama-2-7B ~7B, DeepSeek-LLM-7B ~7B |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion del repositorio (depende del modelo de origen y de la configuracion de llama.cpp) |
| Tipos de cuantizacion | Q4_0 exclusivamente |
| Idiomas soportados | no disponible |
| Licencia | mixta: Apache-2.0 (Yi-1.5-6B), Llama 2 Community License (Llama-2-7B), DeepSeek License Agreement v1.0 (DeepSeek-LLM-7B) |
| Formato de pesos | GGUF (llama.cpp) |

Tamano de cada fichero: `yi15-6b-q4_0.gguf` 3.479.326.848 bytes; `llama2-7b-q4_0.gguf` 3.825.808.512 bytes; `deepseek7b-q4_0.gguf` 4.000.061.152 bytes. Tamano total del repositorio: 11,3 GB. Cada fichero incluye su hash SHA-256 en la model card para verificacion de integridad.

## Arquitectura y entrenamiento

El repositorio no aporta entrenamiento propio: cada fichero es una conversion de formato y una cuantizacion Q4_0 de los pesos del publicador correspondiente, fijados a un commit concreto (`771924d1` para Yi-1.5-6B-Chat, `f5db02db` para Llama-2-7b-chat-hf, `afbda8b3` para deepseek-llm-7b-chat). La herramienta empleada es llama.cpp en el commit `26f78f925`, ejecutada por el script `tools/c3_freeze.sh` del repositorio del proyecto. La model card indica explicitamente que no se cambio nada mas alla de la conversion y la cuantizacion; en el caso de DeepSeek se senala que la conversion es la no modificada, sin cambio de BOS.

Por tanto, las caracteristicas arquitectonicas y de entrenamiento (composicion del dataset, numero de tokens, RLHF/DPO) son las de los modelos de origen y no se documentan en este repositorio. La innovacion tecnica del paquete es de proceso, no de modelo: fijar commits, generar con una version concreta de llama.cpp y publicar hashes SHA-256 para que la campana 3 sea reproducible bit a bit. La cuantizacion Q4_0 es de 4 bits por peso con escala por bloque, lo que reduce el peso en disco a aproximadamente 3,5-4 GB por fichero.

## Capacidades

Las capacidades son las de los modelos empaquetados, no las de un modelo nuevo; el repositorio no las documenta por separado.

- Generacion de texto conversacional en los tres casos (las tres variantes son versiones chat).
- Razonamiento y codigo segun el modelo de origen: Yi-1.5-6B-Chat y DeepSeek-LLM-7B-Chat estan orientados a instrucciones y codigo; Llama-2-7b-chat-hf es conversacional general.
- Soporte de tool calling / function calling: no documentado en este repositorio.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingues: no disponibles en la informacion del repositorio (dependen del modelo de origen).
- Capacidades especiales (vision, audio, modo thinking): no disponibles.
- Ejecucion en CPU mediante llama.cpp, que es el proposito declarado del empaquetado.

## Casos de uso

- Investigacion de decodificacion en CPU movil: el escenario declarado de la campana 3 es la decodificacion densa de clase 7B en la CPU de un telefono de 2021; los ficheros Q4_0 permiten reproducir esas mediciones con pesos fijados por hash.
- Reproducibilidad de experimentos: al fijar commits de origen, commit de llama.cpp y SHA-256 de cada fichero, sirve como base verificable para comparar resultados entre ejecuciones o entre dispositivos.
- Benchmarking de cuantizacion: comparar el comportamiento de Q4_0 frente a otros niveles de cuantizacion sobre los mismos pesos de origen, midiendo latencia y calidad de salida.
- Evaluacion comparativa de tres familias de 6-7B: al empaquetar Yi, Llama 2 y DeepSeek con el mismo formato y nivel de cuantizacion, permite comparar su rendimiento en igualdad de condiciones de despliegue.
- Despliegue de prototipos conversacionales en hardware sin GPU: los ficheros encajan en llama.cpp sobre equipos de gama baja, utiles para demos internas de chat sin infraestructura aceleradora.
- Verificacion de integridad en pipelines de distribucion: los hashes publicados permiten validar que los pesos descargados coinciden con los congelados antes de usarlos en un experimento.
- Docencia sobre cuantizacion y formatos GGUF: el repositorio ejemplifica el flujo completo de conversion y cuantizacion con llama.cpp sobre pesos publicos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de calidad, latencia ni throughput; solo documenta tamanos de fichero y hashes.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: los ficheros ocupan entre 3,5 y 4,0 GB en disco; en Q4_0 la inferencia requiere del orden de esa cantidad de memoria, mas overhead de contexto y buffers de llama.cpp.
- GPU recomendadas: no documentadas. El escenario objetivo es CPU movil, no GPU.
- Cabe en GPU de consumo: previsiblemente si en tarjetas con 6-8 GB o mas, aunque no hay datos publicados que lo confirmen.
- Opciones de despliegue: llama.cpp (herramienta de generacion declarada); el tag `endpoints_compatible` sugiere compatibilidad con endpoints, sin mas detalle.
- Latencia y throughput: no disponibles. La campana 3 se define precisamente para medirlos en CPU de telefono de 2021, pero los resultados no se incluyen en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo empaquetado | Parametros | Formato en este repo | Licencia | Contexto | Disponibilidad |
|---|---|---|---|---|---|
| Yi-1.5-6B-Chat | ~6B | GGUF Q4_0 (3,48 GB) | Apache-2.0 | no disponible | Hugging Face (01-ai) |
| Llama-2-7b-chat-hf | ~7B | GGUF Q4_0 (3,83 GB) | Llama 2 Community License | no disponible | Hugging Face (meta-llama) |
| DeepSeek-LLM-7B-Chat | ~7B | GGUF Q4_0 (4,00 GB) | DeepSeek License Agreement v1.0 | no disponible | Hugging Face (deepseek-ai) |

No se dispone de datos de rendimiento comparativo entre ellos en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo entrenado: no aporta capacidades nuevas; hereda las limitaciones, sesgos y riesgos de alucinacion de cada modelo de origen.
- Licencia mixta por carpeta: Yi-1.5-6B es Apache-2.0; Llama-2-7B se rige por la Llama 2 Community License con su Acceptable Use Policy; DeepSeek-LLM-7B se rige por el DeepSeek License Agreement v1.0, cuyas restricciones de uso de la seccion 5 y el anexo A deben transmitirse. El uso comercial exige revisar cada licencia por separado.
- Q4_0 es una cuantizacion agresiva de 4 bits: puede degradar la calidad de salida respecto a los pesos originales en tareas sensibles, y no hay evaluacion publicada en este repositorio.
- Idiomas, contexto y capacidades no estan documentados aqui; hay que consultar las model cards de origen.
- El dato de parametros del repositorio no describe un unico modelo; no debe citarse como si vollie3 fuera un modelo de 6,9B.
- Fecha de creacion declarada en 2026-11-28, posterior a la de los modelos de origen; conviene verificar los commits fijados antes de confiar en la procedencia.
- Sin likes ni documentacion de evaluacion: madurez y soporte comunitario muy limitados (162 descargas).

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/HoeioUser/vollie3
- Modelo de origen Yi-1.5-6B-Chat: https://huggingface.co/01-ai/Yi-1.5-6B-Chat
- Modelo de origen Llama-2-7b-chat-hf: https://huggingface.co/meta-llama/Llama-2-7b-chat-hf
- Politica de uso aceptable de Llama 2: https://ai.meta.com/llama/use-policy
- Modelo de origen DeepSeek-LLM-7B-Chat: https://huggingface.co/deepseek-ai/deepseek-llm-7b-chat
- llama.cpp: https://github.com/ggerganov/llama.cpp
- Script de congelacion del proyecto (`tools/c3_freeze.sh`): no disponible como enlace publico en la informacion proporcionada.
