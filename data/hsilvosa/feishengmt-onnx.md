# hsilvosa/feishengmt-ONNX

## Resumen

feishengmt-ONNX es la exportación a ONNX, cuantizada en formato `q4f16`, del modelo de traducción hsilvosa/feishengmt, a su vez derivado y ajustado del modelo tencent/Hy-MT2-1.8B (arquitectura `hunyuan_v1_dense`, licencia Apache-2.0). Está pensado para traducción automática en el navegador del lado del cliente mediante `transformers.js` y `onnxruntime-web` con WebGPU, sin necesidad de servidor ni backend de inferencia.

La versión 2.5 del export ocupa 932,83 MB de pesos en int4 con activaciones fp16 (block_size 128, algoritmo `k_quant`, operadores `MatMulNBits` con zero-points) y cubre 12 idiomas de destino: inglés, español, francés, portugués, indonesio, japonés, coreano, alemán, ruso, tailandés, árabe y vietnamita, usando el chino como idioma origen principal. Incluye optimizaciones específicas para WebGPU, como el recorte de las tablas de caché RoPE de 262144 a 8192 posiciones (ahorro de 65,01 MB sin pérdida para contextos de hasta 8k) y una caché KV estática en fp16 con dimensión de cabeza 128.

Su relevancia actual radica en que permite traducción multilingüe de calidad en aplicaciones web sin infraestructura, algo útil para lectores de novelas wuxia/xianxia (el dominio declarado del modelo base) y para interfaces multilingües que necesitan privacidad y baja latencia en el cliente.

## Especificaciones tecnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso (`hunyuan_v1_dense`, derivado de tencent/Hy-MT2-1.8B) |
| Parámetros totales | No disponible en la información proporcionada (modelo base de 1,8B según su nombre) |
| Parámetros activos | No aplica (arquitectura densa) |
| Longitud de contexto | 8192 tokens (tablas RoPE recortadas a `[8192, 64]`) |
| Tipos de cuantización | `q4f16` (int4 pesos, fp16 activaciones, block_size 128, `k_quant`) |
| Idiomas soportados | zh (origen) y 12 destinos: en, es, fr, pt, id, ja, ko, de, ru, th, ar, vi |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (`model_q4f16.onnx` + `model_q4f16.onnx_data`, formato externo) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura `hunyuan_v1_dense` de Tencent, un transformer denso de la familia Hy-MT2 orientado a traducción. La model card no detalla el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO; únicamente indica que el modelo base es tencent/Hy-MT2-1.8B (Apache-2.0) y que hsilvosa/feishengmt es un ajuste/derivado del mismo, sin respaldo de Tencent.

La innovación técnica del export reside en la optimización para WebGPU: cuantización int4 con `MatMulNBits` y zero-points, caché KV estática en fp16 (128 tensores de entrada/salida con dimensión de cabeza 128), recorte exacto de las tablas `cos_cache` y `sin_cache` de `[262144, 64]` a `[8192, 64]`, normalización de `rope_scaling` y `rope_theta`, y tokenizador `PreTrainedTokenizerFast` con `chat_template` y `special_tokens_map.json` embebidos. El grafo ONNX ocupa 0,39 MB con 518 tensores externos y cero referencias faltantes, verificado localmente con comprobaciones automáticas de esquema y rangos de bytes.

## Capacidades

- Traducción de texto del chino a 12 idiomas de destino (en, es, fr, pt, id, ja, ko, de, ru, th, ar, vi), invocada mediante prompts de instrucción en inglés o chino.
- Generación de texto autoregresiva con decodificación greedy (`do_sample: false`) o muestreo.
- Especialización en contenido wuxia y xianxia, el dominio declarado del modelo base.
- Ejecución en navegador mediante `transformers.js` y `onnxruntime-web` con WebGPU (`shader-f16`).
- Soporte de `chat_template` embebido para formatear conversaciones de rol usuario/asistente.
- Capacidad multilingüe de salida en 12 idiomas; no se documentan capacidades de tool calling, agentes, visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Traducción de novelas wuxia/xianxia en el navegador: el modelo está ajustado a ese dominio y puede traducir capítulos del chino a español, inglés u otros idiomas directamente en una aplicación web, sin enviar el texto a servidores externos.
- Lectores web multilingües: una extensión o página que use `transformers.js` con WebGPU puede traducir párrafos seleccionados por el usuario en tiempo real, aprovechando los 932,83 MB de pesos int4 para una descarga razonable.
- Privacidad en traducción de documentos sensibles: al ejecutarse íntegramente en el cliente, evita la exposición de contratos o comunicaciones a APIs de terceros.
- Subtitulado o localización de contenido breve: con contexto de 8k tokens y decodificación greedy, es adecuado para traducir diálogos, descripciones de producto o textos de interfaz de forma determinista.
- Prototipado de aplicaciones de traducción sin backend: permite validar flujos de traducción en demos estáticas o entornos sin GPU de servidor, usando únicamente el navegador del usuario.
- Traducción por lotes en aplicaciones de escritorio basadas en Electron o WebView con WebGPU, reutilizando el mismo export ONNX sin infraestructura adicional.
- Evaluación de calidad de traducción en investigación: al ser un export reproducible con revisión fijada (`revision: "v2.5"`), sirve para comparar resultados de traducción en el navegador frente a modelos de servidor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 1 GB para los pesos `q4f16` (932,83 MB) más la caché KV en fp16 (128 tensores con dimensión de cabeza 128) y el grafo de 0,39 MB; el consumo total depende de la longitud de contexto utilizada hasta 8k tokens.
- GPU recomendadas: cualquier GPU con soporte WebGPU y `shader-f16`; en servidores no se documenta despliegue con A100, H100 ni RTX 4090, ya que el export está orientado a navegador.
- GPU de consumo: cabe en GPU integradas y dedicadas modernas con WebGPU (el requisito explícito de la model card es un navegador con WebGPU y `shader-f16`); no se especifican modelos concretos.
- Opciones de despliegue: `transformers.js` con `onnxruntime-web` y dispositivo `webgpu`; no se documentan vLLM, llama.cpp, Ollama ni TGI para este export.
- Latencia y throughput: no disponibles en la información proporcionada.
- Existe una variante más pequeña, hsilvosa/feishengmt-v2-1.2B-ONNX, con 614,61 MB de descarga para los 12 idiomas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| feishengmt-ONNX (v2.5) | Base de 1,8B (no confirmado en card) | 8192 tokens | ONNX q4f16 (932,83 MB) | Apache-2.0 | Hugging Face, uso en navegador con WebGPU |
| hsilvosa/feishengmt-v2-1.2B-ONNX | Base de 1,2B (según nombre) | No disponible | ONNX (614,61 MB) | Apache-2.0 | Hugging Face, uso en navegador |
| tencent/Hy-MT2-1.8B | 1,8B (según nombre) | No disponible | Pesos originales (no ONNX) | Apache-2.0 | Hugging Face, requiere backend de inferencia |
| hsilvosa/feishengmt | No disponible | No disponible | Pesos base (no ONNX) | Apache-2.0 | Hugging Face |

## Limitaciones y advertencias

- El modelo está orientado a traducción desde chino; no se documenta calidad para traducción entre los 12 idiomas de destino sin pasar por chino.
- No es un modelo oficial de Tencent: es un derivado modificado y cuantizado de tencent/Hy-MT2-1.8B y no cuenta con su respaldo.
- La cuantización int4 puede introducir degradación de calidad frente a los pesos originales en fp16/bf16; no hay benchmarks publicados que la cuantifiquen.
- Requiere un navegador con WebGPU y soporte de `shader-f16`; sin esa capacidad no puede ejecutarse.
- El contexto está recortado a 8192 tokens mediante el recorte de tablas RoPE; textos más largos deben dividirse en fragmentos.
- No se documentan mecanismos de tool calling, agentes ni moderación de contenido; en producción conviene añadir filtros propios.
- La licencia Apache-2.0 permite uso comercial, pero debe conservarse la atribución a Tencent (ver `NOTICE` del repositorio).
- Riesgo de alucinación y sesgos: no disponible en la información proporcionada; al ser un modelo de traducción, conviene validar terminología especializada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hsilvosa/feishengmt-ONNX
- Modelo base ajustado: https://huggingface.co/hsilvosa/feishengmt
- Modelo original de Tencent: https://huggingface.co/tencent/Hy-MT2-1.8B
- Variante más pequeña: https://huggingface.co/hsilvosa/feishengmt-v2-1.2B-ONNX
- Librería transformers.js: https://github.com/huggingface/transformers.js
