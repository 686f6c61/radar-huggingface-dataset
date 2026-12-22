# amd/LFM2.5-24B-A2B-w4a16-llmcompressor

## Resumen

LFM2.5-24B-A2B-w4a16-llmcompressor es una version cuantizada a 4 bits del modelo LFM2.5-24B-A2B de LiquidAI, publicada por AMD para inferencia optimizada en CPU sobre procesadores AMD EPYC. El modelo original es un transformer de tipo mezcla de expertos (MoE) con 24.000 millones de parametros totales y aproximadamente 2.000 millones de parametros activos por token, disenado para generacion de texto en ingles.

La cuantizacion, realizada con LLM Compressor mediante el algoritmo GPTQ en esquema W4A16 (pesos INT4 simetricos por grupos de 128, activaciones en BF16), reduce el checkpoint de 44,7 GiB a 11,9 GiB en disco, una reduccion aproximada del 73 %. El objetivo es habilitar el despliegue del modelo en servidores con CPU AMD EPYC sin GPU, usando el stack ZenDNN/ZenTorch y vLLM.

Es relevante porque muestra una via practica para servir modelos MoE de gran tamano en infraestructura CPU-only, un escenario cada vez mas comun en entornos de coste contenido, y porque documenta de forma detallada que capas se cuantizan y cuales se mantienen en BF16 para preservar la calidad del enrutamiento de expertos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Lfm2MoeForCausalLM (MoE con mezcla de token mixers: 30 capas de convolucion corta y 10 capas de atencion completa) |
| Parametros totales | 24.000 millones (denominacion del modelo; recuento sin verificar) |
| Parametros activos | aproximadamente 2.000 millones (denominacion A2B; recuento sin verificar) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | W4A16: pesos INT4 simetricos group-wise (group_size=128, actorder=static), activaciones BF16; en Zen CPU se sirve por la ruta DA8W4 (pesos INT4, activaciones INT8 dinamicas) |
| Idiomas soportados | ingles (en) |
| Licencia | lfm1.0 (license: other, license_name: lfm1.0) |
| Formato de pesos | safetensors en formato compressed-tensors (pack-quantized) |

## Arquitectura y entrenamiento

El modelo base LFM2.5-24B-A2B es un transformer MoE que intercala dos tipos de token mixer: 30 de sus 40 capas emplean una convolucion corta y las 10 restantes usan atencion completa. Las 38 capas MoE contienen 64 expertos cada una. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en la informacion proporcionada.

La cuantizacion se realizo con LLM Compressor v0.14.0 mediante GPTQ, usando 128 ejemplos de calibracion de `HuggingFaceH4/ultrachat_200k` con longitud maxima de 2048 tokens. Se cuantizaron los 64 expertos de las 38 capas MoE (tensores `w1`, `w2`, `w3`), el feed-forward denso de las capas 0 y 1, las proyecciones de las 30 capas de convolucion corta y las proyecciones `q`, `k`, `v`, `out` de las 10 capas de atencion, sumando 7.402 tensores INT4 empaquetados. Se mantuvieron en BF16 los 38 routers MoE (`feed_forward.gate`), el sesgo por experto, el kernel de convolucion depthwise, `embed_tokens` (atado a `lm_head`) y todas las normalizaciones. La razon documentada para no cuantizar los routers es que un error de redondeo de 4 bits podria alterar la seleccion top-4 de expertos.

## Capacidades

- Generacion de texto conversacional en ingles.
- Razonamiento y respuesta a instrucciones de proposito general (capacidades heredadas del modelo base).
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al ingles segun la metadata del modelo.
- Capacidades especiales (modo thinking, vision, audio): no disponible en la informacion proporcionada.
- Inferencia optimizada en CPU AMD EPYC mediante ZenDNN/ZenTorch y vLLM con la ruta DA8W4.

## Casos de uso

- Servicio de generacion de texto en servidores CPU-only: el checkpoint de 11,9 GiB permite desplegar un modelo MoE de 24B en nodos AMD EPYC sin GPU, usando vLLM con `VLLM_CPU_INT4_W4A8=1`, lo que reduce coste de infraestructura en cargas de inferencia por lotes.
- Chatbots conversacionales internos en ingles: el modelo esta etiquetado como conversacional y su naturaleza MoE con unos 2.000 millones de parametros activos reduce el coste computacional por token frente a un modelo denso del mismo tamano total.
- Procesamiento por lotes de documentos en ingles: tareas de resumen, clasificacion o extraccion sobre grandes volumenes de texto pueden ejecutarse en CPU aprovechando la reduccion de huella de memoria del formato INT4.
- Evaluacion y prototipado de modelos MoE cuantizados: investigadores que necesiten comparar calidad W4A16 frente al modelo base BF16 pueden usar este checkpoint como referencia reproducible, ya que la model card documenta la receta exacta de GPTQ.
- Despliegue en entornos con restricciones de memoria: la reduccion del 73 % en disco y la consiguiente reduccion de RAM en inferencia facilitan ejecutar el modelo en maquinas con menos memoria que las requeridas por el checkpoint original de 44,7 GiB.
- Integracion en pipelines con vLLM: al ser compatible con la API de vLLM y con `endpoints_compatible`, puede conectarse a servidores compatibles con la interfaz de OpenAI para servir peticiones de texto en ingles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM: no aplica como requisito principal; el modelo esta orientado a inferencia en CPU. El checkpoint ocupa 11,9 GiB en disco, por lo que se necesita al menos esa cantidad de RAM mas el overhead del runtime (ZenTorch, vLLM) y de las activaciones.
- GPU recomendadas: no disponible; la model card especifica AMD EPYC (CPU inference) como hardware soportado.
- Cabe en GPU consumer: no disponible; no es el objetivo declarado del checkpoint.
- Opciones de despliegue: vLLM v0.35.0 con la variable de entorno `VLLM_CPU_INT4_W4A8=1` (obligatoria, no opcional), sobre ZenDNN v6.2.0, ZenTorch v2.14.0.5, PyTorch v2.13.0+cpu y Transformers v5.17.0. Sistema operativo preferido: Linux.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LFM2.5-24B-A2B-w4a16-llmcompressor (este) | 24B totales / ~2B activos | no disponible | W4A16 (INT4, group_size=128) | lfm1.0 | Hugging Face, orientado a CPU AMD EPYC |
| LiquidAI/LFM2.5-24B-A2B (modelo base) | 24B totales / ~2B activos | no disponible | BF16 (44,7 GiB) | lfm1.0 | Hugging Face |
| Otros modelos MoE de tamano comparable | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no disponible en la informacion proporcionada; al ser un modelo entrenado principalmente en ingles, es probable que presente sesgos propios de ese dominio, pero no se documentan.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; la cuantizacion W4A16 puede degradar ligeramente la calidad respecto al modelo BF16, aunque no se aportan metricas.
- Limitaciones de contexto o idioma: el modelo solo declara soporte de ingles; la longitud de contexto no esta documentada en la informacion proporcionada.
- Restricciones de licencia: licencia lfm1.0 (license: other); es necesario revisar el archivo LICENSE del repositorio para conocer las condiciones exactas de uso comercial.
- Caveat critico de despliegue: en CPU es obligatorio exportar `VLLM_CPU_INT4_W4A8=1`; con el valor 0, vLLM falla al arrancar con `NotImplementedError: No WNA16 MoE backend supports the deployment configuration`.
- El checkpoint esta optimizado para el stack ZenDNN/ZenTorch en AMD EPYC; su uso fuera de ese entorno (por ejemplo, en GPU o en CPU Intel) no esta documentado ni garantizado.
- La cuantizacion se realizo con solo 128 ejemplos de calibracion, lo que puede afectar la precision en dominios alejados de `ultrachat_200k`.
- El recuento de parametros no esta verificado y no debe inferirse el tamano de pesos ni la VRAM a partir de el.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/amd/LFM2.5-24B-A2B-w4a16-llmcompressor
- Modelo base: https://huggingface.co/LiquidAI/LFM2.5-24B-A2B
- LLM Compressor (repositorio): https://github.com/vllm-project/llm-compressor
- Documentacion de vLLM: https://docs.vllm.ai/en/latest/
