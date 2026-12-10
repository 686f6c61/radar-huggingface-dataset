# eulogik/Bharat-Tiny-LLM-v3-ONNX

## Resumen

Bharat-Tiny-LLM-v3-ONNX es la conversión a formato ONNX del modelo eulogik/Bharat-Tiny-LLM-v3, un LLM de 1.700 millones de parámetros derivado de Qwen3-1.7B-Base y adaptado para hindi, hinglish e inglés. El objetivo del artefacto no es el entrenamiento de un modelo nuevo, sino el despliegue: empaquetar los pesos en un formato que permita inferencia directamente en el navegador mediante Transformers.js y WebGPU, sin servidor ni backend de GPU dedicado.

El modelo base parte de Qwen3-1.7B-Base, al que se le añadieron 326 tokens Devanagari, elevando el vocabulario total a 151.969 entradas. Esta conversión aplica cuantización de pesos simétrica de 4 bits con tamaño de bloque 32 sobre la exportación FP32, y redondea la tabla de embeddings a FP16, reduciendo el repositorio a 1,7 GB. Es relevante para desarrolladores que necesiten un asistente conversacional en hindi o hinglish ejecutándose en el cliente, con los beneficios de privacidad y latencia que ello implica.

La ficha del modelo no documenta datos de entrenamiento, benchmarks ni detalles del proceso de alineación del modelo base; buena parte de las especificaciones se derivan de la arquitectura declarada (Qwen3) y del recetario de conversión publicado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Qwen3-1.7B-Base) |
| Parametros totales | 1,7 mil millones (según denominación del autor) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | ONNX q4f16 (pesos 4 bits simétricos, bloque 32; embeddings FP16); exportación FP32 disponible en el proceso de conversión |
| Idiomas soportados | Hindi, hinglish e inglés (según model card); no se detalla cobertura adicional |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (`onnx/model_q4f16.onnx`), 59 entradas / 57 salidas, compatible con `text-generation-with-past` |

## Arquitectura y entrenamiento

La arquitectura subyacente es un transformer decoder-only de la familia Qwen3, en su variante de 1,7 mil millones de parámetros. El modelo base incorpora 326 tokens adicionales del alfabeto Devanagari sobre el vocabulario original de Qwen3, alcanzando 151.969 entradas, lo que mejora la tokenización eficiente del hindi frente a un tokenizador concebido principalmente para inglés y chino.

Esta publicación no entrena el modelo: documenta una receta de conversión en cuatro pasos. Primero, exportación ONNX en FP32 del modelo fusionado con `optimum-cli export onnx` en modo `text-generation-with-past`, validada contra los logits de PyTorch. Segundo, cuantización simétrica de pesos a 4 bits con tamaño de bloque 32 mediante `MatMulNBitsQuantizer`, con los mismos ajustes que las conversiones de onnx-community. Tercero, redondeo de la tabla de embeddings a FP16, pasando de 1,24 GB a 0,62 GB. Cuarto, verificación con `onnx.checker` y carga efectiva en ONNX Runtime.

No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset, ni si hubo RLHF, DPO u otra fase de alineación en el modelo base.

## Capacidades

- Generación de texto conversacional multi-turno en hindi, hinglish e inglés, con formato de chat por roles (`user`, `assistant`).
- Tokenización mejorada de Devanagari gracias a los 326 tokens añadidos al vocabulario.
- Inferencia en navegador con WebGPU mediante Transformers.js, incluyendo decodificación con caché de claves y valores (`past key/values`).
- Ejecución local en el cliente, sin envío de datos a servidores externos.
- Compatibilidad con el pipeline `text-generation` de `@huggingface/transformers`.
- No se documentan capacidades de tool calling, function calling, agentes, visión, audio ni modo de razonamiento explícito.

## Casos de uso

- Asistente conversacional embebido en una web en hindi o hinglish: el modelo se carga con Transformers.js en el navegador y responde sin backend, lo que elimina costes de servidor y mantiene las conversaciones en el dispositivo del usuario.
- Chatbot de atención al cliente para mercados del norte de la India: al ejecutarse en el cliente, se evita enviar datos personales a infraestructura externa, lo que simplifica el cumplimiento normativo.
- Aplicaciones educativas offline o de bajo ancho de banda: un modelo de 1,7 GB cuantizado puede cachearse y funcionar tras la primera descarga, útil en entornos con conectividad intermitente.
- Prototipado rápido de interfaces conversacionales: el pipeline de Transformers.js permite integrar generación de texto en una aplicación web con pocas líneas de JavaScript.
- Traducción y asistencia de escritura hindi-inglés: útil para redacción bilingüe, normalización de hinglish o borradores de mensajes en Devanagari.
- Demos y pruebas de concepto de IA en el navegador: el espacio de demostración publicado sirve como referencia para validar latencia y calidad antes de invertir en infraestructura.
- Extensiones y aplicaciones de escritorio basadas en web tech: al no requerir servidor, encaja en clientes Electron o PWA con aceleración WebGPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- El repositorio ocupa 1,7 GB; la descarga inicial en el navegador debe contemplarse en el diseño de la aplicación.
- La inferencia requiere WebGPU; navegadores sin soporte estable de WebGPU (o con backend alternativo) no podrán ejecutar el modelo con este artefacto.
- VRAM estimada: no disponible de forma explícita; con pesos de 4 bits y embeddings FP16, el modelo cabe holgadamente en GPUs integradas modernas y en GPUs dedicadas de gama media, aunque la información no aporta cifras medidas.
- GPU de escritorio: se espera funcionamiento en tarjetas con soporte WebGPU (por ejemplo, serie RTX 30/40, Radeon RX 6000/7000); no hay datos de rendimiento publicados.
- GPU de servidor (A100, H100): no aplica al propósito del artefacto, orientado a navegador; para servidor conviene usar el modelo base en PyTorch con vLLM o TGI.
- Despliegue: Transformers.js con `device: 'webgpu'` y `dtype: 'q4f16'`; también puede ejecutarse con ONNX Runtime en Node.js o Python, aunque no está documentado por el autor.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato / despliegue |
|---|---|---|---|---|
| Bharat-Tiny-LLM-v3-ONNX | 1,7 B | no disponible | Hindi, hinglish, inglés | Apache-2.0 | ONNX q4f16, Transformers.js/WebGPU |
| Qwen3-1.7B-Base | 1,7 B | no disponible en esta ficha | Multilingüe (sin refuerzo Devanagari específico) | Apache-2.0 | Safetensors, GGUF, ONNX (comunidad) |
| Gemma 2 2B | 2,6 B | 8.192 tokens | Multilingüe | Gemma Terms | Safetensors, GGUF |
| SmolLM2-1.7B | 1,7 B | 8.192 tokens | Principalmente inglés | Apache-2.0 | Safetensors, GGUF, ONNX |

La ventaja diferencial de Bharat-Tiny-LLM-v3-ONNX es la combinación de vocabulario adaptado al hindi con un artefacto listo para navegador; los modelos comparables requieren conversión propia a ONNX y no incluyen los tokens Devanagari adicionales.

## Limitaciones y advertencias

- Modelo de 1,7 B parámetros: capacidad de razonamiento y conocimiento factual limitada en comparación con modelos de mayor tamaño; riesgo elevado de alucinación en preguntas de dominio específico.
- No se documentan evaluaciones de sesgo ni de seguridad; el comportamiento en temas sensibles es incierto.
- La cobertura lingüística declarada se limita a hindi, hinglish e inglés; el rendimiento en otras lenguas indias no está garantizado.
- La longitud de contexto no está especificada; conviene validarla empíricamente antes de diseñar flujos con historiales largos.
- Dependencia de WebGPU: la compatibilidad del navegador y del sistema operativo condiciona el despliegue; debe preverse una ruta alternativa o un mensaje de degradación.
- El tamaño de descarga de 1,7 GB puede ser prohibitivo en conexiones móviles lentas.
- Licencia Apache-2.0 permite uso comercial, pero al derivar de Qwen3 conviene revisar también las condiciones del modelo base y de los datos con los que fue entrenado.
- El artefacto es una conversión cuantizada: puede presentar una degradación de calidad menor frente al modelo base en FP32/BF16, no cuantificada por el autor.

## Enlaces

- Modelo ONNX: https://huggingface.co/eulogik/Bharat-Tiny-LLM-v3-ONNX
- Modelo base: https://huggingface.co/eulogik/Bharat-Tiny-LLM-v3
- Demo en Spaces: https://huggingface.co/spaces/eulogik/bharat-tiny-llm-v3-demo
- Transformers.js: https://github.com/huggingface/transformers.js
- Documentación de Optimum para exportación ONNX: https://huggingface.co/docs/optimum/exporters/onnx/usage_guides/export_a_model
