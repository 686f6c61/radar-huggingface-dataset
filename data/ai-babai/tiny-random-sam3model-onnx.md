# ai-babai/tiny-random-Sam3Model-ONNX

## Resumen

Tiny random SAM 3 ONNX es un artefacto de prueba publicado por el usuario ai-babai en Hugging Face. No es un modelo entrenado ni utilizable para segmentacion real: se trata de un fixture de regresion destinado a verificar que la implementacion de `Sam3Model` en Transformers.js carga correctamente y que la reutilizacion de caracteristicas de imagen o texto produce exactamente las mismas salidas que una ejecucion desde cero.

El modelo reproduce la arquitectura SAM 3 (Segment Anything Model 3) a escala minima: pesos inicializados aleatoriamente con `Sam3Config` y `Sam3Model` de Transformers 5.24.1, PyTorch 2.8.0 y semilla 1800. Se exporta a tres grafos ONNX en FP32 con opset 18 que suman 373.025 bytes en total, lo que lo convierte en un banco de pruebas extremadamente ligero para pipelines de CI.

Su relevancia es puramente de ingenieria: permite a los mantenedores de Transformers.js y a desarrolladores que integren SAM 3 en el navegador validar el cableado de entrada/salida (codificador de vision, codificador de texto y decodificador de prompts) sin necesidad de descargar pesos reales de cientos de megabytes. La model card advierte explicitamente de que el fixture "no tiene capacidad de segmentacion entrenada".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SAM 3 (vision encoder + text encoder + prompt decoder), transformer multimodal de segmentacion por prompts |
| Parametros totales | no disponible (repo de 0.0 GB; pesos aleatorios a escala minima) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible; longitud de texto fija de 32 tokens |
| Tipos de cuantizacion | solo FP32 (los tres grafos ONNX se exportan en FP32) |
| Idiomas soportados | no disponible; tokenizer limitado a los prompts `cat` y `truck` |
| Licencia | apache-2.0 |
| Formato de pesos | ONNX (opset 18), tres ficheros: `vision_encoder.onnx`, `text_encoder.onnx`, `prompt_decoder.onnx` |

## Arquitectura y entrenamiento

El modelo sigue la topologia de SAM 3 dividida en tres etapas. El `vision_encoder.onnx` recibe `pixel_values` con imagen fija de 28 × 28 y produce tres niveles de caracteristicas FPN (`fpn_hidden_state_0`, `fpn_hidden_state_1`, `fpn_hidden_state_2`). El `text_encoder.onnx` recibe `input_ids` y `attention_mask` con longitud fija de 32 y emite `text_features` con hidden size de 16. El `prompt_decoder.onnx` consume los tres niveles FPN, las caracteristicas de texto y la mascara de atencion, y devuelve `pred_masks`, `pred_boxes`, `pred_logits`, `presence_logits` y `semantic_seg`, con un detector de 3 queries y batch fijo de 1.

No hay entrenamiento: los pesos se inicializan aleatoriamente con semilla 1800 sobre `Sam3Config` y `Sam3Model` de Transformers 5.24.1, usando PyTorch 2.8.0. No se aplico RLHF, DPO ni ajuste fino alguno, y no se documento composicion de dataset. La innovacion tecnica relevante no esta en el modelo sino en el flujo de exportacion: la receta `EXPORT.md` incluye el script, las dependencias Python fijadas y los digests esperados de cada grafo, lo que permite reproducir el fixture de forma determinista.

## Capacidades

- Carga y ejecucion de la arquitectura SAM 3 en Transformers.js mediante `AutoProcessor.from_pretrained` y `AutoModel.from_pretrained(..., { dtype: 'fp32' })`.
- Verificacion de reutilizacion de caracteristicas: comparar salidas de una ejecucion nueva frente a una que reutiliza caracteristicas de imagen o texto.
- Extraccion de caracteristicas multimodales (pipeline `feature-extraction`) a escala de prueba.
- Tokenizacion restringida a los prompts `cat` y `truck`, que generan salidas numericas distinguibles para tests de regresion.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso.
- No tiene capacidades multilingues ni generacion de texto.
- No dispone de modo thinking, vision real ni audio: la "vision" es un tensor 28 × 28 sintetico.

## Casos de uso

- Test de integracion en CI de Transformers.js: cargar el modelo con `AutoModel.from_pretrained` y comprobar que los tres grafos ONNX se resuelven y ejecutan sin errores en cada release.
- Regresion de reutilizacion de caracteristicas: ejecutar el pipeline dos veces, una desde cero y otra reutilizando `fpn_hidden_state_*` o `text_features`, y comparar los tensores de salida para detectar regresiones en la cache interna.
- Validacion de exportacion ONNX: usar los digests de `EXPORT.md` para verificar que una reexportacion con la misma semilla produce grafos identicos.
- Pruebas de forma y dtype: comprobar que las entradas (`pixel_values` 28 × 28, `input_ids` de longitud 32, batch 1) y las salidas (`pred_masks`, `pred_boxes`, `pred_logits`, `presence_logits`, `semantic_seg`) mantienen las dimensiones esperadas.
- Desarrollo de wrappers de SAM 3 en el navegador: prototipar la orquestacion de los tres grafos (vision, texto, decoder) sin coste de descarga ni de computo.
- Benchmark de infraestructura de inferencia: medir latencia de carga y ejecucion de un modelo ONNX minimo (373 KB) para aislar el overhead del runtime de la propia inferencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor no reporta metricas de segmentacion, y por construccion el modelo carece de capacidad entrenada para ello.

## Requisitos de hardware

- VRAM estimada: inferior a 10 MB en FP32 (373.025 bytes de pesos mas activaciones triviales con imagen 28 × 28 y batch 1).
- GPU recomendadas: ninguna en particular; el modelo cabe en cualquier GPU consumer, iGPU o incluso ejecucion en CPU.
- Cabe en cualquier GPU consumer (GTX 1050, RTX 3050, RTX 4090) y en navegador via WebGPU o WASM con Transformers.js.
- Opciones de despliegue: Transformers.js (objetivo principal), ONNX Runtime (CPU, CUDA, WebGPU), y cualquier runtime compatible con ONNX opset 18.
- Latencia y throughput: no disponibles; por el tamano, la latencia estara dominada por el overhead de carga del runtime, no por el computo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ai-babai/tiny-random-Sam3Model-ONNX | no disponible (fixture minimo) | texto fijo 32 tokens | sin benchmarks; sin capacidad de segmentacion | apache-2.0 | Hugging Face |
| SAM 3 (modelo oficial Meta) | no disponible | no disponible | no disponible | no disponible | no disponible en la informacion proporcionada |
| SAM 2 (Meta) | no disponible | no disponible | no disponible | no disponible | no disponible en la informacion proporcionada |

No se dispone de datos verificables de los modelos oficiales SAM 2 y SAM 3 en la informacion proporcionada; la comparativa se limita a senalar que este artefacto es un fixture de prueba y no un modelo funcional equivalente.

## Limitaciones y advertencias

- No es un modelo entrenado: los pesos son aleatorios y no segmentan nada. La model card lo declara explicitamente ("This fixture has no trained segmentation capability").
- El tokenizer solo reconoce `cat` y `truck`; cualquier otro prompt no esta garantizado.
- Entradas fijas: batch 1, imagen 28 × 28, texto de 32 tokens, hidden size 16 y 3 queries. No admite variacion de formas sin reexportar.
- Solo FP32 y opset 18; no hay versiones cuantizadas (INT8, FP16) publicadas.
- Requiere una build de Transformers.js que soporte `Sam3Model`; versiones anteriores fallaran al cargar.
- Licencia apache-2.0 permisiva para uso comercial, pero el uso comercial del artefacto carece de sentido practico al no tener capacidad funcional.
- Riesgo de confusion: el nombre puede llevar a error a quien busque un modelo SAM 3 real; no debe desplegarse en produccion.
- Sesgos y alucinacion: no aplica en el sentido habitual, al no generar texto; las salidas son tensores aleatorios deterministas dada la semilla.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ai-babai/tiny-random-Sam3Model-ONNX
- Receta de exportacion (referenciada en la model card): `EXPORT.md` dentro del repositorio
- Transformers (commit fijado): https://github.com/huggingface/transformers/tree/e68083bdf4035ba6d75976a3b7ce15c98a61f278
- Perfil del autor: https://huggingface.co/ai-babai
