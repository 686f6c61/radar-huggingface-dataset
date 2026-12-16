# client-onnx-hub/opus-mt-en-vi

## Resumen

`client-onnx-hub/opus-mt-en-vi` es una exportación a ONNX del modelo de traducción automática `Helsinki-NLP/opus-mt-en-vi`, desarrollado originalmente por el grupo Language Technology de la Universidad de Helsinki dentro del proyecto OPUS. El modelo resuelve la traducción de inglés a vietnamita mediante una arquitectura Marian NMT entrenada sobre corpus paralelos de OPUS.

La versión publicada por `client-onnx-hub` no aporta pesos nuevos: redistribuye los artefactos de inferencia en formato ONNX junto con el tokenizador, empaquetados específicamente para su uso con `@huggingface/transformers` (Transformers.js). Incluye dos variantes de precisión: `q8` (INT8, orientada a WASM y CPU) y `fp16` (orientada a WebGPU).

Su relevancia radica en que permite ejecutar traducción inglés-vietnamita directamente en el navegador o en entornos Node.js sin backend Python, con un peso de repositorio de aproximadamente 0,4 GB. Es un modelo pequeño y especializado, pensado para inferencia en el cliente más que para competición en benchmarks de traducción de última generación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Marian NMT) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | q8 (INT8) y fp16 |
| Idiomas soportados | ingles y vietnamita (direccion en a vi) |
| Licencia | apache-2.0 |
| Formato de pesos | ONNX (layout `onnx/`), tokenizer.json |
| Libreria de inferencia | transformers.js |
| Tamano del repositorio | 0,4 GB |
| Modelo base | Helsinki-NLP/opus-mt-en-vi |

## Arquitectura y entrenamiento

El modelo subyacente es un Marian NMT, una arquitectura transformer encoder-decoder diseñada para traducción automática neuronal. Los modelos OPUS-MT de Helsinki-NLP se entrenan sobre corpus paralelos agregados del proyecto OPUS, con un vocabulario compartido y técnicas de entrenamiento específicas para NMT de bajo recurso. No se dispone en la información proporcionada de detalles sobre el número exacto de tokens de entrenamiento, la composición del dataset ni si se aplicaron etapas de RLHF o DPO (en NMT clásico no es habitual).

La contribución de esta versión concreta es de empaquetado e infraestructura: exportación de los pesos PyTorch originales a ONNX, fusión y deduplicación de grafos del decodificador cuando aplica, y cuantización para inferencia en el cliente. Los pesos PyTorch originales permanecen en el repositorio upstream `Helsinki-NLP/opus-mt-en-vi`; este repositorio solo replica artefactos de runtime ONNX y archivos de tokenizador.

## Capacidades

- Traducción automática de inglés a vietnamita (text2text-generation).
- Inferencia en navegador mediante Transformers.js con backend WASM (variante q8) o WebGPU (variante fp16).
- Ejecución en Node.js sin dependencias de Python.
- Tokenización integrada mediante `tokenizer.json` en formato compatible con Transformers.js.
- No soporta tool calling, function calling ni razonamiento multi-paso.
- No dispone de modo thinking, visión, audio ni otras modalidades.
- Capacidad multilingüe limitada al par inglés-vietnamita.

## Casos de uso

- Traducción en el navegador sin servidor: integrar el modelo en una aplicación web para traducir texto introducido por el usuario de inglés a vietnamita localmente, evitando enviar datos a un backend y reduciendo la latencia de red.
- Extensión de navegador para lectura: traducir páginas o fragmentos seleccionados en tiempo real usando WebGPU (fp16) en equipos compatibles y WASM (q8) como fallback.
- Aplicaciones offline de escritorio: empaquetar el modelo en una app Electron o Tauri para ofrecer traducción inglés-vietnamita sin conexión en entornos con conectividad limitada.
- Procesamiento por lotes en el cliente: traducir comentarios, reseñas o formularios en una aplicación web antes de enviarlos al servidor, reduciendo el volumen de datos transmitidos.
- Soporte a comunidades vietnamitas: herramientas de accesibilidad o atención al usuario que necesiten traducción rápida de mensajes cortos en inglés a vietnamita en dispositivos de gama media.
- Prototipado de pipelines de traducción: usar el modelo como componente ligero en pruebas de integración de Transformers.js antes de escalar a modelos mayores en servidor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el repositorio completo ocupa 0,4 GB; la variante q8 (INT8) requiere del orden de cientos de MB de memoria en CPU/WASM, y la variante fp16 aproximadamente el doble en WebGPU.
- GPU recomendadas: no requiere GPU dedicada; funciona en CPU. Para WebGPU se beneficia de GPUs integradas modernas o dedicadas con soporte WebGPU (por ejemplo, Apple Silicon, GPUs AMD/NVIDIA recientes con navegador compatible).
- Cabe en cualquier GPU consumer y en CPU de escritorio o móvil; el modelo es lo suficientemente pequeño para ejecutarse en WASM en navegadores.
- Opciones de despliegue: Transformers.js (`@huggingface/transformers`) en navegador o Node.js; los artefactos ONNX también pueden servirse con ONNX Runtime si se construye el pipeline manualmente.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| client-onnx-hub/opus-mt-en-vi | no disponible | no disponible | apache-2.0 | ONNX (q8, fp16) | Exportación Transformers.js del modelo Helsinki-NLP |
| Helsinki-NLP/opus-mt-en-vi | no disponible | no disponible | apache-2.0 | PyTorch (safetensors/bin) | Modelo original upstream |
| Otros modelos OPUS-MT en-vi de Helsinki-NLP | no disponible | no disponible | apache-2.0 | PyTorch | Variantes de entrenamiento del mismo proyecto |
| Modelos NMT multilingües tipo M2M-100 o NLLB | cientos de millones a miles de millones | variable | licencias diversas (MIT, CC-BY-NC) | PyTorch/ONNX | Mayor cobertura de idiomas, mayor huella |

La comparativa se limita a alternativas del mismo proyecto o de la misma familia de traducción; no se dispone de datos de rendimiento comparativo en la información proporcionada.

## Limitaciones y advertencias

- Es una exportación de un modelo upstream; cualquier sesgo o limitación del modelo original `Helsinki-NLP/opus-mt-en-vi` se hereda.
- Riesgo de alucinación en traducción: como todo modelo NMT, puede producir traducciones fluentes pero incorrectas en frases ambiguas o dominios especializados.
- Dirección única inglés a vietnamita: no traduce en sentido inverso ni entre otros pares de idiomas.
- No se han publicado métricas de calidad (BLEU, chrF) en la información disponible; conviene evaluar en el dominio concreto antes de producción.
- Licencia apache-2.0: permite uso comercial con atribución; consultar el repositorio upstream para los términos completos de atribución.
- El modelo está pensado para inferencia en el cliente; para cargas de producción de alto volumen puede ser más adecuado un servidor con el modelo PyTorch original o un modelo NMT de mayor tamaño.
- Longitud de contexto no documentada: las entradas muy largas pueden requerir segmentación previa en frases.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/client-onnx-hub/opus-mt-en-vi
- Modelo base upstream: https://huggingface.co/Helsinki-NLP/opus-mt-en-vi
- Transformers.js: https://github.com/huggingface/transformers.js
- Documentación de Transformers.js: https://huggingface.co/docs/transformers.js
