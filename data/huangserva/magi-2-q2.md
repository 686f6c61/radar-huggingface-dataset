# huangserva/MAGI-2-Q2

## Resumen

MAGI-2-Q2 es una reconstrucción cuantizada a 2 bits del modelo multimodal de generación de vídeo y audio MAGI-2, desarrollado originalmente por sand-ai. Lo publica el usuario huangserva (repositorio huangserva/MAGI-2-Q2) y reduce el peso del modelo principal de unos 965 GB a aproximadamente 135 GB (134,78 GB, 125,52 GiB en 41 ficheros), lo que permite ejecutarlo en una única GPU de consumo profesional con 48 GB de VRAM, como una RTX 4090 modificada.

El modelo es un Mixture-of-Experts (MoE) con 133.238.079.784 parámetros totales según los metadatos del Hub, orientado a text-to-video con soporte de audio sincronizado. La cuantización es parcial: 36 capas de expertos enrutados se comprimen a 2 bits y 304 grupos de proyecciones no-expertas se ajustan a INT4, manteniéndose ciertos tensores en mayor precisión. El resultado es un build experimental, no oficial, bajo licencia comunitaria de MAGI que restringe su uso a fines no comerciales.

Su relevancia actual reside en que demuestra la viabilidad de ejecutar un modelo MoE de vídeo de escala masiva en hardware de gama alta de consumo mediante cuantización agresiva combinada con optimizaciones de atención (SageAttention 2++) y cómputo INT8 de expertos, con tiempos de generación de 5,2 segundos de vídeo en torno a 94,81 segundos a 8 pasos.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE), transformer; 36 capas enrutadas con 16 cabezas y 256 expertos por cabeza |
| Parámetros totales | 133.238.079.784 |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | 2 bits en expertos enrutados, INT4 en proyecciones no-expertas (304 grupos), tensores restantes en mayor precisión (INT8/INT4-ConvRot heredado) |
| Idiomas soportados | chino (zh), inglés (en) |
| Licencia | MAGI Model Community License v1.0 (licencia "other", uso no comercial) |
| Formato de pesos | safetensors en formato personalizado; requiere motor parcheado |

## Arquitectura y entrenamiento

MAGI-2 es un modelo Mixture-of-Experts para generación de vídeo con audio. Según los datos de la cuantización, la capa de expertos enrutados tiene 36 capas, cada una con 16 cabezas y 256 expertos por cabeza. El build Q2 recompresión únicamente esas 36 capas de expertos a 2 bits y reajusta 304 grupos de proyecciones no-expertas a INT4, mientras que el resto de tensores proviene de mesmertech/MAGI-2-INT4-ConvRot y mantiene mayor precisión. La estructura de red no cambia respecto al modelo original.

No se dispone de información sobre el número de tokens de entrenamiento ni sobre la composición del dataset del modelo base sand-ai/MAGI-2. La variante Q2 añade mecanismos de inferencia acelerada: cómputo INT8 de expertos (HmAI), SageAttention 2++ y un adaptador DMD2 externo (Alissonerdx) para decodificación en pocos pasos (6, 8 y 12 pasos funcionan; 16 pasos es el valor por defecto sin adaptador).

## Capacidades

- Generación de vídeo a partir de texto (text-to-video) en resolución 848×480, 12,5 fps, 65 frames (5,2 segundos).
- Generación de audio sincronizado con el vídeo (doble canal, 44,1 kHz), incluido diálogo en chino.
- Generación de contenido con texto visible en la imagen (letreros, carteles) en chino e inglés.
- Escenas con múltiples personajes y acciones complejas (peleas, cocina, apertura de planos).
- Capacidad de extensión por concatenación de primer fotograma: se han producido experimentos de 14,72 segundos combinando tres fragmentos con continuidad.
- Soporte multilingüe de prompts en chino e inglés.
- Inferencia en pocos pasos mediante adaptador DMD2 externo (6-8 pasos) o sin adaptador (16 pasos).
- Modo "fast" (expertos INT8 + SageAttention 2++) frente a motor "legacy" (más lento pero con mayor fidelidad estructural).

## Casos de uso

- Generación de vídeos cortos para redes sociales: con 848×480, 12,5 fps y audio incorporado, el modelo produce clips de 5,2 segundos aptos para formato vertical o cuadrado tras reencuadre, con costes de inferencia de entre 72 y 183 segundos por clip en una RTX 4090 48 GB.
- Prototipado de storyboards con audio: la generación simultánea de vídeo y voz permite previsualizar escenas con diálogo sin pasar por un segundo modelo TTS, útil en estudios pequeños con presupuestos limitados.
- Creación de escenas con diálogo en chino: los ejemplos publicados muestran sincronización aproximada de apertura y cierre de boca con el audio en frases como "大家好，今天我们包饺子", aplicable a vídeos de formación con hablante.
- Generación de letreros y textos en imagen: apto para maquetas de escaparates, carteles de tienda o fondos con texto en chino e inglés, siempre que el tamaño del texto sea grande.
- Investigación sobre cuantización extrema en MoE: el repositorio documenta comparativas 4bit/2bit/1bit con prompts y semillas fijos, lo que sirve como banco de pruebas para metodologías de compresión.
- Experimentos de extensión de vídeo: mediante la concatenación por primer fotograma, el modelo permite construir clips más largos a partir de fragmentos generados, útil para investigación en coherencia temporal.
- Evaluación de aceleración por aproximación de atención: la comparativa entre motor `legacy`, `fast` con INT8 y SageAttention 2++ proporciona datos de velocidad y fidelidad para estudios de rendimiento reales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor sí documenta mediciones de tiempos de inferencia en una única RTX 4090 con 48 GiB de VRAM y Ryzen 9 9950X (128 GB de memoria, ~123,46 GiB reconocidos por el sistema):

| Configuración | Pasos | Tiempo de muestreo a MP4 | Adaptador externo | Notas |
|---|---:|---:|---|---|
| Q2 nueva, motor fast | 6 | 71,77 s | Sí | 848×480, 12,5 fps |
| Q2 nueva, motor fast | 8 | 94,81 s | Sí | 848×480, 12,5 fps |
| Q2 nueva, motor fast | 16 | 182,77 s | No | Por defecto |
| Q2 antigua, legacy | 16 | ~414 s | No | ~25,5 s por paso |
| Q2 antigua, fast (INT8+SageAttention) | 16 | ~178 s | No | ~10,9 s por paso |

Datos de recursos del motor fast: pesos residentes 39,522 GiB de VRAM, 86 GiB de memoria bloqueada, pico de PyTorch 42,81 GiB de VRAM y 89,5 GiB de memoria de proceso. La carga en frío desde disco mecánico y verificación añade 771,6 s.

## Requisitos de hardware

- VRAM estimada: 42,81 GiB de pico en PyTorch con motor fast; 39,522 GiB de pesos residentes. Requiere GPU con al menos 48 GB de VRAM.
- Memoria de sistema: mínimo 97 GiB disponibles al arrancar, y 86 GiB de memoria bloqueada en el modo `fast`.
- GPU recomendadas: NVIDIA RTX 4090 en versión modificada a 48 GB (única configuración documentada). Las variantes estándar de 24 GB no están probadas.
- No cabe en GPU de consumo estándar (24 GB); el modelo requiere la variante de 48 GB.
- Opciones de despliegue: motor propio con parches documentado en GitHub (huangserva/MAGI-2-LowBit) y flujo ComfyUI mediante el repositorio Alissonerdx/MAGI-2-ComfyUI; no se menciona compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: entre 10,9 y 25,5 s por paso según motor; 71,77 s para 6 pasos y 94,81 s para 8 pasos en 5,2 segundos de vídeo.
- Carga desde disco mecánico: ~688 s para la primera carga y verificación; ~745-771 s en el caso legacy.
- Modo "fast": requiere compilación de SageAttention 2++ y expertos INT8; el usuario debe descargar el adaptador DMD2 v3 g0042 desde el repositorio de Alissonerdx.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MAGI-2-Q2 (huangserva) | 133.238.079.784 | no disponible | 94,81 s por 5,2 s a 8 pasos (RTX 4090 48 GB) | Comunidad MAGI, no comercial | Hugging Face, ModelScope |
| MAGI-2 (sand-ai, base) | no disponible | no disponible | No disponible | Comunidad MAGI | Hugging Face |
| MAGI-2-INT4-ConvRot (mesmertech) | no disponible | no disponible | La variante 4bit sirve de referencia cualitativa en las comparaciones | Comunidad MAGI | Hugging Face |
| MAGI-2 Q1.5 (huangserva) | no disponible (~92 GB) | no disponible | No disponible | Comunidad MAGI | ModelScope, experimental |

No se dispone de otros modelos de generación de vídeo de este tamaño en la información proporcionada que permitan comparativa numérica directa.

## Limitaciones y advertencias

- Licencia estrictamente no comercial: la MAGI Model Community License v1.0 prohíbe el uso comercial del modelo y de sus salidas, incluidas la evaluación con ánimo de lucro, el alojamiento gratuito de inferencia y el entrenamiento de otros modelos sin autorización escrita. Las instituciones con ánimo de lucro requieren licencia adicional.
- Los resultados de cuantización a 2 bits son aproximados: se documentan cambios cualitativos entre versiones (personajes de más en una escena, distinto número de ciclistas entre motor `legacy` y `fast`, diferencias en diálogo y sincronización labial por las aproximaciones de SageAttention e INT8).
- El modelo puede producir artefactos en detalles finos: manos y dedos borrosos al saludar, pies y antebrazos confusos en movimientos rápidos, texturas de alimentos poco realistas al voltear (por ejemplo, los fideos se agrupan en una bola).
- Riesgo de alucinación visual y textual: en carteles solo se leen con fiabilidad los textos grandes y bien contrastados; el texto pequeño en puertas no se distingue.
- Sesgo de idioma: los prompts y metadatos solo contemplan chino e inglés; no se documenta soporte para castellano ni otras lenguas.
- No apto para producción sin verificación: el propio autor lo etiqueta como experimento no oficial, no documenta tasas de éxito sobre muestras y advierte de que las variaciones no pueden atribuirse únicamente a la cuantización.
- Fragmentación y gestión de versiones: los ficheros del snapshot cambiaron entre versiones y las tarjetas advierten de no mezclar shards antiguos con nuevos; es necesario verificar con SHA256SUMS antes de ejecutar.
- Naturaleza experimental del build Q1.5 y del Q1 en progreso: no están soportados de la misma forma que el Q2.
- Dependencia de componentes de terceros: el adaptador DMD2 de Alissonerdx y SageAttention se distribuyen por separado y pueden variar su comportamiento entre versiones.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/huangserva/MAGI-2-Q2
- Código y documentación (GitHub): https://github.com/huangserva/MAGI-2-LowBit
- Modelo base: https://huggingface.co/sand-ai/MAGI-2
- Versión en ModelScope: https://modelscope.cn/models/servasyy/MAGI-2-Q2/files
- Versión Q1.5 en ModelScope: https://modelscope.cn/models/servasyy/MAGI-2-Q1.5/files
- Adaptador DMD2 de Alissonerdx: https://huggingface.co/Alissonerdx/MAGI-2-ComfyUI/blob/main/DISTILL_LORAS.md
- Proyecto INT4-ConvRot base de la cuantización: https://huggingface.co/mesmertech/MAGI-2-INT4-ConvRot
