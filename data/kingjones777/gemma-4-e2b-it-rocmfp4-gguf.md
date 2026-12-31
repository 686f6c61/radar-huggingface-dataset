# kingjones777/Gemma-4-E2B-it-ROCmFP4-GGUF

## Resumen

`Gemma-4-E2B-it-ROCmFP4-GGUF` es una cuantización comunitaria del modelo multimodal `google/gemma-4-E2B-it` de Google, publicada por el usuario kingjones777. Su rasgo diferencial es que emplea los tipos de tensor ROCmFP4 y ROCmFPX, formatos de 4 y 8 bits nativos para GPUs AMD que no existen en el llama.cpp principal, lo que permite ejecutar el modelo en hardware Strix Halo (gfx1151, Ryzen AI MAX+ 395 con 128 GB de memoria unificada) con mayor eficiencia de ancho de banda.

El repositorio incluye cuatro variantes GGUF (desde 3,13 GiB y 5,76 bits por peso hasta 4,60 GiB y 8,48 bits por peso) más un proyector de visión `mmproj-BF16.gguf` de 0,99 GB. La variante de 4 bits alcanza 94,46 tokens/s en decodificación, frente a los ~68-71 tokens/s de las variantes de 8 bits y 6 bits, manteniendo resultados idénticos en las pruebas de corrección y visión realizadas por el autor.

Es relevante porque demuestra que es posible servir un modelo multimodal con arquitectura MatFormer/per-layer-embedding en GPUs AMD de consumo y memoria unificada, aunque con la contrapartida de requerir un fork específico de llama.cpp (ROCmFPX) y no ser compatible con Ollama, LM Studio ni el llama.cpp estándar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MatFormer con per-layer embeddings (PLE); modelo multimodal image-text-to-text |
| Parametros totales | 4.647.450.147 (según metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (en las pruebas se cargó con `-c 4096`) |
| Tipos de cuantizacion | ROCmFP4 (4,5 bits), ROCmFPX 6-bit (6,5 bits) y 8-bit (8,25 bits), Q6_K (6,56 bits), Q8_0 (8,5 bits); proyector de visión en BF16/FP32 |
| Idiomas soportados | no disponible |
| Licencia | gemma |
| Formato de pesos | GGUF |

Variantes incluidas en el repositorio:

| Archivo | Cuantización | BPW medio | Tamano | Decode (t/s) |
|---|---|---:|---:|---:|
| `gemma-4-E2B-it-Q4_0_ROCMFP4_COHERENT.gguf` | mixta 4 y 6 bits | 5,76 | 3,13 GiB | 94,46 |
| `gemma-4-E2B-it-Q6_0_ROCMFPX_AGENT.gguf` | mixta 6 y 8 bits | 8,08 | 4,38 GiB | 71,23 |
| `gemma-4-E2B-it-Q8_0_ROCMFPX.gguf` | 8 bits | 8,42 | 4,57 GiB | 68,24 |
| `gemma-4-E2B-it-Q8_0_ROCMFPX_AGENT.gguf` | 8 bits | 8,48 | 4,60 GiB | 68,07 |

## Arquitectura y entrenamiento

El modelo base es `google/gemma-4-E2B-it`, un modelo multimodal de la familia Gemma 4 con arquitectura MatFormer y per-layer embeddings (PLE). En esta arquitectura una fracción significativa de los parámetros reside en tensores como `per_layer_token_embd` y relacionados, que no se cuantizan a 4 bits en la variante de menor precisión. Por ese motivo la variante de 4 bits mide 5,76 bits por peso en lugar de los ~4,5 habituales, y solo es 1,46× más pequeña que la de 8 bits, frente al factor ~1,8× que cabría esperar en un modelo denso convencional. Un tensor concreto, `per_layer_model_proj.weight` [1536, 8960] (~26 MiB), permanece en BF16 en las cuatro variantes. Las normas y escalas se mantienen en FP32.

La cuantización parte del GGUF BF16 publicado en el Hub, sin reconversión desde los safetensors. Los detalles de entrenamiento del modelo base original (número de tokens, composición del dataset, uso de RLHF/DPO) no están disponibles en la información proporcionada.

## Capacidades

- Generación de texto conversacional y razonamiento básico; las pruebas del autor incluyen aritmética (`17×23=391`) y conocimiento factual (capital de Japón: Tokyo).
- Procesamiento de imágenes (image-text-to-text): identificó correctamente los colores de las cuatro cuadrantes de una imagen de prueba.
- Capacidad multimodal mediante el proyector `mmproj-BF16.gguf`, necesario para entrada de imagen.
- Soporte de cuantización de 4 a 8 bits en formato GGUF, con pesos y escalas en precisión completa.
- Despliegue optimizado para GPUs AMD Strix Halo (gfx1151) mediante el fork ROCmFPX de llama.cpp.
- No hay información disponible sobre tool calling, function calling, uso de agentes, modo de razonamiento explícito o cobertura multilingüe.

## Casos de uso

- Inferencia multimodal local en PCs AMD Strix Halo: el modelo, con su proyector BF16, se carga con `-ngl 999` y consume 3,13 GiB en la variante de 4 bits, operación viable dentro de los 128 GB de memoria unificada de un Ryzen AI MAX+ 395 sin GPU dedicada.
- Asistentes conversacionales con capacidad de imagen en entornos de escritorio: el pipeline image-text-to-text permite responder preguntas sobre capturas, gráficos o fotografías en local, con la ventana configurada en 4096 tokens durante las pruebas del autor.
- Clasificación y verificación visual automatizada: el modelo demostró identificar posición y color de objeto en una imagen de cuatro cuadrantes, lo que sirve de base para tareas de inspección visual simple.
- Evaluación de cuantizaciones para ingeniería de modelos: la comparativa entre las cuatro variantes (precisión frente a velocidad) permite a equipos de inferencia escoger el punto de operación adecuado con datos medidos en hardware real.
- Prototipado offline en entornos sin conexión a la nube: al ejecutarse en local con llama.cpp y un modelo de ~3-5 GiB, es adecuado para pruebas de concepto que requieran privacidad de datos o ausencia de red.
- Benchmarking y tuning de llama.cpp en ROCm: el repositorio documenta velocidad de decodificación (68-95 t/s) con comandos de carga concretos (`-ngl 999 -c 4096 -fa on -fit off`), útil como referencia reproducible para medir variantes de compilación o flags.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible (no hay datos de MMLU, HumanEval, GSM8K ni similares).

Los únicos datos medidos por el autor son pruebas de decodificación y corrección en AMD Ryzen AI MAX+ 395 (Strix Halo, gfx1151), con `-ngl 999 -c 4096 -fa on -fit off`, decodificación de 300 tokens, mediana de 3 ejecuciones:

| Quant | Corrección (3/3) | Visión | Mediana decode | Muestras |
|---|---|---|---|---|
| 102 | `17×23=391` · Tokyo · `366` | Sí (4 colores) | 94,46 t/s | 94,61 / 94,56 / 94,46 / 94,4 / 94,41 |
| 114 | `17×23=391` · Tokyo · `366` | Sí | 71,23 t/s | 71,34 / 71,21 / 71,23 / 71,23 / 71,23 |
| 111 | `17×23=391` · Tokyo · `366` | Sí | 68,24 t/s | 68,27 / 68,28 / 68,15 / 68,24 / 68,23 |
| 115 | `17×23=391` · Tokyo · `366` | Sí | 68,07 t/s | 68,09 / 67,94 / 68,09 / 68,07 / 55,05 |

Notas del autor: las dos builds de 8 bits se midieron mientras la misma máquina cuantizaba otro modelo, con dispersiones del 11 % y el 20 %, por lo que deben tratarse como cotas inferiores. La variante 115 presenta una muestra atípica (55,05 frente a ~68) atribuida a un evento transitorio.

## Requisitos de hardware

- Silicio de destino: AMD Strix Halo (gfx1151), p. ej. Ryzen AI MAX+ 395 con 128 GB de memoria unificada.
- Tamano de pesos en disco: 3,13 GiB (variante 4 bits) a 4,60 GiB (variante 8 bits AGENT), más 0,99 GB del proyector de visión `mmproj-BF16.gguf`.
- VRAM/unified memory necesaria: en el entorno de pruebas se cargó con `-ngl 999` en memoria unificada; no se han publicado mediciones de pico de VRAM.
- GPU compatibles: únicamente GPUs AMD con soporte del fork ROCmFPX; no hay datos sobre NVIDIA, Apple Silicon ni consumer GPUs convencionales.
- Software de despliegue: exclusivamente compilaciones de llama.cpp con soporte ROCmFPX (fork de charlie12345). No son compatibles con llama.cpp principal, Ollama ni LM Studio, porque `Q4_0_ROCMFP4_*` y `Q*_0_ROCMFPX*` no son tipos reconocidos por el código principal.
- Rendimiento medido: 94,46 t/s en la variante de 4 bits y 68-71 t/s en las de 6 y 8 bits, en decodificación con contexto de 4096 y en el hardware indicado.
- Latencia de prefill: no disponible.
- Nota técnica: la comprobación habitual de ancho de banda (t/s × GB del archivo frente al pico de ~256 GB/s) no es válida para esta arquitectura, porque el diseño PLE hace que no todos los bytes del archivo se lean por token.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| `kingjones777/Gemma-4-E2B-it-ROCmFP4-GGUF` (este) | 4,65 B totales | no disponible (probado a 4096) | gemma | GGUF (ROCmFP4/ROCmFPX) | Hugging Face, requiere fork ROCmFPX |
| `google/gemma-4-E2B-it` (modelo base) | 4,65 B totales | no disponible | gemma | safetensors / GGUF BF16 | Hugging Face (oficial) |
| Otras cuantizaciones GGUF estándar (Q4_0, Q8_0) del mismo E2B | 4,65 B totales | no disponible | gemma | GGUF | Hugging Face (comunidad) |

No se dispone en la información proporcionada de comparativas de rendimiento frente a otros modelos de tamaño similar ni de resultados de benchmarks para establecer diferencias de calidad. La única ventaja documentada de esta versión frente a otras cuantizaciones GGUF es la eficiencia en GPUs AMD gfx1151 y los tipos FP4/FP8 nativos, a costa de la dependencia de un fork de llama.cpp.

## Limitaciones y advertencias

- Compatibilidad: los archivos no cargan en llama.cpp principal, Ollama ni LM Studio; es imprescindible una compilación con soporte ROCmFPX. Esto condiciona notablemente un despliegue en producción.
- Licencia: licencia gemma, que impone condiciones de uso específicas para uso comercial y redistribución; deben revisarse antes de integrar en productos.
- Idiomas: no hay información disponible sobre la cobertura lingüística del modelo ni sobre su rendimiento fuera del inglés.
- Contexto: no se ha especificado la longitud máxima; las pruebas se hicieron con 4096 tokens, pero no hay datos de comportamiento en ventanas mayores.
- Visión: el autor recomienda usar `-fa off` para entrada de imagen, lo que puede afectar al rendimiento general.
- Decodificación especulativa (MTP): el autor indica que funciona pero resulta más lento, por lo que no debe activarse.
- Compatibility de etiquetas: la etiqueta de cuantización del Hub puede mostrar un número distinto al real, porque Hugging Face aún no reconoce los tipos de tensor ROCmFP4/ROCmFPX.
- Reproducibilidad de las mediciones: las cifras de las variantes de 8 bits son cotas inferiores por contención de la máquina durante la medición; la variante 115 presenta una muestra atípica.
- Sesgos y alucinaciones: no se han publicado evaluaciones de sesgo, alucinación o robustez para este modelo ni para el base en la información proporcionada.
- Reputación: repositorio comunitario con 0 likes y 1662 descargas en la fecha de actualización; el mantenimiento depende de su autor.

## Enlaces

- Hugging Face: https://huggingface.co/kingjones777/Gemma-4-E2B-it-ROCmFP4-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it
- Fork ROCmFPX de llama.cpp: https://github.com/charlie12345/ROCmFPX
