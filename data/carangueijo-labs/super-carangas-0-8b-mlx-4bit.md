# Carangueijo-Labs/Super-Carangas-0.8B-MLX-4bit

## Resumen

Super-Carangas-0.8B-MLX-4bit es una version cuantizada a 4 bits en formato MLX del modelo Super-Carangas-0.8B, desarrollado por Carangueijo-Labs. Se trata de un modelo base de aproximadamente 0,8 mil millones de parametros, orientado a portugues (con variante pt-br) e ingles, y empaquetado especificamente para su ejecucion en Apple Silicon (M1/M2/M3/M4) mediante la libreria `mlx-lm`.

El modelo deriva del checkpoint base Super-Carangas-0.8B y emplea la arquitectura Qwen3.5, segun las etiquetas del repositorio. Su relevancia practica reside en que permite inferencia local en equipos Mac con memoria unificada, sin necesidad de GPU dedicada, gracias a la cuantizacion de 4 bits del formato MLX. El repositorio ocupa 0,4 GB.

La informacion publicada es escasa: no se incluyen detalles sobre datos de entrenamiento, benchmarks ni capacidades especificas mas alla de la propia cuantizacion y el idioma.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3.5 (segun etiquetas del repositorio) |
| Parametros totales | 0,8B (aproximadamente, segun el nombre del modelo) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit (formato MLX) |
| Idiomas soportados | pt, en (incluye pt-br) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (formato MLX) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Qwen3.5, segun las etiquetas declaradas en el repositorio. Se trata de una cuantizacion a 4 bits del modelo base Super-Carangas-0.8B, realizada con la libreria MLX de Apple para ejecucion optimizada en Apple Silicon. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni sobre si se aplicaron tecnicas de RLHF o DPO en el modelo base.

La innovacion principal de esta ficha es el propio proceso de cuantizacion: la version 4-bit reduce la huella de memoria del modelo base para hacer viable su ejecucion en equipos Mac con memoria unificada, manteniendo el formato safetensors compatible con `mlx-lm`.

## Capacidades

- Generacion de texto en portugues (incluida la variante pt-br) e ingles.
- Ejecucion local en Apple Silicon mediante `mlx-lm`.
- Capacidades de razonamiento, codigo, matematicas, tool calling, agentes o vision: no disponible en la informacion proporcionada.
- Capacidades multilingues limitadas a los idiomas declarados (pt, en).

## Casos de uso

- Inferencia local en Mac: ejecutar el modelo en un equipo Apple Silicon (M1/M2/M3/M4) usando `mlx-lm` sin GPU dedicada, aprovechando la cuantizacion 4-bit para reducir el consumo de memoria unificada.
- Prototipado rapido en portugués: generar y probar respuestas en portugues (pt-br) en un entorno de desarrollo local antes de escalar a modelos mayores.
- Asistentes de texto offline: integrar el modelo en aplicaciones de escritorio para Mac que requieran generacion de texto sin conexion a servicios en la nube.
- Experimentacion educativa: usar el modelo como ejemplo practico de cuantizacion MLX y despliegue en Apple Silicon para formacion o investigacion.
- Generacion de texto en ingles y portugues en pipelines ligeros: tareas de resumen o redaccion basica en entornos con recursos limitados.
- Evaluacion de modelos base pequenos: servir como punto de partida para comparar el efecto de la cuantizacion 4-bit frente al modelo base Super-Carangas-0.8B.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: el repositorio ocupa 0,4 GB en disco; el consumo en memoria durante la inferencia no esta especificado en la informacion disponible.
- GPU recomendadas: Apple Silicon (M1/M2/M3/M4) con memoria unificada, segun la model card.
- Compatibilidad con GPU consumer NVIDIA: no disponible (el formato MLX esta orientado a Apple Silicon).
- Opciones de despliegue: `mlx-lm` (comando `uvx --from mlx-lm mlx_lm.chat --model Carangueijo-Labs/Super-Carangas-0.8B-MLX-4bit`).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de especificaciones detalladas de modelos comparables en la informacion proporcionada. Como referencia estructural, el modelo base Super-Carangas-0.8B comparte arquitectura (Qwen3.5) y tamano (0,8B), pero la comparativa de rendimiento no esta disponible.

| Modelo | Parametros | Contexto | Licencia | Formato |
|---|---|---|---|---|
| Super-Carangas-0.8B-MLX-4bit | 0,8B (aprox.) | no disponible | Apache-2.0 | safetensors (MLX 4-bit) |
| Super-Carangas-0.8B (base) | 0,8B (aprox.) | no disponible | Apache-2.0 | no disponible |

## Limitaciones y advertencias

- No se dispone de informacion sobre sesgos conocidos del modelo.
- Riesgo de alucinacion: no evaluado en la informacion disponible.
- Limitaciones de contexto: la longitud de contexto no esta declarada.
- Idiomas: solo se declaran portugues (pt, pt-br) e ingles; el rendimiento en otros idiomas no esta garantizado.
- Licencia Apache-2.0: permite uso comercial, pero se recomienda revisar los terminos completos.
- El formato MLX 4-bit esta orientado a Apple Silicon; no es directamente desplegable en GPU NVIDIA sin conversion.
- El recuento de parametros no esta verificado y no debe inferirse tamano de pesos ni VRAM a partir de el.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validacion comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/Carangueijo-Labs/Super-Carangas-0.8B-MLX-4bit
- Modelo base: https://huggingface.co/Carangueijo-Labs/Super-Carangas-0.8B
