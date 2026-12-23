# mccloskeybr/attn_viz

## Resumen

`mccloskeybr/attn_viz` es un transformer decoder-only de 69,6 millones de parametros entrenado desde cero por el usuario mccloskeybr con un objetivo puramente educativo: servir como visualizador interactivo del mecanismo de atencion en el navegador. El modelo se exporta a ONNX en int8 para ejecutarse con `onnxruntime-web` sobre WebGPU o WASM, y expone no solo los logits sino tambien las matrices de atencion pre-softmax y post-softmax de cada capa y cabeza.

Su interes no reside en el rendimiento, sino en la transparencia: al omitir deliberadamente tecnicas modernas (RoPE, GQA, SwiGLU, RMSNorm o atencion de ventana deslizante), la arquitectura resulta didactica y facil de inspeccionar. Con 12 capas, 10 cabezas, `d_model = 640` y una ventana de contexto de 512 tokens, esta pensado para prompts cortos en ingles y para que un lector pueda ver como fluye la informacion entre tokens.

El entrenamiento cubre aproximadamente 10.750 millones de tokens en tres fases (warmup, stable, decay) sobre un corpus en ingles que mezcla FineWeb-Edu, Cosmopedia-v2, Wikipedia, Simple Wikipedia, FineMath-4plus y TinyStories. El modelo no esta ajustado por instrucciones y su uso previsto es la docencia y la experimentacion, no la produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (sin RoPE, GQA, SwiGLU, RMSNorm ni sliding-window attention) |
| Parametros totales | 69,6 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantizacion | Weight-only int8 (opset 17, `DequantizeLinear`, activaciones float32); checkpoint PyTorch en precision completa |
| Idiomas soportados | Ingles (`en`) |
| Licencia | MIT |
| Formato de pesos | ONNX (`model_69m.onnx`, ~69 MB) y PyTorch (`model_69m.pt`, ~265 MB) |
| Capas / cabezas | 12 capas, 10 cabezas, `d_model = 640`, `d_head = 64` |
| Tokenizer | Byte-Level BPE de 16.384 tokens (`tokenizer.json`, ~1,1 MB) |
| Tamano del repo | 0,4 GB |
| Libreria | `onnx` |

## Arquitectura y entrenamiento

El modelo sigue el diseno clasico de un transformer decoder-only: 12 capas con 10 cabezas de atencion, dimension de modelo 640 y dimension por cabeza 64. Emplea codificacion posicional sinusoidal, Pre-LayerNorm, proyecciones explicitas `W_q`, `W_k`, `W_v` y `W_o`, un MLP GELU de dos capas con expansion 4x y embeddings atados (tied embeddings) entre entrada y salida. La ausencia intencionada de RoPE, GQA, SwiGLU, RMSNorm y atencion de ventana deslizante responde a un criterio pedagogico: mantener la implementacion lo mas cercana posible al transformer original para que las visualizaciones de atencion sean interpretables.

El entrenamiento abarca aproximadamente 10.750 millones de tokens repartidos en tres etapas de warmup, stable y decay, sobre texto en ingles procedente de FineWeb-Edu, Cosmopedia-v2, Wikipedia, Simple Wikipedia, FineMath-4plus y TinyStories. La perdida de validacion final es de 2,48, equivalente a una perplejidad de 11,96. No se menciona en la informacion disponible el uso de RLHF, DPO ni tecnicas de decodificacion especulativa.

## Capacidades

- Generacion de texto autoregresiva en ingles sobre prompts cortos (hasta 512 tokens).
- Inspeccion del mecanismo de atencion: el grafo ONNX devuelve `attn_scores` (pre-softmax) y `attn_weights` (post-softmax) con forma `[12, 10, T, T]`, lo que permite visualizar la atencion por capa y cabeza.
- Ejecucion en navegador mediante `onnxruntime-web` con backend WebGPU o WASM.
- Razonamiento basico y generacion de codigo muy limitados por el tamano (69,6 M de parametros) y por la ausencia de ajuste por instrucciones.
- No dispone de soporte de tool calling ni function calling.
- No dispone de capacidades de agente ni de razonamiento multi-paso estructurado.
- Multilingue: no, unicamente ingles.
- Capacidades especiales: salida explicita de matrices de atencion para visualizacion; no hay modo de razonamiento ni vision ni audio.

## Casos de uso

- Docencia de mecanismos de atencion: el modelo permite mostrar en una pagina web como cada cabeza atiende a los tokens de un prompt corto, gracias a las salidas `attn_scores` y `attn_weights` expuestas por el ONNX.
- Visualizador interactivo en el navegador: al ejecutarse con `onnxruntime-web` sobre WebGPU o WASM, puede integrarse en una demo estatica sin backend, con un peso de ~69 MB.
- Experimentos de interpretabilidad: investigadores pueden comparar patrones de atencion entre capas y cabezas en un modelo pequeno y sin tecnicas modernas que oscurezcan el analisis.
- Validacion de pipelines ONNX: sirve como caso de prueba para flujos de exportacion a ONNX con cuantizacion weight-only int8 (opset 17) y verificacion de formas de salida.
- Prototipado de interfaces de analisis de tokens: la salida `logits` de forma `[1, T, 16384]` permite construir visores de distribucion de probabilidad por posicion.
- Educacion sobre tokenizacion BPE: el `tokenizer.json` de 16.384 tokens permite ilustrar la segmentacion byte-level BPE en ejercicios practicos.
- Demostraciones de inferencia en cliente: util para mostrar las ventajas y limitaciones de ejecutar un transformer completo en el navegador sin servidor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato de rendimiento proporcionado es la perdida de validacion final de 2,48 (perplejidad 11,96) tras aproximadamente 10.750 millones de tokens de entrenamiento.

## Requisitos de hardware

- Inferencia en navegador: el archivo ONNX weight-only int8 ocupa ~69 MB, por lo que cabe holgadamente en cualquier equipo con WebGPU o WASM; el checkpoint PyTorch completo ocupa ~265 MB.
- VRAM estimada para inferencia en PyTorch: no disponible de forma explicita; por el tamano del checkpoint (~265 MB en float32) es del orden de unos cientos de MB, incluyendo activaciones para contexto de 512 tokens.
- GPU recomendadas: no se especifican; el modelo esta disenado para ejecutarse en el cliente, no en GPU de datacenter.
- Cabe en GPU de consumo: si, con margen amplio, dado su tamano inferior a 100 M de parametros.
- Opciones de despliegue: `onnxruntime-web` (WebGPU / WASM) para el archivo ONNX; PyTorch para el checkpoint `model_69m.pt` mediante `VanillaTransformer.from_checkpoint("model_69m.pt")`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se han proporcionado datos comparativos en la informacion disponible. Como referencia de categoria, el modelo pertenece al segmento de transformers educativos de menos de 100 M de parametros con contexto de 512 tokens y licencia permisiva, pero no se dispone de cifras de benchmarks que permitan compararlo con alternativas concretas.

| Modelo | Parametros | Contexto | Licencia | Formato | Benchmarks |
|---|---|---|---|---|---|
| `mccloskeybr/attn_viz` | 69,6 M | 512 | MIT | ONNX, PyTorch | no disponible |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Modelo base sin ajuste por instrucciones: no responde a instrucciones en formato conversacional y puede cometer errores factuales.
- Ventana de contexto muy limitada (512 tokens), insuficiente para documentos largos o conversaciones multi-turno extensas.
- Unicamente ingles; no hay soporte multilingue.
- Tamano reducido (69,6 M de parametros): capacidad de razonamiento, codigo y matematicas muy restringida en comparacion con modelos de miles de millones de parametros.
- Riesgo de alucinacion alto en preguntas factuales, coherente con su perdida de validacion (perplejidad 11,96) y su proposito educativo.
- Sesgos: no se documentan sesgos especificos en la informacion disponible; al entrenarse sobre corpus web en ingles (FineWeb-Edu, Wikipedia, etc.) es previsible que herede sesgos de esas fuentes.
- Licencia MIT: permite uso comercial y modificacion con atribucion, pero el modelo no esta pensado para produccion.
- La ausencia deliberada de tecnicas modernas (RoPE, GQA, SwiGLU, RMSNorm) implica que su comportamiento no es representativo de los transformers actuales.
- No se especifican requisitos de hardware ni metricas de latencia, por lo que cualquier despliegue en produccion requeriria evaluacion propia.

## Enlaces

- Hugging Face: https://huggingface.co/mccloskeybr/attn_viz
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la informacion disponible.
