# kabe0515/memt-Qwen4-35b-a3b

## Resumen

MemT-Qwen4-35B-A3B es una adaptación del modelo Qwen4-35B-A3B (arquitectura MoE, licencia Apache-2.0) a la que se le ha añadido un mecanismo de memoria persistente denominado MemT. El desarrollo corre a cargo del usuario kabe0515 y se distribuye bajo licencia Apache-2.0. El modelo base permanece congelado: los bloques de memoria se adjuntan a las 10 capas de atención completa y la memoria no reside en los pesos, sino en un fichero de estado separado de aproximadamente 5 MiB que el runtime guarda y recarga entre sesiones.

La propuesta resuelve el problema de la memoria a largo plazo en agentes conversacionales: los hechos que el usuario comunica se escriben en un estado dinámico y el modelo puede recuperarlos en sesiones posteriores, incluso tras reiniciar el servidor y sin historial de conversación. Esto lo diferencia de aproximaciones basadas únicamente en ventana de contexto o en RAG externo.

Es relevante ahora porque ofrece una vía práctica de memoria persistente sobre un modelo MoE de gran tamaño, con cuantizaciones GGUF listas para llama.cpp y un harness de agente incluido. No obstante, requiere un binario de llama.cpp modificado específicamente: la versión estándar no puede cargar los bloques MemT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (modelo base Qwen4-35B-A3B) con bloques MemT adjuntos a las 10 capas de atención completa |
| Parametros totales | 5.268.860 (dato de safetensors; no disponible el desglose del modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ3_XXS (dos ficheros), Q4_K_M (33,60 GiB), Q5_K_M (38,20 GiB) |
| Idiomas soportados | japonés (ja), inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (sidecar y base), safetensors (pesos MemT en PyTorch) |

## Arquitectura y entrenamiento

El modelo base es un transformer con mezcla de expertos (MoE) que se mantiene completamente congelado. Sobre él se injertan bloques de memoria derivados del diseño Native Memory Block de la serie MemT-1.0 de MemTensor, conectados a las 10 capas de atención completa del modelo. La memoria no se almacena en los pesos: vive en un fichero de estado de aproximadamente 5 MiB que el runtime persiste y recarga, lo que permite conservar información entre sesiones sin reentrenar el modelo.

Se distribuyen dos checkpoints del sidecar: uno de etapa A (paso 1.000, sonda) y otro con ajuste fino tipo list (paso 1.450), descrito como el mejor actual. El sidecar GGUF contiene 170 tensores y ocupa 20,11 MiB. No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se emplearon RLHF o DPO. El binario incluido soporta control de recuperación por tema mediante el flag `memt_read` por petición.

## Capacidades

- Generación de texto y conservación de las capacidades normales del modelo base, incluida la programación.
- Memoria persistente a largo plazo: los hechos comunicados por el usuario se escriben en un estado dinámico y se recuperan en sesiones posteriores.
- Recuperación tras reinicio del servidor sin historial de conversación, tal como demuestra la demo de la model card.
- Control de recuperación por tema mediante el flag `memt_read` por petición.
- Soporte de entrada de imágenes mediante el proyector de visión `mmproj-F16.gguf`.
- Operación como agente local a través de MemT-Harness, con commits de memoria automáticos por turno, slots de memoria con nombre y recuperación con puerta temática.
- Capacidades multilingües limitadas a japonés e inglés según los metadatos.
- Soporte de tool calling y razonamiento multi-paso: no disponible en la información proporcionada.

## Casos de uso

- Asistentes personales con memoria entre sesiones: el modelo recuerda tareas pendientes y hechos del usuario tras reiniciar el servidor, sin necesidad de reinyectar historial, gracias al estado de memoria de ~5 MiB.
- Gestión de tareas y seguimiento de proyectos: la demo muestra la recuperación de los elementos no completados de una lista, lo que encaja en flujos de trabajo donde el estado de las tareas debe sobrevivir entre conversaciones.
- Agentes locales de escritorio: desplegado con MemT-Harness como WebUI local, gestiona slots de memoria con nombre y commits automáticos por turno, adecuado para entornos de privacidad estricta.
- Atención al cliente en japonés e inglés: la memoria persistente permite mantener preferencias e incidencias previas del cliente entre interacciones sin almacenar el historial completo en el prompt.
- Asistencia a la programación con contexto de proyecto: al conservar las capacidades de código del modelo base y añadir memoria de decisiones y convenciones del proyecto, resulta útil en sesiones de desarrollo prolongadas.
- Análisis de imágenes con contexto recordado: combinando el proyector de visión con la memoria persistente, se pueden procesar imágenes y retener conclusiones para consultas posteriores.
- Investigación sobre mecanismos de memoria en LLM: la separación entre pesos congelados y estado de memoria externo facilita experimentar con arquitecturas de memoria sin reentrenar el modelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- GPU NVIDIA obligatoria: el binario incluido soporta sm_70 a sm_120 en Linux x86_64; la compilación de Windows es de prueba y solo cubre sm_70 (Volta).
- No funciona en macOS ni en GPU AMD.
- VRAM estimada según cuantización (cifras calculadas a partir del tamaño de los ficheros): IQ3_XXS en dos ficheros, Q4_K_M 33,60 GiB, Q5_K_M 38,20 GiB.
- Se admite descarga parcial a CPU (offloading parcial) para cuantizaciones que no quepan íntegras en VRAM.
- El runtime CUDA 12 va incluido en el binario; no es necesaria una instalación de CUDA aparte.
- Despliegue exclusivamente mediante el llama.cpp modificado incluido en el repositorio; la versión estándar de llama.cpp no puede cargar los bloques MemT.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Memoria persistente | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MemT-Qwen4-35B-A3B | 5.268.860 (safetensors) | no disponible | Sí, estado externo de ~5 MiB | Apache-2.0 | GGUF y safetensors en Hugging Face |
| Qwen4-35B-A3B (base) | no disponible | no disponible | No | Apache-2.0 | Hugging Face |
| MemT-Qwen4-35B-A3B Uncensored | no disponible | no disponible | Sí | Solo uso no comercial | Hugging Face |

## Limitaciones y advertencias

- Requiere un binario de llama.cpp modificado incluido en el repositorio; la versión estándar no carga los bloques MemT.
- Solo funciona con GPU NVIDIA: Linux x86_64 con sm_70 a sm_120 y Windows x64 en compilación de prueba limitada a sm_70 (Volta). Sin soporte para macOS ni AMD.
- Idiomas limitados a japonés e inglés según los metadatos; el rendimiento en castellano no está documentado.
- El estado de memoria es un fichero externo de ~5 MiB; su gestión, corrupción o pérdida no está cubierta en la información disponible.
- No se han publicado benchmarks, por lo que el impacto de los bloques MemT sobre las capacidades del modelo base no está cuantificado.
- Riesgo de alucinación y sesgos: no documentados en la información proporcionada.
- La edición uncensored hermana tiene licencia solo para uso no comercial; este repositorio, en cambio, es Apache-2.0.
- El tamaño del repositorio (109,3 GB) implica una descarga considerable si se quieren todas las cuantizaciones.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kabe0515/memt-Qwen4-35b-a3b
- Edición uncensored: https://huggingface.co/kabe0515/memt-Qwen4-35b-a3b-uncensored
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- MemT-Harness en GitHub: https://github.com/kabedayo/MemT-Harness
