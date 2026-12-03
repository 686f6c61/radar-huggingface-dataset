# dhyanam/wren-coder-7b-w4a16

## Resumen

Wren Coder 7B (W4A16) es un ajuste fino del modelo Qwen2.5-Coder-7B-Instruct desarrollado por Osian Enterprise (autor de Hugging Face `dhyanam`). Su funcion concreta es transformar componentes React en capas editables dentro de Wren, un constructor no-code de codigo abierto. No es un modelo de proposito general: es un componente especializado de un pipeline de importacion de React a un editor visual.

El modelo parte de la arquitectura Qwen2 (transformer denso) con 7.615.616.512 parametros y se distribuye cuantizado en formato W4A16 mediante `compressed-tensors`, con pesos en safetensors. El repositorio ocupa 5.6 GB, lo que permite servirlo en una GPU de 16 GB con vLLM. La licencia es Apache-2.0, heredada del modelo base de Alibaba Cloud.

Su relevancia es acotada pero clara: demuestra el patron de especializar un coder de 7B para una tarea estructurada (parseo de JSX a un esquema de capas editable) y desplegarlo en hardware modesto. Para el blog resulta interesante como caso de fine-tuning de tarea unica sobre Qwen2.5-Coder y como ejemplo de cuantizacion W4A16 lista para vLLM. No hay informacion publica sobre el dataset de ajuste, los idiomas soportados ni resultados de evaluacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Qwen2) |
| Parametros totales | 7.615.616.512 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 8192 tokens en el ejemplo de despliegue con vLLM (el maximo nativo del modelo base no se documenta en la informacion disponible) |
| Tipos de cuantizacion | W4A16 (pesos 4 bits, activaciones 16 bits) via `compressed-tensors`; existe una version GGUF en el repositorio `dhyanam/wren-react-import-7b-r2` |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (cuantizacion `compressed-tensors`); GGUF en repositorio separado |

## Arquitectura y entrenamiento

El modelo es un ajuste fino supervisado del checkpoint Qwen2.5-Coder-7B-Instruct, un transformer denso de 7.6 mil millones de parametros de la familia Qwen2. La model card no detalla el proceso de entrenamiento: no se especifica el numero de tokens de ajuste, la composicion del dataset, si hubo RLHF o DPO, ni hiperparametros. La unica informacion tecnica concreta es la tarea objetivo (conversion de componentes React a capas editables del editor Wren) y la etiqueta `react` en los metadatos, que sugiere un corpus de pares componente React / representacion de capas.

La innovacion tecnica destacable no esta en la arquitectura, sino en el empaquetado: la version W4A16 emplea `compressed-tensors` para cuantizar pesos a 4 bits manteniendo activaciones en 16 bits, lo que reduce el peso del repositorio a 5.6 GB y permite servir el modelo con vLLM en una GPU de 16 GB usando `--max-model-len 8192 --enforce-eager`. El autor ofrece ademas una variante GGUF para ejecucion local en portatil mediante Ollama o LM Studio. No se documentan tecnicas de decodificacion especulativa, atencion lineal ni otras optimizaciones de inferencia.

## Capacidades

- Conversion de componentes React (JSX) en capas editables para el editor no-code Wren, que es la funcion principal y practicamente exclusiva del ajuste.
- Generacion de codigo y comprension de JavaScript/JSX, heredadas del modelo base Qwen2.5-Coder-7B-Instruct.
- Razonamiento multi-paso orientado a la tarea: interpretar la estructura de un componente y mapearla a un esquema de capas.
- Capacidad de tool calling y function calling heredada del modelo base; no se documenta si el ajuste la preserva o la degrada.
- Capacidades multilingues: no documentadas para este checkpoint; las del modelo base no se trasladan necesariamente tras el ajuste.
- No se documentan capacidades de vision, audio ni modo de razonamiento explicito con etiquetas think.

## Casos de uso

- Importacion de React a Wren: el modelo recibe el codigo de un componente React y devuelve la representacion de capas editable del editor. Es el caso de uso para el que fue entrenado y el unico documentado por el autor.
- Migracion de proyectos React a un constructor visual: procesar por lotes los componentes de un repositorio y generar capas editables para que un equipo de diseno pueda modificarlas sin tocar codigo.
- Servicio de conversion en servidor con vLLM: desplegar el modelo en una GPU de 16 GB con contexto de 8192 tokens y exponerlo como endpoint interno del backend de Wren para conversiones bajo demanda.
- Prototipado local en portatil: usar la variante GGUF con Ollama o LM Studio para probar la conversion de componentes sin infraestructura GPU dedicada.
- Generacion de codigo React asistida: aprovechar la base Qwen2.5-Coder para tareas de autocompletado o refactor de componentes, aunque sin garantia de que el ajuste no haya degradado esta capacidad.
- Evaluacion de pipelines de no-code: emplear el modelo como referencia para medir la calidad de la conversion automatica de codigo a representaciones visuales en herramientas de bajo codigo.
- Base para nuevos ajustes de tarea: partir de este checkpoint cuantizado como ejemplo de fine-tuning especializado sobre Qwen2.5-Coder para dominios estructurados similares (Vue, Svelte).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el autor indica que la version W4A16 se sirve en una GPU de 16 GB con vLLM; el repositorio pesa 5.6 GB, por lo que la VRAM efectiva depende de la longitud de contexto (8192 tokens configurados) y del tamaño de lote.
- GPU recomendadas: cualquier GPU con al menos 16 GB de VRAM para el despliegue con vLLM tal como lo documenta el autor; no se especifican modelos concretos (A100, H100, RTX 4090).
- GPU de consumo: cabe en tarjetas de 16 GB o mas (por ejemplo, RTX 4080/4090 de 16-24 GB) segun la indicacion del autor; para equipos sin GPU se ofrece la variante GGUF en Ollama o LM Studio.
- Opciones de despliegue: vLLM (comando documentado: `vllm serve dhyanam/wren-coder-7b-w4a16 --max-model-len 8192 --enforce-eager`), Ollama y LM Studio mediante el GGUF de `dhyanam/wren-react-import-7b-r2`. No se documenta soporte de TGI ni llama.cpp directo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Wren Coder 7B W4A16 | 7.615.616.512 | 8192 en despliegue documentado | Apache-2.0 | Hugging Face (61 descargas) | Ajuste especializado en React a capas Wren; cuantizado W4A16 |
| Qwen2.5-Coder-7B-Instruct | 7.6B (aprox.) | no disponible en la informacion proporcionada | Apache-2.0 | Hugging Face (modelo base) | Modelo general de codigo; sin especializacion en no-code |
| Wren React Import 7B R2 | no disponible | no disponible | no disponible | Hugging Face (repo del mismo autor) | Variante con GGUF para portatil; relacion exacta con este checkpoint no documentada |

No se dispone de datos de rendimiento comparado entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Especializacion estrecha: el ajuste esta orientado a la conversion de React a capas de Wren; su calidad fuera de esa tarea no esta evaluada y puede ser inferior a la del modelo base.
- Sin datos de evaluacion: no hay benchmarks, ni comparacion con el modelo base, ni metricas de calidad de conversion publicadas.
- Sesgos: no documentados; al heredar el modelo base de Qwen, arrastra los sesgos de sus datos de entrenamiento, que tampoco se detallan.
- Riesgo de alucinacion: alto en tareas de generacion de codigo fuera de dominio y posible en la propia conversion si el componente React usa patrones no vistos en el ajuste.
- Idiomas: no se declaran idiomas soportados; no se puede asumir el multilingusimo del modelo base tras el ajuste.
- Contexto: el despliegue documentado limita a 8192 tokens; componentes React muy grandes pueden truncarse.
- Licencia: Apache-2.0 permite uso comercial, pero el autor no ofrece garantias sobre el modelo ni sobre la exactitud de las conversiones en produccion.
- Madurez: 61 descargas y 0 likes en el momento de la consulta; es un artefacto reciente y poco validado por la comunidad.
- Dependencia de ecosistema: el modelo esta acoplado al editor Wren y a su esquema de capas; reutilizarlo fuera de ese pipeline requiere conocer dicho esquema.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dhyanam/wren-coder-7b-w4a16
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-7B-Instruct
- Repositorio con GGUF: https://huggingface.co/dhyanam/wren-react-import-7b-r2/tree/main/gguf
- Repositorio de Wren: https://github.com/dhyanamgit/wren
- Guia de configuracion de IA de Wren: https://github.com/dhyanamgit/wren/blob/main/docs/WREN-AI.md
