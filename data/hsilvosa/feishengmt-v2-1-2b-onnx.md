# hsilvosa/feishengmt-v2-1.2B-ONNX

## Resumen

feishengmt-v2-1.2B-ONNX es la exportación a formato ONNX, optimizada para WebGPU y con cuantización q4f16, del modelo de traducción feishengmt-v2-1.2B, publicado por el usuario hsilvosa. Se trata de un modelo derivado (podado, destilado y cuantizado) del modelo de traducción Hy-MT2-1.8B de Tencent, reentrenado y adaptado para traducción de textos de temática wuxia y xianxia (literatura china de artes marciales y fantasía). El objetivo declarado es ofrecer traducción rápida directamente en una pestaña del navegador mediante transformers.js y WebGPU, sin necesidad de servidor.

El modelo emplea la arquitectura hunyuan_v1_dense con 24 capas y dimensión de embedding de 4608, y está pensado especialmente para la dirección chino→inglés en portátiles, GPUs integradas o dispositivos con ancho de banda limitado. Los pesos cuantizados ocupan 614,61 MB (un 42,8 % menos que la versión v1.2 de 1.074,79 MB), lo que lo hace viable para ejecución en cliente.

Es relevante ahora porque demuestra un flujo completo de despliegue de traducción neuronal en el navegador con WebGPU, con licencia Apache-2.0 y soporte para ocho idiomas, aunque su calidad máxima se reserva a la dirección chino→inglés y a la versión insignia de 1.8B para idiomas secundarios europeos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | hunyuan_v1_dense (transformer denso), 24 capas, dimension de embedding 4608 |
| Parametros totales | 1,2B (modelo base feishengmt-v2-1.2B) |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | hasta 8k tokens (cache RoPE recortada a [8192, 64]; contexto mayor no verificado) |
| Tipos de cuantizacion | q4f16 (pesos int4, activaciones fp16, block_size=128, algo k_quant) |
| Idiomas soportados | zh, en, ja, ko, fr, pt, es, id |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (model_q4f16.onnx + model_q4f16.onnx_data), tokenizer PreTrainedTokenizerFast con chat_template |

## Arquitectura y entrenamiento

El modelo base feishengmt-v2-1.2B emplea la arquitectura hunyuan_v1_dense, un transformer denso de 24 capas con dimensión de embedding 4608. Deriva de tencent/Hy-MT2-1.8B mediante un proceso de poda, destilación y ajuste orientado a traducción de literatura wuxia y xianxia, según declara el autor. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO.

La exportación ONNX se realizó con onnxruntime_genai.models.builder usando `-p int4 -e webgpu`, con cuantización q4f16 (block_size=128, k_quant). Entre las optimizaciones destacadas figuran el recorte de las tablas de caché RoPE de [262144, 64] a [8192, 64] (ahorro de 65,02 MB, bit-exacto para contexto ≤8k), una dimensión de cabeza de KV cache estática de 128 (96 tensores KV de entrada/salida en fp16) y el uso de inicializadores lm_head atados. El grafo tiene 51 entradas y 49 salidas, con 16 operadores ONNX, y se verificó la decodificación greedy en vivo con onnxruntime 1.32.0.

## Capacidades

- Traducción automática entre los ocho idiomas declarados (zh, en, ja, ko, fr, pt, es, id), con especial énfasis en chino→inglés.
- Generación de texto condicionada por plantilla de chat (chat_template embebida en el tokenizer).
- Traducción de textos de temática wuxia y xianxia, dominio para el que fue ajustado.
- Ejecución en navegador mediante transformers.js y WebGPU, con soporte de shader-f16.
- Decodificación greedy determinista (do_sample: false) verificada localmente.
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Traducción chino→inglés en el navegador: integrar el pipeline de transformers.js con device "webgpu" para traducir fragmentos de novelas wuxia directamente en una pestaña, sin backend, aprovechando los 614,61 MB de pesos y el contexto de hasta 8k tokens.
- Extensión de navegador para lectura de literatura china: traducir párrafos seleccionados de webs de novelas xianxia en tiempo real, dado el ajuste específico del modelo a ese dominio y su tamaño reducido.
- Aplicación de escritorio ligera: empaquetar el ONNX con onnxruntime para traducir documentos en equipos con GPU integrada o portátiles de gama media, donde un modelo de 1,2B cuantizado a int4 cabe en memoria.
- Traducción offline en dispositivos con ancho de banda limitado: distribuir el modelo una sola vez (1,3 GB de repo) y ejecutar traducciones posteriores sin conexión.
- Prototipado rápido de pipelines de traducción: usar la exportación ONNX como referencia para validar latencia y calidad (COMET) en una build concreta de onnxruntime-web antes de fijar producción.
- Traducción multilingüe de apoyo (ja, ko, fr, pt, es, id): emplear el modelo para direcciones secundarias, asumiendo que el autor recomienda la versión insignia de 1.8B para máxima calidad en idiomas europeos secundarios.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo aporta métricas de tamaño y verificación estructural (pesos de 614,61 MB, grafo de 0,29 MB, 390 tensores externos sin referencias faltantes, 51 entradas / 49 salidas, 16 operadores ONNX) y recomienda medir throughput y COMET en la build objetivo de onnxruntime-web.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos q4f16 ocupan 614,61 MB; con caché KV en fp16 y activaciones, el consumo total dependerá del contexto, pero el modelo está diseñado para caber en memoria de GPU integrada.
- GPU recomendadas: cualquier GPU con soporte WebGPU y shader-f16 (GPUs integradas modernas, portátiles); no se especifican modelos discretos concretos.
- Cabe en GPU de consumo: sí, por su tamaño reducido; el requisito real es un navegador con WebGPU y soporte de shader-f16.
- Opciones de despliegue: transformers.js con WebGPU (dtype q4f16), onnxruntime (verificado con 1.32.0); no se documentan vLLM, llama.cpp, Ollama ni TGI para este export.
- Latencia y throughput: no disponibles; el autor indica que deben medirse en la build de onnxruntime-web objetivo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato / despliegue |
|---|---|---|---|---|---|
| feishengmt-v2-1.2B-ONNX | 1,2B | hasta 8k (verificado) | 8 | Apache-2.0 | ONNX q4f16, WebGPU / transformers.js |
| hsilvosa/feishengmt-ONNX (insignia) | 1,8B (Hy-MT2) | no disponible | 8 (mejor en fr, es, pt, id) | Apache-2.0 | ONNX, 932,83 MB |
| tencent/Hy-MT2-1.8B (original) | 1,8B | no disponible | no disponible | Apache-2.0 | pesos originales (safetensors presumiblemente) |

El modelo se posiciona como la variante ultraligera de la familia feishengmt; frente a la versión insignia de 1,8B sacrifica calidad en idiomas europeos secundarios a cambio de un 34 % menos de peso (614,61 MB frente a 932,83 MB) y de un 42,8 % menos que la v1.2 previa.

## Limitaciones y advertencias

- El propio autor indica que está optimizado para chino→inglés; para máxima calidad o idiomas europeos secundarios (fr, es, pt, id) recomienda la versión de 1,8B.
- No está respaldado por Tencent, pese a derivar de Hy-MT2.
- El recorte de la caché RoPE a [8192, 64] es bit-exacto solo para contexto ≤8k; no se garantiza comportamiento correcto más allá.
- Requiere navegador con WebGPU y soporte de shader-f16; el rendimiento y la calidad (COMET) deben validarse en la build concreta de onnxruntime-web antes de producción.
- Riesgo de alucinación y sesgos: no documentados en la información disponible.
- La licencia Apache-2.0 permite uso comercial, pero debe conservarse el aviso NOTICE y la atribución a Hy-MT2 de Tencent.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; madurez y soporte comunitario no verificados.

## Enlaces

- Hugging Face: https://huggingface.co/hsilvosa/feishengmt-v2-1.2B-ONNX
- Modelo base: https://huggingface.co/hsilvosa/feishengmt-v2-1.2B
- Versión insignia ONNX: https://huggingface.co/hsilvosa/feishengmt-ONNX
- Modelo original de Tencent: https://huggingface.co/tencent/Hy-MT2-1.8B
- transformers.js: https://github.com/huggingface/transformers.js
