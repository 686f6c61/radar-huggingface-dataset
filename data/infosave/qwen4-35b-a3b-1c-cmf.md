# infosave/Qwen4-35B-A3B-1C-cmf

## Resumen

Qwen4-35B-A3B-1C-cmf es un ajuste fino del modelo MoE Qwen4-35B-A3B de Qwen, publicado por el usuario infosave, especializado en la generacion de consultas para el lenguaje de consultas de 1C:Enterprise 8 (la plataforma ERP rusa). El ajuste se implementa como un "skill" CMF de 22 MB que modifica 5,26 millones de multiplicadores (uno por cada neurona de cada experto en las 40 capas), sin reentrenar los pesos base ni el router de expertos, mediante el metodo DTG-MA de la herramienta cortiq.

El modelo esta disenado para escribir consultas 1C validas a partir de un esquema de metadatos proporcionado en el mensaje del usuario, sin sustituirlas por SQL ni por el lenguaje integrado, y explicando la solucion. Es relevante porque la generacion automatica de consultas 1C es un nicho de alto valor industrial: segun la model card, el ajuste eleva la tasa de respuestas completamente correctas en dialogos retenidos del 28,8 % al 99,0 % (promedio por tipo de tarea) y del 40,1 % al 98,6 % (todos los dialogos), con perplejidad de 3,786 a 1,010.

La arquitectura es un transformer MoE con 256 expertos por capa y 8 activos por token, 40 capas, y soporte para ruso, ingles y chino. La licencia es Apache 2.0 y los pesos se distribuyen en formato CMF propietario de cortiq (no safetensors ni GGUF), con variantes cuantizadas q4tp y q2tp.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (256 expertos por capa, 8 activos por token), 40 capas |
| Parametros totales | 35B (segun el nombre del modelo base) |
| Parametros activos | 3B (segun el nombre del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | q4tp y q2tp (formato CMF); tamano del skill: 22 MB |
| Idiomas soportados | russo, ingles, chino |
| Licencia | Apache 2.0 |
| Formato de pesos | CMF (cortiq); archivos q4tp.cmf, q2tp.cmf y q4tp.mtp.cmf (cabeza de borrador) |

## Arquitectura y entrenamiento

El modelo base es Qwen4-35B-A3B, un transformer con mezcla de expertos que cuenta con 256 expertos por capa y activa 8 por token a lo largo de 40 capas. El ajuste no modifica los pesos del modelo base ni el router de expertos: en su lugar, anade un skill CMF de 22 MB que contiene 5,26 millones de multiplicadores, uno por cada neurona de cada experto en las 40 capas, insertados directamente en los pesos. El skill se entreno con el metodo DTG-MA de la herramienta cortiq.

El entrenamiento se realizo con un system prompt especifico (incluido en el repositorio como `system_prompt.txt`) y sin modo de razonamiento, por lo que la model card recomienda ejecutar con `--system` y `--no-think`. El dataset de entrenamiento, con taxonomia anotada de consultas 1C, fue proporcionado por Andrey Drusd. No se dispone de datos sobre el numero de tokens de entrenamiento ni sobre si se aplico RLHF o DPO en el ajuste.

## Capacidades

- Generacion de consultas en el lenguaje de consultas de 1C:Enterprise 8 a partir de un esquema de metadatos (objetos, campos, tablas virtuales) proporcionado en el mensaje del usuario.
- Explicacion de la solucion: las respuestas siguen el formato del dataset con secciones "Consulta", "Parametros" (con tipos) y "Por que asi".
- Razonamiento sobre metadatos 1C: interpreta registros de acumulacion, tablas virtuales de movimientos, parametros de periodo y construcciones del lenguaje de consultas.
- Generacion de texto general heredada del modelo base Qwen4-35B-A3B.
- Multilingue: ruso, ingles y chino.
- Soporte de decodificacion especulativa mediante cabeza de borrador (archivo `.mtp.cmf`), que aumenta el rendimiento de 197 a 322 tok/s en RTX PRO 6000.
- No se documenta soporte de tool calling, function calling, agentes, vision ni audio en la informacion disponible.

## Casos de uso

- Generacion asistida de consultas en 1C:Enterprise: el modelo recibe el esquema de metadatos del sistema (objetos, campos, tablas virtuales) y la tarea en lenguaje natural, y devuelve una consulta 1C valida con parametros tipados y explicacion. Es adecuado porque el ajuste eleva la correccion completa del 28,8 % al 99,0 % en dialogos retenidos.
- Migracion de informes a consultas 1C: a partir de la descripcion de un informe existente y el esquema de metadatos, el modelo produce la consulta equivalente con tablas virtuales de registros de acumulacion, reduciendo el trabajo manual de desarrollo.
- Documentacion tecnica de consultas: el formato de respuesta con secciones "Consulta", "Parametros" y "Por que asi" permite generar documentacion explicativa de consultas existentes o nuevas para equipos de desarrollo 1C.
- Formacion de desarrolladores 1C: el modelo explica por que una construccion es valida o no (por ejemplo, la diferencia entre `ВОЗР` y `ВОЗРАСТ`, o el uso de `ЕСТЬNULL`), lo que lo hace util como asistente didactico en entornos de aprendizaje.
- Integracion en pipelines de CI/CD de 1C: el modelo puede validar sintacticamente consultas generadas por otros sistemas o por desarrolladores antes de desplegarlas, usando la salida estructurada con parametros y tipos.
- Asistencia en herramientas de BI sobre 1C: para generar consultas de extraccion de datos desde registros de acumulacion y otras fuentes 1C hacia sistemas de analitica, el modelo produce consultas con tablas virtuales y manejo de periodos.
- Automatizacion de tareas de consulta en entornos 1C:Enterprise: con el system prompt y el modo `--no-think`, el modelo responde de forma determinista (con decodificacion greedy) a tareas repetitivas de generacion de consultas sobre esquemas de metadatos conocidos.

## Benchmarks y rendimiento

Resultados publicados en la model card (archivo q4tp, dialogos retenidos, 192 dialogos de la particion val del dataset, sin solapamiento con entrenamiento):

| Metrica | Base Qwen4-35B-A3B | Con skill 1C |
|---|---:|---:|
| Respuesta completa correcta (promedio por tipo de tarea) | 28,8 % | 99,0 % |
| Respuesta completa correcta (todos los dialogos) | 40,1 % | 98,6 % |
| Tokens de respuesta correctos | 77,4 % | 99,7 % |
| Pares correcto/incorrecto: el correcto es mas probable | 13,0 % | 99,4 % |
| Perplejidad de la respuesta de referencia | 3,786 | 1,010 |

Rendimiento de inferencia en RTX PRO 6000:

| Archivo | Tokens/s (sin borrador) | Tokens/s (con borrador) | Memoria de expertos en GPU |
|---|---:|---:|---:|
| q4tp | 197 | 322 | 15,7 GiB |
| q2tp | 194 | 313 | 10,7 GiB |

Ejemplos cualitativos de seis tareas fuera del dataset: la base falla en 3 de 6 (construcciones inventadas como `ПО ИТОГИ ПО ... ПЕРИОДАМИ`, `ВОЗРАСТ`, `ПО ИЗМЕНЕНИЯМ`, ausencia de `ПОМЕСТИТЬ` y de `ЕСТЬNULL`), mientras que con el skill 4 de 6 son correctas y 2 tienen errores menores (falta de `;` entre consultas de un paquete y un `ИТОГИ ПО` sobrante).

## Requisitos de hardware

- VRAM estimada para inferencia: los expertos ocupan 15,7 GiB en q4tp y 10,7 GiB en q2tp en RTX PRO 6000; el resto de la memoria depende del modelo base y del contexto.
- GPU recomendadas: RTX PRO 6000 (datos medidos: 197-322 tok/s en q4tp). No se dispone de datos para A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: no se especifica; el requisito de 15,7 GiB de expertos en q4tp sugiere que una GPU de 24 GB podria ser insuficiente o justa, pero no hay datos confirmados.
- Opciones de despliegue: cortiq (CLI `cortiq-cli` con features cuda; sin cuda soporta CPU, Vulkan y Apple Metal), version 0.9.29 o superior. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 197 tok/s en q4tp y 194 tok/s en q2tp sin borrador; 322 y 313 tok/s con la cabeza de borrador `.mtp.cmf`, medidos en RTX PRO 6000.
- Descarga: `hf download infosave/Qwen4-35B-A3B-1C-cmf qwen4-35b-a3b-1c-q4tp.cmf qwen4-35b-a3b-1c-q4tp.mtp.cmf ...`; el repositorio completo ocupa 229,7 GB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en 1C | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-1C-cmf | 35B totales / 3B activos | no disponible | 99,0 % respuestas correctas (retenido) | Apache 2.0 | Hugging Face, formato CMF |
| Qwen4-35B-A3B (base) | 35B totales / 3B activos | no disponible | 28,8 % respuestas correctas (retenido) | Apache 2.0 | Hugging Face, formato CMF |
| Otros modelos especializados en 1C | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de informacion sobre otros modelos comparables especializados en el lenguaje de consultas de 1C:Enterprise 8 en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo esta especializado en el lenguaje de consultas de 1C:Enterprise 8; su utilidad fuera de ese dominio no esta documentada y puede degradarse respecto al modelo base.
- Las consultas generadas no se ejecutan en 1C durante la evaluacion: los ejemplos se verificaron por lectura, por sintaxis y por condicion de la tarea, no por ejecucion real. Existe riesgo de errores semanticos o sintacticos no detectados.
- En los ejemplos cualitativos, el modelo con skill aun produce errores en 2 de 6 tareas (falta de `;` entre consultas de un paquete y un `ИТОГИ ПО` sobrante), por lo que la tasa de 99,0 % corresponde a dialogos retenidos del dataset y no garantiza correccion universal.
- Requiere ejecucion con el system prompt incluido (`system_prompt.txt`) y con `--no-think`; usarlo con otras configuraciones puede degradar el rendimiento.
- El formato de pesos CMF es propietario de cortiq y requiere la herramienta `cortiq-cli` (version 0.9.29 o superior); no es compatible con vLLM, llama.cpp, Ollama ni TGI segun la informacion disponible.
- El repositorio ocupa 229,7 GB, lo que implica requisitos de almacenamiento considerables.
- No se documentan sesgos conocidos, riesgos de alucinacion fuera del dominio 1C, ni limitaciones de contexto o idioma mas alla de los tres idiomas soportados.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y el skill deben cumplir tambien las condiciones de la licencia del modelo base Qwen4-35B-A3B (Apache 2.0 segun la informacion disponible).
- No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF/DPO.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/infosave/Qwen4-35B-A3B-1C-cmf
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio cortiq / CMF: https://github.com/infosave2007/cmf
- Releases de cortiq: https://github.com/infosave2007/cmf/releases
- Crate cortiq-core: https://crates.io/crates/cortiq-core
- Perfil del autor: https://huggingface.co/infosave
- Archivos base CMF: https://huggingface.co/infosave/Qwen4-35B-A3B-cmf
