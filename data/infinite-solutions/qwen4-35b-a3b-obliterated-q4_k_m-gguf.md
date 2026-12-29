# Infinite-Solutions/Qwen4-35B-A3B-OBLITERATED-Q4_K_M-GGUF

## Resumen

Qwen4-35B-A3B-OBLITERATED-Q4_K_M-GGUF es una cuantizacion GGUF en formato Q4_K_M del modelo Qwen4-35B-A3B-OBLITERATED, una variante "abliterated" (sin comportamiento de rechazo) del modelo base Qwen/Qwen4-35B-A3B de Qwen. Lo publica el usuario Infinite-Solutions y esta orientado a inferencia local con llama.cpp. El fichero principal ocupa 33,6 GB.

El modelo base es una arquitectura MoE (mixture of experts) de 35 000 millones de parametros totales y 3 000 millones activos, con 256 expertos, atencion hibrida lineal/completa, capas de prediccion MTP (nextn) y PLE. Su contexto de entrenamiento declarado es de 1 048 576 tokens. El pipeline declarado es image-text-to-text, por lo que el modelo base es multimodal (vision y texto).

Es relevante porque permite ejecutar en local un modelo multimodal MoE de gran tamano con una ventana de contexto muy extensa, cuantizado en Q4_K_M y sin el filtrado de rechazo del modelo original. La licencia declarada es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | qwen4exp (MoE, 256 expertos, atencion hibrida lineal/completa) |
| Parametros totales | 35B (segun nombre del modelo base) |
| Parametros activos | 3B (segun nombre del modelo base) |
| Longitud de contexto | 1 048 576 (entrenamiento); la card indica servir segun VRAM disponible |
| Tipos de cuantizacion | Q4_K_M (file_type 15, quantization_version 2) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo base emplea la arquitectura `qwen4exp`, que combina capas de mezcla de expertos (256 expertos, 3B activos de 35B totales) con atencion hibrida lineal y completa, capas de prediccion MTP (nextn) y PLE. El pipeline declarado es image-text-to-text, lo que indica soporte multimodal de entrada de imagen y texto.

Esta publicacion es una re-cuantizacion local a Q4_K_M del modelo abliterated Qwen4-35B-A3B-OBLITERATED, realizada con las herramientas de llama.cpp sobre una estacion de trabajo Intel Arc Pro B70. La card indica que el proceso de abliteracion proviene del linaje de Obliteratus, que modifica el comportamiento de rechazo respecto al Qwen4 original. No se detallan datos de entrenamiento (tokens, composicion del dataset, RLHF/DPO) en la informacion disponible. Tampoco se publican checksums ni el resultado de la ejecucion de imatrix, aunque la card indica que pueden anadirse bajo peticion.

## Capacidades

- Generacion de texto y razonamiento, al ser un modelo Qwen4 de 35B con 3B activos.
- Entrada multimodal imagen-texto (pipeline `image-text-to-text`).
- Ventana de contexto de hasta 1 048 576 tokens en entrenamiento, con atencion hibrida lineal/completa para gestionar secuencias largas.
- Comportamiento "uncensored": el linaje abliterated reduce los rechazos del modelo base.
- Soporte de inferencia via llama.cpp y llama-server (segundo la card, con `--jinja` para plantillas).
- Capas MTP (nextn) presentes en la arquitectura, orientadas a prediccion especulativa.
- Soporte de tool calling y agentes: no disponible en la informacion proporcionada.
- Idiomas concretos soportados: no disponible.

## Casos de uso

- Asistente local multimodal: analizar imagenes junto a texto en un entorno sin conexion, usando el fichero Q4_K_M con llama-server.
- Procesamiento de documentos extensos: aprovechar la ventana de 1 048 576 tokens para resumir o consultar libros, expedientes o repositorios completos en una sola pasada.
- Investigacion sobre alineacion y seguridad: estudiar el efecto de la abliteracion comparando las respuestas del modelo frente al Qwen4 original.
- Desarrollo y pruebas de pipelines con llama.cpp: validar plantillas Jinja (`--jinja`), cuantizacion y rendimiento en hardware local.
- Generacion de codigo y razonamiento tecnico en estacion de trabajo con GPU de gama alta, dado el tamano de 35B totales y 3B activos.
- Escenarios de contexto largo con atencion hibrida: análisis de series largas de conversacion o transcripciones donde la atencion lineal reduce el coste computacional.
- Evaluacion comparativa de cuantizaciones Q4_K_M frente a modelos base, para medir perdida de calidad y uso de VRAM.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El fichero Q4_K_M pesa 33,6 GB, por lo que la VRAM necesaria para cargarlo completo es de al menos ~34 GB mas overhead de contexto.
- GPU con 40 GB o mas (A100 40 GB, A100 80 GB, H100, L40S) son candidatas para carga completa. No hay datos especificos del autor.
- No cabe en GPU consumer de 24 GB (RTX 4090) sin offloading parcial a RAM o cuantizacion adicional no incluida en este repositorio.
- La card indica que la cuantizacion se produjo en una Intel Arc Pro B70, por lo que el autor tiene acceso a hardware Intel; no se publican cifras de latencia en esa plataforma.
- Opciones de despliegue: llama.cpp / llama-server (comando de ejemplo en la card: `llama-server -m Qwen4-35B-A3B-OBLITERATED.Q4_K_M.gguf -c 262144 -ngl 99 --jinja`). Otras herramientas compatibles con GGUF no se mencionan.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-OBLITERATED Q4_K_M (este) | 35B totales / 3B activos | 1 048 576 (entrenamiento) | Apache 2.0 | GGUF | Abliterated, cuantizado Q4_K_M, multimodal |
| Qwen/Qwen4-35B-A3B | 35B totales / 3B activos | 1 048 576 (según la card) | Apache 2.0 | safetensors/otros | Modelo base original, con filtrado de rechazo |
| Qwen4-35B-A3B-OBLITERATED | 35B totales / 3B activos | no disponible | Apache 2.0 (heredada) | no disponible | Variante abliterated pre-cuantizacion |

Comparativa con otros modelos de otros fabricantes de tamano o tarea similar: no disponible en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo ha sido "abliterated": elimina parte del comportamiento de rechazo. Puede generar contenido sensible, toxico o inapropiado, y el autor advierte explicitamente de que el comportamiento difiere del Qwen4 original.
- Riesgo de alucinacion propio de un modelo generativo; no hay benchmarks publicados que cuantifiquen su calidad tras la abliteracion y la cuantizacion Q4_K_M.
- La cuantizacion Q4_K_M puede degradar la calidad respecto al modelo en precision completa; no se ha publicado imatrix ni evaluaciones de calidad.
- Idiomas soportados no declarados; no se puede garantizar rendimiento en castellano u otros idiomas sin evaluacion propia.
- La longitud de contexto de 1 048 576 tokens es la de entrenamiento; la card indica servir segun VRAM disponible, por lo que el contexto efectivo dependera del hardware y configuracion.
- El uso comercial esta permitido por la licencia Apache 2.0 heredada del modelo base, pero conviene verificar la licencia y condiciones del modelo base original.
- Sobre inferencia: el ejemplo de la card usa `-c 262144`; con esa configuracion, la memoria de contexto (KV cache) puede incrementar significativamente el uso de VRAM respecto al peso del modelo.
- No se han publicado checksums ni resultados de imatrix, por lo que la integridad del fichero no puede verificarse desde la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/Infinite-Solutions/Qwen4-35B-A3B-OBLITERATED-Q4_K_M-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio de referencia de la abliteracion (Obliteratus): https://github.com/obliteratus
