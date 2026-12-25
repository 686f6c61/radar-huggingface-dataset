# Karglabs/KARG-35B

## Resumen

KARG-35B es una conversion cuantizada y empaquetada de Qwen3.6-35B-A3B, el modelo Mixture-of-Experts de 35 000 millones de parametros desarrollado por el equipo Qwen de Alibaba Cloud. Lo publica Karglabs, un proyecto independiente, y esta pensado como dependencia de runtime para KARG, una aplicacion de IA local para Macs con Apple silicon: el modelo se descarga automaticamente la primera vez que la app lo necesita.

El modelo parte de la conversion de 4 bits de `mlx-community` y aplica un repack de pesos al formato interno del motor de KARG, ademas de reducir aproximadamente la mitad de los expertos de 4 a 3 bits. El resultado es un repositorio de 17,5 GB con solo la parte textual del modelo, sin vision ni video, bajo licencia Apache 2.0.

Su relevancia para desarrolladores es limitada pero clara: no es un modelo utilizable en los runtimes habituales (Transformers, MLX, llama.cpp, Ollama), sino un artefacto de despliegue propietario. Quien quiera el modelo debe usar el original de Qwen o la cuantizacion de mlx-community.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts derivada de Qwen3.6-35B-A3B (reempaquetado propietario para el motor de KARG) |
| Parametros totales | 35 000 millones (heredados de Qwen3.6-35B-A3B; el repositorio no detalla el conteo tras la cuantizacion) |
| Parametros activos | No disponible en la informacion proporcionada |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Mixta: 4 bits para una parte de los expertos y 3 bits para aproximadamente la mitad de ellos |
| Idiomas soportados | No disponible (no se especifica; el tokenizer es el original de Qwen) |
| Licencia | Apache 2.0 |
| Formato de pesos | Layout propio del motor de KARG con `manifest.json` (tamanos y SHA-256 por fichero); no compatible con safetensors estandar, GGUF ni MLX |

## Arquitectura y entrenamiento

KARG-35B no es un modelo entrenado desde cero: es una derivacion de Qwen3.6-35B-A3B, un modelo Mixture-of-Experts de Alibaba Cloud. El autor no documenta los datos de entrenamiento, el numero de tokens, la composicion del dataset ni si hubo fases de RLHF o DPO; esos datos corresponden al modelo base y no aparecen en la informacion disponible.

Las modificaciones respecto a `mlx-community/Qwen3.6-35B-A3B-4bit` son tres: repack de los pesos de 4 bits al layout que lee el motor de KARG; reduccion de aproximadamente la mitad de los expertos de 4 a 3 bits, lo que ahorra espacio a costa de una posible degradacion leve de la calidad; y eliminacion de las partes de vision y video, conservando solo el modulo de texto. El tokenizer y la plantilla de chat no se han modificado. No se documentan innovaciones adicionales como decodificacion especulativa o atencion lineal en este repositorio.

## Capacidades

- Generacion de texto en el pipeline declarado (`text-generation`), limitada al modulo de texto del modelo base.
- Capacidades heredadas de Qwen3.6-35B-A3B (razonamiento, codigo, matematicas, tool calling, agentes) en la medida en que sobrevivan a la cuantizacion mixta 4/3 bits; el autor no las verifica ni las detalla.
- No incluye entrada de imagen ni video: esas capacidades del modelo base estan ausentes.
- Capacidades multilingues: no documentadas en este repositorio.
- Ejecucion exclusivamente en el motor interno de KARG sobre Apple silicon; no carga en Transformers, MLX, llama.cpp ni Ollama.

## Casos de uso

- Asistente local en Mac con Apple silicon: es el caso para el que existe el artefacto; KARG descarga los pesos automaticamente y los ejecuta en su propio motor, sin salida a la nube.
- Escritura y edicion de texto offline: para usuarios de KARG que necesitan generar o reescribir documentos sin depender de servicios externos, con los 17,5 GB de pesos en disco.
- Integracion como dependencia de aplicacion: un desarrollador que construya sobre el motor de KARG puede usar este repositorio como cache de modelo gestionada por la app, con verificacion de integridad via SHA-256 en `manifest.json`.
- Experimentacion con cuantizacion mixta 4/3 bits: util para estudiar el impacto de bajar la mitad de los expertos a 3 bits frente a la conversion uniforme de 4 bits de mlx-community.
- Distribucion reproducible en equipos de desarrollo: el manifiesto con hashes permite desplegar el mismo artefacto en varias maquinas y comprobar que no se ha alterado.
- Base para derivaciones propias: al ser Apache 2.0, se puede inspeccionar el layout y reutilizar el modelo en un motor compatible con el formato de KARG, siempre que se implemente dicho formato.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor solo advierte de que la reduccion de expertos a 3 bits "puede empeorar ligeramente algunas respuestas" respecto a la version de 4 bits.

## Requisitos de hardware

- Solo funciona en Apple silicon (Macs con chip M de Apple), segun los tags del repositorio y la model card.
- VRAM/RAM unificada estimada: el autor no la publica; el repositorio ocupa 17,5 GB en disco, por lo que se necesita al menos esa cantidad de memoria disponible mas el margen del runtime.
- GPU recomendadas: no disponible (el modelo esta orientado a GPU integrada de Apple silicon y no a A100, H100 ni RTX).
- Opciones de despliegue: unicamente el motor interno de KARG. No es compatible con vLLM, llama.cpp, Ollama, TGI, MLX ni Transformers.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad / runtime |
|---|---|---|---|---|
| KARG-35B (este repositorio) | 35B totales (MoE, base Qwen3.6-35B-A3B) | No disponible | Apache 2.0 | Solo motor de KARG en Apple silicon; 17,5 GB |
| mlx-community/Qwen3.6-35B-A3B-4bit | 35B totales (MoE) | No disponible | Apache 2.0 | MLX, Apple silicon |
| Qwen/Qwen3.6-35B-A3B | 35B totales (MoE) | No disponible | Apache 2.0 | Transformers, vLLM y otros runtimes estandar |

El principal diferencial de KARG-35B es negativo en interoperabilidad: frente a las otras dos opciones pierde vision y video, degrada parte de los expertos a 3 bits y queda atado a un runtime propietario.

## Limitaciones y advertencias

- Incompatibilidad total con runtimes estandar: no carga en Transformers, MLX, llama.cpp ni Ollama; usar el original si se necesita integracion.
- Perdida de capacidades multimodales: solo se conserva la parte de texto, sin imagen ni video.
- Degradacion de calidad asumida por el autor al bajar aproximadamente la mitad de los expertos de 4 a 3 bits.
- Riesgo de alucinacion no evaluado en este repositorio; no hay benchmarks publicados.
- Idiomas y longitud de contexto no documentados en la ficha; conviene consultar la del modelo base.
- Licencia Apache 2.0: permite uso comercial, pero KARG no esta avalado ni fabricado por Qwen ni Alibaba Cloud, segun el propio autor.
- Artefacto muy reciente (creado el 25 de diciembre de 2026) con 0 descargas y 0 likes: sin validacion de la comunidad.
- El contacto del autor es un correo personal (`karglabs@gmail.com`); no hay repositorio ni soporte formal documentado.

## Enlaces

- https://huggingface.co/Karglabs/KARG-35B
- https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- https://huggingface.co/mlx-community/Qwen3.6-35B-A3B-4bit
- https://huggingface.co/Qwen/Qwen3.6-35B-A3B/blob/main/LICENSE
