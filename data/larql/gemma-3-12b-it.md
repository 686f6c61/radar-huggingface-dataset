# larql/gemma-3-12b-it

## Resumen

`larql/gemma-3-12b-it` es un contenedor VINDEX3 publicado por el usuario larql que empaqueta los pesos BF16 sin modificar de `google/gemma-3-12b-it` (el modelo instructivo de 12.000 millones de parametros de Google) junto con la estructura del modelo representada como un grafo ejecutable e inspeccionable para el runtime LARQL. No se trata de un fine-tune ni de una cuantizacion: el autor indica que los pesos son los originales de Google, verificados frente al commit `96b6f1eccf38110c56df3a15bffe176da04bfd80` del repositorio base, con digests documentados en `PROVENANCE.md`.

El problema que resuelve es de infraestructura de inspeccion y ejecucion: LARQL permite cargar el modelo y a la vez observar su estructura interna (etiqueta de tags `vindex3`, comando `vindex3 observe`), algo que no ofrece un checkpoint estándar en safetensors. El repositorio ocupa 24,4 GB, coherente con los pesos en BF16 de un modelo de 12B.

Es relevante ahora por su fecha de actualizacion (24 de diciembre de 2026) y porque demuestra un patron de distribucion alternativo a GGUF o safetensors, con servidor compatible con la API de OpenAI incluido (`larql serve`). El numero de descargas y de likes registrados es 0, por lo que no hay evidencia publica de adopcion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No detallada en la informacion disponible (heredada de `google/gemma-3-12b-it`) |
| Parametros totales | 12B (segun el nombre del modelo base) |
| Parametros activos | No disponible (no consta que sea MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | No disponible; el contenedor incluye pesos BF16 sin modificar |
| Idiomas soportados | No disponible |
| Licencia | Gemma Terms of Use (`license: gemma`) |
| Formato de pesos | Contenedor VINDEX3 para LARQL (no safetensors ni GGUF) |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna del modelo; se limita a indicar que se trata de una codificacion de `google/gemma-3-12b-it` en un contenedor VINDEX3 para LARQL. Segun el autor, el contenedor incluye los pesos BF16 originales sin modificar mas la estructura del modelo como grafo ejecutable e inspeccionable. No se aportan datos sobre numero de tokens de entrenamiento, composicion del dataset, ni fases de RLHF o DPO, porque este repositorio no entrena: repaqueta.

El unico detalle tecnico diferencial anotado es que el contenedor transporta tambien los pesos de vision del modelo base, aunque la build de LARQL referenciada no admite entrada de imagen ni de audio para este modelo. La codificacion se realizo desde el commit `96b6f1eccf38110c56df3a15bffe176da04bfd80` del repositorio de Google, con verificacion y digests en `PROVENANCE.md`.

## Capacidades

- Generacion de texto: comandos `run`, `chat` y `serve` (API compatible con OpenAI) segun la model card.
- Consultas en LQL, el lenguaje de consulta propio de LARQL.
- Inspeccion estructural mediante `vindex3 observe`, que expone el grafo del modelo.
- Vision y audio: los pesos estan en el contenedor, pero la build de LARQL no admite entrada de imagen ni de audio para este modelo.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible (idiomas no declarados en el repositorio).
- Modo de razonamiento extendido: no disponible en la informacion proporcionada.

## Casos de uso

- Inspeccion de mecanismos internos: investigadores que necesitan examinar la estructura del modelo (capas, componentes del grafo) mientras lo ejecutan, mediante `vindex3 observe`, sin converter los pesos a otro formato.
- Servidor local con API compatible con OpenAI: desplegar `larql serve gemma-3-12b-it --port 8080` para sustituir llamadas a una API remota en prototipos de aplicaciones de chat.
- Prototipado rapido por linea de comandos: `larql pull` y `larql run` permiten probar el modelo en una sola instruccion, util para validar prompts antes de montar infraestructura.
- Consultas estructuradas sobre el modelo con LQL: analisis reproducibles de la estructura del modelo para documentacion tecnica o auditoria de pesos.
- Verificacion de procedencia: equipos que necesitan comprobar que los pesos corresponden al commit exacto de Google, apoyandose en `PROVENANCE.md` y los digests publicados.
- Base para experimentos de interpretabilidad comparada: al mantener los pesos BF16 sin modificar y anadir un grafo consultable, sirve como referencia frente a versiones cuantizadas del mismo modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye MMLU, HumanEval, GSM8K ni ninguna otra metrica, ni datos de latencia o throughput.

## Requisitos de hardware

- VRAM estimada: no disponible en la informacion proporcionada. Como referencia de calculo, 12B parametros en BF16 equivalen a unos 24 GB solo en pesos, lo que coincide con el tamano del repositorio (24,4 GB); no hay datos de cuantizacion ofrecidos por este repositorio.
- GPU recomendadas: no disponible. Por el volumen de pesos en BF16, encajan GPU de 24 GB o mas (por ejemplo A100 40/80 GB o H100), pero el autor no publica requisitos.
- GPU de consumo: no confirmado. Con 24 GB de pesos en BF16 no cabe en tarjetas de 16 GB sin cuantizar, y este contenedor no ofrece variantes cuantizadas.
- Opciones de despliegue: LARQL (`larql run`, `larql serve` con API compatible con OpenAI). No se mencionan vLLM, llama.cpp, Ollama ni TGI, y el formato VINDEX3 no es compatible con ellos segun la informacion disponible.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| `larql/gemma-3-12b-it` | 12B | No disponible | VINDEX3 (LARQL) | Gemma Terms of Use | Pesos BF16 de Google sin modificar mas grafo inspeccionable; 0 descargas |
| `google/gemma-3-12b-it` | 12B | No disponible en esta informacion | No disponible en esta informacion | Gemma Terms of Use | Modelo base original del que deriva el contenedor |
| Otras alternativas de 12B | No disponible | No disponible | No disponible | No disponible | No se han proporcionado datos de modelos comparables |

## Limitaciones y advertencias

- Dependencia de un runtime especifico: el formato VINDEX3 solo se carga con LARQL, por lo que no es directamente utilizable en vLLM, llama.cpp, Ollama ni TGI segun la informacion disponible.
- Sin datos de rendimiento: no hay benchmarks ni mediciones de latencia que permitan comparar calidad con el modelo base u otras alternativas.
- Vision y audio no operativos en esta build: los pesos existen en el contenedor, pero LARQL no admite esas entradas para este modelo.
- Licencia restrictiva: se aplican los Gemma Terms of Use, incluida la seccion 3.2 de restricciones de uso y la Gemma Prohibited Use Policy; el contenedor redistribuye pesos de Google sin modificar y el uso o redistribucion implica aceptar esos terminos.
- Sesgos y alucinacion: no hay informacion especifica en el repositorio; al conservar los pesos originales, cabe esperar el comportamiento del modelo base, pero no se documenta.
- Idiomas y contexto: no declarados, por lo que no se puede garantizar cobertura multilingue ni una ventana concreta.
- Adopcion nula registrada: 0 descargas y 0 likes en el momento de la consulta, sin senales de mantenimiento mas alla de la actualizacion del 24 de diciembre de 2026.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/larql/gemma-3-12b-it
- Modelo base: https://huggingface.co/google/gemma-3-12b-it
- Proyecto VINDEX3: https://vindex3.org
- Runtime LARQL: https://github.com/chrishayuk/larql
- Terminos de uso de Gemma: https://ai.google.dev/gemma/terms
- Politica de uso prohibido de Gemma: https://ai.google.dev/gemma/prohibited_use_policy
