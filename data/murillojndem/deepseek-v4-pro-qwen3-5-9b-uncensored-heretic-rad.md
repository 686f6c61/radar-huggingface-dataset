# murillojndem/DeepSeek-V4-Pro-Qwen3.5-9B-UNCENSORED-heretic-rad

## Resumen

`murillojndem/DeepSeek-V4-Pro-Qwen3.5-9B-UNCENSORED-heretic-rad` es una conversión cuantizada al formato `.rad` del modelo `xtools-at/DeepSeek-V4-Pro-Qwen3.5-9B-UNCENSORED-heretic`, una variante "uncensored" derivada de `Jackrong/DeepSeek-V4-Pro-Qwen3.5-9B`, que a su vez parte de `unsloth/Qwen3.5-9B`. El modelo es denso, de 9B de parámetros nominales, con arquitectura Qwen3.5 híbrida: atención completa en una de cada cuatro capas y atención lineal en el resto, torre de visión y un bloque MTP nativo de una capa para decodificación especulativa.

La conversión la ha realizado el usuario murillojndem con la receta IQ4R-L-V4 de Brilliance, una herramienta de cuantización orientada a GPU AMD RDNA3 (gfx1100) bajo ROCm y Windows. El contenedor pesa 6,36 GiB y está pensado para ejecutarse en una Radeon RX 7900 XT de 20 GB, con resultados medidos de hasta 149,6 tok/s de generación mediana usando el drafter MTP nativo.

Su relevancia es acotada pero concreta: demuestra un flujo completo de cuantización GPTQ con códigos trellis y rotación fwht128 para hardware AMD de consumo, con contexto entrenado de 262.144 tokens y un perfil de servicio reproducible. No es un modelo nuevo, sino un artefacto de despliegue de un modelo existente.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Qwen3.5 densa (`qwen35`), 32 capas: atención completa cada 4 capas y atención lineal en el resto; 16 cabezas de consulta y 4 de KV de dimensión 256; torre de visión; bloque MTP nativo de 1 capa |
| Parámetros totales | 9B (según el nombre del modelo base; no se detalla el desglose exacto) |
| Parámetros activos | No aplica (modelo denso) |
| Longitud de contexto | 262.144 tokens de contexto entrenado; el perfil de servicio usa `max-ctx` de 131.072 |
| Tipos de cuantización | IQ4R-L-V4: 148 tensores en GPTQ trellis de 4 a 7 bits con rotación fwht128; embedding de tokens en trellis de 4 bits; bloque MTP en int8 con cabeza de draft a 2 bits; 547 tensores en bf16; caché KV i6r |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.rad` (contenedor de Brilliance); el modelo base está en safetensors BF16 |

## Arquitectura y entrenamiento

El modelo base sigue la arquitectura Qwen3.5 densa: 32 capas con atención completa en cada cuarta capa y atención lineal en las demás, 16 cabezas de consulta y 4 de KV con dimensión 256, vocabulario de 248.320 tokens, torre de visión y un bloque MTP (multi-token prediction) de una capa que actúa como drafter especulativo. La cadena de linaje es `unsloth/Qwen3.5-9B` → `Jackrong/DeepSeek-V4-Pro-Qwen3.5-9B` → variante `heretic` de xtools-at → conversión a `.rad`. La model card no documenta el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en ninguna de las etapas.

La conversión a `.rad` se hizo con `rad-convert` de Brilliance 2026.12.18-r2 (commit `39bbdcf`) sobre la revisión `fbccdc6` del modelo base, verificando los SHA-256 de los shards, el fichero MTP y `tokenizer.json` contra los hashes LFS del repositorio. La calibración usó matrices Gram registradas sirviendo un contenedor int8 temporal (grupo 128, round-to-nearest) sobre 635 documentos y 1.257.527 tokens de código fuente y texto, más tres muestras con system prompt de agente de código; el corpus y las Gram no se publican. La cuantización tardó aproximadamente una hora y se ejecutó en la propia RX 7900 XT mediante dos parches locales que permitían usar `--gpus` en Windows y enlazaban `libquant` con OpenBLAS para usar LAPACK en la factorización de la Hessiana. El contenedor final tiene 703 tensores.

## Capacidades

- Generación de texto en contexto largo: 262.144 tokens de contexto entrenado, con prefill medido de hasta 73.656 tokens en 27,33 s.
- Razonamiento y código: la model card reporta una prueba informal de una función Python y un ejercicio de cinco partes sobre comportamientos del lenguaje (argumento mutable por defecto, lambdas con late binding, `round(2.5)`, `-7 // 2` y comparación de flotantes), con acierto en cuatro de cinco partes.
- Decodificación especulativa nativa mediante el bloque MTP de una capa, activable con `num-speculative-tokens: auto`.
- Capacidad de visión por la torre de visión incluida en el checkpoint (870,2 MiB en bf16, fijada en RAM de host en el perfil de servicio).
- Comportamiento "uncensored": el modelo responde a peticiones que el original rechaza; esto proviene del modelo fuente y la conversión no lo modifica.
- Ajustes de muestreo por defecto para modo pensamiento: temperature 0.6, top_p 0.95, top_k 20, min_p 0.
- Soporte de tool calling y agentes: no disponible de forma explícita en la información; el perfil se probó con 299 peticiones de un agente de código (opencode), pero no se documenta el formato de herramientas.

## Casos de uso

- Agente de código local con contexto largo: el modelo se ha validado con 299 peticiones de opencode y prompts de hasta 78.621 tokens, con prefill de 2.695 a 3.283 tok/s, lo que lo hace adecuado para asistentes de programación que arrastran ficheros y repositorios completos en el contexto.
- Despliegue en estación de trabajo AMD RDNA3: el contenedor `.rad` y el perfil `rx7900xt.yaml` permiten servir el modelo en una RX 7900 XT de 20 GB con 5,02 GiB de pesos y 1,80 GiB de caché KV i6r para 131.072 tokens, sin necesidad de GPU NVIDIA.
- Generación de código asistida con decodificación especulativa: el drafter MTP nativo da una mediana de 149,6 tok/s (rango 80,1-232,3) en las 186 peticiones que generaron 100 tokens o más, útil para completado interactivo en IDE.
- Análisis de documentos extensos: con 262.144 tokens de contexto entrenado y caché i6r, se pueden procesar manuales, expedientes o bases de código de cientos de miles de tokens en una sola pasada.
- Experimentación con cuantización trellis y rotación fwht128: el repositorio incluye la receta (`ornith-1.5-9b-iq4r-l-v4.recipe`), el perfil de servicio y el comando exacto de conversión, lo que sirve como referencia reproducible para investigar cuantización GPTQ de 4 a 7 bits en hardware AMD.
- Tareas de visión en local: la torre de visión permanece en bf16 y se fija en RAM de host, por lo que se puede usar para descripción de imágenes o extracción de información de capturas sin cuantizar la parte visual.
- Evaluación de modelos sin filtros de contenido: para investigación sobre comportamiento de modelos "uncensored" y comparación con la variante original, aunque con las advertencias de la sección de limitaciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandarizados (MMLU, HumanEval, GSM8K) en la información disponible. El autor indica explícitamente que no ha medido perplejidad ni divergencia KL frente al modelo BF16.

Rendimiento medido en RX 7900 XT (20 GB), Ryzen 7 5800X3D, 64 GB de RAM, Windows 11, driver AMD 32.0.32031.5009, Brilliance 2026.12.18-r2 para gfx1100:

| Métrica | Valor |
|---|---|
| Tiempo de arranque | 37,1 s |
| VRAM de pesos | 5,02 GiB |
| Caché KV i6r (1 secuencia, 131.072 tokens) | 1,80 GiB |
| Arena de scratch | 1,02 GiB |
| Embedding de tokens en RAM de host | 492,6 MiB |
| Torre de visión en RAM de host | 870,2 MiB |
| Prefill sin acierto de caché | 21.835 tokens en 6,65 s (3.283 tok/s); 58.858 en 21,03 s (2.799 tok/s); 73.656 en 27,33 s (2.695 tok/s) |
| Generación con MTP | Mediana 149,6 tok/s (rango 80,1-232,3) sobre 186 peticiones de 100+ tokens |

## Requisitos de hardware

- VRAM estimada: 5,02 GiB de pesos más 1,80 GiB de caché KV i6r para 131.072 tokens y 1,02 GiB de arena de scratch, es decir, en torno a 8 GiB de VRAM en el perfil medido. El embedding (492,6 MiB) y la torre de visión (870,2 MiB) se fijan en RAM de host.
- GPU recomendadas: AMD Radeon RX 7900 XT (RDNA3, gfx1100) es la única configuración validada; el formato `.rad` y las librerías `libr3d` están orientados a ROCm y RDNA3.
- Cabe en GPU de consumo: sí, en una RX 7900 XT de 20 GB con margen amplio; no hay datos para otras GPU de consumo ni para GPU NVIDIA.
- Opciones de despliegue: Brilliance 2026.12.18-r2 con el perfil `rx7900xt.yaml` y el fichero `.generation.json` de ajustes de muestreo. No se mencionan vLLM, llama.cpp, Ollama ni TGI para este contenedor.
- Latencia y throughput: prefill de 2.695 a 3.283 tok/s y generación mediana de 149,6 tok/s con decodificación especulativa MTP en la configuración citada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (`.rad`, IQ4R-L-V4) | 9B densos | 262.144 entrenado; 131.072 en servicio | `.rad` (Brilliance) | Apache 2.0 | Hugging Face, 0 descargas, 0 likes |
| `xtools-at/DeepSeek-V4-Pro-Qwen3.5-9B-UNCENSORED-heretic` | 9B densos | 262.144 | Safetensors BF16 | No disponible en la información | Modelo base de esta conversión |
| `unsloth/Qwen3.5-9B` | 9B densos | No disponible | Safetensors | No disponible en la información | Origen del linaje |
| Qwen4-35B-A3B IQ3R-S | 35B totales (MoE) | No disponible | `.rad` | No disponible en la información | Mencionado solo como comparación informal en la model card |

La comparativa de rendimiento con alternativas no está disponible: el autor solo menciona que Qwen4-35B-A3B IQ3R-S también falló en la parte del argumento mutable por defecto de su prueba informal.

## Limitaciones y advertencias

- La variante es "uncensored" por construcción: responde a peticiones que el modelo original rechaza. Esto proviene del modelo fuente y la conversión no lo atenúa; implica riesgo de generar contenido inapropiado o no seguro en producción sin filtros adicionales.
- No hay medición de perplejidad ni de divergencia KL frente al BF16, por lo que la pérdida de calidad introducida por la cuantización IQ4R-L-V4 es desconocida.
- El corpus de calibración (635 documentos, 1.257.527 tokens de código y texto, más tres system prompts de agente) no se publica, lo que dificulta reproducir la cuantización y evaluar sesgos introducidos por la calibración.
- El rendimiento solo está validado en una RX 7900 XT con Windows 11 y una versión concreta de Brilliance; no hay datos en Linux, ROCm estándar ni GPU NVIDIA.
- El perfil de servicio limita el contexto a 131.072 tokens aunque el modelo esté entrenado para 262.144, por la caché i6r y el tamaño de la arena de scratch.
- La atención para dimensión de cabeza 256 con 4 consultas por KV en RDNA3 solo admite cachés i4r e i6r, lo que restringe las opciones de precisión de la caché KV.
- Los ficheros de la receta conservan rutas locales del directorio de Gram en los campos `calib=`, lo que puede romper la reproducibilidad fuera de la máquina del autor.
- El repositorio tiene 0 descargas y 0 likes y se creó en diciembre de 2026, por lo que no hay validación comunitaria del artefacto.
- La licencia Apache 2.0 del contenedor no informa sobre las condiciones de los modelos intermedios del linaje (`Jackrong`, `xtools-at`), que no están disponibles en la información proporcionada.
- Riesgo de alucinación: no evaluado; la única comprobación de calidad son dos pruebas informales de código.

## Enlaces

- Hugging Face: https://huggingface.co/murillojndem/DeepSeek-V4-Pro-Qwen3.5-9B-UNCENSORED-heretic-rad
- Modelo base: https://huggingface.co/xtools-at/DeepSeek-V4-Pro-Qwen3.5-9B-UNCENSORED-heretic
- Perfil del autor en Hugging Face: https://huggingface.co/murillojndem
- GitHub del autor: https://github.com/murillojndem
- Brilliance (herramienta de cuantización y servicio): https://github.com/adamczhang/Brilliance
