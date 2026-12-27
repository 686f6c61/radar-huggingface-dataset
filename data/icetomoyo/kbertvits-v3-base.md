# icetomoyo/kbertvits-v3-base

## Resumen
KBertViTs v3.1 Base es un checkpoint base de texto a voz (TTS) bilingue zh/en publicado por el usuario icetomoyo en Hugging Face. No es un modelo final de inferencia, sino un peso intermedio en FP16 con EMA (134,91 MiB, con `mel_mean` y `mel_std` en FP32) extraido del modelo completo KBertViTs v3.1 Natural Prosody OT-CFM en el paso 60.000, entrenado con 192 hablantes bilingues, pensado para fine-tuning de voces personalizadas en una sola GPU y clonacion de voz con 15 segundos de audio.

El modelo combina un Transformer de prosodia de 2 capas con RoPE (Prosody DP) y un codificador contextual de puntuacion basado en ModernBERT, sobre un flujo de coincidencia optima condicional (OT-CFM). El problema que resuelve es el ajuste fino eficiente de voces en entornos con recursos limitados: el peso base ocupa apenas 0,3 GB en el repositorio y el flujo documentado permite preparar, entrenar y exportar una voz nueva en cuatro pasos con AMP en una unica GPU.

Su relevancia actual radica en que la licencia MPL-2.0 permite uso comercial y el pipeline de exportacion genera un paquete ONNX int8-hybrid con aceleracion por CPU, iGPU Intel y DirectML en GPUs NVIDIA. No obstante, el propio autor advierte que para inferencia se debe usar el paquete ONNX separado (`icetomoyo/kbertvits-v3-4spk`), no este checkpoint base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de prosodia de 2 capas con RoPE (Prosody DP) + ModernBERT contextual de puntuacion + OT-CFM |
| Parametros totales | No disponible (el repositorio ocupa 0,3 GB; el checkpoint pesa 134,91 MiB en FP16 EMA) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Entrenamiento en FP16 con EMA y `mel_mean`/`mel_std` en FP32; exportacion a ONNX int8-hybrid |
| Idiomas soportados | Chino (zh) e ingles (en) |
| Licencia | MPL-2.0 |
| Formato de pesos | PyTorch (`.pt`), exportable a ONNX |

## Arquitectura y entrenamiento
La arquitectura se compone de un Transformer de prosodia de dos capas con embeddings rotacionales (RoPE) que actua como Prosody DP, combinado con un ModernBERT contextual de puntuacion (`KdaiP/ModernBERT-CJE-tiny`) para condicionar la prosodia segun el contexto textual. La generacion de espectrogramas mel se basa en OT-CFM (Optimal Transport Conditional Flow Matching), con representacion de audio a 80-mel y 50 Hz.

El checkpoint deriva del modelo KBertViTs v3.1 Natural Prosody OT-CFM en el paso 60.000, entrenado sobre un conjunto de 192 hablantes bilingues zh/en. Los datos exactos de entrenamiento (numero de tokens, composicion del dataset, uso de RLHF o DPO) no estan disponibles en la informacion proporcionada. El pipeline de ajuste fino documentado por el autor usa AMP en una sola GPU, con un manifiesto validado por `DATA_POLICY.md` que exige licencia y procedencia del hablante, preprocesado de 80-Mel a 50 Hz, G2P en JavaScript de fuente unica y cache de ModernBERT contextual.

## Capacidades
- Sintesis de voz (TTS) bilingue chino-ingles con control de prosodia natural mediante OT-CFM.
- Clonacion de voz a partir de 15 segundos de audio de referencia.
- Ajuste fino de voz personalizada en una sola GPU en un maximo de 2000 pasos documentado.
- Condicionamiento de prosodia por puntuacion contextual mediante ModernBERT.
- Exportacion a ONNX int8-hybrid con verificacion integrada.
- Aceleracion en CPU (2,2x-2,8x), iGPU Intel (4,0x) y DirectML en RTX 5080 (hasta 35x) segun el autor.
- No dispone de soporte de tool calling, agentes, vision, audio de entrada ni capacidades multimodales mas alla de la sintesis.
- No se ha documentado un modo de razonamiento (thinking).

## Casos de uso
- Clonacion de voz para locuciones de 15 segundos: se parte del checkpoint base y se ajusta con un pequeno conjunto autorizado de wav+txt para obtener una voz personalizada con prosodia natural.
- Produccion de audiolibros bilingues: el soporte zh/en y el condicionamiento por puntuacion permiten generar narraciones con entonacion coherente en ambos idiomas.
- Doblaje y localizacion de contenido: la clonacion de voz permite mantener la identidad vocal del actor original en contenidos traducidos entre chino e ingles.
- Asistentes de voz embebidos: el paquete ONNX exportado admite ejecucion en CPU e iGPU Intel, adecuado para dispositivos sin GPU dedicada.
- Prototipado rapido de voces personalizadas para desarrolladores: el flujo de cuatro pasos con AMP en una sola GPU minimiza el coste de experimentacion.
- Generacion de avisos y locuciones para sistemas de atencion al cliente: la licencia MPL-2.0 permite integracion comercial en productos de sintesis de voz.
- Investigacion en modelado de prosodia: al ser un checkpoint base con mel_mean y mel_std en FP32, sirve como punto de partida reproducible para estudiar OT-CFM y condicionamiento contextual.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible; el autor indica que la inferencia debe realizarse con el paquete ONNX separado, no con este checkpoint.
- Peso base en disco: 134,91 MiB en FP16 EMA; el repositorio completo ocupa 0,3 GB.
- GPU recomendadas: no disponibles de forma explicita; el autor menciona ajuste fino en una unica GPU y aceleracion DirectML en RTX 5080 para inferencia ONNX.
- Cabe en GPU de consumo: si, segun el tamano del checkpoint (134,91 MiB), aunque el autor no detalla el hardware minimo.
- Opciones de despliegue: PyTorch para entrenamiento y exportacion a ONNX; el paquete ONNX se ejecuta en CPU, iGPU Intel y DirectML. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; solo se indican los factores de aceleracion del paquete ONNX (2,2x-2,8x CPU, 4,0x iGPU Intel, hasta 35x RTX 5080 DirectML).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Estado |
|---|---|---|---|---|---|
| KBertViTs v3.1 Base (este) | No disponible | No disponible | zh, en | MPL-2.0 | Checkpoint base para fine-tuning |
| icetomoyo/kbertvits-v3-4spk | No disponible | No disponible | No disponible | No disponible | Paquete ONNX de inferencia del mismo autor |
| Otras alternativas TTS bilingues | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes para comparar con modelos de terceros de la misma categoria.

## Limitaciones y advertencias
- Este repositorio contiene un checkpoint base para fine-tuning, no un modelo listo para inferencia; el autor remite al paquete ONNX `icetomoyo/kbertvits-v3-4spk` para uso directo.
- Solo soporta chino e ingles; no se ha documentado soporte para castellano ni otros idiomas.
- Riesgo de alucinacion o artefactos en la prosodia no evaluado en la informacion disponible.
- Sesgos conocidos no documentados.
- La exportacion a ONNX requiere el fichero `hift.pt` de Fun-CosyVoice3 bajo licencia Apache-2.0, una dependencia externa.
- El flujo de fine-tuning exige audio autorizado y manifiestos validados por `DATA_POLICY.md` con licencia y procedencia del hablante.
- La licencia MPL-2.0 permite uso comercial, pero impone obligaciones de apertura sobre modificaciones del codigo cubierto.
- No se han publicado benchmarks que permitan evaluar la calidad objetiva del modelo.
- Longitud de contexto no disponible, lo que impide estimar el limite practico para textos largos.

## Enlaces
- Hugging Face: https://huggingface.co/icetomoyo/kbertvits-v3-base
- Paquete ONNX de inferencia: https://huggingface.co/icetomoyo/kbertvits-v3-4spk
- Mirror en ModelScope: https://modelscope.cn/models/icetomoyo/kbertvits-v3-4spk
- Codigo fuente y CLI de clonacion: https://github.com/icetomoyo/KBertViTs
- ModernBERT de puntuacion contextual: https://huggingface.co/KdaiP/ModernBERT-CJE-tiny
