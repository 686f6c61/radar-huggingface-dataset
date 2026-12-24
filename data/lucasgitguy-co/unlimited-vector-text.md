# Lucasgitguy-co/Unlimited-Vector-Text

## Resumen

Unlimited-Vector-Text (LvW-SVG) es un adaptador de tipo LoRA desarrollado por Lucasgitguy-co que convierte indicaciones de texto breves en inglés en iconos SVG editables y logotipos geometricos. Se apoya en el modelo base Unlimited-Vector y se distribuye bajo licencia MIT con pesos en formato `adapter.safetensors` para la libreria MLX de Apple.

El modelo no genera SVG token a token: el decodificador elige entre 254 sujetos de icono y 4 marcas, prediciendo un ID de grupo que se expande a arte vectorial editable ya existente. Reglas explicitas gestionan badges, colores, formas y texto entrecomillado. La innovacion principal es el uso de un vocabulario cerrado de arte vectorial con un adaptador LoRA de rango 32 (147.520 parametros entrenables) que ajusta la proyeccion final de un experto compartido.

Es relevante por su enfoque poco comun (text-to-SVG mediante seleccion de arte preexistente en lugar de generacion simbolica) y por publicar una evaluacion cuantitativa reproducible frente a baselines como Qwen3.5-2B y el modelo base sin adaptador. Su uso esta orientado a iconos y marcas sencillas, no a ilustracion vectorial abierta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decodificador basado en MLX con adaptador LoRA (rango 32) sobre modelo base Unlimited-Vector; compositor Python con reglas explicitas |
| Parametros totales | no disponible (adaptador LoRA: 147.520 parametros entrenables) |
| Parametros activos | no disponible |
| Longitud de contexto | 512 tokens (presupuesto de los baselines); no especificado para el modelo |
| Tipos de cuantizacion | 8-bit MLX en decodificador congelado; ONNX float32, FP16 e INT8 en cabezal de salida |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT |
| Formato de pesos | safetensors (adaptador LoRA MLX); variantes GGUF, ONNX, ONNX fp16, ONNX int8 |

## Arquitectura y entrenamiento

El decodificador congela las representaciones del modelo base Unlimited-Vector y aplica un adaptador LoRA de rango 32 sobre la proyeccion descendente del ultimo experto compartido y sobre las filas de salida restringidas. El modelo predice un ID de grupo entre 254 sujetos de icono y 4 marcas, que se expande a artevectorial editable mediante un compositor Python con reglas explicitas para badges, colores y texto entrecomillado. Un mecanismo de refuerzo puntua nombres de sujeto coincidentes.

El entrenamiento se realizo sobre 1.000 pares texto-SVG documentados en `pairs.jsonl`, con descripciones generadas por Qwen3.5-2B (Apache-2.0) incluyendo parafraseos de indicaciones revisadas. El arte proviene de Lucide (344 pares, ISC/MIT), Tabler (248 pares, MIT) y otras fuentes (el listado esta truncado en la model card). La seleccion de la epoca 10 con learning rate de 3e-05 en el experto compartido se hizo maximizando la media de IoU de primer plano y SSIM RGB a 256 px sobre 20 indicaciones de validacion (puntuacion 0.45263). La allowlist del dataset excluye logotipos de marca.

## Capacidades

- Generacion de iconos SVG editables a partir de indicaciones cortas en ingles (por ejemplo, "red and teal lamp").
- Generacion de marcas geometricas con texto entrecomillado (por ejemplo, `teal orbit logo "Nuviro"`).
- Seleccion entre 254 sujetos de icono y 4 tipos de marca mediante clasificacion sobre arte preexistente.
- Composicion de elementos (bandera con llama, combinaciones de formas y colores).
- Recoloreado de imagenes raster mediante entorno CUDA separado con codigo personalizado confiable del modelo base.
- Generacion de bocetos oscuros centrados mediante integracion con Cairo (`--sketch`).
- no disponible: soporte de tool calling, function calling, agentes, razonamiento multi-paso, matematicas o multilingueismo fuera del ingles.

## Casos de uso

- Prototipado rapido de iconos de interfaz: el modelo devuelve SVG editables en una sola pasada a partir de nombres cortos, adecuado para equipos que necesitan variantes de color de iconos Lucide o Tabler sin disenar desde cero.
- Generacion de logotipos geometricos con texto: indicaciones del tipo `teal orbit logo "Nuviro"` producen marcas centradas con tipografia integrada, utiles para pruebas de concepto de identidad visual.
- Automatizacion de pipelines de diseno: el adaptador se integra en scripts Python con MLX junto al compositor, permitiendo generar lotes de iconos con SVGO multipaso sin perdida apreciable (SSIM minimo 0.99881 en 300/300 salidas).
- Recoloreado de arte raster existente: mediante la ruta CUDA con `--image` se puede reescribir la paleta de un PNG de entrada manteniendo la geometria original, util para temas oscuros o variantes de marca.
- Generacion de cabeceras oscuras con boceto: con Cairo y el flag `--sketch` se producen bocetos centrados sobre fondo oscuro para documentacion tecnica o portadas.
- Evaluacion y formacion de modelos text-to-SVG: al publicar manifest de entrenamiento, gating con 300 indicaciones reales de Tabler y puntuaciones por indicacion, sirve como referencia reproducible para investigacion en generacion vectorial por seleccion.

## Benchmarks y rendimiento

Datos de la evaluacion publicada en la model card (300 indicaciones con nombres reales de iconos Tabler, presupuesto de 512 tokens para baselines, CLIP ViT-B/32 con fondo blanco):

| Sistema | SVG validos | CLIP cosine | IoU primer plano | SSIM RGB |
|---|---:|---:|---:|---:|
| LvW-SVG | 300/300 | 0.22828 | 0.23845 | 0.61643 |
| Mismas reglas sin LoRA | 300/300 | 0.22764 | 0.23398 | 0.60217 |
| Qwen3.5-2B BF16 | 214/300 | 0.16266 | 0.11410 | 0.40785 |
| Unlimited-Vector texto crudo | 0/300 | 0.00000 | 0.00000 | 0.00000 |

Metricas adicionales:

- Umbral de validez requerido: 97 % (cumplido con 300/300).
- Umbral de CLIP cosine requerido: 0.19266.
- Cambio medio de CLIP por efecto del LoRA: +0.00064.
- LoRA modifico 190 salidas respecto a la misma gramatica sin adaptador.
- SVGO multipaso retuvo SSIM RGB >= 0.99 en 300/300 salidas.
- Prueba de preservacion de color: 32/32 SVGs base coincidentes; IoU de primer plano 0.96919.
- La mediana de conteo de rutas fue 2 frente a un limite de 12.
- La mayor parte de la mejora frente a Qwen se debe a un mayor porcentaje de SVG validos.

No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K ni similares) en la informacion disponible.

## Requisitos de hardware

- Entorno principal en Apple Silicon (MLX), con Python 3.12, `uv` y CLI de Hugging Face; el decodificador congelado usa pesos 8-bit MLX.
- Entorno alternativo CUDA con `requirements.txt` para la ruta de procesamiento de imagen y recoloreado; requiere descargar el checkpoint del modelo base Unlimited-Vector (revision fijada en `1867ee80a6f5f6554b47a7ce79d5b4ccc84a41e1`).
- Generacion de bocetos con `--sketch` requiere Cairo y `DYLD_FALLBACK_LIBRARY_PATH` en Homebrew.
- VRAM estimada: no disponible; el repo ocupa 0.0 GB y no hay datos de consumo del decodificador base.
- GPU recomendadas: no disponible; el flujo principal apunta a Apple Silicon, con una ruta CUDA separada cuya GPU recomendada no se detalla.
- Cabe en GPU consumer: no disponible.
- Opciones de despliegue: cabezales exportados en GGUF, ONNX, ONNX fp16 y ONNX int8 (entradas float32 de ancho 3072, salidas 258 puntuaciones). GGUF almacena tensores personalizados y requiere `head.py`; llama.cpp estandar no puede cargarlo como modelo autonomo. vLLM, Ollama y TGI no se mencionan.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Aspecto | Unlimited-Vector-Text | Unlimited-Vector (base) | Qwen3.5-2B BF16 |
|---|---|---|---|
| Tipo | Adaptador LoRA text-to-SVG | Modelo base generativo | LLM generativo general |
| Parametros | 147.520 entrenables | no disponible | 2B |
| Contexto | no disponible (baselines: 512 tokens) | no disponible | no disponible |
| SVGs validos (300 prompts) | 300/300 | 0/300 (texto crudo) | 214/300 |
| CLIP cosine | 0.22828 | 0.00000 | 0.16266 |
| IoU primer plano | 0.23845 | 0.00000 | 0.11410 |
| SSIM RGB | 0.61643 | 0.00000 | 0.40785 |
| Licencia | MIT | MIT | Apache-2.0 |
| Idiomas | Ingles | no disponible | no disponible |

Ademas existen variantes del propio modelo con la misma salida (300/300 SVGs identicos usando caracteristicas cacheadas) exportadas a MLX, GGUF, ONNX, ONNX fp16 y ONNX int8.

## Limitaciones y advertencias

- Verbosidad y cobertura: solo selecciona entre 254 sujetos de icono y 4 marcas; indicaciones fuera de ese vocabulario pueden devolver simbolos sin relacion (por ejemplo, un caballo devolvio un croissant y una bolsa de playa devolvio una lampara).
- La model card limita la validez del gate a indicaciones cortas de iconos: descripciones largas, logotipos, coincidencia de bocetos y la herramienta Convert word-vote quedan fuera de la evaluacion.
- Idioma: soporte solo en ingles; captions y nombres estan en ingles.
- Riesgo de alucinacion visual: el modelo no verifica la correspondencia semantica entre indicacion y arte cuando el sujeto no coincide con el vocabulario cerrado.
- La preservation de imagen solo se verifico por reproduccion (replay); una pasada CUDA end-to-end fresca no esta verificada.
- El entorno CUDA ejecuta codigo personalizado confiable del modelo base (riesgo de seguridad operativa) y no interpreta ediciones geometricas arbitrarias.
- GGUF no es cargable en llama.cpp estandar como modelo autonomo.
- Los archivos ONNX int8 y FP16 pueden cambiar decisiones de cierre respecto a float32.
- Solapamiento de pretraining del modelo base desconocido; solapamiento entre el dataset de finetuning y los nombres completos de iconos Tabler excluido, pero palabras sueltas pueden reaparecer.
- Licencia MIT en base y adaptador; arte fuente con licencias ISC/MIT; la allowlist excluye logos de marca, pero no se detalla el regimen de cada fuente mas alla del listado (que aparece truncado en la model card).

## Enlaces

- Hugging Face (modelo principal): https://huggingface.co/Lucasgitguy-co/Unlimited-Vector-Text
- Modelo base: https://huggingface.co/Lucasgitguy-co/Unlimited-Vector
- Variante MLX: https://huggingface.co/Lucasgitguy-co/Unlimited-Vector-Text-MLX
- Variante GGUF: https://huggingface.co/Lucasgitguy-co/Unlimited-Vector-Text-GGUF
- Variante ONNX: https://huggingface.co/Lucasgitguy-co/Unlimited-Vector-Text-ONNX
- Codigo fuente y CI: https://github.com/Gitguy268/lvw-svg
- Guia de reproduccion: https://huggingface.co/Lucasgitguy-co/Unlimited-Vector-Text/blob/main/REPRODUCE.md
- Manifest de entrenamiento: https://huggingface.co/Lucasgitguy-co/Unlimited-Vector-Text/blob/main/pairs.jsonl
- Puntuaciones por prompt: https://huggingface.co/Lucasgitguy-co/Unlimited-Vector-Text/blob/main/candidate-scores.json
- Informe de imagen: https://huggingface.co/Lucasgitguy-co/Unlimited-Vector-Text/blob/main/image-report.json
- Hoja de contacto: https://huggingface.co/Lucasgitguy-co/Unlimited-Vector-Text/blob/main/contact-sheet.png
