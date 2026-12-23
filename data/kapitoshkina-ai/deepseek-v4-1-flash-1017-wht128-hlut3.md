# kapitoshkina-ai/DeepSeek-V4.1-Flash-1017-WHT128-HLUT3

## Resumen

DeepSeek-V4.1-Flash-1017-WHT128-HLUT3 es una cuantizacion experimental del modelo multimodal DeepSeek-V4.1-Flash-1017, publicada por el usuario kapitoshkina-ai. El modelo base es un MoE (mixture of experts) de DeepSeek con capacidad de procesamiento de imagen y texto (pipeline image-text-to-text). Esta version aplica una cuantizacion propietaria denominada WHT128-HLUT3 a 3,125 bits por peso (bpw), con tiles de 32x32 y calibracion FP64 RAREBAL-LDLQ, reduciendo el peso de los expertos enrutados a 43,05 GiB.

El repositorio contiene los shards de pesos de 3.344 expertos promovidos, el encoder de vision DeepSeek-ViT en BF16 (926 MiB), manifiestos de colocacion balanceada y los ficheros de tokenizer y configuracion del modelo original. La model card indica explicitamente que esta version WHT128-HLUT esta retirada y congelada como linea base historica (Wave 10/11), sustituida por las variantes Wave 12 basadas en reticulos E8 y compresion rANS64.

Su relevancia radica en el objetivo de desplegar un MoE de gran tamano en hardware heterogeneo de gama alta pero no convencional (AMD MI50 gfx906 y Tenstorrent Blackhole), con resultados de rendimiento medidos en silicio real: 53,08 tok/s en decodificacion especulativa y 923,4 tok/s en prefill en frio con M=4096.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts) transformer multimodal, con encoder de vision DeepSeek-ViT y modulo MTP DSpark |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 1.048.576 tokens (verificado en la model card) |
| Tipos de cuantizacion | WHT128-HLUT3 (3,125 bpw, tiles 32x32, FP64 TARQ RAREBAL-LDLQ); encoder de vision en BF16 |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (shards sin particionar, 43,05 GiB de expertos + 926 MiB de ViT) |

## Arquitectura y entrenamiento

El modelo base DeepSeek-V4.1-Flash-1017 es un MoE multimodal con encoder de vision DeepSeek-ViT y un modulo de prediccion multi-token (MTP) denominado DSpark, usado para decodificacion especulativa. Esta publicacion no reentrena el modelo: cuantiza los pesos del modelo original sin modificaciones de abliteration, sin fine-tuning sintetico y sin fusion de LoRA, con verificacion SHA-256 byte a byte contra el checkpoint upstream.

La cuantizacion WHT128-HLUT3 aplica una transformada de Walsh-Hadamard de 128 puntos seguida de una tabla de consulta (HLUT) de 3 bits, con calibracion FP64 RAREBAL-LDLQ. Los 3.344 expertos promovidos se reparten en tres shards (dev3, dev4, tp3) con un desequilibrio minimax de carga de 0,000732%. La fidelidad medida sobre 2.915 expertos calibrados es de coseno medio 0,98668 y SNR medio 16,48 dB. Los kernels HIP para gfx906 estan auditados sin scratch (170/170 kernels sin spills de registros).

## Capacidades

- Generacion de texto y razonamiento conversacional multi-turno.
- Procesamiento de imagen y texto (pipeline image-text-to-text) mediante el encoder DeepSeek-ViT.
- Contexto largo verificado de hasta 1.048.576 tokens, con 100% de recall en la prueba de agujas (3/3 needles HIT).
- Decodificacion especulativa mediante el modulo MTP DSpark.
- Soporte de tool calling verificado en campana de ingenieria: 173/173 llamadas a herramientas sin errores.
- Reutilizacion de cache de prefijo (98,64% medido en la campana).
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Analisis de documentos extensos con imagenes: el modelo puede ingerir contratos, informes o manuales de cientos de miles de tokens junto con figuras y tablas, gracias al contexto de 1M tokens y al encoder de vision integrado.
- Agentes autonomos con tool calling: la verificacion de 173/173 llamadas sin errores en una campana de 133 pasos respalda su uso en flujos agenticos multi-paso donde el modelo debe invocar APIs y mantener estado.
- Atencion al cliente multimodal: conversaciones multi-turno con contexto largo que incluyen capturas de pantalla o fotos de producto, aprovechando la ventana de 1M tokens y la reutilizacion de cache de prefijo.
- Despliegue en infraestructura AMD gfx906: los kernels HIP auditados y los shards sin particionar permiten ejecutar el modelo en estaciones de trabajo con MI50 (128 GiB HBM2 agregados) sin reensamblado manual.
- Inferencia en hardware Tenstorrent Blackhole: la arquitectura Dual-Switchbox SB-M5-P2-192G combina 2x Blackhole P150A con 64 GiB GDDR6 sobre fabric de 3,2 Tbps, orientada a despliegues de bajo consumo.
- Evaluacion de tecnicas de cuantizacion: este checkpoint sirve como linea base historica para comparar WHT128-HLUT3 frente a las variantes Wave 12 (E8-RANS3 y E8-RANS4) en fidelidad y throughput.
- Procesamiento por lotes de prefill masivo: con 923,4 tok/s en prefill frio a M=4096, es adecuado para ingesta de documentos largos en pipelines offline.

## Benchmarks y rendimiento

| Metrica | Resultado verificado |
|---|---|
| Prefill frio M=4096 | 923,4 tok/s (4.435,9 ms); pico 959,8 tok/s |
| Decodificacion especulativa DSpark | 53,08 tok/s pico; 47,58 tok/s sostenido a 739,3K de contexto |
| Pasos DSpark consecutivos | 44.777 sin cuelgues, 0/0 errores PCIe AER |
| Contexto 1M tokens (E2E) | 100% recall HSI, 3/3 needles HIT, CSA2 cos = 1,00000000 |
| Fidelidad de cuantizacion | coseno medio 0,98668, SNR medio 16,48 dB (+5,46 dB vs HLUT2 RAREBAL) |
| Llamadas a herramientas | 173/173 sin errores en 133 pasos |
| Reutilizacion de cache de prefijo | 98,64% |
| Recarga de cache KV desde NVMe | 467,8K tok/s E2E |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 43,05 GiB para los expertos cuantizados a 3,125 bpw mas 926 MiB del encoder de vision en BF16; el repo completo ocupa 47,2 GB.
- Hardware validado: 5x AMD Radeon Instinct MI50 (3x 32 GiB + 2x 16 GiB = 128 GiB HBM2) mas 2x Tenstorrent Blackhole P150A (64 GiB GDDR6) y 384 GiB de DDR4-3200 ECC, con 192 GiB de memoria total de acelerador.
- GPU consumer: no disponible; el modelo no cabe en GPUs de consumo habituales por el tamano de los shards.
- Opciones de despliegue: runtime propio en C++20/17 con kernels HIP para gfx906 y TT-Metal para Blackhole, publicado en el repositorio bespokeontology/dsv41-wht128-hlut2. No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 923,4 tok/s en prefill frio (M=4096) y 47,58 tok/s sostenidos en decodificacion especulativa a 739,3K de contexto.
- Memoria libre medida: 4.184-4.610 MiB de HBM2 libre por rango TP3 de 32 GiB.

## Comparativa con modelos similares

| Modelo | Cuantizacion | bpw | Contexto | Licencia | Estado |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1017-WHT128-HLUT3 (este) | WHT128-HLUT3 | 3,125 | 1M | MIT | Retirado (linea base Wave 10/11) |
| DeepSeek-V4.1-Flash-1214-RAREBAL-E8-RANS4 | E8 + rANS64 | ~4,0 | 1M | MIT | Activo (Wave 12, precision insignia) |
| DeepSeek-V4.1-Flash-1214-RAREBAL-E8-RANS3 | E8 + rANS64 | ~3,0 | 1M | MIT | Activo (Wave 12, runtime nativo) |
| Hy4-flash-WHT128-HLUT4 | WHT128-HLUT4 | 4,125 | no disponible | no disponible | Companero (base tencent/Hy4-flash) |

## Limitaciones y advertencias

- Checkpoint retirado y congelado: la model card indica que WHT128-HLUT esta retirado desde Wave 12 y se conserva solo como linea base historica; para uso en produccion recomienda las variantes E8-RANS.
- Doble cuantizacion heredada: las variantes Wave 12 eliminan la doble cuantizacion presente en los shards WHT128-HLUT.
- Hardware muy especifico: el runtime validado depende de kernels HIP para gfx906 y TT-Metal para Blackhole; no hay soporte documentado para CUDA, vLLM ni llama.cpp.
- Riesgo de alucinacion: no se han publicado evaluaciones de alucinacion en la informacion disponible.
- Sesgos: no disponibles en la informacion proporcionada.
- Idiomas soportados: no disponibles; no se puede confirmar cobertura multilingue.
- Licencia MIT: permite uso comercial, pero el modelo base y los pesos derivados deben verificarse contra las condiciones de DeepSeek-V4.1-Flash-1017.
- Fidelidad de cuantizacion imperfecta: coseno medio 0,98668 y SNR de 16,48 dB implican cierta degradacion respecto al modelo en precision completa.
- Co-autoria declarada con Google DeepMind / Gemini en la model card: conviene verificar la procedencia y las condiciones reales del checkpoint antes de usarlo en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/kapitoshkina-ai/DeepSeek-V4.1-Flash-1017-WHT128-HLUT3
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1017
- Variante Wave 12 insignia: https://huggingface.co/kapitoshkina-ai/DeepSeek-V4.1-Flash-1214-RAREBAL-E8-RANS4
- Variante Wave 12 rapida: https://huggingface.co/kapitoshkina-ai/DeepSeek-V4.1-Flash-1214-RAREBAL-E8-RANS3
- Motor C++20/17 Wave 10: https://github.com/bespokeontology/dsv41-wht128-hlut2/releases/tag/v2.1.0-wave10-192g
- Motor companero HLUT4: https://github.com/bespokeontology/hy4-flash-wht128-hlut4/releases/tag/v1.0.0-hlut4-192g
- Pesos companeros HLUT4: https://huggingface.co/kapitoshkina-ai/Hy4-flash-WHT128-HLUT4
