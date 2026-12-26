# luvette/ADA

## Resumen

ADA es un proyecto experimental de arte computacional publicado por el usuario luvette en Hugging Face que convierte los pesos de un modelo de lenguaje en un retrato de Ada Lovelace. El modelo subyacente es SmolLM2-360M-Instruct de Hugging Face, con unos 361,8 millones de parámetros, y la intervención consiste en reescalar pares de filas y columnas (up-projection y down-projection) de las capas feed-forward para codificar en la relación de sus normas una imagen en escala de grises con dos planos de color, sin retrenar ni añadir parámetros.

El resultado es un checkpoint funcional: el modelo conserva el comportamiento generativo del original (perplejidad prácticamente idéntica, mismas respuestas en las sondas del autor) y, además, permite reconstruir el retrato directamente a partir de `model.safetensors` mediante un script. El autor va más allá y publica una edición "ejecutable" en la que un PNG de 8.580 × 8.580 píxeles contiene un GGUF recuperable con un decodificador escrito solo con la biblioteca estándar de Python.

Su relevancia es, por tanto, conceptual y educativa más que de rendimiento: demuestra que la simetría de escala en las proyecciones MLP puede usarse como canal de información visual sin degradar la inferencia, y ofrece un caso reproducible de esteganografía en pesos de modelos. No está pensado como modelo de producción, sino como pieza de investigación y divulgación.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer causal decoder-only (base SmolLM2-360M-Instruct, 32 capas feed-forward de 2.560 canales) |
| Parámetros totales | 361.821.120 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la información proporcionada |
| Tipos de cuantización | GGUF F16 y Q8_0 publicados; el checkpoint principal en safetensors (FP32) |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, GGUF (F16 y Q8_0) y versión incrustada en PNG RGB16 |

## Arquitectura y entrenamiento

ADA no introduce una arquitectura nueva: reutiliza SmolLM2-360M-Instruct, un transformer causal decoder-only de 361.821.120 parámetros desarrollado por el equipo SmolLM de Hugging Face (Loubna Ben Allal y colaboradores, arXiv:2502.02737). Cada una de las 32 capas feed-forward tiene 2.560 canales; para cada canal se parte de su fila de up-projection (u), su columna de down-projection (d) y su fila de gate (g), cuya contribución a la salida es `d · SiLU(gᵀx) · (uᵀx)`.

La intervención aplica una simetría exacta: multiplicar u por s y dividir d por s cancela el factor en aritmética exacta, pero altera en s² la ratio de normas. Esa ratio se mapea a una intensidad de gris mediante `v = 127.5 + 64 log₂(‖u‖₂ / ‖d‖₂)` y se resuelve s para alcanzar el objetivo. Leyendo los canales en orden de capa, redondeando a entero y recortando a 0–255, los primeros 65.536 valores forman un retrato en escala de grises de 256 × 256 y los 16.384 restantes dos planos de color de 128 × 64. En total se usan 81.920 canales, todos activos en la prueba de inferencia. No hubo reentrenamiento ni parámetros adicionales.

El autor documenta un experimento alternativo de 512 × 512 RGB con escalas separadas por bloques dentro de cada canal: reproducía los píxeles objetivo, pero rompía la cancelación en el producto escalar y elevaba la perplejidad a 178,74; la destilación por capas la reducía a 123,73, todavía lejos de la línea base. La versión publicada en Transformers usa la construcción de canal completo. Además, el paquete incluye un GGUF F16 y un GGUF Q8_0 de referencia, así como un PNG ejecutable (441,75 MB) cuyos píxeles RGB16 codifican el Q8_0 completo, recuperable byte a byte.

## Capacidades

- Generación de texto en inglés, heredada de SmolLM2-360M-Instruct.
- Conversación multi-turno básica (etiqueta `conversational` heredada del modelo base).
- Razonamiento elemental y respuesta a sondas factuales, con el mismo comportamiento que el modelo base.
- Formato de instrucciones sencillo, aunque el propio autor reporta un cumplimiento estricto bajo (1/6).
- Reconstrucción del retrato de Ada Lovelace desde los pesos del checkpoint mediante `render.py`.
- Extracción de un GGUF funcional desde la imagen PNG ejecutable mediante `decode.py`.
- Inferencia compatible con Transformers (`AutoModelForCausalLM`, `AutoTokenizer`), llama.cpp y text-generation-inference.
- No dispone de tool calling, agentes, visión, audio ni modo de pensamiento.

## Casos de uso

- Docencia sobre interpretabilidad de pesos: usar `render.py` para mostrar cómo la ratio de normas de las proyecciones MLP codifica información visible sin afectar a la inferencia, en un taller de 30 minutos con un solo checkpoint.
- Investigación en esteganografía de modelos: comparar la construcción de canal completo con la de bloques para estudiar el compromiso entre fidelidad de la imagen y degradación de la perplejidad.
- Divulgación y arte generativo: exhibir el retrato y el vídeo `emergence.mp4` en charlas sobre historia de la computación, usando el modelo como objeto físico-digital autocontenido.
- Pruebas de pipelines GGUF: emplear `ADA-F16.gguf` o el PNG ejecutable como fixture ligero (3 GB de repo, GGUF Q8_0 embebido) para validar instalaciones de llama.cpp y decodificadores offline.
- Verificación de integridad de checkpoints: usar el par PNG/GGUF y los `SHA256SUMS` como caso de estudio de conversión sin pérdida y comparación byte a byte entre formatos.
- Evaluación de cuantización en modelos pequeños: reproducir la comparación F16 frente a Q8_0 (aumento de perplejidad del 0,56 % en llama.cpp) con un modelo de 360 M de parámetros que cabe en cualquier portátil.

## Benchmarks y rendimiento

Datos publicados por el autor comparando ADA en FP32 con SmolLM2-360M-Instruct:

| Medición | SmolLM2-360M-Instruct | ADA · FP32 |
|---|---:|---:|
| Perplejidad · Tiny Shakespeare | 29,461401 | 29,461404 |
| ARC-Easy · 100 primeras preguntas de test | 48/100 | 48/100 |
| Sondas factuales | 12/12 | 12/12 |
| Sondas de razonamiento | 9/12 | 9/12 |
| Cumplimiento estricto de formato de instrucciones | 1/6 | 1/6 |

El autor reporta además que ambos modelos eligieron el mismo siguiente token más probable en el 100 % de 8.160 posiciones probadas, con una divergencia KL media de 1,72 × 10⁻¹¹ nats. La reconstrucción en escala de grises coincide píxel a píxel con el objetivo (SSIM 1,0000); con color submuestreado, SSIM 0,9957. En la comparación con llama.cpp, Q8_0 incrementa la perplejidad un 0,56 % respecto a F16. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: unos 1,5 GB en FP32 (361,8 M de parámetros), alrededor de 0,75 GB en F16 y en torno a 0,4 GB en Q8_0; el repo completo ocupa 3,0 GB por incluir múltiples formatos y el PNG ejecutable.
- GPU recomendadas: cualquier GPU con 2 GB o más de VRAM; modelos como A100, H100 o RTX 4090 son sobredimensionados para este tamaño.
- Cabe en GPU de consumo: sí, en cualquier tarjeta moderna (RTX 3060, RTX 4060, GTX 1660, incluso iGPU con suficiente memoria compartida) y en CPU.
- Despliegue: Transformers (`AutoModelForCausalLM`), llama.cpp (`llama-cli -m ADA.gguf -cnv`), text-generation-inference y endpoints compatibles según las etiquetas del Hub; no se menciona soporte explícito de vLLM ni Ollama.
- Latencia y throughput: no disponibles en la información proporcionada; por tamaño, la inferencia en GPU de consumo es de decenas de tokens por segundo, pero el autor no publica cifras.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---:|---|---|---|---|
| luvette/ADA | 361,8 M | no disponible | Idéntico a SmolLM2-360M-Instruct en las sondas del autor | Apache 2.0 | Hugging Face (safetensors, GGUF, PNG) |
| HuggingFaceTB/SmolLM2-360M-Instruct | 361,8 M | no disponible | Línea base de ADA | Apache 2.0 | Hugging Face |
| Qwen2.5-0.5B-Instruct | ~0,5 B | no disponible | Superior en benchmarks generales, según datos públicos del autor del modelo | Apache 2.0 | Hugging Face |
| Gemma 2 2B | ~2 B | no disponible | Mayor calidad, mayor coste de cómputo | Términos de uso de Gemma | Hugging Face |

La única comparación directa publicada es frente a SmolLM2-360M-Instruct, de la que ADA es un derivado funcionalmente equivalente. Frente a otros modelos pequeños de la misma categoría no hay datos comparativos en la información disponible.

## Limitaciones y advertencias

- Hereda las limitaciones de SmolLM2-360M-Instruct, incluidos errores factuales y un cumplimiento estricto de instrucciones muy bajo (1/6 en la prueba del autor).
- El modelo solo soporta inglés; no hay evaluación multilingüe.
- Riesgo de alucinación propio de un modelo de 360 M de parámetros entrenado con un presupuesto de cómputo reducido.
- La coincidencia con el modelo base se verificó en una muestra de 8.160 posiciones; el autor advierte que el redondeo en coma flotante no garantiza respuestas idénticas en todos los prompts.
- La simetría de escala solo se preserva con la construcción de canal completo; variantes con escalas por bloques degradan gravemente la perplejidad (178,74 sin destilación).
- La cuantización GGUF es con pérdida (Q8_0 sube la perplejidad un 0,56 % respecto a F16); la conversión PNG/GGUF sí es sin pérdida.
- El PNG ejecutable debe usarse sin redimensionar ni volver a guardar, y requiere el archivo original de 441,75 MB.
- Uso comercial permitido por Apache 2.0, pero el modelo no está pensado para producción: su interés es artístico y de investigación.
- No se documentan longitud de contexto, sesgos específicos ni evaluaciones de seguridad en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/luvette/ADA
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM2-360M-Instruct
- Paper de SmolLM2: https://arxiv.org/abs/2502.02737
- Informe de investigación: https://huggingface.co/luvette/ADA/blob/main/REPORT.md
- Guía de reproducción: https://huggingface.co/luvette/ADA/blob/main/REPRODUCE.md
- Renderizador: https://huggingface.co/luvette/ADA/blob/main/render.py
- Retrato en color: https://huggingface.co/luvette/ADA/resolve/main/ada-color.png
- Retrato en escala de grises: https://huggingface.co/luvette/ADA/resolve/main/ada-gray.png
- Vídeo de aparición: https://huggingface.co/luvette/ADA/resolve/main/emergence.mp4
- Experimento RGB 512 × 512: https://huggingface.co/luvette/ADA/resolve/main/results/distilled-detail.png
- GGUF F16: https://huggingface.co/luvette/ADA/resolve/main/ADA-F16.gguf
- GGUF Q8_0 de referencia: https://huggingface.co/luvette/ADA/resolve/main/executable/ADA-Q8_0.gguf
- PNG ejecutable: https://huggingface.co/luvette/ADA/resolve/main/executable/ADA.png
- Decodificador: https://huggingface.co/luvette/ADA/resolve/main/executable/decode.py
- Notas de codec y verificación: https://huggingface.co/luvette/ADA/blob/main/executable/README.md
- Sumas de verificación: https://huggingface.co/luvette/ADA/blob/main/SHA256SUMS
- Licencia: https://huggingface.co/luvette/ADA/blob/main/LICENSE
- Retrato original de A. E. Chalon (1838): https://commons.wikimedia.org/wiki/File:Ada_Lovelace_1838.jpg
