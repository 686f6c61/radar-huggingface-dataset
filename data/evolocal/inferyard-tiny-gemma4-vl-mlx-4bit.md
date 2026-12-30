# evolocal/inferyard-tiny-gemma4-vl-MLX-4bit

## Resumen
`inferyard-tiny-gemma4-vl-MLX-4bit` es un modelo multimodal de vision-lenguaje de 46,86 millones de parametros publicado por `evolocal` bajo licencia Apache 2.0. Se presenta como un modelo de pruebas de extremo a extremo para InferYard, con arquitectura derivada de Gemma 4 (`Gemma4ForConditionalGeneration`) compuesta por un tronco de texto de 4 capas con mezcla de expertos y un codificador visual de 1 capa.

Su interes no reside en la calidad de generacion, sino en la compatibilidad: el autor declara soporte verificado en seis familias de motores y siete objetivos (`llama-cpp`, `llama-cpp-prism`, `mlx-lm`, `omlx`, `vllm`, `polystrata` y `ninfer`), lo que lo convierte en una pieza util para validar rutas de integracion multimodal sin depender de modelos de gran tamano. Los pesos estan en formato MLX, con texto cuantizado a 4 bits y vision en BF16.

Es relevante ahora para desarrolladores que construyen herramientas de despliegue, conversores de formato o suites de pruebas: permite ejercitar el pipeline `image-text-to-text`, los tokens especiales nativos (control, vision, tool y thinking) y las rutas de inferencia sin los requisitos de GPU de un VLM grande. El tamano del repositorio se informa como 0,0 GB, por lo que no hay datos verificables sobre el peso real de los ficheros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `Gemma4ForConditionalGeneration`: tronco `gemma4_text` (4 capas: 3 sliding + 1 full, hidden=512, 8Q/4KV/1GKV, MoE de 4 expertos top-2) + codificador `gemma4_vision` (1 capa, hidden=1152, 16x72, patch=16, pooling=3, position_embedding_size=256) |
| Parametros totales | 46,86 M (segun model card; recuento sin verificar) |
| Parametros activos | No disponible (MoE de 4 expertos con top-2, sin cifra explicita) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 4 bits en texto; BF16 en vision (formato MLX) |
| Idiomas soportados | No disponible (vocabulario SentencePiece-BPE de 24.576 tokens con 24.296 tokens CJK/ASCII) |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX (`safetensors`); exportaciones adicionales verificadas en `.ninfer` v3 (`text,vision`) y otras rutas de motor |

## Arquitectura y entrenamiento
El modelo es una variante reducida de la familia Gemma 4 basada en `Gemma4ForConditionalGeneration`. El tronco de texto combina atencion deslizante y atencion completa (3 capas *sliding* y 1 capa *full*) con dimension oculta 512, 8 cabezas de consulta, 4 cabezas clave-valor y 1 cabeza clave-valor agrupada por grupo. Introducido en el bloque de mezcla de expertos, se declararan 4 expertos con enrutado top-2. El vocabulario es nativo de Gemma 4 (SentencePiece-BPE, 24.576 tokens, con 24 tokens nativos de control, vision, herramienta y razonamiento, 256 tokens de reserva de bytes y 24.296 tokens CJK/ASCII), lo que permite ejercitar los identificadores especiales reales de la familia.

El codificador visual tiene una unica capa, dimension oculta 1152, resolucion de parche 16x72 con tamano de parche 16, agrupacion de pooling 3 y un tamano de embedding posicional de 256. Segun el autor, el entrenamiento se realizo exclusivamente sobre texto sintetizado proceduralmente y datos de vision renderizados con Pillow, sin elementos ni recursos procedentes de los conjuntos de referencia citados en la model card (`zh-vision`, `zh-core`, `zh-smoke`, `zh-os-ops`); no se detallan volumen de tokens, regimen de ajuste (RLHF/DPO) ni hiperparametros de entrenamiento.

## Capacidades
- Generacion de texto y respuesta conversacional en el pipeline `image-text-to-text`.
- Comprension de imagenes en un codificador visual ligero pensado para pruebas de integracion, no para precision perceptual.
- Soporte de identificadores nativos de Gemma 4 para control, vision, herramientas y razonamiento (etiquetas think), lo que permite validar el manejo de tokens especiales en cada motor.
- Ejercicio de enrutado MoE top-2 en un tronco de solo 4 capas.
- Validacion de conversores y parsers de formato mediante las exportaciones en MLX, `.ninfer` v3 y las rutas de `llama-cpp` y `vllm`.
- Cobertura parcial de un vocabulario multilingue y CJK a nivel de tokenizador, sin datos publicados de rendimiento por idioma.
- Capacidades multimodales completas (tool calling, agentes, audio, razonamiento multi-paso de produccion) no estan documentadas en la informacion disponible.

## Casos de uso
- Pruebas de integracion de motores VLM: el modelo se ejecuta en seis familias de motor y siete objetivos distintos, lo que permite comparar tokenizacion, logits y salidas de vision entre `llama-cpp`, `mlx-lm`, `vllm` y `ninfer` dentro de una misma tuberia de CI.
- Validacion de conversores de formato: al disponer de pesos MLX y exportaciones `.ninfer` v3, sirve para comprobar la fidelidad de conversiones entre motores antes de aplicar el proceso a modelos grandes como Gemma 4 de escala completa.
- Pruebas de tokens especiales y etiquetas think: los 24 tokens nativos de control, vision, herramienta y razonamiento permiten verificar que cada motor los decodifica y emite correctamente en entornos conversacionales.
- Ajuste de pipelines multimodales en integracion continua: al ser un modelo de pocos millones de parametros, puede ejecutarse en o con muy pocos recursos en pruebas de humo que validan el preprocesado de imagen, el pooling y el encuadre de parches.
- Pruebas de compatibilidad negativa: la model card indica que `strata` (geometria fija `qwen4exp`, con identificadores especiales 200080-200092 codificados en `strata-glimmer`) y `splash` (diseños de produccion fijos) no lo soportan, por lo que sirve como caso de prueba de deteccion y rechazo controlado.
- Validacion del tokenizador SentencePiece-BPE: los 256 tokens de reserva de bytes y el bloque CJK/ASCII de 24.296 tokens permiten comprobar el comportamiento de tokenizacion sobre texto multilingue y binario sin depender de un modelo de gran tamano.
- Banco de pruebas de cuantizacion mixta: permite comprobar el equilibrado entre texto en 4 bits y vision en BF16 en un unico paquete MLX.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La model card solo declara que el modelo se entrena sobre datos sinteticos y renderizados con Pillow, con cero contaminacion de los conjuntos citados, pero no ofrece metricas de MMLU, HumanEval, GSM8K ni de tareas de vision.

## Requisitos de hardware
- VRAM estimada: no disponible de forma verificada. Con 46,86 M de parametros y texto en 4 bits, la huella deberia situarse en el orden de decenas de MB, pero el tamano real del repositorio se informa como 0,0 GB y no se han publicado cifras de memoria.
- GPU recomendadas: no disponibles. Las rutas verificadas incluyen `mlx-lm`/`mlx-vlm`, `vllm-metal` y `llama-cpp`, lo que sugiere ejecucion en Apple Silicon y en GPUs con soporte de los motores citados.
- Cabe en GPU de consumo: previsiblemente si, dado el tamano del modelo, pero no hay confirmacion de VRAM ni de modelos concretos de GPU en la documentacion.
- Despliegue: `llama-cpp`, `llama-cpp-prism`, `mlx-lm` (`mlx-vlm`), `omlx`, `vllm` (`vllm-metal`), `polystrata` (`strata-poly` + `strata-vision`) y `ninfer` (`.ninfer` v3, `text,vision`). No soportados segun el autor: `strata` y `splash`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Estado |
|---|---|---|---|---|
| `evolocal/inferyard-tiny-gemma4-vl-MLX-4bit` | 46,86 M (no verificado) | No disponible | Apache 2.0 | Publicado, 0 descargas, orientado a pruebas E2E |
| Gemma 4 (familia oficial, escalas multimodal) | No disponible en la informacion | No disponible | No disponible | Referencia de arquitectura, sin datos aqui |
| Otros VLM ligeros de pruebas de integracion | No disponible | No disponible | No disponible | No se identifican alternativas comparables en la informacion |

No se dispone de datos comparativos de rendimiento, contexto ni de otros modelos de la misma categoria dentro de la informacion proporcionada.

## Limitaciones y advertencias
- Modelo de proposito exclusivo de pruebas: el autor lo etiqueta como `e2e-test-model`; no esta pensado para generation de calidad ni para tareas de produccion.
- Capacidad muy limitada: 46,86 M de parametros totales y 4 capas de texto reducen drasticamente la calidad de razonamiento, generacion y tareas de vision.
- Sin datos publicados de contexto, idiomas, benchmarks ni hiperparametros de entrenamiento; la evaluacion cae sobre el usuario.
- Entrenamiento sintetico y renderizado con Pillow, sin datos de distribucion real, con el consiguiente riesgo de alucinacion y de comportamiento impredecible fuera del protocolo de prueba.
- Riesgo de interpretacion inadecuada: la cuantizacion 4 bits en texto y BF16 en vision en un solo paquete puede ocultar efectos de precision en los resultados de pruebas.
- Restricciones de motor: `strata` y `splash` no estan soportados por diseño (geometrias y identificadores especiales fijos), por lo que no sirve para validar esas rutas.
- El recuento de parametros no esta verificado y el tamano del repositorio se informa como 0,0 GB, lo que impide estimar peso en disco y VRAM con fiabilidad.
- Licencia Apache 2.0: permite uso comercial y modificacion con las obligaciones habituales de atribucion; no restringe el uso en produccion, aunque la finalidad declarada del modelo sigue siendo la prueba de integracion.
- Cero descargas y cero likes en el momento de la consulta: ausencia de validacion externa de comunidad.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/evolocal/inferyard-tiny-gemma4-vl-MLX-4bit
- Repositorio, paper, blog o demo adicionales: no disponible
