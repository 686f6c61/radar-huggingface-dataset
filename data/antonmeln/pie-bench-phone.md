# antonmeln/pie-bench-phone

## Resumen

`antonmeln/pie-bench-phone` no es un modelo de lenguaje entrenado desde cero, sino un repositorio de artefactos empaquetados para la aplicacion Pie Bench en plataformas Apple. Contiene cuatro artefactos en formato `.metal.zt` generados con el comando `pie model import <repo> --deployment <sku>` sobre el commit `fdc91d79` de la herramienta Pie, y esta pensado para que la app descargue el fichero correspondiente a su propia compilacion desde la ruta `metal/<pie commit>/<artifact>.metal.zt`.

Los pesos subyacentes no son propios del autor: se reempaquetan modelos ya publicados por `mlx-community` en cuantizacion de 4 bits. En concreto, el repositorio agrupa Qwen3.5-0.8B, Qwen3.5-4B, Gemma-4-E2B-it y Gemma-4-E4B-it, todos en variante MLX de 4 bits. El autor indica explicitamente que los pesos pertenecen a los modelos de origen y que sus licencias respectivas se aplican al uso de cada artefacto.

La relevancia de este repositorio es por tanto operativa mas que de investigacion: sirve como canal de distribucion de modelos pequenos optimizados para inferencia en dispositivos Apple mediante el backend Metal de Pie. El tamano del repo (19,4 GB) refleja la suma de los cuatro artefactos empaquetados, no un unico modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (artefactos empaquetados de modelos de origen; no se detalla en la model card) |
| Parametros totales | no disponible como conjunto; los artefactos corresponden a modelos de 0,8B, 4B, E2B y E4B |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits (sufijo `mlx4` en los artefactos; `u4g64` en los identificadores de despliegue) |
| Idiomas soportados | no disponible |
| Licencia | `other` (se aplican las licencias de los modelos de origen) |
| Formato de pesos | `.metal.zt` (artefacto Pie para backend Metal); origen en MLX de 4 bits |

## Arquitectura y entrenamiento

No se proporciona informacion sobre la arquitectura interna ni sobre el proceso de entrenamiento de los modelos subyacentes en la model card de este repositorio. El contenido es un empaquetado de artefactos: el autor ejecuto `pie model import` sobre cuatro repositorios de `mlx-community` y genero ficheros `.metal.zt` con identificadores de despliegue del tipo `qwen35-d0.8b-u4g64-kv-bf16`, `qwen35-d4b-u4g64-kv-bf16`, `gemma4-e2b-u4g64-kv-bf16` y `gemma4-e4b-u4g64-kv-bf16`. Estos identificadores sugieren cuantizacion de pesos en grupos de 64 (`u4g64`) y cache KV en bfloat16 (`kv-bf16`), aunque la model card no lo confirma de forma explicita.

Los modelos de origen son Qwen3.5-0.8B y Qwen3.5-4B (familia Qwen) y Gemma-4-E2B-it y Gemma-4-E4B-it (familia Gemma, variantes con sufijo E). No hay datos en la informacion proporcionada sobre numero de tokens de entrenamiento, composicion del dataset, RLHF/DPO ni innovaciones tecnicas de decodificacion. Cualquier detalle de arquitectura o entrenamiento debe consultarse en las model cards de los repositorios de origen enlazados.

## Capacidades

- Distribucion de modelos para inferencia local en dispositivos Apple mediante el backend Metal de la aplicacion Pie Bench.
- Incluye modelos de distinto tamano (0,8B, 4B, E2B, E4B) para adaptarse a distintos presupuestos de memoria y latencia en telefono.
- Los modelos de origen son instructivos (sufijo `-it` en Gemma-4-E2B/E4B y variantes MLX de Qwen3.5), por lo que se espera soporte de generacion de texto e instrucciones, aunque la model card no lo detalla.
- No se documentan en este repositorio capacidades de tool calling, agentes, vision, audio ni modo de razonamiento.
- Capacidades multilingues: no disponible.

## Casos de uso

- Inferencia local en iPhone o iPad: la app Pie Bench descarga el artefacto `.metal.zt` correspondiente a su build y ejecuta el modelo en el dispositivo usando Metal, sin depender de servidores externos.
- Prototipado de asistentes conversacionales offline: los artefactos de 0,8B y E2B permiten respuestas rapidas en dispositivos con poca memoria, utiles para demos de chat sin conexion.
- Evaluacion comparativa de modelos pequenos en hardware Apple: al reunir cuatro modelos en un mismo formato de empaquetado, facilita probar Qwen3.5 frente a Gemma-4 en el mismo entorno de inferencia.
- Aplicaciones de accesibilidad con procesamiento en dispositivo: modelos de 4B o E4B en cuantizacion de 4 bits permiten tareas de resumen o reescritura sin enviar datos a la nube.
- Integracion en pipelines de distribucion de modelos: el esquema de rutas `metal/<pie commit>/<artifact>.metal.zt` permite versionar artefactos por commit de la herramienta Pie y servir la version correcta a cada build de la app.
- Pruebas de regresion de la app Pie Bench: los cuatro artefactos cubren distintos tamanos y familias, lo que permite validar el backend Metal con cargas diversas antes de publicar una version.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita. El repo completo ocupa 19,4 GB, pero cada artefacto individual es una fraccion de ese total; el tamano exacto por fichero no se detalla.
- Los artefactos estan orientados a hardware Apple con soporte Metal (iPhone, iPad y presumiblemente Apple Silicon), no a GPU NVIDIA.
- No se indica compatibilidad con A100, H100 ni RTX 4090; el formato `.metal.zt` es especifico del backend Metal de Pie.
- Opciones de despliegue: aplicacion Pie Bench (descarga de artefactos `.metal.zt`). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Formato |
|---|---|---|---|---|---|
| pie-bench-phone (Qwen3.5-0.8B) | 0,8B | no disponible | 4 bits | other (la del origen) | `.metal.zt` |
| pie-bench-phone (Qwen3.5-4B) | 4B | no disponible | 4 bits | other (la del origen) | `.metal.zt` |
| pie-bench-phone (Gemma-4-E2B-it) | E2B | no disponible | 4 bits | other (la del origen) | `.metal.zt` |
| pie-bench-phone (Gemma-4-E4B-it) | E4B | no disponible | 4 bits | other (la del origen) | `.metal.zt` |

No se dispone de datos de rendimiento ni de modelos comparables alternativos en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo entrenado por el autor: los pesos pertenecen a `mlx-community/Qwen3.5-0.8B-4bit`, `mlx-community/Qwen3.5-4B-4bit`, `mlx-community/gemma-4-e2b-it-4bit` y `mlx-community/gemma-4-e4b-it-4bit`, y sus licencias se aplican individualmente.
- La licencia declarada es `other`, sin texto de licencia en la model card; es imprescindible revisar la licencia de cada modelo de origen antes de un uso comercial.
- El formato `.metal.zt` esta atado al commit `fdc91d79` de Pie y al backend Metal; no es portable a otros runtimes sin reconversion.
- No hay informacion sobre sesgos, riesgo de alucinacion, limitaciones de contexto o idioma en la informacion disponible.
- El repositorio tiene 0 descargas y 0 likes, y no se ha publicado pipeline ni evaluacion; su madurez y soporte son limitados.
- Los resultados de busqueda web proporcionados no guardan relacion con el modelo (tratan sobre un supermercado Lidl en Evry) y no aportan informacion tecnica utilizable.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/antonmeln/pie-bench-phone
- Modelo de origen Qwen3.5-0.8B-4bit: https://huggingface.co/mlx-community/Qwen3.5-0.8B-4bit
- Modelo de origen Qwen3.5-4B-4bit: https://huggingface.co/mlx-community/Qwen3.5-4B-4bit
- Modelo de origen Gemma-4-E2B-it-4bit: https://huggingface.co/mlx-community/gemma-4-e2b-it-4bit
- Modelo de origen Gemma-4-E4B-it-4bit: https://huggingface.co/mlx-community/gemma-4-e4b-it-4bit
