# ANANT786/gpt2-int8-numpy

## Resumen

gpt2-int8-numpy es una recodificación en enteros de 8 bits de GPT-2 small (124 millones de parámetros) publicada por el usuario ANANT786. El modelo no introduce cambios en la arquitectura original de OpenAI: se limita a almacenar cada matriz de pesos bidimensional como int8 acompañada de una escala float32 por fila, de modo que la reconstrucción aproximada es `weight ≈ int8 * scale`. El resultado es un archivo de 125,3 MB frente a los 497,8 MB del GPT-2 original en float32, una reducción de 3,97 veces.

La particularidad del proyecto es que va acompañado de un motor de inferencia escrito desde cero en NumPy, sin PyTorch ni la librería `transformers`, distribuido en el propio repositorio (`gpt2/`). El objetivo declarado es demostrar que es posible ejecutar GPT-2 con pesos cuantizados en un entorno de solo NumPy, y medir el coste de la cuantización en términos de perplejidad. Los pesos se descomprimen a float32 al cargarlos, por lo que el ahorro es de almacenamiento, no de cómputo.

El modelo es relevante como referencia educativa y como prueba de concepto de cuantización int8 sin calibración (round-to-nearest con una escala por fila), no como alternativa de producción a GPT-2.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (GPT-2 small), sin modificaciones |
| Parametros totales | 124 millones (GPT-2 small) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 1024 tokens (contexto nativo de GPT-2) |
| Tipos de cuantizacion | int8 con una escala float32 por fila (per-row), round-to-nearest sin calibración |
| Idiomas soportados | No disponible (el modelo base GPT-2 está entrenado principalmente en inglés) |
| Licencia | MIT |
| Formato de pesos | safetensors (`model_int8.safetensors`), con tensores `name` (int8) y `name.scale` (float32, forma `(rows, 1)`) |

## Arquitectura y entrenamiento

La arquitectura es exactamente la de GPT-2 small de OpenAI: 12 capas de transformer decoder-only, 12 cabezas de atención, dimensión de embedding de 768 y 124 millones de parámetros. No hay cambios estructurales, ni fine-tuning, ni entrenamiento adicional: el autor toma los pesos de `openai-community/gpt2` y los recodifica.

El proceso de cuantización es deliberadamente simple. Para cada matriz de pesos 2-D (embeddings y capas lineales) se calcula una escala float32 por fila, de forma que cada fila ajusta su propio rango dinámico. Las biases y los pesos de layer-norm se mantienen en float32. Las máscaras de atención almacenadas (`h.*.attn.bias`) se omiten porque no son pesos. No se emplea calibración con datos, a diferencia de métodos como GPTQ o AWQ, que el propio autor señala que perderían menos precisión.

El motor de inferencia incluido en el repositorio (`gpt2/`) está escrito íntegramente en NumPy, con soporte de caché KV (`use_cache=True`). El autor reporta que el motor en float32 coincide con `transformers` dentro de 6,6e-4 en los logits sobre 3 prompts, con el mismo token top-1 en todos los casos. Los pesos del archivo safetensors son idénticos (diferencia máxima 0,0) a los generados por la ruta `quantize_params(per_row=True)` del repositorio de GitHub.

## Capacidades

- Generación de texto autoregresiva con decodificación greedy y caché KV.
- Modelado de lenguaje en inglés (capacidad heredada de GPT-2 small).
- Inferencia en un entorno de solo NumPy, sin dependencias de PyTorch ni `transformers` (requiere `numpy`, `regex`, `safetensors` y `huggingface_hub`).
- Reconstrucción de pesos int8 a float32 en tiempo de carga.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene modo de pensamiento ni capacidades de visión o audio.
- Capacidades multilingües limitadas a las del GPT-2 original (principalmente inglés).

## Casos de uso

- Docencia y estudio de cuantización: el modelo sirve para ilustrar el compromiso entre tamaño de almacenamiento y perplejidad con una implementación mínima y auditable, comparando directamente int8 per-array (33,450 de perplejidad) frente a int8 per-row (32,727) y float32 (29,828).
- Inferencia en entornos sin PyTorch: proyectos donde no se puede instalar el stack de deep learning (entornos embebidos, restricciones de dependencias) pueden ejecutar GPT-2 con solo NumPy y safetensors.
- Prototipado de motores de inferencia: el código de `gpt2/` sirve como base para quien quiera implementar su propio motor de transformer y validarlo contra `transformers` usando la comparación de logits incluida.
- Pruebas de regresión de cuantización: la métrica de coincidencia top-1 frente a float32 (82,1 % para per-row) permite evaluar métodos de cuantización alternativos sobre el mismo conjunto de 342 tokens.
- Generación de texto corta en inglés con fines de demostración: el ejemplo de la model card produce continuaciones coherentes con decodificación greedy sobre prompts sencillos.
- Reproducción de experimentos: el repositorio de GitHub incluye los scripts de evaluación (`results/eval_quant.txt`, `results/compare_hf.txt`) para replicar las cifras de perplejidad y la comparación con Hugging Face.

## Benchmarks y rendimiento

Datos declarados por el autor (no verificados) sobre `data/sample.txt`, un texto de 342 tokens:

| Pesos | Tamano | Reduccion | Perplejidad | Cambio | Mismo token top-1 que float32 |
|---|---|---|---|---|---|
| float32 (original) | 497,8 MB | 1,00x | 29,828 | — | 100,0 % |
| int8, una escala por array | 124,8 MB | 3,99x | 33,450 | +12,1 % | 77,4 % |
| int8, una escala por fila (este modelo) | 125,3 MB | 3,97x | 32,727 | +9,7 % | 82,1 % |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La única métrica reportada es la perplejidad sobre un conjunto de 342 tokens, insuficiente para caracterizar el rendimiento general del modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: al descomprimirse los pesos a float32 en carga, el consumo de memoria es el del GPT-2 small original, aproximadamente 500 MB de pesos más la caché KV (unos pocos cientos de MB adicionales según la longitud de contexto y el batch).
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM es suficiente; el modelo cabe holgadamente en GTX 1060, RTX 3060, RTX 4090, A100 o H100.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU moderna, e incluso en CPU.
- Opciones de despliegue: el motor incluido en el repositorio (NumPy puro). No se proporcionan integraciones con vLLM, llama.cpp, Ollama ni TGI, y el formato safetensors con tensores int8 y escalas por fila no es directamente compatible con esos motores sin conversión.
- Latencia y throughput estimados: no disponibles. El ahorro de la cuantización es de almacenamiento, no de cómputo, ya que los pesos se convierten a float32 al cargar.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Perplejidad (sample.txt) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gpt2-int8-numpy (este modelo) | 124 M | 1024 | 32,727 (int8 per-row) | MIT | Hugging Face + GitHub |
| openai-community/gpt2 (float32) | 124 M | 1024 | 29,828 | MIT | Hugging Face |
| GPT-2 small int8 per-array (misma familia) | 124 M | 1024 | 33,450 | MIT | Repositorio del autor |

No se dispone de datos comparativos frente a otras alternativas cuantizadas de GPT-2 (por ejemplo, variantes en GGUF o GPTQ) en la información proporcionada.

## Limitaciones y advertencias

- La cuantización introduce una degradación medible: +9,7 % de perplejidad y solo el 82,1 % de coincidencia en el token top-1 frente a float32, sobre una muestra muy pequeña de 342 tokens.
- La evaluación es insuficiente para uso en producción: un único conjunto de 342 tokens no permite extrapolar el comportamiento en dominios reales.
- El modelo hereda todos los sesgos y limitaciones de GPT-2 small: entrenado principalmente en inglés, con conocimiento desactualizado y tendencia a generar texto plausible pero incorrecto.
- Riesgo de alucinación alto, como en cualquier GPT-2 small sin ajuste por instrucciones.
- No está ajustado para seguir instrucciones ni para diálogo; la generación es de continuación de texto.
- El ahorro de memoria es solo en disco: al cargar, los pesos vuelven a float32, por lo que no reduce la VRAM ni acelera la inferencia.
- El formato int8 con escalas por fila no es compatible de forma nativa con motores estándar (vLLM, llama.cpp, TGI); requiere el motor NumPy incluido o una conversión.
- Licencia MIT: permite uso comercial, pero el modelo base GPT-2 también es MIT, por lo que no hay restricciones adicionales conocidas.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso o validación por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ANANT786/gpt2-int8-numpy
- Repositorio del motor de inferencia: https://github.com/Anant-srivastav/gpt2-inference-engine
- Resultados de evaluación de cuantización: https://github.com/Anant-srivastav/gpt2-inference-engine/blob/main/results/eval_quant.txt
- Comparación con Hugging Face transformers: https://github.com/Anant-srivastav/gpt2-inference-engine/blob/main/results/compare_hf.txt
- Modelo base: https://huggingface.co/openai-community/gpt2
