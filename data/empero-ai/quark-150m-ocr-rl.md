# empero-ai/Quark-150M-OCR-RL

## Resumen

Quark-150M-OCR-RL es un checkpoint de vision-lenguaje (VLM) de 261,4 millones de parametros especializado en OCR de documentos, desarrollado por empero-ai. Se construye sobre la serie Quark-150M y aplica aprendizaje por refuerzo (GRPO) sobre el checkpoint de ajuste supervisado Quark-150M-OCR-SFT para mejorar tareas de OCR difíciles, especialmente reconocimiento de texto irregular en escenas y cadenas de digitos recortadas. El modelo combina un codificador visual SigLIP2-base-patch16-384 (93,2 M de parametros) con un LLM Quark de 165,3 M y un proyector de 2,95 M, lo que lo convierte en uno de los VLM de OCR mas compactos disponibles.

La relevancia del modelo esta en su tamano: con 261 M de parametros totales y un repo de 0,5 GB, puede ejecutarse en GPUs de consumo y en entornos con recursos limitados, algo poco habitual en VLM de OCR. El entrenamiento con RL (GRPO) sobre un modelo tan pequeno busca corregir fallos sistematicos del SFT, como la incapacidad de transcribir cadenas de digitos o el bajo rendimiento en texto irregular. El autor lo declara explicitamente como artefacto de investigacion experimental, no evaluado para seguridad ni para uso en produccion.

La licencia Apache 2.0 permite uso comercial, pero el modelo solo soporta ingles y su rendimiento global en OCRBench es bajo (142/1000), por lo que debe considerarse una pieza de investigacion sobre RL en modelos pequenos mas que una solucion lista para desplegar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLM: codificador visual SigLIP2-base-patch16-384 + LLM Quark (transformer) + proyector; anyres multi-tile |
| Parametros totales | 261.384.320 (165,3 M LLM + 93,2 M ViT + 2,95 M proyector) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (soporta multiples imagenes y contexto largo de 128-256 imagenes segun la familia VL-Base) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers, custom_code) |

## Arquitectura y entrenamiento

La arquitectura es un VLM de dos torres: un codificador visual SigLIP2-base-patch16-384 procesa las imagenes en modo anyres, dividiendo documentos grandes en hasta 5 tiles (imagen completa mas cuatro recortes de esquina al 55 %) para preservar detalle en documentos densos. Las caracteristicas visuales se proyectan mediante un proyector de 2,95 M de parametros al espacio del LLM Quark de 165,3 M, que genera la salida de texto. El modelo se carga con `trust_remote_code=True` y expone utilidades propias como `build_prompt` y `num_image_tokens`.

El entrenamiento parte de Quark-150M-VL-Base (VLM multi-imagen de contexto largo) y pasa por un SFT especifico de OCR anyres (Quark-150M-OCR-SFT) antes de aplicar aprendizaje por refuerzo con GRPO. El checkpoint publicado corresponde al paso 500 de RL. La model card reporta mejoras tras RL en texto irregular de escena (+6 %), VQA de texto en escena (+0,5 %), coincidencia exacta en formularios de factura de 5 tiles (+6,7 %) y cadenas de digitos recortadas (de 0 % a 85,8 % NED), manteniendo el 100 % exacto en recibos, tablas Markdown y codigo. No se detalla el numero de tokens de entrenamiento ni la composicion del dataset.

## Capacidades

- Transcripcion de texto en imagenes (OCR) con soporte anyres multi-tile para documentos densos.
- Reconocimiento de texto regular, artistico e irregular en escenas.
- Extraccion estructurada: recibos a JSON, tablas a Markdown, formularios de factura a pares clave-valor.
- Transcripcion de capturas de codigo Python con coincidencia exacta.
- Transcripcion de cadenas de digitos recortadas (capacidad adquirida via RL).
- VQA centrada en texto en escena y VQA orientada a documentos.
- Generacion de texto conversacional a partir de imagen y prompt (pipeline image-text-to-text).
- No se reporta soporte de tool calling, function calling ni razonamiento multi-paso agentico.
- Capacidades multilingues limitadas al ingles.

## Casos de uso

- Digitalizacion de recibos y facturas: el modelo convierte recibos itemizados a JSON y formularios de factura a pares clave-valor con 100 % y 80 % de coincidencia exacta respectivamente en las pruebas del autor, adecuado para pipelines de contabilidad con documentos de estructura fija.
- Extraccion de tablas a Markdown: convierte tablas de documentos escaneados a Markdown con 100 % de coincidencia exacta en el benchmark interno, util para migrar documentacion impresa a wikis o bases de conocimiento.
- Transcripcion de capturas de codigo: extrae codigo Python desde capturas de pantalla con coincidencia exacta, util para recuperar snippets de tutoriales o documentacion visual.
- Lectura de documentos densos tipo A4: con 5 tiles y 97,6 % NED en parrafos densos, sirve para digitalizar memorandos y textos corridos en entornos con poca VRAM.
- OCR de escenas para accesibilidad: el reconocimiento de texto irregular (42 % en OCRBench) permite transcribir letreros y texto en imagenes para aplicaciones de lectura asistida, aunque con precision limitada.
- Procesamiento en el borde o en GPUs de consumo: con 261 M de parametros y 0,5 GB de pesos, puede desplegarse en estaciones de trabajo modestas para preprocesar lotes de documentos sin depender de APIs externas.
- Investigacion sobre RL en modelos pequenos: sirve como referencia reproducible para estudiar GRPO aplicado a VLM compactos y comparar checkpoints SFT frente a RL.

## Benchmarks y rendimiento

Resultados en OCRBench oficial (1.000 items, tile_mode=auto), comparando SFT frente a RL (paso 500):

| Categoria | Items | OCR-SFT | OCR-RL | Delta |
|---|---|---|---|---|
| Texto regular | 50 | 44,0 % | 44,0 % | 0,0 % |
| Texto artistico | 50 | 44,0 % | 44,0 % | 0,0 % |
| Texto irregular | 50 | 36,0 % | 42,0 % | +6,0 % |
| VQA de texto en escena | 200 | 25,5 % | 26,0 % | +0,5 % |
| Reconocimiento de escritura manual | 50 | 22,0 % | 18,0 % | -4,0 % |
| VQA orientada a documentos | 200 | 4,5 % | 3,5 % | -1,0 % |
| Extraccion de informacion clave | 200 | 4,0 % | 3,0 % | -1,0 % |
| Total OCRBench | 1.000 | 147/1000 | 142/1000 | -5 |

Benchmarks estructurados internos (held-out, 15 ejemplos cada uno):

| Tarea | Tiles | OCR-SFT | OCR-RL |
|---|---|---|---|
| receipt_json | 5 | 100,0 % NED / 100,0 % exacto | 100,0 % NED / 100,0 % exacto |
| markdown_table | 5 | 100,0 % NED / 100,0 % exacto | 100,0 % NED / 100,0 % exacto |
| code | 1 | 100,0 % NED / 100,0 % exacto | 100,0 % NED / 100,0 % exacto |
| kv_form | 5 | 95,7 % NED / 73,3 % exacto | 96,4 % NED / 80,0 % exacto |
| digit_string | 1 | 0 % (no visto en SFT) | 85,8 % NED / 33,3 % exacto |
| paragraph | 5 | 97,9 % NED | 97,6 % NED |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni comparaciones con modelos de terceros en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; con 261 M de parametros en bfloat16 el peso ronda los 0,5 GB, por lo que la VRAM necesaria es modesta y dependera del numero de tiles y de la longitud de salida.
- GPU recomendadas: cualquier GPU con al menos unos pocos GB de VRAM; el quickstart usa CUDA con bfloat16.
- Cabe en GPU de consumo: si, por el tamano del modelo (0,5 GB de repo); modelos como RTX 3060, RTX 4060 o superiores son suficientes.
- Opciones de despliegue: transformers con `trust_remote_code=True` (unico soportado documentado); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye comparaciones con otros modelos de OCR o VLM de tamano similar, ni datos de terceros que permitan una tabla comparativa fiable.

## Limitaciones y advertencias

- Artefacto de investigacion experimental: el autor indica explicitamente que no ha sido evaluado para seguridad ni para uso en produccion.
- Rendimiento global bajo en OCRBench (142/1000), con categorias especialmente debiles como VQA de documentos (3,5 %) y extraccion de informacion clave (3,0 %).
- El RL mejoro texto irregular y digitos pero degradó escritura manual (-4 %), VQA de documentos (-1 %) y extraccion de informacion clave (-1 %) respecto al SFT.
- Solo soporta ingles; no hay capacidades multilingues.
- Riesgo de alucinacion en campos estructurados y en documentos con layout no visto durante el entrenamiento.
- Requiere `trust_remote_code=True`, lo que implica ejecutar codigo personalizado del repositorio.
- Los benchmarks internos son held-out de solo 15 ejemplos por tarea, por lo que la varianza es alta y los porcentajes deben interpretarse con cautela.
- Licencia Apache 2.0 permite uso comercial, pero la falta de evaluacion de seguridad y el bajo rendimiento global desaconsejan su uso directo en produccion sin validacion adicional.

## Enlaces

- Hugging Face: https://huggingface.co/empero-ai/Quark-150M-OCR-RL
- Modelo base SFT: https://huggingface.co/empero-ai/Quark-150M-OCR-SFT
- Modelo base VL: https://huggingface.co/empero-ai/Quark-150M-VL-Base
- Modelo base VL-Raw: https://huggingface.co/empero-ai/Quark-150M-VL-Raw
- Modelo base RL previo: https://huggingface.co/empero-ai/Quark-150M-1M-RL
- Codificador visual: https://huggingface.co/google/siglip2-base-patch16-384
- Benchmark OCRBench: https://huggingface.co/datasets/echo840/OCRBench
