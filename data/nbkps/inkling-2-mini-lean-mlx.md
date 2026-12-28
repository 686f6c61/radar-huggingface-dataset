# nbKPS/Inkling-2-Mini-Lean-MLX

## Resumen

Inkling-2-Mini-Lean-MLX es una version cuantizada y ligeramente ajustada de Inkling-2-Mini, un modelo de lenguaje de arquitectura Mixture of Experts (MoE) desarrollado originalmente por Thinking Machines Lab y publicado en Hugging Face. Esta variante ha sido creada por nbKPS (Kith Precision Services) como derivado independiente, no oficial y no respaldado por el laboratorio original.

El modelo conserva la arquitectura completa del original: 24 capas fisicas con bucle en las capas 6-17 (48 visitas), 128 expertos por capa y 8 expertos activos por token. La modificacion principal consiste en una cuantizacion MLX de precision mixta (formato affine, group_size=64) hasta 4,09 bits por peso (unos 13,34 GB), junto con un small fine-tune de rango 8 aplicado solo a la proyeccion de salida de atencion de las capas 20-23. Esta pensado para ejecutarse en Macs con Apple Silicon y al menos 24 GB de memoria unificada.

Es relevante ahora porque demuestra que la familia Inkling-2 puede desplegarse en hardware de consumo Apple con perdida insignificante de calidad (perplejidad de 5,165 frente a 5,168 en 8 bits), preservando todos los expertos sin poda y manteniendo capacidades de codigo, agentes y tool calling con un contexto entrenado de hasta 1 millon de tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE con capas recurrentes (inkling2_loop): 24 capas fisicas, capas 6-17 repetidas 3 veces (48 visitas), 128 expertos/capa, 8 activos por token |
| Parametros totales | No disponible (el recuento no esta verificado) |
| Parametros activos | No disponible |
| Longitud de contexto | Entrenado hasta 1.000.000 de tokens; en el servidor Annul los prompts se limitan a 32.768 tokens |
| Tipos de cuantizacion | MLX affine (group_size=64): 3/4 bits en expertos enrutados, 8 bits en atencion/embeddings/salida, F32 en las proyecciones de salida de atencion ajustadas (capas 20-23) y tensores de control sin cuantizar |
| Idiomas soportados | No disponibles |
| Licencia | Apache-2.0 |
| Formato de pesos | MLX safetensors (4 shards, layout nativo `inkling2_loop`) |

Datos adicionales: 13.336.803.879 bytes totales (12,42 GiB de payload tensor), 4,093 bits por peso; vocabulario de 201.024 tokens almacenados (200.058 sin padding).

## Arquitectura y entrenamiento

Inkling-2-Mini emplea una arquitectura Mixture of Experts con atencion y mecanismos de capa recurrente: de las 24 capas fisicas, las capas 6-17 se recorren tres veces, sumando 48 visitas por inferencia. Cada capa contiene 128 expertos enrutados de los que se activan 8 por token. El modelo tambien incorpora mecanismos de atencion residual (queries `r_proj`, `gate_proj`, `sink_proj`) y una convolucion corta dinamica global (`weight_proj`). El vocabulario tiene 201.024 tokens.

El proceso de creacion de esta variante ha tenido dos fases. En la primera se generaron 73 prompts sobre codigo, ingenieria de software, uso de herramientas agenticas, razonamiento y formato de respuesta; Inkling-2-Mini respondio a cada uno de forma autonoma y se retuvieron unicamente respuestas correctas y completas (incluyendo etiquetas think). Sobre esas respuestas se entreno una LoRA de rango 8 en la proyeccion de salida de atencion de las capas 20-23, que despues se fusiono a precision completa. En la segunda fase se aplico cuantizacion mixta MLX: 3/4 bits en los expertos enrutados (3 bits en `gate_up_proj` y 4 bits en `down_proj` en capas 0-5; 3 bits en ambos en capas 6-19; 4 bits en ambos en capas 20-23), 8 bits en atencion, embeddings y head, y F32 en las proyecciones ajustadas de las capas 20-23.

## Capacidades

- Generacion de texto y razonamiento de multiples pasos, con modo de pensamiento (etiquetas think).
- Generacion de codigo y tareas de ingenieria de software.
- Uso de herramientas (tool calling / function calling) y flujos agenticos, con soporte de tool calling restringido en el servidor Annul.
- Conversacion multi-turno con reutilizacion de prefijo (97,7% de warm reuse en medidas del autor).
- Contexto largo: entrenado hasta 1.000.000 de tokens.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Capacidades visuales: no incluidas; el modelo es solo texto.

## Casos de uso

- Asistente de programacion local en Mac: el modelo puede generar fragmentos de codigo y explicaciones tecnicas ejecutandose integramente en un Mac con Apple Silicon de 24 GB o mas, gracias a la cuantizacion MLX a ~13,3 GB.
- Agente de uso de herramientas en desarrollo: la base se ha ajustado con prompts de uso agentico de herramientas; puede orquestar llamadas a funciones en pipelines de automatizacion.
- Servidor local de chat multi-usuario: mediante Annul con `--lanes` (hasta 8), varios usuarios o agentes pueden compartir el modelo con aislamiento por `scope_key`, con ~37 tokens/s en M5 Pro y ~36 tokens/s en M3 Ultra.
- Procesado de documentos largos: con contexto entrenado de hasta 1M tokens y reutilizacion de prefijo, es adecuado para analisis de codebases o textos extensos en un unico turno (limitado a 32.768 tokens en el servidor Annul).
- Razonamiento con modo think: para tareas de analisis logico o resolucion de problemas donde se quiere una cadena de pensamiento explicita, activable via prompt.
- Prototipado de aplicaciones conversacionales sin conexion: al ser Apache-2.0 y ejecutable localmente via `mlx-lm` o Annul, permite iterar en entornos sin acceso a la nube.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor reporta metricas internas:

| Metrica | Valor | Condiciones |
|---|---|---|
| Perplejidad | 5,165 | 4 ventanas de 2048 tokens de texto general (frente a 5,168 en los mismos pesos a 8 bits) |
| Decodificacion | ~40 tokens/s | Apple Silicon con mlx-lm, contexto corto |
| Memoria pico | ~13,7 GiB | Generacion en contexto corto, mlx-lm |
| Arranque del servidor | 2,03 s | Annul en M5 Pro |
| Streaming | 37,24 tokens/s | Annul en M5 Pro, 1 caller |
| Throughput multi-usuario | ~36 tokens/s (1 caller), 18 tokens/s (2 callers) | Annul en M3 Ultra |
| Memoria pico servidor | 15,0 GB (M5 Pro) / 16,2 GB (M3 Ultra) | Annul |
| Prefill con reutilizacion de prefijo | 6,36x de aceleracion (97,7% warm reuse) | Annul |
| Reanudacion de turno en 14.168 tokens | 0,22 s (frente a 13,2 s sin cache) | Annul en M3 Ultra |

## Requisitos de hardware

- Memoria: ~12,42 GiB de pesos activos y ~13,7 GiB de pico en contexto corto con mlx-lm; ~15-16,2 GB en servidor Annul segun chip; recomendado Mac con 24 GB o mas de memoria unificada.
- GPU: Apple Silicon (M-series). No se soporta de forma nativa en AMD/NVIDIA con estos pesos; para esas plataformas existe la release GGUF del mismo autor.
- Consumer GPU: si cabe en Macs Apple Silicon de 24 GB o mas; no se indica soporte en GPUs de consumo tipo RTX 4090.
- Despliegue: mlx-lm (>= la version de la PR #2086 con soporte `inkling2_loop`), Annul (Apache-2.0, backend MLX) y su release GGUF con `annul_vellum_serve` para AMD/NVIDIA.
- Latencia y throughput: ~40 tokens/s en MLX-LM; 37,24 tokens/s en streaming en Annul sobre M5 Pro; ~36 tokens/s en M3 Ultra con un caller y 18 tokens/s con dos.
- Nota: el recuento de parametros no esta verificado; las cifras de VRAM provienen de las medidas del autor, no de inferencias a partir del tamano del repo.

## Comparativa con modelos similares

No se dispone de datos externos de modelos de la misma categoria para esta comparativa. Los datos comparables disponibles son internos del propio autor:

| Modelo | Formato / bits | Perplejidad (4x2048 textos generales) | Contexto | Licencia |
|---|---|---|---|---|
| Inkling-2-Mini-Lean-MLX (esta ficha) | MLX affine, 4,093 bits/peso | 5,165 | 1M entrenados | Apache-2.0 |
| Inkling-2-Mini-Lean mismos pesos a 8 bits | MLX 8 bits | 5,168 | no disponible | Apache-2.0 |
| thinkingmachines/Inkling-2-Mini | Original (bf16/fp) | no disponible | 1M entrenados | no disponible |
| nbKPS/Inkling-2-Mini-Lean-GGUF | GGUF | no disponible | no disponible | Apache-2.0 |

La arquitectura original (24 capas, 128 expertos, 8 activos, bucle en capas 6-17) es identica en todas las variantes; las diferencias se limitan a cuantizacion y soporte de runtime.

## Limitaciones y advertencias

- Es una derivada no oficial: no esta creada ni respaldada por Thinking Machines Lab.
- Solo texto: no incluye la torre de vision del original; no puede procesar imagenes.
- El fine-tune de LoRA de rango 8 sobre capas 20-23 puede introducir deriva respecto al modelo base; solo se entreno con 73 prompts, lo que limita la cobertura.
- Riesgo de alucinacion: no se reportan evaluaciones de factualidad ni de sesgos; el modelo es un LLM de proposito general con el comportamiento habitual de este tipo de sistemas.
- Idiomas soportados no disponibles; la calidad fuera del ingles puede degradarse.
- En Annul, los prompts se limitan a 32.768 tokens pese a que el modelo este entrenado hasta 1M; el servidor no puede servir contextos completos de 1M.
- Capacidad de concurrencia limitada: el servidor Annul admite hasta dos callers por defecto (`--lanes` hasta ocho); el resto recibe 503.
- Dependencias de ejecucion: MLX >= 0,32.2 y una rama concreta de mlx-lm (`refs/pull/2086/head`), que puede cambiar o no estar en version estable.
- El recuento de parametros no esta verificado, por lo que pueden existir discrepancias entre el tamano del repo y los parametros efectivos.
- Licencia Apache-2.0: permite uso comercial, con las obligaciones de atribucion y avisos correspondientes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nbKPS/Inkling-2-Mini-Lean-MLX
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Release GGUF: https://huggingface.co/nbKPS/Inkling-2-Mini-Lean-GGUF
- Runtime Annul: https://github.com/Kith-Precision-Services/annul
- Capa MLX de Annul: https://github.com/Kith-Precision-Services/annul/tree/main/catalyst/mlx
- PR mlx-lm con soporte `inkling2_loop`: https://github.com/ml-explore/mlx-lm/pull/2086
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
