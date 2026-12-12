# Ch1ppyone/Kimodo-SOMA-RP-ArdyRep-v1.2-MLX

## Resumen

Kimodo-SOMA-RP-ArdyRep-v1.2-MLX es un port independiente a MLX del checkpoint original de NVIDIA `nvidia/Kimodo-SOMA-RP-ArdyRep-v1.2`, publicado por el usuario Ch1ppyone. No se trata de un modelo de lenguaje, sino de un modelo de generacion de movimiento humano (motion generation) que produce secuencias de esqueleto a partir de prompts en ingles. El modelo base fue entrenado por NVIDIA, y esta adaptacion reimplementa la inferencia sobre MLX para ejecutarse en Apple Silicon con Metal, manteniendo el checkpoint original sin reentrenamiento.

La relevancia de esta ficha es doble: por un lado, documenta un modelo de generacion de movimiento condicionado por texto, una categoria menos habitual que los LLM; por otro lado, es un ejemplo de portabilidad de checkpoints de PyTorch a MLX en hardware de consumo Apple. El modelo genera 366 caracteristicas por frame, predice directamente la traslacion de la pelvis (variante ArdyRep) y produce movimiento a 30 Hz sobre un esqueleto SOMA de 77 articulaciones. La model card se centra en la equivalencia numerica con la implementacion de referencia de NVIDIA, no en la calidad perceptual del movimiento.

El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y el tamano reportado del repo es 0.0 GB, lo que sugiere que los pesos no estan alojados en este repositorio sino que se descargan desde las fuentes originales. La licencia es la NVIDIA Open Model License, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de difusion para generacion de movimiento; variante ArdyRep con prediccion directa de traslacion de pelvis) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (prompts de texto en ingles; ejemplos de 2 a 6 segundos de movimiento) |
| Tipos de cuantizacion | BF16 (por defecto), FP32, INT8 e INT4 para el codificador de texto (con impacto en la calidad del movimiento) |
| Idiomas soportados | en (ingles) |
| Licencia | nvidia-open-model-license (NVIDIA Open Model License) |
| Formato de pesos | no disponible de forma explicita; checkpoint original de NVIDIA consumido via MLX (libreria `mlx`) |
| Frecuencia de salida | 30 Hz, 77 articulaciones, 366 caracteristicas por frame |
| Pasos de difusion | 15 pasos en la comparacion numerica; 40-50 pasos en los ejemplos de demo |
| Hardware objetivo | Apple Silicon con Metal |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna del modelo base mas alla de que es un modelo de difusion para generacion de movimiento condicionada por texto. La variante ArdyRep se distingue por predecir la traslacion de la pelvis directamente y generar movimiento de forma independiente del controlador ARDY autonomo. El modelo predice 30 articulaciones y reconstruye el esqueleto SOMA completo en metros con eje Y hacia arriba; los dedos siguen la pose de reposo. La salida se compone de 366 caracteristicas por frame a 30 Hz.

El codificador de texto empleado en el port es una conversion BF16 de LocalAI (`LocalAI-io/Llama-3-Kimodo-GGML`) con adaptadores LLM2Vec de McGill, construido sobre Meta Llama. No se proporcionan en la informacion disponible datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO. La innovacion tecnica documentada de este port es la implementacion en MLX con soporte de streaming del codificador (`--stream-encoder`), que reduce el pico de memoria del proceso de 16,50 GiB a 2,21 GiB en una prueba de tres segundos, con salidas identicas byte a byte.

## Capacidades

- Generacion de movimiento humano condicionado por texto en ingles a partir de descripciones como "A person jumps over a small obstacle".
- Salida a 30 Hz sobre esqueleto SOMA de 77 articulaciones, exportable a BVH, NPZ o JSON mediante el visor offline.
- Prediccion directa de traslacion de pelvis (variante ArdyRep), independiente del controlador ARDY.
- Duraciones de 2 a 6 segundos en los ejemplos y pruebas documentadas (3-5 segundos en las demos).
- Control de semilla para reproducibilidad (seeds 21, 42, 13, 87, 95 en los ejemplos).
- Numero de pasos de difusion configurable (15 en la comparacion, 40-50 en las demos).
- Soporte de precision mixta: BF16 por defecto, FP32 para maxima fidelidad numerica.
- No dispone de tool calling, function calling, capacidades de agente, vision, audio ni modo de razonamiento extendido; no es un modelo de lenguaje general.
- No modela geometria de escena: el obstaculo de los ejemplos existe solo en el prompt.

## Casos de uso

- Previsualizacion de animaciones en pipelines de videojuegos: generar tomas de movimiento de 3-5 segundos a partir de descripciones textuales para iterar rapidamente antes de la captura de movimiento definitiva, exportando el resultado a BVH para su integracion en el motor.
- Prototipado de personajes en produccion audiovisual: el modelo produce movimiento sobre el esqueleto SOMA y permite retargeting a un rig propio mediante un mapeo fijo, lo que sirve para validar poses y timing en preproduccion.
- Investigacion en generacion de movimiento: el port MLX permite ejecutar el checkpoint de NVIDIA en un Mac con Apple Silicon sin GPU dedicada, facilitando experimentos reproducibles con semillas y pasos de difusion controlados.
- Docencia y demostraciones: el visor offline incluido en el repositorio permite abrir una toma, inspeccionar las 77 articulaciones y exportar en varios formatos, lo que resulta util para explicar tecnicas de difusion aplicadas a movimiento.
- Benchmarking de portabilidad de checkpoints: el estudio de equivalencia numerica (13/50 clips bajo 1 mm con BF16 y 50/50 con FP32) sirve como caso de referencia para evaluar la fidelidad de otras conversiones de PyTorch a MLX.
- Generacion de datos sinteticos de movimiento para aumentar datasets de entrenamiento de clasificadores o detectores de accion, siempre que se valide la naturalidad de las secuencias generadas.
- Pruebas de retargeting: el protocolo documentado en `PURE_DEMO.md` permite verificar que un rig reproduce la misma toma generada, util para validar herramientas de retargeting antes de usarlas en produccion.

## Benchmarks y rendimiento

La model card no publica benchmarks de calidad perceptual (FID, precision de texto-movimiento, etc.). Lo que si documenta es un estudio de equivalencia numerica entre MLX sobre Metal y NVIDIA Kimodo sobre PyTorch CPU, ejecutado en un Apple M4 Max con 48 GiB, con el mismo ruido inicial, 15 pasos de difusion y 2-6 segundos de movimiento a 30 Hz, con correccion desactivada:

| Entrada de texto | Mediana (mm) | P95 (mm) | Max (mm) | Clips bajo 1 mm |
|---|---:|---:|---:|---:|
| BF16, por defecto | 2,3366 | 22,9331 | 51,2192 | 13/50 |
| FP32 | 0,0089 | 0,0426 | 0,1592 | 50/50 |
| Vector compartido | 0,0090 | 0,0447 | 0,1578 | 50/50 |

Cada valor resume la distribucion de distancias medias entre articulaciones sobre 50 clips. La ultima columna cuenta pares en los que tanto la distancia media entre articulaciones como la distancia media de pelvis quedaron por debajo de 1 mm. En las dos primeras filas cada runtime codifica el prompt de forma independiente con los mismos pesos BF16 premezclados; la prueba de vector compartido pasa un unico embedding de PyTorch a ambos generadores para aislar el muestreo y la decodificacion del movimiento.

En cuanto a cuantizacion del codificador, respecto a MLX BF16 la distancia mediana entre articulaciones fue de 4,39 mm con INT8 y de 35,97 mm con INT4; el mayor clip con INT4 alcanzo una media de 1413,5 mm. No se han publicado resultados de benchmarks de calidad de movimiento en la informacion disponible.

## Requisitos de hardware

- Hardware objetivo: Mac con Apple Silicon y Metal. El estudio se ejecuto en un Apple M4 Max con 48 GiB.
- Espacio en disco: aproximadamente 17 GB para el checkpoint y el codificador de texto.
- Memoria: con el codificador en modo streaming (`--stream-encoder`), el pico de memoria del proceso baja de 16,50 GiB a 2,21 GiB en una prueba de tres segundos. Sin streaming, se requieren del orden de 16,5 GiB.
- Macs mas pequenos: la model card indica explicitamente que los equipos Apple Silicon de menor capacidad no han sido probados.
- GPU dedicadas (A100, H100, RTX 4090): no contempladas en esta ficha; el port esta disenado para MLX y Metal, no para CUDA.
- Despliegue: repositorio `ch1ppyone/kimodo-mlx` (rama v0.1.0), gestionado con `uv` y Python 3.12; comando `kimodo-mlx demo --model soma-rp-ardyrep-v1.2 --download`.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Exportacion: visor offline con soporte de BVH, NPZ y JSON para las 77 articulaciones.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de calidad ni de especificaciones de parametros para establecer una comparativa rigurosa con otros modelos de generacion de movimiento. La informacion disponible solo permite comparar con la implementacion de referencia del mismo checkpoint:

| Modelo | Runtime | Hardware | Precisión | Equivalencia numérica | Licencia |
|---|---|---|---|---|---|
| Kimodo-SOMA-RP-ArdyRep-v1.2 (NVIDIA) | PyTorch | CPU | FP32 | Referencia | NVIDIA Open Model License |
| Kimodo-SOMA-RP-ArdyRep-v1.2-MLX (este) | MLX | Apple M4 Max, Metal | BF16 / FP32 | 13/50 y 50/50 clips bajo 1 mm | NVIDIA Open Model License |
| Kimodo-SOMA-RP-v1.2-MLX | MLX | Apple Silicon | no disponible | no disponible | NVIDIA Open Model License |

Como alternativas de la misma categoria (generacion de movimiento condicionada por texto) no se han encontrado datos comparables en la informacion proporcionada; se indica "no disponible".

## Limitaciones y advertencias

- El modelo predice 30 articulaciones y reconstruye el esqueleto SOMA completo; los dedos siguen la pose de reposo, por lo que no hay articulaciones de mano funcionales.
- No modela geometria de escena: el suelo, los obstaculos y el resto del entorno no existen para el modelo, solo en el prompt. Hay que inspeccionar contacto de pies, holgura respecto al suelo y auto-intersecciones antes de hacer retargeting.
- El estudio de equivalencia usa un solo Mac y una sola semilla por prompt; mide acuerdo numerico con la implementacion de referencia, no si el movimiento parece natural ni si coincide con el prompt.
- La cuantizacion del codificador degrada el movimiento de forma notable: 4,39 mm de mediana con INT8 y 35,97 mm con INT4, con un caso extremo de 1413,5 mm.
- Solo soporta ingles como idioma de prompt.
- La licencia es la NVIDIA Open Model License, no una licencia permisiva tipo Apache o MIT; es imprescindible revisar los terminos del componente (`ATTRIBUTION.md`) antes de cualquier uso comercial.
- El repositorio tiene 0 descargas y 0 likes y un tamano reportado de 0.0 GB: los pesos no se alojan aqui y deben descargarse de las fuentes originales, lo que anade dependencia externa.
- El rig de prueba y su renderer son activos separados, no forman parte del modelo.
- No es un modelo de lenguaje: no admite tool calling, agentes, vision ni audio, y no debe evaluarse con benchmarks de LLM.

## Enlaces

- Hugging Face: https://huggingface.co/Ch1ppyone/Kimodo-SOMA-RP-ArdyRep-v1.2-MLX
- Modelo base en Hugging Face: https://huggingface.co/nvidia/Kimodo-SOMA-RP-ArdyRep-v1.2
- Licencia del modelo base: https://huggingface.co/nvidia/Kimodo-SOMA-RP-ArdyRep-v1.2/blob/032d1ee4725587b04615d765243a9ce40ad17915/LICENSE
- Repositorio del port MLX: https://github.com/ch1ppyone/kimodo-mlx
- Release v0.1.0: https://github.com/ch1ppyone/kimodo-mlx/releases/tag/v0.1.0
- Repositorio original de NVIDIA Kimodo: https://github.com/nv-tlabs/kimodo
- Port previo en el que se basa: https://github.com/NomaDamas/kimodo-mlx
- Conversion BF16 del codificador de texto (LocalAI): https://huggingface.co/LocalAI-io/Llama-3-Kimodo-GGML
- Modelo hermano SOMA RP v1.2 MLX: https://huggingface.co/Ch1ppyone/Kimodo-SOMA-RP-v1.2-MLX
- Diseno del estudio de equivalencia: https://github.com/ch1ppyone/kimodo-mlx/blob/v0.1.0/reports/STUDY.md
- Guia de reproduccion: https://github.com/ch1ppyone/kimodo-mlx/blob/v0.1.0/docs/REPRODUCE.md#fifty-prompt-comparison
