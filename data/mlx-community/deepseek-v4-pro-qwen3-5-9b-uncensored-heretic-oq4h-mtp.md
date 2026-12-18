# mlx-community/DeepSeek-V4-Pro-Qwen3.5-9B-UNCENSORED-heretic-oQ4h-mtp

## Resumen

DeepSeek-V4-Pro-Qwen3.5-9B-UNCENSORED-heretic-oQ4h-mtp es una cuantizacion mixta en formato MLX publicada por mlx-community a partir de un checkpoint de 9.653B parametros logicos etiquetado como Qwen3.5-9B, con el sufijo "UNCENSORED-heretic" que indica un ajuste orientado a reducir los rechazos del modelo base. El repositorio pesa 13,1 GB e incluye pesos en safetensors para la libreria MLX (Apple Silicon), con un promedio efectivo de 5,405 bits por peso y un total almacenado de 6,075 GiB.

La relevancia practica esta en el esquema de cuantizacion: mezcla formatos affine y trellis en 4, 5 y 6 bits por tensor, mantiene 0,491B parametros en BF16 y anade una cabeza MTP (multi-token prediction) de 0,243B, ademas de un modulo de vision de 0,456B. Es un artefacto de despliegue local, no un modelo nuevo: no se documentan datos de entrenamiento, licencia, idiomas ni evaluaciones.

La ficha se limita a lo verificable en la informacion disponible; los apartados sin datos se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5) con cabeza MTP y modulo de vision; detalles no disponibles |
| Parametros totales | 9,653B logicos (8,954B lenguaje, 0,456B vision, 0,243B MTP) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Mixta: affine 4/5/6 bits (grupo 64), trellis 4/5/6 bits (escala por fila), BF16; media efectiva 5,405 bits/peso |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (libreria mlx) |

## Arquitectura y entrenamiento

El checkpoint base se identifica como Qwen3.5-9B, pero la model card no describe la arquitectura interna (atencion, capas, normalizacion) ni el proceso de entrenamiento: no hay numero de tokens, composicion del dataset, ni indicacion de RLHF o DPO. Tampoco se documenta el ajuste "heretic" que da nombre al modelo, mas alla del sufijo "UNCENSORED".

Lo unico documentado es la cuantizacion: realizada con oQ de oMLX v0.8.6rc2, con distribucion de 1,157B en affine 4-bit (11,981%), 2,634B en trellis 4-bit (27,287%), 0,077B en affine 5-bit (0,793%), 4,161B en trellis 5-bit (43,103%), 1,017B en affine 6-bit (10,537%), 0,117B en trellis 6-bit (1,217%) y 0,491B en BF16 (5,083%). El almacenamiento se reparte en 5,044 GiB para el modelo de lenguaje, 0,849 GiB para vision y 0,181 GiB para la cabeza MTP. La cabeza MTP sugiere soporte de decodificacion especulativa, aunque no se detalla su funcionamiento en la card.

## Capacidades

- Generacion de texto en un modelo de 9,653B parametros logicos.
- Modulo de vision incluido (0,456B), lo que apunta a entrada de imagenes, sin detalles de resolucion ni tareas soportadas.
- Cabeza MTP (0,243B) orientada a prediccion multi-token y, presumiblemente, decodificacion especulativa.
- Ajuste "UNCENSORED-heretic": el autor indica que reduce rechazos, sin especificar metodologia ni alcance.
- Tool calling, function calling y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Modo thinking, audio u otras capacidades especiales: no disponible.

## Casos de uso

- Inferencia local en Apple Silicon: el formato MLX y el peso de 6,075 GiB permiten cargar el modelo en Macs con memoria unificada de 16-32 GB mediante la libreria MLX, sin GPU dedicada.
- Prototipado de asistentes conversacionales en local: el checkpoint puede usarse para pruebas de dialogo con contexto no especificado, siempre que el desarrollador valide el comportamiento del ajuste "heretic".
- Experimentos de cuantizacion mixta: la distribucion affine/trellis por tensor sirve como referencia para evaluar el impacto de 4, 5 y 6 bits en calidad frente a BF16.
- Evaluacion de decodificacion especulativa: la cabeza MTP permite comparar latencia con y sin prediccion multi-token en pipelines MLX.
- Pruebas de vision-lenguaje: el modulo de vision de 0,456B habilita experimentos de descripcion de imagenes o VQA, sujeto a validacion propia.
- Investigacion sobre alineacion y censura: el ajuste "UNCENSORED" es util para estudiar como cambia la tasa de rechazo respecto al modelo base, con las cautelas del caso.
- Despliegue en entornos sin conexion: al ser un artefacto local de 13,1 GB, puede ejecutarse en equipos aislados para tareas de generacion de texto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 6,075 GiB de pesos mas overhead de ejecucion; en la practica, al menos 8-10 GB de memoria unificada para inferencia comoda.
- GPU recomendadas: hardware Apple Silicon (M1/M2/M3/M4 y variantes Pro/Max/Ultra), por el formato MLX; no se documenta soporte CUDA.
- Cabe en GPU consumer: si, en Macs con 16 GB o mas de memoria unificada; no hay datos para RTX 4090, A100 ni H100.
- Opciones de despliegue: libreria MLX y oMLX; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| DeepSeek-V4-Pro-Qwen3.5-9B-UNCENSORED-heretic-oQ4h-mtp | 9,653B logicos | no disponible | MLX safetensors, 5,405 bits/peso | no disponible | Incluye vision y MTP |
| Modelo base Qwen3.5-9B | no disponible | no disponible | no disponible | no disponible | Referencia nominal del checkpoint |
| Alternativas de 9B en MLX | no disponible | no disponible | no disponible | no disponible | Sin datos en la informacion proporcionada |

No hay datos suficientes para una comparativa cuantitativa con alternativas concretas.

## Limitaciones y advertencias

- Licencia no declarada: no se puede asumir uso comercial; hay que consultar el repositorio del modelo base antes de desplegar.
- El ajuste "UNCENSORED-heretic" reduce rechazos, lo que aumenta el riesgo de contenido inapropiado o danoso en produccion; requiere filtros propios.
- Riesgo de alucinacion no evaluado: no hay benchmarks ni evaluaciones de calidad.
- Contexto, idiomas y capacidades de tool calling no documentados; no apto para planificacion de produccion sin pruebas propias.
- Es un artefacto de cuantizacion de terceros (mlx-community), no el modelo oficial; la fidelidad respecto al original no esta verificada.
- La cuantizacion mixta de 5,405 bits/peso introduce perdida de precision frente a BF16, especialmente en los tensores en 4 bits (39,3% de los pesos).
- Dependencia de MLX: no es directamente portable a CUDA sin conversion adicional.
- La model card advierte de que se re-cuantizo con oMLX v0.8.6rc2 el 2026-12-18; copias anteriores pueden diferir.

## Enlaces

- Hugging Face: https://huggingface.co/mlx-community/DeepSeek-V4-Pro-Qwen3.5-9B-UNCENSORED-heretic-oQ4h-mtp
- Repositorio oQ / oMLX: https://github.com/jundot/omlx
