# luokelabs/Muse-Glimmer-1.5-30B-CoreAI-ANE

## Resumen

Muse-Glimmer-1.5-30B-CoreAI-ANE es una conversión experimental del modelo de texto Muse Glimmer 1.5 30B de Meta (52 capas densas más la cabeza de salida) al formato Core AI de macOS 27, con todas las capas ejecutándose en la Apple Neural Engine (ANE) en tablas de 4 bits. Lo publica Luoke Labs como release de investigación, no como modelo de producción, y está pensado para ejecutarse en Macs con Apple Silicon de 32 GB de memoria unificada. El repositorio por sí solo no basta: requiere además los pesos MLX INT4 (17,4 GB) y el drafter DFlash-2 (1,9 GB), que se descargan mediante el script del repositorio de GitHub asociado.

La propuesta técnica es inusual: llevar un modelo de 30B a la ANE, que no puede ejecutar int4 por bloques, obligando a reajustar cada matriz de pesos a una única tabla de 16 entradas repetida cada 128 canales de salida (64 en la cabeza) más una escala fp16 por canal. El resultado se combina con decodificación especulativa mediante el drafter DFlash-2 en la GPU y 12 capas de prefill en GPU, con una ventana de contexto limitada a 4096 tokens. Es relevante para quienes investigan inferencia local de bajo consumo en hardware Apple, aunque su alcance práctico está muy acotado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (52 capas) convertido a paquetes Core AI `.aimodel` para Apple Neural Engine |
| Parametros totales | 30B (según nombre del modelo; no se detalla desglose) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 4096 tokens |
| Tipos de cuantizacion | 4 bits en tablas de 16 entradas repetidas cada 128 canales de salida (64 en la cabeza) + escala fp16 por canal; pesos fuente INT4 QAT de Meta |
| Idiomas soportados | Inglés (en), chino (zh) |
| Licencia | Apache-2.0 (sujeta además a la política de uso de Meta) |
| Formato de pesos | Paquetes Core AI `.aimodel` (13 chunks de 4 capas de 0,97 GB + `head.aimodel` de 0,67 GB) y `final_norm.npy`; requiere además pesos MLX INT4 y drafter DFlash-2 |

## Arquitectura y entrenamiento

El modelo base es Muse Glimmer 1.5 30B de Meta, un transformer denso de 52 capas con cuantización INT4 QAT. Luoke Labs toma los códigos INT4 de la conversión MLX byte-idéntica de Avifenesh y los reajusta para la ANE: como la Neural Engine no soporta int4 por bloques, cada matriz de pesos se reajusta a una tabla única de 16 entradas repetida cada 128 canales de salida (64 en la cabeza) más una escala fp16 por canal. No hay GPTQ, destilación ni entrenamiento adicional. El encoder de visión no está incluido.

La inferencia combina la ANE (capas del modelo) con la GPU (drafter DFlash-2 para decodificación especulativa y 12 capas de prefill). El chunk de 16 tokens por llamada acepta una máscara intra-bloque como entrada para soportar tree drafts. La primera carga compila el modelo para el Mac del usuario (varios minutos); las cargas posteriores tardan segundos. El runtime se apoya en ANEMLL Forge (MIT) y mlx-vlm (MIT).

## Capacidades

- Generación de texto en inglés y chino.
- Decodificación especulativa con el drafter DFlash-2 y tree drafts (máscara intra-bloque en la entrada de 16 tokens).
- Ejecución íntegra de las capas del modelo en la Apple Neural Engine, con prefill parcial en GPU.
- Solo decodificación greedy; no hay modo de muestreo configurable documentado.
- Sin soporte de visión (encoder de visión excluido).
- Sin chat UI ni servidor incluidos en el repositorio.
- No soporta tool calling, function calling ni agentes multi-paso de forma documentada.
- No carga en transformers, MLX ni llama.cpp: solo mediante el runtime Core AI del repositorio.

## Casos de uso

- Investigación de inferencia en ANE: medir velocidad y consumo energético de un modelo de 30B ejecutado en la Neural Engine frente a la GPU en un Mac de 32 GB, usando los scripts de evaluación del repositorio.
- Benchmarking de cuantización: comparar la calidad del reajuste a tablas de 16 entradas frente al modelo INT4 en GPU (KL 0,067, mismo token top en 222 de 256 posiciones) en tareas de GSM8K, CMMLU, HumanEval+ e IFEval.
- Evaluación de decodificación especulativa: probar tree drafts en la ANE con 12 capas de prefill en GPU y medir tok/s y J/token en prompts de 170 a 3365 tokens.
- Prototipado de asistentes de texto local en Mac: generar texto en inglés o chino con contexto de hasta 4096 tokens sin conexión, aceptando que solo hay decodificación greedy.
- Estudio de consumo energético: usar las métricas de J/token del repositorio para analizar el coste energético de la inferencia local en Apple Silicon.
- Base para experimentos de portabilidad: partir de los chunks `.aimodel` y el manifiesto para investigar otras combinaciones de capas en ANE y GPU en macOS 27.

## Benchmarks y rendimiento

Rendimiento medido en un Mac mini (M6, 32 GB), decodificación greedy, comparando GPU solo (MLX INT4 + DFlash-2) frente a este modelo con tree drafts y 12 capas de prefill en GPU:

| Metrica | Short prompts (~170 tokens) | 553–1075 tokens | 2160–3365 tokens |
|---|---|---|---|
| Decode, tok/s | 18,2 → 28,6 | 17,7 → 28,8 | 17,2 → 28,9 |
| Decode energy, J/token (equipo completo) | 2,09 → 1,06 | 2,24 → 1,05 | 2,24 → 1,01 |
| Prefill, tok/s | 261 → 223 | 247 → 264 | 203 → 277 |
| Mean time to first token, s | 0,65 → 0,76 | 3,22 → 3,02 | 13,6 → 10,0 |
| Peak used memory, GB (equipo completo) | 24,8 → 28,0 | 26,5 → 28,8 | 26,5 → 28,5 |

Con una sola cadena en ambos lados, la ANE es aproximadamente un 32 % más rápida y usa aproximadamente un 41 % menos de energía. Calidad frente al modelo INT4 en GPU: KL 0,067, mismo token top en 222 de 256 posiciones; en 380 ítems emparejados (GSM8K, CMMLU, HumanEval+, IFEval), 339 aciertos frente a 340 (diferencia −0,3 puntos, intervalo del 95 % de −2,0 a +1,4). No se comparó con el modelo sin cuantizar.

## Requisitos de hardware

- Mac con Apple Silicon de 32 GB de memoria unificada (solo se ha probado en un M6).
- macOS 27 con Core AI y Xcode command line tools; Python 3.12 o uv.
- Unos 32 GB de disco para las tres descargas (repositorio, pesos MLX INT4 de 17,4 GB y drafter DFlash-2 de 1,9 GB) y 20+ GB libres para la caché de compilación.
- Memoria pico observada en el equipo completo: 24,8–28,8 GB según longitud de prompt.
- No cabe en GPUs de consumo tipo RTX 4090 ni en A100/H100: el formato `.aimodel` solo se ejecuta en la Neural Engine de macOS 27.
- Despliegue exclusivamente mediante el runtime del repositorio `github.com/luokelabs/glimmer1.5-30b-ane`; no compatible con vLLM, llama.cpp, Ollama ni TGI.
- Throughput y latencia medidos: 28,6–28,9 tok/s en decodificación, 223–277 tok/s en prefill y 0,65–13,6 s hasta el primer token según longitud de prompt (valores de la tabla de benchmarks).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Ejecucion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-CoreAI-ANE (este) | 30B | 4096 | ANE + GPU, macOS 27, Mac 32 GB | Apache-2.0 + política de uso de Meta | Hugging Face + GitHub |
| meta-models/Muse-Glimmer-1.5-30B-INT4 | 30B | no disponible | GPU (MLX INT4 + DFlash-2) | Apache-2.0 | Hugging Face |
| Avifenesh/Muse-Glimmer-1.5-30B-INT4-MLX | 30B | no disponible | MLX en Apple Silicon | no disponible | Hugging Face |

No se dispone de datos de benchmarks de los modelos comparables en la información proporcionada, salvo la comparación directa del autor frente al INT4 en GPU (KL 0,067; 339 frente a 340 aciertos en 380 ítems).

## Limitaciones y advertencias

- Solo funciona en Macs de 32 GB con Apple Silicon; el autor solo ha probado un M6 y queda poca memoria libre.
- Contexto limitado a 4096 tokens y precisión en contextos largos no medida.
- Solo texto; el encoder de visión no está incluido.
- Solo decodificación greedy; sin chat UI ni servidor.
- El repositorio no es autosuficiente: necesita pesos MLX INT4 y drafter DFlash-2 adicionales.
- Los paquetes `.aimodel` no cargan en transformers, MLX ni llama.cpp.
- Release de investigación sin garantías de soporte ni actualizaciones; no es un modelo usado en productos de Luoke Labs.
- Licencia Apache-2.0 sujeta además a la política de uso de Meta; el modelo no está destinado a menores de 18 años.
- No afiliado ni respaldado por Meta.
- Velocidad y energía medidas en una única máquina.
- No se ha comparado con el modelo sin cuantizar; el riesgo de sesgos y alucinación del modelo base no está documentado en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/luokelabs/Muse-Glimmer-1.5-30B-CoreAI-ANE
- Repositorio de runtime: https://github.com/luokelabs/glimmer1.5-30b-ane
- Resultados y caveats: https://github.com/luokelabs/glimmer1.5-30b-ane/blob/main/docs/results.md
- Conversión MLX de referencia: https://huggingface.co/Avifenesh/Muse-Glimmer-1.5-30B-INT4-MLX
- ANEMLL Forge: https://github.com/Anemll/anemll-forge
- mlx-vlm: https://github.com/Blaizzy/mlx-vlm
