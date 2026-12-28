# HCHs/NemoChonk-Nano-95B-A7B-Preview-DT-Q1

## Resumen

NemoChonk-Nano-95B-A7B-Preview-DT-Q1 es una cuantización comunitaria de un modelo MoE (mixture-of-experts) de 95 000 millones de parámetros totales con 7 000 millones activos, derivada del checkpoint Mistral NemoChonk Nano 95B-A7B Preview mediante el formato propietario "doit DT" en precisión Q1. La publica el usuario HCHs sobre el release nativo verificado del mismo autor, que a su vez parte del checkpoint original de Mistral. El objetivo es reducir el peso de los 14 336 expertos enrutados principales a 2,625 bits por peso (incluidos metadatos), permitiendo ejecutar el modelo en hardware de consumo con ROCm.

La relevancia de esta ficha radica en que se trata de una cuantización agresiva a 1 bit con decodificación especulativa integrada (pesos draft en MXFP4 originales), orientada a entornos ROCm/HIP RTC con GPU Radeon. El repositorio ocupa 45,01 GB en tres ficheros `.dt`: núcleo nativo (expertos compartidos, atención, enrutamiento, pesos comunes MTP y tokenizador), expertos Q1 más 512 expertos draft MXFP4, y codificador visual nativo cargado bajo demanda.

No se ha realizado fine-tuning: solo se recuantizan W1 y W2 de los 14 336 FFN enrutados principales del modelo nativo. La licencia es la Mistral 5 Ecosystem Open-Weight License, y el modelo no tiene aún descargas ni validaciones publicadas de calidad general.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (transformer) con decodificación especulativa MTP y codificador visual |
| Parámetros totales | 95 000 millones (según nombre del modelo) |
| Parámetros activos | 7 000 millones (según nombre del modelo) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | Q1 (1 bit de signo por peso, selector de magnitud de 5 bits cada 4 pesos, tabla compartida de 1 bit cada 8 pesos, escala E8M0 por grupo de 32); draft experts en MXFP4; KV cache en BF16, FP8 E4M3FN o FP4 E2M1 |
| Idiomas soportados | No disponible (las pruebas smoke mencionan coreano, inglés y Python) |
| Licencia | mistral-5-ecosystem-open-weight-license |
| Formato de pesos | `.dt` (doit DT, tres ficheros: nano-core.dt, nano-experts.dt, nano-vision.dt) |

## Arquitectura y entrenamiento

El modelo subyacente es un transformer MoE con 95 000 millones de parámetros totales y 7 000 millones activos, con 14 336 FFN enrutados principales más expertos compartidos, atención y enrutamiento en el núcleo. Incluye Multi-Token Prediction (MTP) para decodificación especulativa: los pesos draft emplean su representación MXFP4 original (512 expertos draft) y se mantienen sin recuantizar. El codificador visual y su adaptador se cargan bajo demanda desde `nano-vision.dt`.

La cuantización Q1 aplica un esquema binario agresivo: 1 bit de signo por peso, un selector de vector de magnitud de 5 bits por cada 4 pesos y 1 bit de tabla compartida por cada 8 pesos, conservando la escala E8M0 original por grupo de 32 pesos. El resultado son 2,625 bits por peso efectivos incluidos metadatos para los expertos enrutados principales. No hubo fine-tuning ni calibración adicional: solo se recuantizaron W1 y W2 de los 14 336 FFN enrutados principales. No se dispone de datos sobre número de tokens de entrenamiento, composición del dataset ni etapas de RLHF/DPO del modelo original.

## Capacidades

- Generación de texto multilingüe (las pruebas smoke cubren coreano e inglés).
- Razonamiento aritmético básico (validado en pruebas smoke con decodificación greedy).
- Generación de código en Python (validado en pruebas smoke).
- Visión: codificador visual nativo con adaptador, cargado bajo demanda.
- Decodificación especulativa mediante MTP (MTP3 en las pruebas smoke) con expertos draft MXFP4.
- Gestión independiente de KV cache para main y MTP en BF16, FP8 E4M3FN o FP4 E2M1.
- Tool calling, uso de agentes, razonamiento multi-paso y modo thinking: no disponibles en la información proporcionada.

## Casos de uso

- Inferencia local en GPU Radeon de consumo: el formato Q1 de 2,625 bits por peso permite cargar un MoE de 95B en 45 GB totales, viable en estaciones ROCm con Radeon 8060S mediante el servidor incluido en doit.
- Servidor de chat local con API OpenAI-compatible: el engine expone el modelo como `doit-nano-q1` en `127.0.0.1:8080`, con monitorización integrada, adecuado para prototipos privados sin nube.
- Experimentación con decodificación especulativa MTP: el modelo incluye pesos draft MXFP4 y permite probar almacenamiento K/V a 16, 8 y 4 bits, útil para investigación en compresión de KV cache.
- Evaluación de cuantización extrema a 1 bit: los checksums y el fichero `verify_quant.py` permiten reproducir y auditar el proceso, útil para estudios comparativos de esquemas Q1 frente a MXFP4 nativo.
- Tareas multimodales experimentales: el codificador visual nativo permite probar entrada de imagen en pipelines de investigación, aunque la precisión visual no está establecida.
- Aplicaciones de generación de código y asistencia en Python en entornos ROCm, aprovechando la capacidad de generación verificada en las pruebas smoke.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. Las únicas pruebas documentadas son comprobaciones smoke (`smoke-q1.json`) de generación corta en coreano, aritmética, inglés y Python con MTP3 y decodificación greedy, sin métricas de calidad agregadas.

## Requisitos de hardware

- Tamaño en disco: 45,01 GB para los tres ficheros `.dt` combinados.
- VRAM estimada para inferencia: no disponible de forma explícita; por el tamaño de pesos (45 GB) y el KV cache en BF16/FP8/FP4 configurable, se requiere previsiblemente una GPU con al menos ~48 GB o descarga/offload parcial, aunque el dato no está confirmado en la documentación.
- GPU recomendadas: entorno ROCm con HIP RTC; pruebas realizadas en Windows Radeon 8060S (GPU integrada AMD).
- Compatibilidad con GPU de consumo: sí, al menos en Radeon 8060S según las pruebas del autor.
- Opciones de despliegue: exclusivamente el engine doit (`server.py --model-dir ... --model doit-nano-q1`), con verificación previa mediante `verify_quant.py`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; las mediciones smoke incluyen actividad concurrente de disco y no reportan cifras.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| HCHs/NemoChonk-Nano-95B-A7B-Preview-DT-Q1 | 95B totales / 7B activos | No disponible | Q1 (2,625 bits por peso) | Mistral 5 Ecosystem Open-Weight | Hugging Face (0 descargas) |
| HCHs/NemoChonk-Nano-95B-A7B-Preview-DT-Native | 95B totales / 7B activos | No disponible | Nativa (sin recuantizar) | Mistral 5 Ecosystem Open-Weight | Hugging Face |
| mistralai/NemoChonk-Nano-95B-A7B-Preview | 95B totales / 7B activos | No disponible | Original Mistral | Mistral 5 Ecosystem Open-Weight | Hugging Face |

No se dispone de modelos comparables de otros autores con datos verificables en la información proporcionada.

## Limitaciones y advertencias

- La cuantización es con pérdida y puede producir salidas incorrectas o repetitivas; el autor recomienda conservar el modelo Native para recuperación sin pérdida.
- Las pruebas smoke no establecen calidad general, precisión de visión ni paridad en contexto largo.
- No se ha realizado fine-tuning sobre el modelo original; solo recuantización de pesos W1 y W2 de los expertos enrutados.
- El engine requiere entorno ROCm con HIP RTC y dependencias específicas de doit; no es compatible de facto con frameworks de inferencia estándar como vLLM o llama.cpp según la documentación.
- Licencia Mistral 5 Ecosystem Open-Weight: es necesario revisar los términos completos y las condiciones comerciales en LICENSE.md antes de uso en producción.
- El modelo deriva de un checkpoint "Preview" del modelo base, con posibles cambios posteriores en el release final.
- No hay afiliación con Mistral implícita en esta distribución.
- Idiomas soportados no documentados de forma oficial; solo coreano e inglés aparecen en pruebas smoke.

## Enlaces

- [Hugging Face: HCHs/NemoChonk-Nano-95B-A7B-Preview-DT-Q1](https://huggingface.co/HCHs/NemoChonk-Nano-95B-A7B-Preview-DT-Q1)
- [Modelo Native padre](https://huggingface.co/HCHs/NemoChonk-Nano-95B-A7B-Preview-DT-Native)
- [Checkpoint original de Mistral](https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview/tree/001e8a39c5a0559a4da5683056bcc5547f0a2a18)
- [Repositorio doit](https://github.com/hanchangha1127/doit)
- [Guía de setup](https://github.com/hanchangha1127/doit/blob/main/agent.md)
- [Documentación del formato de cuantización](https://github.com/hanchangha1127/doit/blob/main/docs/quant.md)
- [Ficheros del modelo](https://huggingface.co/HCHs/NemoChonk-Nano-95B-A7B-Preview-DT-Q1/tree/main)
- [Licencia](LICENSE.md)
