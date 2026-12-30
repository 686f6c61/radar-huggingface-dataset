# evolocal/inferyard-tiny-gemma4-vl-ninfer

## Resumen

EvoLocal/inferyard-tiny-gemma4-vl-ninfer es un modelo multimodal de vision-lenguaje extremadamente pequeno (46,86 M de parametros totales) publicado por el usuario evolocal bajo licencia Apache 2.0. Se presenta como un Gemma 4 en miniatura (`Gemma4ForConditionalGeneration`) disenado especificamente como banco de pruebas de integracion de extremo a extremo para el motor de inferencia InferYard, no como un modelo para uso productivo real.

El modelo combina una torre de texto `gemma4_text` de 4 capas (3 deslizantes y 1 completa, hidden=512, atencion 8Q/4KV/1GKV con arquitectura MoE de 4 expertos y top-2) con una torre de vision `gemma4_vision` de 1 capa (hidden=1152, 16x72, patch=16, pooling=3 y position_embedding_size=256). El vocabulario nativo es de 24.576 tokens Gemma 4 SentencePiece-BPE, e incluye 24 tokens nativos de control/vision/tool/thinking, 256 tokens de byte fallback y 24.296 tokens CJK/ASCII.

Su relevancia es practica para desarrolladores de infraestructura de inferencia: al ser un modelo diminuto con pesos en formato propietario `.ninfer` v3 (text+vision), permite validar rapidamente 6 familias de motores distintos (7 objetivos: llama-cpp, llama-cpp-prism, mlx-lm/mlx-vlm, omlx, vllm-metal, polystrata y ninfer) sin necesidad de hardware de gran escala y sin contaminacion de benchmark.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `gemma4_text` (transformer con atencion deslizante/completa y MoE) + `gemma4_vision` (encoder de vision) |
| Parametros totales | 46,86 M |
| Parametros activos | No disponible (MoE de 4 expertos top-2; no se detalla el numero de parametros activos) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en formato `.ninfer` v3; conversiones a GGUF/MLX no detalladas) |
| Idiomas soportados | No disponibles (vocabulario nativo Gemma 4 con 24.296 tokens CJK/ASCII) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.ninfer` v3 (text+vision) propietario del ecosistema NInfer |

## Arquitectura y entrenamiento

El componente de texto `gemma4_text` consta de 4 capas: 3 con atencion deslizante (sliding window) y 1 con atencion completa, con dimension oculta de 512, 8 cabezas de query, 4 de key/value y 1 cabeza de grupo KV (8Q/4KV/1GKV), y una capa MoE con 4 expertos y top-2. El componente de vision `gemma4_vision` tiene 1 capa con dimension oculta 1152, resolucion de entradas 16x72, patch size de 16, pooling de factor 3 y `position_embedding_size=256`. El vocabulario de 24.576 tokens es el nativo de Gemma 4 en SentencePiece-BPE, con 24 tokens de control/vision/tool/thinking, 256 de byte fallback y 24.296 tokens CJK/ASCII.

El entrenamiento se realizo estrictamente sobre datos sintetizados de forma procedural: protocolos de texto generados sinteticamente y datos de vision renderizados con Pillow. La model card declara "cero contaminacion de benchmark", es decir, el modelo no contiene elementos ni activos de los conjuntos `zh-vision`, `zh-core`, `zh-smoke` ni `zh-os-ops`. No se indican numero de tokens de entrenamiento, composicion detallada del dataset ni fases de RLHF o DPO.

## Capacidades

- Generacion de texto y comprension texto-imagen (pipeline `image-text-to-text`).
- Arquitectura multimodal con torre de vision integrada (encoder `gemma4_vision`).
- Soporte de tokens nativos de tool/function calling y de modo thinking (segun el vocabulario: 24 tokens de control/vision/tool/thinking).
- Capacidades de vision sobre imagenes renderizadas (entrenado con datos de vision sinteticos).
- Vocabulario con cobertura CJK y ASCII mediante 24.296 tokens.
- Pensado como modelo de prueba de integracion entre motores, no como modelo de proposito general.

## Casos de uso

- Validacion de integracion de motores de inferencia: usado como caso de prueba E2E para verificar que llama-cpp, mlx-lm/mlx-vlm, omlx, vllm-metal, polystrata y ninfer cargan y ejecutan correctamente pesos `.ninfer` v3 text+vision.
- Pruebas de sistema en pipelines de despliegue: al ocupar ~0,1 GB de repo, permite ejecutar pruebas de humo en CI/CD sin GPU de gran capacidad.
- Verificacion de compatibilidad multimodal: comprobar que la ruta de vision del motor procesa correctamente imagenes con patch=16, pooling=3 y entradas 16x72.
- Benchmark de infraestructura sin contaminacion: al entrenarse solo con datos sinteticos, sirve para medir latencia/throughput de motores sin sesgos de memorizacion de conjuntos publicos.
- Pruebas de formatos de cuantizacion y carga de pesos: util para verificar la conversion y carga de pesos en los distintos backends listados.
- Pruebas de regresion de tokenizacion: valida el vocabulario SentencePiece-BPE de 24.576 tokens y los 256 tokens de byte fallback.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 46,86 M de parametros totales el coste de memoria es minimo (el repo ocupa ~0,1 GB), aunque depende del backend y de la precision.
- GPU recomendadas: no determinado por la model card; al ser un modelo de test E2E, deberia caber en cualquier GPU consumer, pero no se especifican modelos concretos.
- Opciones de despliegue verificadas: llama-cpp, llama-cpp-prism, mlx-lm (mlx-vlm), omlx, vllm (vllm-metal), polystrata (strata-poly + strata-vision) y ninfer (`.ninfer` v3 text,vision).
- Motores no soportados por diseno: `strata` (geometria fija `qwen4exp`; `strata-glimmer` fija IDs especiales 200080-200092) y `splash` (layouts de produccion fijos).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| EvoLocal/inferyard-tiny-gemma4-vl-ninfer | 46,86 M | No disponible | Apache 2.0 | Hugging Face (0 descargas, creado 2026-12-30) |
| Modelos comparables de tamano similar | no disponible | no disponible | no disponible | no disponible |

No se dispone en la informacion proporcionada de modelos comparables de la misma categoria (Gemma 4 multimodal en miniatura para pruebas de integracion), por lo que la comparativa detallada queda como no disponible.

## Limitaciones y advertencias

- Es un modelo de prueba E2E y de integracion, no destinado a uso en produccion ni a tareas reales de vision-lenguaje.
- Entrenado unicamente con datos sinteticos de protocolo de texto y vision renderizada con Pillow: la calidad y generalizacion son muy limitadas.
- Formato de pesos propietario `.ninfer` v3: la portabilidad a formatos estandar (GGUF, MLX, safetensors) no se detalla en la model card.
- Motores `strata` y `splash` no lo soportan por diseno, lo que limita la cobertura de despliegue.
- Idiomas soportados no declarados; el vocabulario cubre CJK/ASCII pero no se garantiza calidad linguistica.
- Bronca/posibles sesgos: no se reportan analisis de sesgos; al entrenarse con datos sinteticos, cualquier sesgo queda sin caracterizar.
- Riesgo de alucinacion alto por tamano y datos sinteticos, no cuantificado.
- Aunque la licencia es Apache 2.0, el uso en produccion no esta recomendado por la naturaleza del modelo.

## Enlaces

- Hugging Face: https://huggingface.co/evolocal/inferyard-tiny-gemma4-vl-ninfer
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la informacion proporcionada.
