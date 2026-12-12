# Ch1ppyone/Kimodo-SOMA-RP-v1.2-MLX

## Resumen

Kimodo-SOMA-RP-v1.2-MLX es un port independiente a MLX del checkpoint SOMA RP 1.2 de NVIDIA para generación de movimiento humano a partir de prompts en inglés. El modelo original fue entrenado por NVIDIA (nv-tlabs) y este port lo adapta para ejecutarse en Apple Silicon mediante el framework MLX de Apple. No es un modelo de lenguaje: es un modelo generativo de movimiento que produce secuencias de 77 articulaciones a 30 Hz, representando el movimiento con una trayectoria de raíz suavizada y un desplazamiento de cadera separado, con 369 características por fotograma.

El problema que resuelve es la síntesis de animación humana realista desde texto, un paso clave en pipelines de animación, robótica y simulación. Este port concreto permite ejecutar el modelo en hardware de Apple con Metal, sin depender de GPUs NVIDIA, y ofrece una comparación numérica detallada frente a la implementación de referencia en PyTorch. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y un tamaño de 0.0 GB (los pesos se descargan por separado desde las fuentes originales).

La relevancia actual radica en la reproducibilidad: el autor documenta con detalle la concordancia numérica entre MLX y PyTorch (mediana de 0,0055 mm en FP32 con 50/50 clips por debajo de 1 mm) y el impacto de la cuantización del codificador de texto, lo que facilita evaluar la fidelidad del port antes de integrarlo en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusión para generación de movimiento (basado en Kimodo de NVIDIA); representación SOMA RP con trayectoria de raíz y offset de cadera |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (prompts de texto en inglés; duración de movimiento de 2 a 6 segundos en los estudios) |
| Tipos de cuantizacion | BF16 (por defecto), FP32, INT8, INT4 (evaluados en el codificador de texto) |
| Idiomas soportados | en (inglés) |
| Licencia | nvidia-open-model-license |
| Formato de pesos | MLX (pesos descargados por separado desde las fuentes originales); exportación de movimiento en BVH, NPZ y JSON |
| Articulaciones | 77 a 30 Hz (el modelo predice 30 articulaciones y reconstruye el esqueleto SOMA completo en metros, eje Y hacia arriba) |
| Caracteristicas por fotograma | 369 |
| Pasos de difusión | 15 (en el estudio numérico); 40-50 en los ejemplos de demo |
| Libreria | mlx |
| Hardware objetivo | Apple Silicon con Metal |

## Arquitectura y entrenamiento

El modelo subyacente es Kimodo, entrenado por NVIDIA, un modelo de difusión para generación de movimiento humano condicionado por texto. La representación SOMA RP codifica el movimiento con una trayectoria de raíz suavizada y un desplazamiento de cadera independiente, generando 369 características por fotograma sobre 77 articulaciones a 30 Hz. El modelo predice 30 articulaciones y reconstruye el esqueleto completo en metros con eje Y hacia arriba; los dedos siguen la pose de reposo.

Este port a MLX no reentrena el modelo: adapta el checkpoint original de NVIDIA para ejecutarse en Apple Silicon mediante Metal. El codificador de texto utiliza la conversión BF16 de LocalAI (Llama-3-Kimodo) y los adaptadores LLM2Vec de McGill, construidos sobre Meta Llama 3. El autor documenta un modo `--stream-encoder` que lee un bloque a la vez, reduciendo la memoria pico de proceso de 16,50 a 2,21 GiB en una prueba de tres segundos, con salidas idénticas byte a byte. Los detalles de entrenamiento (número de tokens, composición del dataset, RLHF/DPO) no están disponibles en la información proporcionada.

## Capacidades

- Generación de movimiento humano a partir de prompts de texto en inglés (caminar, correr, saltar, saludar, bailar, etc.).
- Producción de secuencias de 77 articulaciones a 30 Hz con duraciones típicas de 2 a 6 segundos.
- Exportación de movimiento en formatos BVH, NPZ y JSON para su uso en pipelines de animación.
- Retargeting a un test rig mediante un mapeo fijo documentado.
- Control de la generación mediante semilla (seed) y número de pasos de difusión.
- Codificador de texto con opción de streaming para reducir el uso de memoria.
- Capacidades multilingües: no disponibles (solo inglés).
- Soporte de tool calling, agentes o razonamiento multi-paso: no aplica (no es un modelo de lenguaje).
- Modo thinking, visión o audio: no disponible.

## Casos de uso

- Animación de personajes en producción: el modelo genera tomas de movimiento desde un prompt en inglés y exporta BVH/NPZ/JSON, integrándose en pipelines de animación 3D donde se necesita previsualización rápida antes del trabajo manual de keyframes.
- Previsualización en estudios pequeños con hardware Apple: al ejecutarse en Apple Silicon con Metal, permite a estudios sin GPUs NVIDIA generar borradores de movimiento en un Mac (probado en M4 Max con 48 GiB).
- Generación de datos sintéticos de movimiento: las secuencias exportadas pueden alimentar entrenamientos de modelos de captura de movimiento o de control de personajes simulados.
- Retargeting a rigs personalizados: el protocolo de retargeting documentado permite transferir el movimiento generado a un esqueleto propio para su uso en motores de juego o herramientas DCC.
- Investigación en síntesis de movimiento: la comparación numérica reproducible (50 casos, hashes de movimiento, scripts de verificación) sirve para validar ports o estudiar la sensibilidad a la precisión numérica.
- Pruebas de concepto en robótica o simulación: el movimiento generado con contacto de pies y altura de suelo puede inspeccionarse antes de retargetear a un simulador, aunque requiere verificación manual de contactos.
- Evaluación de cuantización: los datos de INT8 (4,90 mm de mediana) e INT4 (44,35 mm) permiten decidir el compromiso precisión/memoria en despliegues con recursos limitados.

## Benchmarks y rendimiento

El autor publica una comparación de concordancia numérica entre MLX en Metal y NVIDIA Kimodo en PyTorch CPU, sobre un Apple M4 Max con 48 GiB, con el mismo ruido inicial, 15 pasos de difusión y 2-6 segundos de movimiento a 30 Hz, con corrección desactivada. Cada valor resume la distribución de distancias medias entre articulaciones sobre 50 clips.

| Entrada de texto | Mediana (mm) | P95 (mm) | Max (mm) | Por debajo de 1 mm |
|---|---:|---:|---:|---:|
| BF16 (por defecto) | 2,2529 | 14,7172 | 71,6069 | 13/50 |
| FP32 | 0,0055 | 0,0488 | 0,0564 | 50/50 |
| Vector compartido | 0,0051 | 0,0465 | 0,0627 | 50/50 |

Impacto de la cuantización del codificador (respecto a MLX BF16): distancia mediana entre articulaciones de 4,90 mm con INT8 y 44,35 mm con INT4; el mayor clip medio con INT4 alcanzó 719,0 mm.

Memoria: con `--stream-encoder`, la memoria pico de proceso bajó de 16,50 a 2,21 GiB en una prueba de tres segundos, con salidas idénticas byte a byte.

No se han publicado resultados de benchmarks de calidad de movimiento (naturalidad, coincidencia con el prompt) en la información disponible; el estudio mide únicamente concordancia numérica con la implementación de referencia.

## Requisitos de hardware

- Hardware objetivo: Apple Silicon con Metal (probado en Apple M4 Max con 48 GiB).
- Espacio en disco: aproximadamente 17 GB para el checkpoint y el codificador de texto.
- Memoria: pico de proceso de 16,50 GiB con el codificador en BF16; 2,21 GiB con `--stream-encoder`.
- GPU NVIDIA: no aplica a este port (el original de NVIDIA se ejecuta en PyTorch; el estudio usa CPU).
- GPUs consumer: no disponible para este port; los Macs más pequeños no han sido probados según el autor.
- Despliegue: repositorio kimodo-mlx (v0.1.0), Python 3.12 con uv, comando `kimodo-mlx demo --model soma-rp-v1.2 --download`; visor offline con exportación a BVH, NPZ y JSON.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Hardware | Licencia | Concordancia numérica | Disponibilidad |
|---|---|---|---|---|---|
| Kimodo-SOMA-RP-v1.2-MLX (este) | Port MLX de difusión de movimiento | Apple Silicon (Metal) | nvidia-open-model-license | Mediana 0,0055 mm en FP32; 2,2529 mm en BF16 | Hugging Face, 0 descargas |
| nvidia/Kimodo-SOMA-RP-v1.2 | Modelo original de difusión de movimiento | PyTorch (CPU/GPU) | nvidia-open-model-license | Referencia | Hugging Face (NVIDIA) |
| Ch1ppyone/Kimodo-SOMA-RP-ArdyRep-v1.2-MLX | Port MLX de variante ArdyRep | Apple Silicon (Metal) | nvidia-open-model-license | no disponible | Hugging Face |

No se dispone de datos de benchmarks de calidad para comparar el rendimiento de generación con otras alternativas de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- El modelo predice 30 articulaciones y reconstruye el esqueleto completo; los dedos siguen la pose de reposo, sin animación de manos.
- No modela geometría de escena: los obstáculos existen solo en el prompt. Hay que inspeccionar contacto de pies, holgura con el suelo y auto-intersecciones antes de retargetear.
- La comparación numérica se hizo con un solo Mac y una semilla por prompt; no evalúa si el movimiento parece natural ni si coincide con el prompt.
- La cuantización del codificador altera el movimiento: INT8 produce 4,90 mm de mediana e INT4 44,35 mm, con un máximo de 719,0 mm por clip.
- Solo soporta inglés; no hay capacidades multilingües.
- Los Macs más pequeños no han sido probados; el requisito documentado es Apple Silicon con Metal y unos 17 GB de disco.
- Licencia nvidia-open-model-license: revisar los términos de componentes y atribución antes de uso comercial; el repositorio incluye un archivo ATTRIBUTION.md con las condiciones.
- El repositorio indica 0 descargas y 0 likes, por lo que no hay evidencia de uso en producción ni validación comunitaria.
- El test rig y su renderer son activos separados, no incluidos en el modelo.
- Riesgo de sesgos: no disponible en la información proporcionada.

## Enlaces

- Hugging Face: https://huggingface.co/Ch1ppyone/Kimodo-SOMA-RP-v1.2-MLX
- Modelo base: https://huggingface.co/nvidia/Kimodo-SOMA-RP-v1.2
- Repositorio del port: https://github.com/ch1ppyone/kimodo-mlx
- Release v0.1.0: https://github.com/ch1ppyone/kimodo-mlx/releases/tag/v0.1.0
- Repositorio original de NVIDIA: https://github.com/nv-tlabs/kimodo
- Port previo extendido: https://github.com/NomaDamas/kimodo-mlx
- Codificador de texto (LocalAI): https://huggingface.co/LocalAI-io/Llama-3-Kimodo-GGML
- Variante ArdyRep MLX: https://huggingface.co/Ch1ppyone/Kimodo-SOMA-RP-ArdyRep-v1.2-MLX
- Licencia: https://huggingface.co/nvidia/Kimodo-SOMA-RP-v1.2/blob/0e3c89024d896064b6851201373f7834784a386b/LICENSE
- Diseño del estudio: https://github.com/ch1ppyone/kimodo-mlx/blob/v0.1.0/reports/STUDY.md
- Guía de reproducción: https://github.com/ch1ppyone/kimodo-mlx/blob/v0.1.0/docs/REPRODUCE.md#fifty-prompt-comparison
