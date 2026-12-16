# client-onnx-hub/opus-mt-tc-big-gmq-en

## Resumen

`client-onnx-hub/opus-mt-tc-big-gmq-en` es una exportación a ONNX del modelo de traducción automática `Helsinki-NLP/opus-mt-tc-big-gmq-en`, desarrollado originalmente por el grupo Language Technology de la Universidad de Helsinki (Helsinki-NLP). El modelo traduce desde el gmq (código ISO 639-5 para lenguas germánicas septentrionales, que incluye danés, sueco, noruego, islandés y feroés) hacia inglés.

La versión aquí descrita no es un modelo nuevo, sino un empaquetado para el ecosistema Transformers.js (`@huggingface/transformers`), con pesos en formato ONNX y variantes cuantizadas `q8` (INT8 para WASM/CPU) y `fp16` (para WebGPU). Está pensada para inferencia en el cliente (navegador o Node.js) sin necesidad de servidor.

Su relevancia radica en que permite desplegar traducción germánica-inglés de calidad OPUS-MT directamente en aplicaciones web y entornos edge, con un tamaño de repositorio de 1,0 GB y licencia CC-BY-4.0 que facilita el uso comercial con atribución.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Marian) |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | q8 (INT8), fp16 |
| Idiomas soportados | gmq (lenguas germánicas septentrionales) a inglés |
| Licencia | cc-by-4.0 |
| Formato de pesos | ONNX (safetensors no disponible en este repo) |

## Arquitectura y entrenamiento

El modelo base `Helsinki-NLP/opus-mt-tc-big-gmq-en` pertenece a la familia OPUS-MT de Helsinki-NLP, basada en la arquitectura Transformer encoder-decoder de Marian NMT. La variante "tc-big" indica un modelo de traducción multilingüe entrenado con datos de OPUS y con mayor capacidad que las variantes estándar. El sufijo "gmq" identifica el grupo de lenguas germánicas septentrionales como idioma origen.

La exportación a ONNX realizada por `client-onnx-hub` incluye la fusión y deduplicación de grafos del decodificador (cuando aplica) y la cuantización para inferencia en cliente. No se dispone de información detallada sobre el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas de RLHF o DPO, ya que la model card de esta exportación no lo detalla.

## Capacidades

- Traducción automática de lenguas germánicas septentrionales (danés, sueco, noruego, islandés, feroés) a inglés.
- Generación de texto secuencia a secuencia mediante pipeline `translation`.
- Inferencia en navegador y Node.js vía Transformers.js.
- Ejecución en CPU/WASM con cuantización `q8` y en WebGPU con `fp16`.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión ni audio.
- Capacidades multilingües limitadas al par gmq-inglés.

## Casos de uso

- Traducción en el navegador sin backend: integración directa en una aplicación web mediante Transformers.js para traducir texto de usuario desde sueco, danés o noruego a inglés, sin enviar datos a un servidor.
- Procesamiento de contenido escandinavo en pipelines editoriales: traducción automática de artículos, metadatos o descripciones de producto desde lenguas nórdicas al inglés antes de su publicación.
- Atención al cliente multilingüe en el cliente: traducción en tiempo real de mensajes de usuarios nórdicos en widgets o extensiones de navegador, reduciendo la dependencia de APIs externas.
- Normalización de datos para investigación: traducción de corpus en danés, sueco o noruego a inglés para facilitar su análisis con herramientas y modelos entrenados principalmente en inglés.
- Traducción offline en aplicaciones de escritorio o edge: despliegue en entornos con conectividad limitada usando la variante `q8` sobre CPU/WASM.
- Prototipado rápido de funcionalidades de traducción: evaluación de la calidad del par gmq-inglés en demos y pruebas de concepto sin infraestructura de servidor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el repositorio ocupa 1,0 GB e incluye variantes `q8` y `fp16`.
- La variante `q8` (INT8) está pensada para CPU/WASM, por lo que puede ejecutarse sin GPU.
- La variante `fp16` está pensada para WebGPU y requiere un navegador con soporte WebGPU.
- GPU recomendadas: no disponible.
- Cabe en GPU de consumo: no disponible (el modelo está orientado a inferencia en cliente, no a GPU de servidor).
- Opciones de despliegue: Transformers.js (`@huggingface/transformers`) en navegador o Node.js; no se documentan despliegues con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Arquitectura | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| client-onnx-hub/opus-mt-tc-big-gmq-en | Marian (ONNX, q8/fp16) | no disponible | cc-by-4.0 | Hugging Face (Transformers.js) |
| Helsinki-NLP/opus-mt-tc-big-gmq-en | Marian (PyTorch) | no disponible | cc-by-4.0 | Hugging Face |
| Otros modelos OPUS-MT gmq-en | Marian | no disponible | cc-by-4.0 | Hugging Face |

La diferencia principal frente al modelo upstream es el formato (ONNX frente a PyTorch) y la disponibilidad de variantes cuantizadas para inferencia en cliente. No se dispone de datos de rendimiento comparativo.

## Limitaciones y advertencias

- Solo cubre la dirección gmq a inglés; no traduce al revés ni entre lenguas germánicas septentrionales.
- No se documentan sesgos específicos, pero al ser un modelo NMT entrenado con datos OPUS puede heredar sesgos de esos corpus.
- Riesgo de alucinación en traducción: como todo modelo seq2seq, puede producir traducciones plausibles pero incorrectas en textos ambiguos o de dominio especializado.
- Longitud de contexto no documentada; textos muy largos pueden requerir fragmentación.
- Licencia CC-BY-4.0: permite uso comercial con atribución al modelo upstream y a la exportación.
- La model card indica que solo se replican artefactos ONNX y tokenizer; los pesos PyTorch originales están en el repositorio upstream.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en producción.

## Enlaces

- Hugging Face (exportación ONNX): https://huggingface.co/client-onnx-hub/opus-mt-tc-big-gmq-en
- Modelo upstream: https://huggingface.co/Helsinki-NLP/opus-mt-tc-big-gmq-en
