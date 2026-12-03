# alesha-pro/Looped-Qwen3.8-Flash-Next

## Resumen

Looped-Qwen3.8-Flash-Next es un adaptador de profundidad recurrente (recurrent-depth adapter) entrenado sobre el modelo base congelado Qwen/Qwen3.8-Flash-Next, un Mixture of Experts de 125B parametros totales con 6B activos y 51.2B parametros adicionales de PLE. Lo desarrolla el usuario alesha-pro y se publica bajo licencia MIT. No se trata de un modelo completo, sino de una capa superpuesta de 268 MB en FP32 (70.2M parametros, el 0.056% del modelo base) que se aplica en tiempo de inferencia sin modificar un solo peso del checkpoint original.

El problema que resuelve es el de aumentar la profundidad efectiva de un transformer congelado sin reentrenarlo: el adaptador introduce un mecanismo de "looping" que permite reutilizar las capas del modelo base varias veces (T = 1, 2 o 3 pasadas), de modo que con T=2 se obtienen 64 capas efectivas a partir de las 32 originales. Esto se traduce, segun la model card, en mejoras medibles en tareas de razonamiento y codigo, con una reduccion del 34.2% en tokens generados y un 85.7% en LiveCodeBench v6 en la evaluacion completa de 64k.

La relevancia actual radica en que demuestra una via de escalado barata: en lugar de entrenar un modelo mayor, se entrena un adaptador minimo que se apila sobre pesos existentes y se puede activar o desactivar en tiempo de ejecucion segun la tarea. El repositorio incluye integracion con vLLM (fork propio), un motor CUDA llamado Strata, cuantizaciones GGUF y soporte de decodificacion especulativa DFlash2.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador de profundidad recurrente (looped-transformer) sobre base MoE Qwen3.8-Flash-Next |
| Parametros totales | 70.2M en el adaptador (0.056% del base); base: 125B totales + 51.2B PLE |
| Parametros activos | 6B en el modelo base (MoE 125B-A6B) |
| Longitud de contexto | 65.536 tokens (64k) en evaluacion; 32.768 tokens (32k) en configuracion consumer con Strata |
| Tipos de cuantizacion | FP32 (adaptador); base en FP8, GGUF IQ3_S, IQ2_XS, IQ3_XXS, Q2_0, UD-IQ4_XS |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (ckpt_final.safetensors + ckpt_final.json); base en GGUF y FP8 |

## Arquitectura y entrenamiento

El adaptador implementa una arquitectura de transformer con profundidad recurrente: en lugar de anadir capas nuevas, se reinyecta la salida de las capas existentes del modelo base congelado a traves de un modulo ligero entrenado, de forma que el mismo bloque de capas se recorre T veces. La model card indica que el checkpoint final corresponde a un entrenamiento en dos etapas con RLVR (Stage 2 RLVR ckpt_final) y que el adaptador se aplica como overlay puro sin editar pesos del base. El parametro omega (ω) controla la mezcla de la senal recurrente y en la evaluacion principal se fija a 0.0.

El entrenamiento se realizo sobre el checkpoint Qwen3.8-Flash-Next, que combina un backbone MoE de 125B parametros totales y 6B activos con 51.2B parametros de PLE (probablemente "Parallel Layer Expansion" o similar, no se detalla en la informacion disponible). No se especifica el numero de tokens de entrenamiento, la composicion del dataset ni los detalles del pipeline de RLHF/DPO mas alla de la mencion a RLVR. La innovacion tecnica destacable es la posibilidad de conmutar la profundidad en tiempo de ejecucion (T=1 para comportamiento identico al base, T=2 o T=3 para mayor profundidad efectiva) sin recargar pesos, combinada con decodificacion especulativa DFlash2 y soporte de MTP (multi-token prediction).

## Capacidades

- Generacion de texto y razonamiento con modo "thinking" oficial de Qwen3.8 (sampling con temperature=1.0, top_p=0.95, top_k=20).
- Generacion de codigo: evaluado en LiveCodeBench v6 con un 85.7% de acierto en la configuracion FP8 de 64k.
- Razonamiento multi-paso mediante profundidad recurrente: con T=2 el modelo puede reutilizar capas para refinar representaciones intermedias.
- Soporte de tool calling / function calling heredado del modelo base Qwen3.8-Flash-Next (no se detalla en la model card, pero es una capacidad estandar de la familia Qwen3.8).
- Soporte de agentes y razonamiento multi-paso, con integracion en vLLM para servir como endpoint OpenAI-compatible.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Decodificacion especulativa DFlash2 con draft model dedicado (qwen3.8-flash-next-dflash2.q4_0-selq4.pack), con `--spec 4` y `--draft-conf 0.5`.
- Conmutacion de profundidad en runtime (T=1/2/3) y modo "uncensored" opcional mediante vector de proyeccion de rechazo (480 KB) en el kit GSQ-RCO.

## Casos de uso

- Generacion de codigo en produccion: el adaptador se integra en vLLM 0.34+ sobre el checkpoint FP8 y sirve como endpoint OpenAI-compatible con 64k de contexto, adecuado para pipelines de CI/CD que necesitan generar y revisar parches con contexto de repositorio amplio.
- Razonamiento con presupuesto de tokens ajustado: la evaluacion reporta una reduccion del 34.2% en tokens generados con T=2 frente a T=1, lo que lo hace util en entornos donde el coste por token es critico (APIs de pago, batch offline).
- Despliegue en GPU de consumo: con el kit GSQ-RCO (IQ3_S) y Strata en una RTX 3090 de 24 GB mas offload a RAM, se puede ejecutar el modelo completo en hardware consumer, util para prototipado e investigacion sin acceso a datacenter.
- Investigacion sobre profundidad recurrente: el adaptador es un caso de estudio reproducible para experimentar con looped transformers sobre un base congelado, con codigo abierto en el fork de Strata.
- Atencion al cliente automatizada: con 32k-64k de contexto y modo thinking, puede gestionar conversaciones multi-turno con historial largo y documentacion de soporte inyectada.
- Evaluacion comparativa de tecnicas de escalado: sirve como baseline para medir si el looping supera a otras tecnicas (decodificacion especulativa sola, MTP, cuantizacion agresiva) en la misma tarea.
- Generacion asistida con modo "uncensored": el kit GSQ-RCO con vector de rechazo permite desactivar proyecciones de rechazo en capas 4-44, util para investigacion sobre alineamiento y robustez.

## Benchmarks y rendimiento

Evaluacion pareada completa de 64k con vLLM 0.34.0 FP8 sobre H200, 731 items, comparando base congelado (Stock T=1) frente a adaptador (Looped T=2, ω=0.0), max_tokens=65.536:

| Metrica | Stock T=1 | Looped T=2 |
|---|---|---|
| LiveCodeBench v6 | no disponible | 85.7% |
| Reduccion de tokens generados | linea base | -34.2% |
| Throughput en RTX 3090 (UD-IQ4_XS + DFlash2) | no disponible | 92.1 tok/s |
| Precisión DFlash2 en RTX 3090 | no disponible | 88.5% |

No se han publicado en la informacion disponible resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estandar. Los datos de la tabla anterior son los unicos reportados en la model card.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador ocupa 268 MB en FP32; el modelo base requiere aproximadamente 125B parametros en el formato elegido. En FP8 (H200) se necesita un acelerador de datacenter con al menos 80 GB. En GGUF IQ3_S se puede ejecutar en 1x RTX 3090 (24 GB) con offload a RAM.
- GPU recomendadas: H200 para FP8 con vLLM 0.34+; RTX 3090 (1x o 2x con `--gpu 0,1 --layer-split auto`) para el kit consumer con Strata; A100 no mencionada explicitamente pero compatible por VRAM.
- Cabe en GPU consumer: si, en RTX 3090 de 24 GB con cuantizacion IQ3_S o UD-IQ4_XS y offload parcial a RAM.
- Opciones de despliegue: vLLM 0.34+ (fork `vllm_looped_qwen38`), motor Strata (fork CUDA con `--loop-adapter`), llama.cpp no mencionado explicitamente pero el formato GGUF es compatible, Ollama no mencionado.
- Latencia y throughput: 92.1 tok/s en RTX 3090 con UD-IQ4_XS y DFlash2; 88.5% de precision en decodificacion especulativa. No se reporta latencia en H200.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Looped-Qwen3.8-Flash-Next (adaptador) | 70.2M sobre base 125B-A6B | 64k | MIT | Hugging Face, 0 descargas, 196 likes |
| Qwen3.8-Flash-Next (base) | 125B totales, 6B activos + 51.2B PLE | 64k (no confirmado) | no disponible en la informacion | Hugging Face (Qwen) |
| Qwen3.8-Flash-Next-FP8 | 125B en FP8 | 64k | no disponible | Hugging Face (Qwen) |
| Qwen3.8-Flash-Next-abliterated-GSQ-RCO-Strata-GGUF | 125B en GGUF | 32k en Strata | MIT (kit) | Hugging Face (alesha-pro) |

No se dispone de datos de benchmarks de los modelos comparables en la informacion proporcionada, por lo que la comparativa se limita a parametros, contexto, licencia y disponibilidad.

## Limitaciones y advertencias

- El adaptador no es un modelo autonomo: requiere descargar el checkpoint base Qwen3.8-Flash-Next (125B) y el runtime adecuado (Strata o el fork de vLLM). El repo de 0.3 GB solo contiene el overlay.
- La licencia MIT del adaptador no cubre necesariamente el modelo base; hay que verificar la licencia de Qwen3.8-Flash-Next para uso comercial.
- El modo "uncensored" del kit GSQ-RCO desactiva proyecciones de rechazo, lo que puede producir contenido no filtrado; no apto para produccion sin moderacion adicional.
- Riesgo de alucinacion: no se reportan evaluaciones de factualidad ni de calibracion en la model card.
- Idiomas soportados no documentados; el comportamiento multilingue depende enteramente del base y no ha sido evaluado con el adaptador.
- El rendimiento reportado (85.7% en LiveCodeBench v6) corresponde a una unica evaluacion con sampling especifico (temperature=1.0, top_p=0.95, top_k=20) y no es directamente comparable con otras configuraciones.
- El adaptador tiene 0 descargas en el momento de la ficha, lo que sugiere poca validacion externa; los 196 likes no implican uso en produccion.
- La integracion con vLLM requiere un fork no oficial (`feat/looped-qwen4exp`), lo que anade riesgo de mantenimiento y compatibilidad con versiones futuras.
- El contexto maximo en consumer con Strata se limita a 32.768 tokens, la mitad que en la evaluacion de datacenter.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alesha-pro/Looped-Qwen3.8-Flash-Next
- Codigo (Strata + vLLM): https://github.com/alesha-pro/Strata/tree/feat/looped-qwen4exp
- Kit uncensored GSQ-RCO Strata GGUF: https://huggingface.co/alesha-pro/Qwen3.8-Flash-Next-abliterated-GSQ-RCO-Strata-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Base en FP8: https://huggingface.co/Qwen/Qwen3.8-Flash-Next-FP8
- Base en GGUF (Unsloth): https://huggingface.co/unsloth/Qwen3.8-Flash-Next-GGUF
- Variante optimizada MTPLX: https://huggingface.co/Youssofal/Qwen3.8-Flash-Next-MTPLX-Optimized-Speed
