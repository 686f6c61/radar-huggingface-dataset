# karwin7664/BX-Gemma-4-31B-it-Uncensored-NVFP4-VTQ

## Resumen
BX-Gemma-4-31B-it-Uncensored-NVFP4-VTQ es una cuantizacion nativa en formato GGUF de un modelo Gemma 4 de 31B de parametros, derivada de `llmfan46/gemma-4-31B-it-uncensored-heretic-v1`. La publica el usuario karwin7664 (ecosistema CUDAXceed / BlackwellXceed) y está pensada para ejecutarse con el motor `BlackwellXceed-Dense` (`bxd`), con soporte de cuantizacion NVFP4 (FP4 E2M1) en GPUs Blackwell y de una variante hibrida NVFP4+VTQ para GPUs de 16 GB.

El modelo resuelve el problema de desplegar un Gemma 4 de 31B en VRAM domestica: el GGUF principal ocupa 16,10 GiB y la variante Win16G baja a 13,98 GiB, a lo que se añade un drafter de decodificacion especulativa de 5 capas y bloque 16 (824 MiB o 756 MiB) que acelera la generacion. Se trata de una variante "uncensored/heretic" que elimina la capa de rechazo del modelo instruct original.

Resulta relevante porque combina una cuantizacion FP4 nativa, decodificacion especulativa empaquetada con drafter propio y un modelo conversacional de 31B ampliamente conocido, con 3.142 descargas registradas en el Hub y un repositorio de 34,0 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (base Gemma 4 31B IT); motor `blackwellxceed-dense` |
| Parametros totales | 30.697.345.751 (~30,7B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card; el ejemplo de ejecucion usa `--ctx 32768` |
| Tipos de cuantizacion | NVFP4 (FP4 E2M1) nativo; Win16G hibrido NVFP4 + VTQ_T3P5; VTQ_T4 (drafter) |
| Idiomas soportados | no disponible (se menciona generacion coherente en ingles y coreano en la verificacion) |
| Licencia | gemma |
| Formato de pesos | GGUF (v3, cuantizador VTQ) |

## Arquitectura y entrenamiento
El modelo base es Gemma 4 31B IT en su variante "uncensored heretic" de `llmfan46`, es decir, un Gemma 4 instruct con ajuste de alineacion modificado (ablacion de rechazos o "heretic"). No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO; tampoco sobre la arquitectura interna de Gemma 4 mas alla de que el tag `dense` indica un transformer denso sin mezcla de expertos.

La cuantizacion se realizo con el cuantizador VTQ (`github.com/wjsghk7664/VTQ`), descrito como un cuantizador vectorial/de reticulado GGUF v3 libre de calibracion. La variante Win16G asigna NVFP4 a los tensores de atencion, FFN global y cabeza de salida, y VTQ_T3P5 a los tensores FFN locales, lo que reduce el tamaño a 13,98 GiB. El paquete incluye un drafter de decodificacion especulativa de 5 capas con bloque 16 (`z-lab/gemma-4-31B-it-DFlash`), disponible en NVFP4 (824 MiB) y VTQ_T4 (756 MiB). Todos los artefactos se verifican con checksums en `SHA256SUMS.txt` sobre GPU fisica, con verificacion especulativa sin perdida.

## Capacidades
- Generacion de texto en modelo instruct (IT) de Gemma 4, en nativo y en cuantizacion NVFP4/ VTQ.
- Razonamiento y conversacion multi-turno (contexto de 32K recomendado en el ejemplo).
- Decodificacion especulativa con drafter dedicado DFlash para acelerar la generacion.
- Modo "uncensored": menor tendencia a rechazar peticiones en comparacion con el instruct original.
- Integracion con servidor HTTP (`bxd serve`) con endpoints compatibles (tag `endpoints_compatible`).
- Generacion en ingles y coreano verificada (según la model card).
- Capacidades de codigo y estructuracion indicadas por la metrica E[tau] del drafter; no se detallan tareas concretas.
- No disponible: tool calling, function calling, modo thinking, vision o audio (no mencionados).

## Casos de uso
- Generacion de codigo local en focos de trabajo: con el GGUF principal (16,10 GiB) puede ejecutarse en una RTX 5090 de 32 GB con 64K de KV cache y drafter activo, lo que permite autocompletado y refactorizacion sin coste de API.
- Despliegue en estaciones Windows con GPU de 16 GB: la variante Win16G (13,98 GiB) cabe completa en RTX 5070 Ti o RTX 5080 y evita el particionado de capas en CPU, con latencia predecible.
- Servicio HTTP compatible con endpoints: sirve automaticamente modelos como cliente de un chat interno o de un pipeline de evaluacion mediante `bxd serve --ctx 32768`.
- Aceleracion de generacion especulativa: el drafter DFlash (5 capas, bloque 16) y sus metricas E[tau] de 8,79 en codigo y 13,42 en estructuras permiten aumentar tokens/s en entornos donde la verificacion es exacta.
- Analisis asistido de texto sin rechazos: util en auditoria de seguridad, red teaming o analisis de contenido sensible donde el instruct alineado bloquearia la respuesta.
- Prototipado local con GPU Blackwell: al ser NVFP4 nativo, aprovecha los Tensor Cores FP4 de sm_100/120 y puede integrarse en pruebas de rendimiento y benchmarks de cuantizacion.
- Ejecucion en portables con GPU dedicada: la combinacion NVFP4 + VTQ_T4 en 16 GB permite mantener el modelo cargado mientras se usa el drafter en VRAM, util para entornos offline.

## Benchmarks y rendimiento

| Configuracion | Suite | Temp. | Rendimiento | Notas |
|---|---|---|---|---|
| Blackwell sm_120a (NVFP4 + Win16G NVFP4-VTQ + DFlash) | Full-VRAM RTX 5070 Ti 16G / 5080 16G / 5090 32G | 0,0 / 0,7 | no disponible en tok/s | Target E[tau]=8,79 (codigo) / 13,42 (estructurado), verificado en V100 |

No se han publicado resultados de benchmarks clasicos (MMLU, HumanEval, GSM8K) en la informacion disponible. La model card no reporta throughput en tok/s para las configuraciones listadas, solo la etiqueta de objetivo E[tau].

## Requisitos de hardware
- VRAM: 16,10 GiB para `gemma4_31b_it_uncensored_nvfp4.gguf`; 13,98 GiB para la variante Win16G; entre 756 MiB y 824 MiB adicionales para el drafter DFlash.
- GPUs recomendadas: Blackwell (B200, B300 Ultra, RTX PRO 6000, RTX 50, DGX Spark) para ejecucion nativa NVFP4; RTX 5090 32 GB para el GGUF principal con DFlash y 64K de KV cache; RTX 5070 Ti / RTX 5080 16 GB para la variante Win16G.
- GPUs compatibles: Ada (RTX 40, L40S, RTX 6000 Ada) mediante puente QMMA NVFP4->FP8; Hopper (H100, H200, GH200) con W4A8-FP8 nativo.
- Si cabe en GPU de consumo: si, en RTX 50 y con el fork Ada en RTX 40, segun las variantes de cuantizacion.
- Despliegue: `bxd serve --model ... --drafter ... --ctx 32768 --port 8080`; motores compatibles: CUDAXceed (hub), BlackwellXceed-Dense, AdaXceed-Dense, HopperXceed-Dense, BlackwellXceed, AdaXceed, HopperXceed. No se menciona soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles en tok/s; la model card solo reporta E[tau] del drafter (8,79 en codigo, 13,42 en estructurado).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BX-Gemma-4-31B-it-Uncensored-NVFP4-VTQ | ~30,7B | 32K (recomendado) | GGUF NVFP4/VTQ | gemma | Hub, 3.142 descargas |
| llmfan46/gemma-4-31B-it-uncensored-heretic-v1 | ~31B | no disponible | no disponible | gemma (heredada) | Hub |
| z-lab/gemma-4-31B-it-DFlash | drafter 5 capas | no disponible | NVFP4/VTQ | no disponible | Hub |

No hay datos de benchmarks comparativos publicados para establecer una comparativa de rendimiento con alternativas. Los modelos comparables directos son el propio modelo base y el drafter, ambos referenciados en la model card.

## Limitaciones y advertencias
- La variante "uncensored/heretic" elimina filtros de rechazo, por lo que aumenta el riesgo de generar contenido sensible, peligroso o no alineado; no es apta para produccion orientada al publico sin moderacion adicional.
- Riesgo de alucinacion no evaluado en la model card; no se aportan tasas de fidelidad ni evaluaciones de seguridad.
- La licencia "gemma" impone restricciones de uso y redistribucion; hay que revisar los terminos de Gemma antes de uso comercial.
- Solo se ha verificado coherencia en ingles y coreano; el soporte multilingue no está cuantificado.
- El modelo depende de motores propios (CUDAXceed/BlackwellXceed-Dense) y no se documenta compatibilidad con vLLM, llama.cpp u Ollama, lo que limita su portabilidad.
- La cuantizacion NVFP4 y VTQ tiene perdidas potenciales frente al modelo original en FP16/BF16; no se reportan tasas de degradacion.
- Algunos datos de la ficha (contexto maximo, idiomas, benchmarks) no están disponibles; la ejecucion de ejemplo usa 32K de contexto, pero no se confirma el maximo.
- Repositorio reciente (creado el 21-12-2026, actualizado el 28-12-2026) con 0 likes; la validacion externa es limitada.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/karwin7664/BX-Gemma-4-31B-it-Uncensored-NVFP4-VTQ
- Modelo base: https://huggingface.co/llmfan46/gemma-4-31B-it-uncensored-heretic-v1
- Drafter DFlash: https://huggingface.co/z-lab/gemma-4-31B-it-DFlash
- CUDAXceed (hub unificado): https://github.com/wjsghk7664/CUDAXceed
- Simulador y setup GPU: https://wjsghk7664.github.io/CUDAXceed/
- Discusiones y benchmarks: https://github.com/wjsghk7664/CUDAXceed/discussions
- Cuenta X: https://x.com/CudaXceed
- Patrocinio: https://github.com/sponsors/wjsghk7664
- BlackwellXceed-Dense: https://github.com/wjsghk7664/BlackwellXceed-Dense
- Cuantizador VTQ: https://github.com/wjsghk7664/VTQ
