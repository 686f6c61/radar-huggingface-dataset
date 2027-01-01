# avinist/OvisOCR3-Ko-GGUF

## Resumen
OvisOCR3-Ko-GGUF es la distribucion en formato GGUF de OvisOCR3-Ko, un modelo multimodal de vision-lenguaje de 0,86B parametros especializado en OCR de coreano y parseo de documentos a Markdown. Lo publica el usuario avinist sobre el modelo base OvisOCR3-Ko, que a su vez deriva del modelo ascendente ATH-MaaS/OvisOCR3. El repositorio incluye cuantizaciones del modelo de lenguaje (Q8_0 y F16) y proyectores visuales `mmproj` (F16 y BF16) para ejecutarse con `llama.cpp`, LM Studio u Ollama sin Python ni PyTorch.

El modelo resuelve la extraccion de contenido legible de imagenes de documentos (texto impreso, tablas densas, escritura manuscrita y orden de lectura) en una sola pasada, generando un unico documento Markdown con tablas en HTML y formulas en LaTeX. Es relevante porque permite ejecutar OCR de coreano de calidad casi BF16 (0,8881 frente a 0,8885 en el split estratificado de 96 paginas de KoOCR-Bench v2) en hardware de consumo. El checkpoint completo tiene 1.006.672.704 parametros segun los metadatos del Hub, con un repo de 3,5 GB y licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Multimodal vision-lenguaje (image-text-to-text), etiqueta de familia `qwen3_5`, con proyector visual separado (`mmproj`) |
| Parametros totales | 1.006.672.704 (checkpoint completo); el modelo de lenguaje se describe como 0,86B |
| Parametros activos | No disponible |
| Longitud de contexto | Hasta 16.384 tokens en los ejemplos de despliegue (`-c 16384`); `--image-max-tokens 4096` para la imagen |
| Tipos de cuantizacion | Q8_0 y F16 en el modelo de lenguaje; F16 y BF16 en el proyector visual |
| Idiomas soportados | coreano (ko) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (`llama.cpp`, LM Studio, Ollama) |

## Arquitectura y entrenamiento
OvisOCR3-Ko es un modelo multimodal de tipo image-text-to-text con un modelo de lenguaje de ~0,86B parametros (etiquetado en la model card como familia `qwen3_5`) y un proyector visual `mmproj` que se carga por separado en `llama.cpp`. En la distribucion GGUF, el pipeline funciona en modo llama-cpp con una imagen codificada y un prompt de documento, ajustado para no truncar tablas densas ni texto pequeno: el autor advierte que el limite por defecto de `--image-max-tokens` en `llama.cpp` es 2116 y recomienda subirlo a 4096.

No se dispone de detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se empleo RLHF o DPO. Si se menciona que el modelo se evalua sobre el dataset `schift-io/koocr-bench-v2` y que la inferencia verificada usa `temperature=0.0` y `enable_thinking=False` (etiquetas think desactivadas). El prompt oficial solicita orden de lectura natural, salida Markdown unica, tablas en HTML, formulas en LaTeX y etiquetas `<img>` con coordenadas de bounding box escaladas a [0, 1000).

## Capacidades
- OCR de coreano e ingles con salida en un unico documento Markdown.
- Parseo de documentos: deteccion y conversion de tablas a HTML y de formulas a LaTeX.
- Reconocimiento de escritura manuscrita.
- Preservacion del orden de lectura natural y de las coordenadas de bounding box para imagenes o graficos.
- Modo conversacional con plantilla de chat (`--jinja`, compatible con endpoints OpenAI).
- Control de etiquetas think: se recomienda `enable_thinking=False` para OCR determinista.
- Sin soporte documentado de tool calling, agentes o capacidades de audio.

## Casos de uso
- Digitalizacion masiva de archivos administrativos coreanos: convertir lotes de imagenes de formularios y expedientes a Markdown estructurado con tablas HTML, usando Q8_0 en `llama-server` con `--image-max-tokens 4096` para no perder texto pequeno.
- Extraccion de libros tecnicos y articulos con formulas: el modelo conserva las ecuaciones en LaTeX y el texto en su orden original, adecuado para generar corpus de investigacion sin reprocesado posterior.
- Procesamiento de transcripciones manuscritas (actas, notas, cuestionarios): el benchmark reporta 0,8608 en el subconjunto de escritura manuscrita del split de 96 paginas, frente a 0,8602 del BF16.
- Migracion de tablas de inventarios, facturas y estados financieros a estructura HTML consumible por sistemas ERP: el subconjunto de tablas obtiene 0,8677 en Q8_0.
- Flujos offline en macOS (Apple Silicon), Windows (CUDA/Vulkan/CPU) y Linux: el requisito de solo dos GGUF (modelo + `mmproj`) permite desplegar sin dependencias de Python ni PyTorch en equipos de escritorio.
- Integracion via API compatible con OpenAI: el snippet oficial usa el SDK `openai` contra `http://127.0.0.1:8080/v1`, lo que permite enchufar el modelo a pipelines existentes de extraccion documental.

## Benchmarks y rendimiento
Resultados publicados por el autor en `KoOCR-Bench v2`, split estratificado de 96 paginas, con `llama-server --image-max-tokens 4096`, `temperature=0.0` y `enable_thinking=False`:

| Variante | Runtime | Total | Tables (50%) | Text (20%) | Handwriting (20%) | Order (10%) |
|---|---|---:|---:|---:|---:|---:|
| OvisOCR3-Ko (BF16) | vLLM | 0.8885 | 0.8700 | 0.9225 | 0.8602 | 0.9693 |
| OvisOCR3-Ko-Q8_0.gguf + mmproj-F16 | llama.cpp | 0.8881 | 0.8677 | 0.9262 | 0.8608 | 0.9685 |

La model card indica ademas una puntuacion de 0,892 sobre las 877 paginas publicas de KoOCR-Bench v2 para el modelo base. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K y similares) en la informacion disponible.

## Requisitos de hardware
- VRAM estimada: en torno a 1,3 GB para Q8_0 (1,1 GB de pesos) mas el `mmproj` F16 (196 MB); aproximadamente 2,1 GB para F16 (1,9 GB) mas el proyector.
- GPU recomendadas: el autor cita compatibilidad verificada con Apple Silicon (Metal), Windows con CUDA y Vulkan, y CPU en Linux; no se enumeran modelos concretos como A100, H100 o RTX 4090.
- Cabe en GPU de consumo: por el tamano (<=2,1 GB de pesos), si, en cualquier GPU con al menos 2 GB libres de VRAM o en CPU; no se especifican modelos concretos.
- Opciones de despliegue: `llama.cpp` (`llama-server` y `llama-mtmd-cli`), LM Studio y Ollama; tambien endpoints compatibles con OpenAI contra el servidor local.
- Latencia y throughput: no disponibles.
- Recomendaciones de inferencia: `-c 16384`, `-ngl 99`, `--flash-attn on`, `--jinja`, `--image-max-tokens 4096`, `temperature=0.0`, `max_tokens=8192` y `enable_thinking=False`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento KoOCR-Bench v2 (96p) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OvisOCR3-Ko-GGUF (Q8_0 + mmproj F16) | 1.006.672.704 (LLM ~0,86B) | 16.384 en configuracion | 0.8881 (total) | Apache 2.0 | GGUF en Hugging Face |
| OvisOCR3-Ko (BF16) | 1.006.672.704 | no disponible | 0.8885 (total) | Apache 2.0 | Pesos BF16 en Hugging Face |
| ATH-MaaS/OvisOCR3 | no disponible | no disponible | no disponible | no disponible | Hugging Face (upstream) |

No se dispone de datos sobre otros modelos OCR comparables (tamano, contexto, rendimiento y disponibilidad) en la informacion proporcionada.

## Limitaciones y advertencias
- Idiomas limitados a coreano e ingles; el prompt oficial exige preservar el texto sin traducir ni parafrasear, por lo que no se garantiza calidad en otros idiomas.
- Solo OCR y parseo de documentos: no se documentan capacities de agentes, tool calling ni audio.
- El modelo depende de una configuracion concreta: por encima del limite por defecto de 2116 tokens por imagen (`--image-max-tokens`) se deteriora la lectura de tablas densas y texto pequeno.
- Requiere `temperature=0.0` y etiquetas think desactivadas (`enable_thinking=False`) para una salida determinista; desviarse de estos parametros puede introducir variabilidad no verificada.
- Riesgo de alucinacion: como cualquier modelo generativo, puede completar texto o reformatear tablas incorrectamente; la puntuacion total de 0,8881 implica un ~11 % de contenido imperfecto segun la metrica, lo que exige validacion en produccion.
- Sin datos sobre sesgos, numero de tokens de entrenamiento, composicion del dataset ni si se aplico RLHF/DPO.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar las condiciones del modelo ascendente ATH-MaaS/OvisOCR3 por si hubiera restricciones adicionales no reflejadas en la ficha.

## Enlaces
- Repositorio GGUF: https://huggingface.co/avinist/OvisOCR3-Ko-GGUF
- Modelo base BF16: https://huggingface.co/avinist/OvisOCR3-Ko
- Modelo ascendente: https://huggingface.co/ATH-MaaS/OvisOCR3
- Dataset de evaluacion: https://huggingface.co/datasets/schift-io/koocr-bench-v2
- Repositorio llama.cpp: https://github.com/ggml-org/llama.cpp
- Releases de llama.cpp: https://github.com/ggml-org/llama.cpp/releases
