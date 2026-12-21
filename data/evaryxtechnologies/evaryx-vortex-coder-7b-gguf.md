# EvaryxTechnologies/Evaryx-Vortex-Coder-7B-GGUF

## Resumen

Evaryx Vortex Coder 7B GGUF es la version cuantizada en formato GGUF del modelo Evaryx-Vortex-Coder-7B, desarrollado por Evaryx Technologies (fundada por Evans Njoabuzina). Se trata de un modelo de generacion de texto orientado a programacion, ingenieria de software, function calling y uso de herramientas, con etiquetas que lo vinculan a la familia Qwen2.5-Coder. El repositorio proporciona pesos cuantizados en Q4_K_M (4,68 GB) listos para ejecutarse en local con Ollama, LM Studio, Cline, Roo Code, Continue o aplicaciones moviles como PocketPal AI y Layla.

El modelo cuenta con 7.615.616.512 parametros segun los metadatos del Hub y esta publicado bajo licencia Apache 2.0, lo que permite uso comercial y personal sin restricciones de pago. Su propuesta principal es ofrecer un agente de codigo autonomo con soporte de tool calling ejecutable 100 % en local, sin claves de API ni suscripciones, en equipos con 8 GB o mas de RAM. El repositorio acumula 532 descargas y 1 like en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen2, segun etiquetas `qwen2` y `qwen2.5-coder`); detalles internos no disponibles |
| Parametros totales | 7.615.616.512 (aproximadamente 7,6 B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4_K_M (4,68 GB); no se listan otras cuantizaciones en la informacion disponible |
| Idiomas soportados | Ingles (`en` segun la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repositorio cuantizado); pesos completos 16-bit en el repositorio base |

## Arquitectura y entrenamiento

La informacion disponible indica que el modelo deriva de la familia Qwen2.5-Coder y usa una arquitectura transformer con etiquetas `qwen2` y `qwen2.5-coder`. No se han publicado en la informacion proporcionada detalles sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF, DPO o ajuste por instrucciones. Tampoco se documentan innovaciones tecnicas especificas como decodificacion especulativa o atencion lineal.

El repositorio GGUF es una conversion cuantizada del modelo base EvaryxTechnologies/Evaryx-Vortex-Coder-7B. La cuantizacion Q4_K_M reduce el peso a 4,68 GB, lo que permite ejecutar el modelo en equipos con 8 GB o mas de RAM o VRAM. No se dispone de informacion sobre el proceso de cuantizacion, calibracion o perdida de calidad asociada.

## Capacidades

- Generacion de texto y codigo en ingles, orientada a tareas de ingenieria de software.
- Soporte de function calling y tool use, con enfasis en llamadas a herramientas en JSON estricto segun la model card.
- Uso como agente de codigo autonomo en entornos como Cline, Roo Code o Continue.dev.
- Capacidad de scaffolding de aplicaciones, refactorizacion de archivos y depuracion de errores en local.
- Modo conversacional (`conversational`) y compatible con endpoints.
- Ejecucion 100 % offline en portatiles, Macs con Apple Silicon, GPU NVIDIA/AMD y telefonos modernos con 8 GB o mas de RAM.
- Capacidades multilingues: solo ingles documentado; no se indica soporte de otros idiomas.

## Casos de uso

- Agente de codigo en VS Code: integrado con Cline, Roo Code o Continue.dev mediante Ollama, el modelo puede generar scaffolding de aplicaciones, refactorizar archivos y depurar errores sin conexion a servicios en la nube.
- Asistente de programacion offline en portatil: con 4,68 GB en Q4_K_M y unos 5,5-6,5 GB de RAM/VRAM, puede ejecutarse en portatiles de 8 GB o mas para tareas de autocompletado y generacion de codigo en entornos sin internet.
- Automatizacion de tool calling en pipelines locales: su soporte de function calling en JSON estricto permite invocar herramientas y scripts desde un agente local en flujos de CI/CD o tareas de automatizacion.
- Desarrollo en movilidad: mediante PocketPal AI o Layla en Android/iOS, el modelo permite codificar o depurar desde el telefono sin conexion.
- Prototipado rapido de aplicaciones: la capacidad de scaffolding permite generar estructuras de proyecto y archivos base en cuestiones de minutos en local.
- Educacion y formacion en programacion: al ejecutarse sin coste de API y bajo licencia Apache 2.0, es adecuado para entornos docentes con recursos limitados.
- Depuracion asistida de errores: el modelo puede analizar mensajes de error y proponer correcciones dentro del editor, manteniendo el codigo en local sin enviarlo a terceros.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia con Q4_K_M: aproximadamente 5,5-6,5 GB.
- GPU recomendadas: no se especifican modelos concretos; la model card menciona GPU NVIDIA/AMD, Apple Silicon Macs y telefonos modernos con 8 GB o mas de RAM.
- Cabe en GPU consumer: si, en equipos con 8 GB o mas de VRAM o memoria unificada; no se detallan modelos concretos como RTX 4090.
- Opciones de despliegue: Ollama (`ollama run hf.co/EvaryxTechnologies/Evaryx-Vortex-Coder-7B-GGUF:Q4_K_M`), LM Studio, Cline, Roo Code, Continue.dev, PocketPal AI y Layla.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Evaryx Vortex Coder 7B GGUF | 7,6 B | No disponible | Apache 2.0 | GGUF (Q4_K_M) | Orientado a coding y tool calling, ejecucion offline |
| Qwen2.5-Coder 7B | No disponible en la informacion | No disponible | No disponible en la informacion | No disponible en la informacion | Familia referenciada en las etiquetas del modelo |
| Alternativas de 7B para coding local | No disponible | No disponible | No disponible | GGUF | No se dispone de datos comparativos en la informacion proporcionada |

No se dispone de datos suficientes en la informacion proporcionada para establecer una comparativa cuantitativa con alternativas concretas.

## Limitaciones y advertencias

- Solo se documenta soporte de ingles; el rendimiento en castellano u otros idiomas no esta verificado.
- No se han publicado benchmarks, por lo que el rendimiento real en tareas de codigo, matematicas o razonamiento no esta cuantificado.
- La cuantizacion Q4_K_M puede introducir perdida de calidad respecto a los pesos completos de 16 bits; no se documenta el impacto.
- No se dispone de informacion sobre sesgos conocidos, riesgo de alucinacion o limitaciones de contexto.
- La longitud de contexto no esta disponible, lo que dificulta planificar tareas con ventanas largas.
- Aunque la licencia Apache 2.0 permite uso comercial, el modelo base y su procedencia (familia Qwen2.5-Coder) deben verificarse para cumplir con las condiciones de la licencia original.
- El repositorio tiene un numero bajo de descargas (532) y likes (1), lo que limita la validacion comunitaria del modelo.
- La model card no detalla el proceso de entrenamiento ni las tecnicas de alineacion aplicadas.

## Enlaces

- Repositorio GGUF: https://huggingface.co/EvaryxTechnologies/Evaryx-Vortex-Coder-7B-GGUF
- Modelo base: https://huggingface.co/EvaryxTechnologies/Evaryx-Vortex-Coder-7B
- Organizacion: https://huggingface.co/EvaryxTechnologies
- Ollama: https://ollama.com
- Cline: no disponible
- Roo Code: no disponible
- Continue.dev: no disponible
- PocketPal AI: no disponible
- Layla: no disponible
