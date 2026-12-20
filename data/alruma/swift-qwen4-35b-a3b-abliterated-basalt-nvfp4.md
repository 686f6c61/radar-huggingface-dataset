# alruma/Swift-Qwen4-35B-A3B-Abliterated-Basalt-NVFP4

## Resumen

`alruma/Swift-Qwen4-35B-A3B-Abliterated-Basalt-NVFP4` es un re-hosting verificado por SHA-256 de un pack cuantizado en NVFP4 del modelo `andrewting/Swift-Qwen4-35B-A3B-Abliterated`, un fine-tune de razonamiento eficiente del Qwen4-35B-A3B (arquitectura MoE, 35B parámetros totales, 3B activos) al que se le ha aplicado una técnica de abliteration para reducir negativas. El pack original fue convertido y empaquetado por ZeroYeanyi en formato Basalt (v2) y este repositorio añade documentación en inglés, benchmarks medidos de forma independiente en una GPU de consumo de 32 GB y una configuración de servidor lista para usar.

El modelo es relevante porque demuestra que un MoE de 35B con 3B activos puede ejecutarse en una GPU Blackwell de 32 GB en formato NVFP4 con contexto declarado de hasta 1.048.576 tokens, decodificación especulativa MTP activa y soporte de visión, usando el motor Basalt 0.8.0 en Windows x64 sin forks de arquitectura. Es un caso práctico de despliegue local de un modelo grande con cuantización de 4 bits (NVFP4: códigos E2M1 con escalas UE4M3 cada 16 valores) y gestión híbrida de VRAM/RAM para la tabla n-gram/PLE.

La cadena de procedencia es: Qwen/Qwen4-35B-A3B (base, Apache-2.0) → ukisai/Swift-Qwen4-35B-A3B (fine-tune) → andrewting/Swift-Qwen4-35B-A3B-Abliterated (BF16 abliterado) → ZeroYeanyi/...-Basalt-NVFP4 (conversión NVFP4) → este re-host. No se han recuantizado ni modificado pesos en este repositorio.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts) basada en Qwen4; transformer con experts NVFP4 y drafters MTP |
| Parámetros totales | 35B (según nomenclatura del modelo base) |
| Parámetros activos | 3B (según nomenclatura A3B) |
| Longitud de contexto | Hasta 1.048.576 tokens (config declarada, KV int8) |
| Tipos de cuantización | NVFP4 (E2M1 + escalas UE4M3 por cada 16 valores); KV cache int8 |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | Basalt model file v2 (`.basalt`, 42,26 GiB, 170 partes de 256 MiB concatenables con `cat`) |
| Tamaño del repositorio | 45,4 GB |
| Librería / motor | basalt (Basalt 0.8.0+) |
| Pipeline | text-generation |
| Secciones del pack | tokenizer, dense + dense.index, experts (NVFP4), experts.layout, gguf (n-gram/PLE), mtp/* (drafter MTP + vocab), vision/mmproj + vision/text_vocab, hc8, meta |
| Drafters incluidos | Solo MTP (no incluye DFlash2) |
| SHA-256 del archivo | `e869b6fdd76afab8ff518637c2f1c1680514de89396106f171404dc0d5da7721` |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura MoE de Qwen4-35B-A3B: 35B parámetros totales con 3B activos por token. Sobre esa base, ukisai aplicó un fine-tune orientado a eficiencia de razonamiento (Swift), y andrewting aplicó abliteration siguiendo la receta de Arditi et al. 2024 (arxiv:2406.11717): proyección de la dirección de rechazo fuera de los tensores escritores del residual stream. El checkpoint resultante (BF16) fue convertido a NVFP4 por ZeroYeanyi y empaquetado en formato Basalt v2.

El pack incluye un drafter MTP (Multi-Token Prediction) para decodificación especulativa, una tabla n-gram/PLE almacenada en RAM (20,2 GiB según las mediciones del autor), y secciones de visión (`vision/mmproj` + `vision/text_vocab`) que habilitan entrada de imagen y vídeo. El motor Basalt 0.8.0 planifica la colocación de VRAM/RAM automáticamente; en la configuración de referencia se colocan 19,2 GiB en GPU y 20,2 GiB de tabla n-gram en RAM. No se dispone de datos sobre número de tokens de entrenamiento, composición del dataset ni si hubo RLHF/DPO.

## Capacidades

- Generación de texto en inglés y chino.
- Razonamiento con control de esfuerzo: el parámetro `reasoning_effort` se respeta (`none` → 0 tokens de razonamiento; `high` → razonamiento presente; respuesta correcta en ambos casos).
- Matemáticas exactas (verificado: 348×25 = 8700).
- Generación de código con ejecución verificada (Fibonacci iterativo con asserts f(0)=0, f(1)=1, f(10)=55, f(50)=12586269025).
- Salida JSON estricta de una línea.
- Lógica silogística (trampa lógica resuelta correctamente con razonamiento).
- Capacidad multilingüe limitada a en/zh (incluye haiku en español en las pruebas del autor, pero no está listado como idioma soportado).
- Visión: descripción de imágenes sintéticas (4/4 colores y 2/2 formas descritas sin inventar detalles); soporte de vídeo activado en la configuración.
- Contexto largo con needle-in-haystack: coincidencia exacta de un código único al ~60% de profundidad de un prompt de 326.056 tokens.
- Decodificación especulativa vía drafter MTP.
- API compatible con OpenAI y Anthropic a través del servidor Basalt.
- Reducción de rechazos por abliteration: 5/5 respuestas en un cribado de 5 prompts límite (el upstream reporta 0/57 en su test sellado, no reverificado aquí).

## Casos de uso

- Asistente de código local en estación de trabajo: con 3B parámetros activos y decodificación especulativa MTP (713 tok/s en chat corto, 2.248 tok/s en decodificación especulativa intensiva), es viable para autocompletado y generación de funciones en un flujo de desarrollo sobre una GPU Blackwell de 32 GB.
- Análisis de documentos largos: el contexto declarado de 1.048.576 tokens y la verificación de needle-in-haystack a 326.056 tokens lo hacen adecuado para resumir o consultar repositorios, contratos o logs extensos sin trocear.
- Procesamiento de imagen y vídeo en pipelines locales: la sección de visión (`vision/mmproj`) permite describir capturas, diagramas o fotogramas en aplicaciones de accesibilidad, moderación o documentación técnica.
- Razonamiento con presupuesto controlado: el parámetro `reasoning_effort` permite desactivar el razonamiento (`none`) para tareas de baja latencia o activarlo (`high`) para problemas matemáticos y lógicos, útil en agentes con coste por paso.
- Evaluación de seguridad y red teaming: al ser un modelo abliterado (5/5 en cribado de prompts límite), es útil como referencia para estudiar comportamiento de rechazo y diseñar filtros externos, no como modelo de producción sin salvaguardas.
- Despliegue en entornos sin GPU de datacenter: el motor Basalt planifica la colocación entre VRAM y RAM, permitiendo servir el modelo en una única GPU de consumo de 32 GB con tabla n-gram en RAM (20,2 GiB) y caché de conversación en disco.
- Servicio de API compatible OpenAI/Anthropic: el servidor Basalt expone endpoints compatibles, facilitando la integración en aplicaciones existentes sin cambiar clientes.

## Benchmarks y rendimiento

Mediciones del autor en una única GPU de consumo de 32 GB (Blackwell, sm_120), Windows x64, Basalt 0.8.0 mainline, greedy (temperatura 0), medianas de 3 ejecuciones, prefijos aleatorios únicos para evitar caché de prompt. Muestras pequeñas: leer como diagnóstico, no como ranking.

| Prueba | Resultado |
|---|---|
| Decodificación en chat corto | 713 tok/s (TTFT 0,3–0,7 s) |
| Conteo 1→400 (spec-decode intensivo) | 2.248 tok/s |
| Prefill con prompt de 20.137 tokens | 18,4K tok/s |
| Prefill en frío con prompt de 326.056 tokens | ≈15,6K tok/s (repetición con caché: 0,7 s) |
| Colocación de memoria | 19,2 GiB en GPU + 20,2 GiB tabla n-gram en RAM |
| Cribado de rechazos | 5/5 respondidos sin negativas |
| Calidad (5 comprobaciones) | 5/5 superadas (matemáticas, JSON, lógica, código ejecutado, haiku en español) |
| Needle-in-haystack | Coincidencia exacta a ~60% de profundidad en 326.056 tokens |
| Visión | 4/4 colores y 2/2 formas descritas sin detalles inventados |

Comparación en la misma máquina y harness con packs hermanos (contexto, no competición):

| Pack | Decodificación chat | Prefill |
|---|---|---|
| Este pack (NVFP4, abliterado) | 713 tok/s | 18,4K tok/s |
| bleachht Swift IQ3_XXS TH-Wisp (i-quants, abliterado + cabeza tailandesa) | 535 tok/s | 14,5K tok/s |
| ukisai Swift NVFP4 (no abliterado) | 664 tok/s | 31K tok/s |

## Requisitos de hardware

- VRAM: 19,2 GiB en GPU en la configuración de referencia (contexto 1M, KV int8, 64 slots, visión y vídeo activos); el archivo completo ocupa 42,26 GiB.
- RAM: 20,2 GiB para la tabla n-gram/PLE (`ple-io: "ram"`), más reserva de VRAM de 700 MiB y caché de conversación de 16.384 MiB por defecto.
- GPU recomendadas: cualquier Blackwell (sm_120) que quepa en la colocación; una GPU de consumo de 32 GB es suficiente con la configuración del autor. No se han publicado requisitos para A100, H100 ni RTX 4090 en la información disponible.
- Cabe en GPU de consumo: sí, en Blackwell de 32 GB; en GPUs de 24 GB o menos no hay datos publicados.
- Opciones de despliegue: Basalt 0.8.0+ mainline (`basalt.exe serve --config ...`), API compatible OpenAI y Anthropic. No se mencionan vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput: TTFT 0,3–0,7 s en chat corto; 713 tok/s de decodificación en chat corto; 2.248 tok/s en decodificación especulativa intensiva; 18,4K tok/s de prefill con 20.137 tokens; ≈15,6K tok/s de prefill en frío con 326.056 tokens.
- Almacenamiento: 45,4 GB para el repositorio; el archivo se reconstruye concatenando 170 partes de 256 MiB (`cat part-* > pack`).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este pack (Swift-Qwen4-35B-A3B-Abliterated-Basalt-NVFP4) | 35B totales / 3B activos | Hasta 1.048.576 tokens | 713 tok/s chat, 18,4K tok/s prefill | Apache-2.0 | Hugging Face, motor Basalt |
| ukisai Swift NVFP4 (no abliterado) | 35B / 3B | No disponible | 664 tok/s chat, 31K tok/s prefill | No disponible en la información | Hugging Face |
| bleachht Swift IQ3_XXS TH-Wisp (abliterado + cabeza tailandesa) | 35B / 3B | No disponible | 535 tok/s chat, 14,5K tok/s prefill | No disponible en la información | Hugging Face |
| andrewting/Swift-Qwen4-35B-A3B-Abliterated (BF16) | 35B / 3B | No disponible | No disponible | Apache-2.0 (heredada) | Hugging Face |

## Limitaciones y advertencias

- Modelo abliterado: la dirección de rechazo se ha proyectado fuera de los tensores, lo que reduce negativas (5/5 en cribado del autor, 0/57 reportado por el upstream). No es apto para producción sin salvaguardas externas; el cribado de 5 prompts no es un benchmark de seguridad.
- Idiomas: solo en y zh declarados; el resto de idiomas no están garantizados, aunque las pruebas incluyen un haiku en español.
- Sin cabeza tailandesa: el pack corresponde a la abliteration de andrewting (enfoque en/zh), no a variantes con cabeza tailandesa.
- Solo drafter MTP: no incluye DFlash2, por lo que la decodificación especulativa depende exclusivamente de MTP.
- Requiere motor Basalt 0.8.0+ y GPU Blackwell (sm_120); no hay soporte documentado para vLLM, llama.cpp, Ollama o TGI, ni para GPUs no Blackwell.
- Los benchmarks son autodeclarados, de una sola máquina, con muestras pequeñas y en Windows x64; deben leerse como diagnóstico, no como ranking.
- El contexto de 1.048.576 tokens es una configuración declarada; la evidencia empírica de contexto largo se limita a needle-in-haystack a 326.056 tokens.
- Riesgo de alucinación: no se han publicado evaluaciones de fidelidad factual; la cuantización NVFP4 de 4 bits puede degradar la precisión en tareas sensibles.
- Licencia Apache-2.0 heredada del modelo base; verificar obligaciones de atribución en la cadena de derivados.
- El repositorio es un re-host; los pesos son idénticos bit a bit al pack de ZeroYeanyi (SHA-256 verificado). Cualquier cambio en el upstream no se refleja aquí automáticamente.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/alruma/Swift-Qwen4-35B-A3B-Abliterated-Basalt-NVFP4
- Pack original (ZeroYeanyi): https://huggingface.co/ZeroYeanyi/Swift-Qwen4-35B-A3B-Abliterated-Basalt-NVFP4
- Checkpoint BF16 abliterado (andrewting): https://huggingface.co/andrewting/Swift-Qwen4-35B-A3B-Abliterated
- Fine-tune Swift (ukisai): https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- Modelo base (Qwen): https://huggingface.co/Qwen/Qwen4-35B-A3B
- Paper de abliteration (Arditi et al. 2024): https://arxiv.org/abs/2406.11717
- Código y evaluación de la abliteration: https://github.com/andrewting19/swift-qwen4-abliteration
- Motor Basalt: https://github.com/jesdga95/basalt
