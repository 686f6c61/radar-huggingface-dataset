# evolocal/inferyard-tiny-gemma4-vl

## Resumen

EvoLocal/inferyard-tiny-gemma4-vl es un modelo multimodal de tipo vision-language muy reducido, con 46.860.196 parámetros, publicado por el usuario evolocal en Hugging Face el 30 de diciembre de 2026. Se trata de un modelo de prueba (la etiqueta de la model card es `e2e-test-model`) construido específicamente para validar integraciones y flujos end-to-end entre distintos motores de inferencia dentro del proyecto InferYard. No es un modelo destinado a producción ni a tareas reales de usuario final.

El modelo sigue la arquitectura `Gemma4ForConditionalGeneration` e integra dos componentes: un backbone de texto `gemma4_text` de 4 capas con mezcla de capas sliding y full, y un encoder de visión `gemma4_vision` de 1 capa. El vocabulario es de 24.576 tokens con SentencePiece-BPE. Su función principal es servir como banco de pruebas reproducible para verificar que motores como llama.cpp, MLX, vLLM y otros producen resultados equivalentes con arquitecturas Gemma 4 multimodales.

Su relevancia ahora es acotada: por tamaño y propósito, no compite con modelos de producción, pero sí aporta un caso de prueba pequeño (0,1 GB de repositorio) para desarrolladores de motores de inferencia que necesitan validar soporte multimodal de Gemma 4 sin consumir recursos de un modelo completo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Gemma4ForConditionalGeneration: gemma4_text (MoE, 4 capas: 3 sliding + 1 full, hidden=512, 8Q/4KV/1GKV, 4 expertos top-2) + gemma4_vision (1 capa, hidden=1152, 16x72, patch=16, pooling=3, position_embedding_size=256) |
| Parametros totales | 46.860.196 |
| Parametros activos | no disponible (MoE con 4 expertos top-2; no se detalla el reparto exacto de activos) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el repositorio se distribuye en BF16) |
| Idiomas soportados | no disponible (vocabulario con 24.296 tokens CJK/ASCII, 24 tokens nativos de control/vision/tool/thinking y 256 de byte fallback) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16, HF format) |
| Tamano del repositorio | 0,1 GB |
| Pipeline | image-text-to-text |
| Motores verificados | llama-cpp, llama-cpp-prism, mlx-lm (mlx-vlm), omlx, vllm (vllm-metal), polystrata (strata-poly + strata-vision), ninfer (.ninfer v3 text,vision) |
| Motores no soportados | strata (geometria fija qwen4exp), splash (layouts fijos de produccion) |

## Arquitectura y entrenamiento

El modelo combina un decoder de texto con arquitectura MoE de 4 capas (3 capas sliding-window y 1 capa full attention, dimensión oculta 512, 8 cabezas de query, 4 de key/value y 1 de key/value global, con 4 expertos y top-2 enrutamiento) y un encoder de visión de una sola capa con hidden=1152, resolución 16x72, patch de 16, pooling 3 y tamaño de embedding posicional 256. El vocabulario es de 24.576 tokens en SentencePiece-BPE nativo de Gemma 4, e incluye 24 tokens nativos de control, visión, tool y thinking, más 256 tokens de byte fallback y 24.296 tokens CJK/ASCII.

El entrenamiento se hizo estrictamente sobre datos sintéticos de forma procedural: protocolos de texto sintetizados y datos de visión renderizados con Pillow. La model card afirma explícitamente que no contiene elementos de los conjuntos `zh-vision`, `zh-core`, `zh-smoke` ni `zh-os-ops`, por lo que se presenta como un modelo libre de contaminación de benchmarks. No se documenta el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO.

## Capacidades

- Generación de texto a partir de entradas de texto o imagen (pipeline image-text-to-text).
- Comprensión de imágenes en un formato muy restringido: datos renderizados con Pillow y protocolos sintéticos.
- Soporte de tokens nativos de tool y thinking en el vocabulario (24 tokens de control, visión, tool y thinking), orientado a validar el parseo de esas etiquetas por parte de los motores.
- Capacidad conversacional básica según la etiqueta `conversational` del Hub.
- Multilingüismo limitado al reparto de tokens del vocabulario (CJK/ASCII); no se documenta cobertura de idiomas concretos.
- Uso principal como modelo de prueba de integración end-to-end entre motores de inferencia.

## Casos de uso

- Validación de integración multimodal en vLLM y vllm-metal: se usa un modelo de 46,86 M de parámetros y 0,1 GB para comprobar que el pipeline de carga, preprocesado de imagen y generación decodifica correctamente sin necesidad de desplegar un Gemma 4 completo.
- Pruebas de regresión en llama.cpp y llama.cpp-prism: sirve para detectar roturas en el soporte de arquitectura `gemma4_text` + `gemma4_vision` tras cambios en el proyecto (kernel, tokenizador, pooling de visión).
- Verificación de paridad entre backends (MLX/omlx frente a vLLM y ninfer): al ser tan pequeño, permite ejecutar la misma petición en varios motores y comparar logits o tokens generados en tiempo reducido.
- Integración continua de motores: un modelo de 46,86 M se puede descargar y ejecutar en el runner de CI sin GPU dedicada, lo que permite tener un test end-to-end en cada commit.
- Pruebas de tokenizador y de tokens especiales: valida que los 24 tokens nativos de control, visión, tool y thinking, los 256 de byte fallback y los 24.296 CJK/ASCII se mapean de forma consistente en cada motor.
- Evaluación de pipelines de tool calling y thinking en entornos de laboratorio: al incluir tokens nativos para estas funciones, sirve como caja de arena para desarrollar y testear parsers de etiquetas think y de llamadas a herramientas.
- Prueba de conversión de formatos: comprobar exportaciones a `.ninfer` v3 (text,vision) o a formatos GGUF usados por llama.cpp, verificando que la geometría MoE y la torre de visión se preservan.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card únicamente indica que el entrenamiento se realizó sobre datos sintéticos sin contaminación de los conjuntos citados (`zh-vision`, `zh-core`, `zh-smoke`, `zh-os-ops`), pero no reporta métricas de MMLU, HumanEval, GSM8K ni de tareas de visión.

## Requisitos de hardware

- VRAM estimada para inferencia: en BF16, aproximadamente 0,1 GB de pesos más overhead de activaciones y contexto; cabe con holgura en cualquier GPU consumer (incluso iGPU o Apple Silicon).
- GPU recomendadas: no requiere GPU dedicada; funciona en RTX 3060, RTX 4090, Apple Silicon (vía MLX/omlx) y CPU (vía llama.cpp/ninfer).
- Motores de despliegue verificados: llama-cpp, llama-cpp-prism, mlx-lm (mlx-vlm), omlx, vllm (vllm-metal), polystrata (strata-poly + strata-vision) y ninfer (formato .ninfer v3).
- Latencia y throughput: no disponible; por el tamaño (46,86 M), se espera latencia en el orden de milisegundos por token pero no hay cifras publicadas.
- Motores no soportados: strata (geometría fija qwen4exp) y splash (layouts de producción fijos).

## Comparativa con modelos similares

No se han identificado modelos comparables publicados con esta configuración exacta (Gemma 4 multimodal de ~47 M parámetros para tests de integración). A modo de referencia estructural:

| Modelo | Parametros | Contexto | Modalidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Evolocal/inferyard-tiny-gemma4-vl | 46,86 M | no disponible | texto + vision | Apache 2.0 | Hugging Face (evolocal) |
| Modelos Gemma 4 completos | no disponible | no disponible | texto + vision | licencia de Gemma | no disponible en la busqueda |
| Alternativas de test E2E de motores | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes para una comparativa cuantitativa con benchmarks.

## Limitaciones y advertencias

- Diseñado como `e2e-test-model` de InferYard: no debe usarse en producción ni para tareas reales de usuario.
- Entrenado solo con datos sintéticos (protocolos de texto y datos de visión renderizados con Pillow), por lo que la calidad y la generalización estarán muy limitadas.
- Sesgos conocidos: no documentados; con datos sintéticos, los sesgos son fundamentalmente los del generador procedural.
- Riesgo de alucinación: elevado por su tamaño y por el carácter sintético del entrenamiento, aunque en este contexto no es un problema operativo.
- Cobertura de contexto e idiomas: no documentada; el vocabulario solo cubre CJK/ASCII y byte fallback.
- Compatibilidad limitada de motores: los motores `strata` y `splash` no lo soportan por diseño.
- Restricciones de licencia: Apache 2.0, uso comercial permitido; las restricciones aplican a los motores que lo consumen.
- El repositorio se publica como BF16 sin cuantizaciones oficiales; cualquier GGUF debe generar el propio usuario.

## Enlaces

- Hugging Face: https://huggingface.co/evolocal/inferyard-tiny-gemma4-vl
- No se han encontrado en la búsqueda web papers, blogs, repositorios adicionales ni demos asociados a este modelo.
