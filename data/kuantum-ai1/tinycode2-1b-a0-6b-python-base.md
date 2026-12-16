# Kuantum-ai1/TinyCode2-1B-A0.6B-Python-Base

## Resumen

TinyCode2-1B-A0.6B-Python-Base es un modelo de lenguaje especializado en generación de código Python, desarrollado por Kuantum-ai1. Se trata de un modelo Mixture-of-Experts (MoE) de arquitectura Mixtral, obtenido mediante sparse-upcycling a partir de TinyCode2-360M-Python-Base (cuyo linaje remonta a SmolLM2-360M-Instruct de Hugging Face). Cuenta con aproximadamente 1.070 millones de parametros totales, de los cuales solo unos 598 millones estan activos por token, lo que reduce el coste computacional de inferencia.

El problema que resuelve es la necesidad de modelos pequenos, rapidos y especializados en Python que puedan ejecutarse en hardware modesto o en local sin sacrificar demasiado la calidad. Es relevante ahora porque la tendencia hacia modelos de codigo compactos y eficientes permite despliegues en portatiles, edge y pipelines de CI sin depender de GPUs de gama alta.

El modelo se entreno con hasta 50 millones de tokens de Python en bloques de 1024 tokens, congelando embeddings, atencion y normalizaciones, y entrenando solo el router y los expertos. Se publica bajo licencia Apache 2.0 en formatos safetensors y GGUF.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixtral (MoE), sparse-upcycling desde TinyCode2-360M-Python-Base |
| Parametros totales | ~1.069.732.800 (1.07B) |
| Parametros activos | ~598M (top-2 de 4 expertos) |
| Longitud de contexto | no disponible (entrenamiento en bloques de 1024 tokens) |
| Tipos de cuantizacion | Q4_0, Q4_K_S, Q4_K_M, Q5_K_M, Q6_K, Q8_0 (GGUF) |
| Idiomas soportados | Ingles (en); salida de codigo en Python |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors y GGUF |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura Mixtral con 4 expertos y enrutamiento top-2, de modo que por cada token solo se activan 2 de los 4 expertos (aproximadamente el 56% de los parametros totales). El proceso de sparse-upcycling partio de TinyCode2-360M-Python-Base: se duplicaron las capas feed-forward para crear los expertos y se entreno unicamente el router y los expertos, manteniendo congelados embeddings, atencion y capas de normalizacion. Esta tecnica permite convertir un modelo denso pequeno en un MoE con capacidad ampliada a un coste de entrenamiento reducido.

El entrenamiento utilizo hasta 50 millones de tokens de Python en bloques de 1024 tokens. Los datos proceden de tres fuentes publicas: nvidia/OpenCodeInstruct (CC BY 4.0), bigcode/self-oss-instruct-sc2-exec-filter-50k (ODC-By) y jon-tow/starcoderdata-python-edu (CC BY 4.0). Los datos fueron filtrados mediante validacion sintactica con `ast.parse`, deduplicacion y eliminacion de solapamientos con HumanEval y MBPP, y reformateados al formato de instruccion del modelo. No se menciona entrenamiento con RLHF ni DPO.

## Capacidades

- Generacion de codigo Python a partir de instrucciones en lenguaje natural, usando el formato de prompt "### Instruction: / ### Response:" con bloque de codigo markdown
- Completado y sintesis de funciones Python (el modelo base es un modelo base, no afinado con instrucciones conversacionales)
- Es un modelo base (Base), no un modelo instruct: esta pensado como punto de partida para afinado posterior o para uso con el formato de prompt documentado
- No hay soporte documentado de tool calling, function calling, agentes, vision ni audio
- No hay modo de razonamiento extendido (thinking mode) documentado
- Capacidades multilingues limitadas: el modelo esta etiquetado solo en ingles y especializado en Python

## Casos de uso

- Autocompletado de codigo Python en editores locales: con 598M de parametros activos y cuantizacion Q4_0 de solo 628 MB, cabe en portatiles sin GPU dedicada, ideal para plugins de IDE offline
- Generacion de funciones Python a partir de descripciones: el formato de instruccion documentado permite pedir funciones concretas (por ejemplo, invertir una cadena) y obtener codigo en un bloque markdown
- Datos sinteticos para destilacion: al ser un modelo base pequeno y rapido, puede usarse para generar grandes volumenes de codigo Python sintetico que sirvan de datos de entrenamiento para modelos mas grandes
- Afinado posterior especializado: su naturaleza de modelo base lo hace adecuado como punto de partida para fine-tuning en dominios Python concretos (scripts de automatizacion, analisis de datos, web scraping)
- Experimentacion con arquitecturas MoE: al ser un MoE pequeno entrenado por sparse-upcycling, es util como banco de pruebas para investigar routing y expertos en hardware de consumo
- Integracion en pipelines de CI para generar o rellenar codigo boilerplate Python de forma automatica, dado su bajo coste de inferencia

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente "Not yet evaluated".

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (safetensors, ~1.07B parametros en fp16): alrededor de 2,5-3 GB; gracias al enrutamiento top-2, el computo por token equivale a un modelo denso de ~600M
- Con cuantizacion GGUF, los requisitos son muy bajos: 628 MB (Q4_0) hasta 1.139 MB (Q8_0) de memoria, ejecutable en CPU o en cualquier GPU con 2 GB de VRAM
- Cabe con holgura en GPUs de consumo: RTX 3060, RTX 4060, RTX 4090 e incluso integradas modernas; no requiere A100 ni H100
- Ejecutable en portatiles sin GPU dedicada mediante llama.cpp con los GGUF
- Opciones de despliegue: transformers (codigo de ejemplo en la model card), llama.cpp (GGUF incluidos en el repo) y, razonablemente, Ollama o LM Studio al tratarse de GGUF estandar; no hay soporte documentado de vLLM o TGI
- Latencia y throughput: no disponibles, aunque el tamaño activo (~598M) sugiere inferencia muy rapida incluso en CPU

## Comparativa con modelos similares

| Modelo | Parametros | Arquitectura | Especializacion | Licencia | Formato |
|---|---|---|---|---|---|
| TinyCode2-1B-A0.6B-Python-Base | 1,07B totales / ~598M activos | Mixtral MoE (4 expertos, top-2) | Codigo Python (base) | Apache 2.0 | safetensors, GGUF |
| Qwen2.5-Coder-1.5B | ~1,5B (denso) | Transformer denso | Codigo multilenguaje | Qwen Research (no Apache) | safetensors, GGUF |
| StarCoder2-3B | ~3B (denso) | Transformer denso | Codigo multilenguaje | BigCode OpenRAIL-M | safetensors, GGUF |
| Replit-code-v1_5-3b | ~2,7B (denso) | Transformer denso (MHA, LLaMA-like) | Codigo (20 lenguajes) | CC-BY-SA 4.0 | safetensors |

Frente a estos densos, TinyCode2 ofrece menor coste por token (598M activos) y licencia Apache 2.0 sin restricciones, aunque su especializacion exclusiva en Python y su tamano reducido implican menor cobertura de lenguajes y, probablemente, menor rendimiento general; no hay benchmarks que permitan comparar cuantitativamente.

## Limitaciones y advertencias

- La propia model card advierte que es un modelo pequeno y que todo el codigo generado debe revisarse antes de ejecutarse
- Riesgo de alucinacion elevado: al tratarse de un modelo base de ~1B sin afinado con RLHF/DPO, puede generar codigo incorrecto, inseguro o con APIs inexistentes
- Es un modelo base, no instruct: las respuestas conversacionales arbitrarias no son su caso de uso disenado; requiere el formato de prompt especifico para mejores resultados
- Contexto de entrenamiento de 1024 tokens: el uso con secuencias mucho mas largas puede degradar la calidad; la longitud de contexto maxima soportada no esta documentada
- Especializado exclusivamente en Python: el rendimiento en otros lenguajes de programacion no esta garantizado
- Sesgos heredados de los datasets de entrenamiento (OpenCodeInstruct, self-oss-instruct, StarCoder Data), que pueden contener patrones y licencias de codigo de terceros; conviene revisar la procedencia del codigo generado
- Los datos de evaluacion no existen todavia ("Not yet evaluated"), por lo que su calidad real frente a alternativas esta sin verificar
- Licencia Apache 2.0 sin restricciones de uso comercial, aunque los datasets de entrenamiento tienen licencias distintas (CC BY 4.0, ODC-By) que conviene revisar para usos sensibles

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Kuantum-ai1/TinyCode2-1B-A0.6B-Python-Base
- Modelo base: https://huggingface.co/Kuantum-ai1/TinyCode2-360M-Python-Base
- Dataset nvidia/OpenCodeInstruct: https://huggingface.co/datasets/nvidia/OpenCodeInstruct
- Dataset bigcode/self-oss-instruct-sc2-exec-filter-50k: https://huggingface.co/datasets/bigcode/self-oss-instruct-sc2-exec-filter-50k
- Dataset jon-tow/starcoderdata-python-edu: https://huggingface.co/datasets/jon-tow/starcoderdata-python-edu
- Linaje base (SmolLM2-360M-Instruct): https://huggingface.co/HuggingFaceTB/SmolLM2-360M-Instruct
