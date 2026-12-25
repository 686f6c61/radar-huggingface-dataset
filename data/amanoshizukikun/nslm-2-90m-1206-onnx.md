# AmanoShizukikun/NSLM-2-90M-1206-ONNX

## Resumen

NSLM-2-90M-1206-ONNX es la exportación a formato ONNX del modelo de lenguaje NSLM-2-90M-1206, desarrollado por AmanoShizukikun. Se trata de un modelo de generación de texto conversacional de 90 millones de parámetros, entrenado principalmente para chino tradicional, con soporte adicional de inglés y japonés. Su propósito es ofrecer inferencia local en dispositivos con recursos muy limitados: teléfonos, CPUs y navegadores web.

El valor diferencial de esta versión no está en la arquitectura ni en el entrenamiento (idénticos al modelo base), sino en el empaquetado: incluye pesos cuantizados a int8 (7 bits por canal), float32 y float16 optimizados para `onnxruntime-web`, con grafos separados de prefill y decode, y una demo funcional en navegador que se ejecuta vía WebGPU o WebAssembly. El repositorio ocupa 1,7 GB e incluye documentación detallada de los niveles de precisión, tasas de acuerdo con fp32 y formatos de tensores de estado.

Es relevante ahora porque demuestra un flujo completo de despliegue edge para un modelo conversacional pequeño: cuantización per-channel con smoothing de la capa de salida, exportación a ONNX con KV cache dinámica y ejecución en navegador sin instalación. Existe una versión más reciente (NSLM-2-90M-1224-ONNX) publicada el 2026-12-24.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (decoder-only, inferida del formato ONNX con KV cache y GroupQueryAttention; detalles no disponibles) |
| Parametros totales | 90M (según el nombre del modelo; desglose no disponible) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 4.096 por defecto, hasta 65.536 (KV cache dinámica) |
| Tipos de cuantizacion | int8 (per-channel, 7-bit), float32, float16 |
| Idiomas soportados | Chino tradicional (zh), inglés (en), japonés (ja) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (`model.onnx`, `decode.onnx`, `model.gpu.onnx`, `decode.gpu.onnx`, `model.onnx.data`) |

## Arquitectura y entrenamiento

La model card de esta versión ONNX no describe la arquitectura interna ni el proceso de entrenamiento; remite al modelo base NSLM-2-90M-1206 para esos detalles. Los artefactos exportados indican un transformer decoder-only con KV cache compartida de longitud dinámica y, en los grafos WebGPU, `GroupQueryAttention` en todas las capas. Los grafos se dividen en prefill (`model.onnx`) y decode (`decode.onnx`), lo que acelera la generación token a token en torno a un 30 % a costa de más disco y memoria.

El único "entrenamiento" documentado en esta versión es la cuantización: la actualización del 2026-12-07 pasó el int8 a cuantización per-channel con smoothing de la capa de salida y pesos de 7 bits, sin reentrenar. Esto elevó la tasa de acuerdo con fp32 del 79 % al 93 %, medida sobre 384 posiciones de 8 conversaciones multi-turno. Los datos de entrenamiento originales (número de tokens, composición, uso de RLHF/DPO) no están disponibles en la información proporcionada.

## Capacidades

- Generación de texto conversacional multi-turno en chino tradicional, inglés y japonés.
- Inferencia en navegador mediante `onnxruntime-web` (WebGPU o WebAssembly) y en dispositivos edge (Android, Windows, placas ARM como RK3399).
- KV cache dinámica configurable (4.096 por defecto, hasta 65.536 tokens).
- Grafos separados de prefill y decode para optimizar latencia de generación.
- Tool calling: el repositorio incluye `capabilities.json`, descrito como "la tabla de herramientas que el modelo ha aprendido"; el detalle de las herramientas no está disponible.
- Modo conversacional con personaje ("Nagato Sakura") en la demo online.
- No se documentan capacidades de visión, audio ni razonamiento extendido.

## Casos de uso

- Chat conversacional en navegador sin instalación: la demo `sakura-chat` carga `web-fp16/` y ejecuta el modelo en el dispositivo del usuario vía WebGPU o CPU, útil para asistentes embebidos en webs con requisitos de privacidad (los datos no salen del cliente).
- Aplicaciones móviles Android con inferencia local: la app NS-LM descarga el repositorio (int8, 161 MB + grafo decode de 175 MB) desde la configuración y verifica hashes, adecuado para asistentes offline en dispositivos de gama media.
- Despliegue en placas ARM de bajo coste: el servidor `scripts/deploy/nslm_server.py` funciona en RK3399, lo que permite prototipos de atención al cliente o asistentes de voz en hardware embebido sin GPU.
- Generación de texto en CPU x86 sin aceleración: la cuantización int8 es estable con y sin VNNI, con 93 % de acuerdo con fp32, para entornos de servidor sin GPU dedicada.
- Integración en pipelines Python con `onnxruntime`: la API `nslm.runtime.engine.load_engine(..., backend="onnx")` permite usar el modelo como componente de generación en aplicaciones existentes del ecosistema NSLM-2.
- Prototipado de personajes conversacionales en chino tradicional: el modelo está orientado a diálogo con personaje y soporta contexto de hasta 65.536 tokens, adecuado para demos interactivas y pruebas de concepto de chatbots temáticos.
- Evaluación de técnicas de cuantización: el repositorio documenta metodología de medición de acuerdo (384 posiciones, 8 conversaciones) y niveles de precisión, útil como referencia para experimentos de compresión de modelos pequeños.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Los únicos datos cuantitativos son las tasas de acuerdo con fp32:

| Variante | Precisión | Tamaño | Acuerdo con fp32 |
|---|---|---|---|
| Nivel superior | int8 (per-channel, 7-bit) | 161 MB + 175 MB grafo decode | 93 % (384 posiciones, 8 conversaciones) |
| `fp32/` | float32 | 425 MB + 17 MB grafo decode | 100 % (idéntico a PyTorch) |
| `web-fp16/` | float16 | 187 MB (pesos compartidos por 4 grafos) | 99,6 % CPU (WebAssembly), 96,4 % WebGPU (248 posiciones, 6 conversaciones) |

## Requisitos de hardware

- VRAM/RAM para inferencia: int8 requiere aproximadamente 161 MB de pesos más 175 MB del grafo decode; fp32 unos 425 MB más 17 MB; fp16 unos 187 MB. El consumo total depende del KV cache (4.096 por defecto, hasta 65.536 tokens).
- GPU recomendadas: no se especifican; el modelo está diseñado para CPU, móviles y navegador. En navegador usa WebGPU cuando está disponible.
- Cabe en cualquier GPU consumer y en la mayoría de dispositivos móviles actuales; también en placas ARM sin GPU (RK3399).
- Opciones de despliegue: `onnxruntime` en Python (`nslm.runtime.engine.load_engine`), `onnxruntime-web` en navegador, app NS-LM (Android/Windows) y servidor `nslm_server.py`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. El grafo decode ofrece aproximadamente un 30 % más de velocidad de generación frente a usar solo el grafo prefill.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| NSLM-2-90M-1206-ONNX | 90M | 4.096–65.536 | zh, en, ja | Apache-2.0 | ONNX |
| NSLM-2-90M-1206 (base) | 90M | no disponible | zh, en, ja | Apache-2.0 | PyTorch (presumible) |
| NSLM-2-90M-1224-ONNX | 90M | no disponible | no disponible | Apache-2.0 (presumible) | ONNX |
| NSLM-2-300M-1224-ONNX | 300M | no disponible | no disponible | no disponible | ONNX |

No se dispone de datos de rendimiento comparativo entre estas variantes ni frente a modelos de terceros de tamaño similar.

## Limitaciones y advertencias

- El tag `not-for-all-audiences` indica que el modelo puede generar contenido no apto para todas las audiencias; requiere filtrado o moderación en producción.
- Riesgo de alucinación no cuantificado: no hay benchmarks de fidelidad ni evaluaciones publicadas en la información disponible.
- El contexto efectivo en el grafo CPU de navegador se limita a los últimos 128 tokens de KV en las capas locales, muy por debajo de la ventana nominal de 4.096–65.536.
- La cuantización int8 introduce un 7 % de divergencia respecto a fp32 en la generación token a token; para máxima fidelidad debe usarse `fp32/`.
- Cobertura lingüística limitada a chino tradicional, inglés y japonés; el chino simplificado no se menciona.
- Licencia Apache-2.0 permite uso comercial, pero debe revisarse el cumplimiento de las condiciones de atribución y el aviso de contenido sensible.
- Existe una versión más reciente (1224) publicada el 2026-12-24; la 1206 puede quedar sin mantenimiento.
- Los archivos int8 anteriores al 2026-12-07 permanecen en el historial del repositorio y tienen menor acuerdo (79 %); la app NS-LM requiere actualización para descargar los nuevos.

## Enlaces

- Hugging Face: https://huggingface.co/AmanoShizukikun/NSLM-2-90M-1206-ONNX
- Modelo base: https://huggingface.co/AmanoShizukikun/NSLM-2-90M-1206
- Versión más reciente (90M): https://huggingface.co/AmanoShizukikun/NSLM-2-90M-1224-ONNX
- Versión más reciente (300M): https://huggingface.co/AmanoShizukikun/NSLM-2-300M-1224-ONNX
- Demo en navegador: https://amanoshizukikun.github.io/apps/sakura-chat/
- Repositorio GitHub: https://github.com/AmanoShizukikun/NSLM-2
