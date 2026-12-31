# DarkMatter-X/SingleAI-Gemma

## Resumen

SingleAI-Gemma es un paquete ejecutable para Windows que empaqueta un modelo Gemma 4 E4B (variante instruct, cuantizada por Unsloth en formato GGUF Q4_K_XL con QAT) junto con el runner llama.cpp en un unico fichero `.exe` de 4.268.321.200 bytes. Lo publica el usuario DarkMatter-X en Hugging Face bajo licencia Apache 2.0 y el repositorio ocupa 4,3 GB.

El objetivo es ofrecer inferencia local de un LLM en Windows sin instalacion, sin dependencias y sin conexion a internet: basta con colocar el ejecutable en una carpeta y hacer doble clic. El programa crea dos directorios (`workspace`, unico ambito de lectura/escritura de ficheros, y `system`, donde se guarda el historial de chat) y permite elegir entre ejecucion en GPU o en CPU.

Su relevancia es practica: demuestra un patron de distribucion de modelos abiertos como binarios autocontenidos para usuarios finales, reduciendo la friccion de despliegue a cero frente a stacks como Ollama o llama.cpp compilado a mano. No obstante, el repositorio no publica pipeline, idiomas soportados ni resultados de evaluacion, y el ejecutable no esta firmado digitalmente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base: Gemma 4 E4B instruct; runner: llama.cpp) |
| Parametros totales | no disponible (la nomenclatura E4B sugiere aproximadamente 4 mil millones de parametros efectivos; no confirmado en la informacion) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | QAT 4-bit, variante Q4_K_XL (Unsloth) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (modelo y repositorio); runner llama.cpp bajo licencia MIT |
| Formato de pesos | GGUF (`gemma-4-E4B-it-qat-UD-Q4_K_XL.gguf`), empaquetado dentro de un `.exe` |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna del modelo Gemma 4 E4B en el material proporcionado: no se detallan tipo de transformer, mecanismos de atencion, datos de entrenamiento, numero de tokens ni si hubo etapas de RLHF o DPO. Lo unico documentado es que se trata de la variante instruct cuantizada con quantisation-aware training (QAT) en 4 bits y convertida a GGUF mediante Unsloth.

El componente diferencial de este repositorio no es el modelo sino el empaquetado: un ejecutable que integra el binario de llama.cpp en el commit `171527522610996f5f0acf12334e185156ca8f44` junto con los pesos GGUF. El runner expone dos modos de ejecucion (GPU, cuando el modelo cabe en la tarjeta grafica, o CPU) y restringe el acceso a ficheros a la carpeta `workspace`, sin capacidad de lanzar otros procesos ni de salir de ese directorio.

## Capacidades

- Generacion de texto conversacional en modo instruct (`gemma-4-E4B-it`), con historial de chat persistido en la carpeta `system`.
- Inferencia completamente local y offline: el ejecutable no usa internet.
- Ejecucion con aceleracion por GPU o en CPU, seleccionable por el usuario.
- Entrada y salida de ficheros limitada a la carpeta `workspace`.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de agente, razonamiento multi-paso o modo thinking: no disponibles en la informacion proporcionada.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Vision, audio u otras modalidades: no disponibles en la informacion proporcionada.

## Casos de uso

- Asistente de escritorio offline en entornos aislados: el ejecutable no requiere conexion a internet ni instalacion, por lo que encaja en maquinas de laboratorio o redes air-gapped donde no se permite descargar dependencias ni instalar runtimes.
- Procesamiento de documentos locales con confidencialidad: el modelo solo puede leer y escribir dentro de `workspace`, lo que acota el radio de accion sobre el sistema de ficheros y resulta adecuado para trabajar con borradores o notas que no deben salir de la maquina.
- Chat persistente para uso personal: el historial se guarda en `system`, permitiendo conversaciones multi-turno entre sesiones sin infraestructura adicional.
- Evaluacion rapida de un modelo cuantizado en 4 bits en equipos de desarrollo Windows: sirve para medir en primera persona el comportamiento de la cuantizacion QAT Q4_K_XL con llama.cpp sin montar un proyecto de compilacion.
- Prototipado de asistentes para usuarios no tecnicos: al ser un unico `.exe` con doble clic, permite distribuir un asistente conversacional sin explicar instalacion de Python, CUDA ni dependencias.
- Pruebas de rendimiento GPU frente a CPU: el selector de modo permite comparar latencia y throughput en el mismo equipo y modelo, util para decidir el hardware de despliegue de un proyecto mayor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Huella en disco: 4,3 GB en el repositorio (ejecutable de 4.268.321.200 bytes) mas el espacio de los directorios `workspace` y `system`.
- VRAM estimada: no disponible de forma explicita; con pesos cuantizados en 4 bits el plano de pesos ronda los 2-3 GB, a lo que hay que sumar el contexto KV, cuyo tamano no se documenta.
- GPU recomendadas: no disponibles en la informacion; el programa usa la GPU "cuando el modelo cabe" y ofrece CPU como alternativa.
- Compatibilidad con GPU de consumo: no se enumeran modelos concretos; con una cuantizacion de 4 bits de un modelo del orden de 4B de parametros es esperable que quepa en tarjetas de consumo con 6-8 GB de VRAM, pero el dato no esta confirmado en la model card.
- Opciones de despliegue: ejecutable standalone con llama.cpp embebido (commit `171527522610996f5f0acf12334e185156ca8f44`). Tambien puede obtenerse el GGUF original en `unsloth/gemma-4-E4B-it-qat-GGUF` para usarlo con llama.cpp, Ollama o vLLM en otros flujos.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se proporcionan datos de rendimiento del modelo empaquetado, por lo que no es posible comparar metricas. A nivel de formato de distribucion:

| Criterio | SingleAI-Gemma | Paquetes GGUF de Unsloth | Ollama / llama.cpp con GGUF |
|---|---|---|---|
| Formato | `.exe` autocontenido (4,3 GB) | ficheros `.gguf` sueltos | binarios + descarga de modelos |
| Instalacion | ninguna | requiere runner | requiere runtime o instalador |
| Licencia | Apache 2.0 (modelo) / MIT (runner) | segun el modelo original | MIT (software) |
| Contexto / parametros | no disponibles | depende del modelo base | depende del modelo base |

## Limitaciones y advertencias

- El ejecutable no esta firmado digitalmente: Windows mostrara la advertencia "se ha protegido el PC" y requiere "Mas informacion" -> "Ejecutar de todos modos", lo que es un vector potencial de friccion y de recelo en entornos corporativos.
- La model card no documenta pipeline, idiomas soportados, longitud de contexto ni parametros exactos: hay que consultar la ficha del modelo base (Gemma 4 E4B) para obtenerlos.
- Al no publicarse benchmarks, no hay evidencia en el repositorio sobre la calidad de la cuantizacion QAT Q4_K_XL frente al modelo en precision completa.
- Riesgo de alucinacion: inherente a cualquier LLM; no se documentan mitigaciones.
- La version de llama.cpp esta fijada a un commit concreto; no se indica politica de actualizacion ni historial de cambios del ejecutable.
- Sin firmas ni hashes publicados en la documentacion, la verificacion de integridad del binario depende del propio autor.
- El confinamiento a `workspace` limita la utilidad para tareas que requieran acceso a rutas arbitrarias del sistema.

## Enlaces

- Hugging Face: https://huggingface.co/DarkMatter-X/SingleAI-Gemma
- Modelo base cuantizado (Unsloth): https://huggingface.co/unsloth/gemma-4-E4B-it-qat-GGUF
- Licencia Apache 2.0 de Gemma 4: https://gemma.ai/resources/apache-2/
