# ahrazzle/Qwen2.5-1.5B-Siliquant-A16-BlockH4-QuadLPT-SharedNorm-4.5bpw

## Resumen

Qwen2.5-1.5B-Siliquant-A16-BlockH4-QuadLPT-SharedNorm-4.5bpw es una copia cuantizada de Qwen2.5-1.5B, un modelo de generacion de texto de 1.500 millones de parametros desarrollado originalmente por Alibaba Qwen. La version publicada por ahrazzle (Moissanite Labs / Foundation-0) comprime los pesos a una media efectiva de 5,2055 bits por peso (objetivo 4,5 bpw sobre 196 capas lineales) mediante cuantizacion en retícula entera A_16 con codificacion Extended Hamming [16,11,4], rotacion Block-H4 y permutaciones compartidas QuadLPT.

El modelo resuelve el problema de servir Qwen2.5-1.5B con menos memoria (~1,23 GiB de checkpoint frente a los ~3 GiB en BF16) manteniendo una fidelidad alta: perplejidad de WikiText-2 de 12,78 frente a 12,62 en BF16, con un 91,88 % de acuerdo top-1. Es relevante porque demuestra un formato de cuantizacion verificado sin errores de sindrome (0 errores en 81.887.232 bloques A_16) que puede ejecutarse con transformers estandar en CPU o CUDA sin compilacion de kernels personalizados.

La ficha se dirige a desarrolladores e investigadores que evaluan modelos cuantizados para inferencia en entornos con restricciones de memoria. El autor indica explicitamente que es para evaluacion en investigacion y no para servir en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Qwen2 (base Qwen/Qwen2.5-1.5B), tie_word_embeddings=True |
| Parametros totales | 1.051.659.612 (metadatos del Hub); 1.310.195.712 pesos en las 196 capas lineales cuantizadas |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | Retícula A_16 con Extended Hamming [16,11,4] (qham11), cocientes empaquetados por bytes minimos (qquot, 2/3/4 bits), desbordamientos CSR dispersos, escalas IEEE-754 exactas; tamano de grupo g=128; objetivo 4,5 bpw; efectivo 5,2055 bpw |
| Idiomas soportados | Ingles (etiqueta language: en en la model card) |
| Licencia | Apache 2.0 (heredada de Qwen/Qwen2.5-1.5B) |
| Formato de pesos | safetensors con custom_code (siliquant-hf-v1); checkpoint de 1,23 GiB (1.319.757.780 bytes) |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-1.5B, un transformer denso de la familia Qwen2 con embeddings y lm_head atados. No se ha reentrenado: los pesos cuantizados se obtienen a partir del checkpoint BF16 original. Las capas de embedding, lm_head, pesos RMSNorm y sesgos permanecen en bfloat16 sin tocar; las 196 capas lineales se cuantizan a la retícula A_16 = 2Z^16 + C_[16,11,4], donde cada grupo de 16 pesos se codifica con 11 bits sistematicos y las 5 coordenadas de paridad se reconstruyen con un codigo Extended Hamming [16,11,4] (0,6875 bpw adicionales).

Las innovaciones tecnicas destacadas por el autor son tres. Primero, la topologia de permutaciones compartidas: Q, K y V comparten una permutacion de activaciones, Gate y Up comparten otra, o_proj queda sin permutar y down_proj mantiene su propio equilibrado LPT, reduciendo las recolecciones de permutacion en tiempo de ejecucion. Segundo, la rotacion Block-H4, que aplica una transformada de Hadamard a cada bloque de 4 pesos antes del redondeo para repartir pesos grandes entre las coordenadas del bloque. Tercero, el equilibrado de columnas QuadLPT, que reordena columnas para que las mas pesadas caigan en sub-bloques distintos. La calibracion utilizo 6.144 tokens de validacion de WikiText-2 disjuntos.

## Capacidades

- Generacion de texto en ingles heredada de Qwen2.5-1.5B; el autor indica que no anade capacidades mas alla del modelo base.
- Razonamiento basico y respuesta conversacional (pipeline text-generation, tag conversational).
- Generacion de codigo (la model card reporta perplejidad sobre CPython de 3,785 frente a 3,740 en BF16).
- No hay soporte documentado de tool calling, function calling ni modo agente en la informacion proporcionada.
- Capacidades multilingues limitadas al ingles segun la etiqueta de idioma de la model card.
- No se documentan capacidades de vision, audio ni modo de razonamiento explicito (etiquetas think).

## Casos de uso

- Evaluacion de investigacion en cuantizacion: sirve como referencia reproducible para medir el impacto de la retícula A_16, Block-H4 y QuadLPT frente a BF16 con metricas de perplejidad y acuerdo top-1 ya publicadas.
- Inferencia en CPU con memoria limitada: al ejecutarse con `from_pretrained` estandar y sin compilacion CUDA, permite probar Qwen2.5-1.5B en portatiles o servidores sin GPU con un checkpoint de ~1,23 GiB.
- Prototipado de pipelines de generacion de texto en ingles: adecuado para pruebas de concepto de chatbots o resumenes donde la latencia y la calidad no son criticas.
- Benchmarking de kernels de cuantizacion: los kernels PTX y AVX-512 incluidos son implementaciones de referencia que pueden usarse para validar nuevas implementaciones de decodificacion.
- Educacion y analisis de formatos de compresion: la documentacion del formato (qham11, qquot, qov_*, escalas IEEE-754) permite estudiar codificacion en retícula con codigos correctores de errores.
- Verificacion de integridad de pesos: la comprobacion de sindromes (0 errores en 81.887.232 bloques) puede integrarse en pipelines de validacion de checkpoints cuantizados.

## Benchmarks y rendimiento

| Metrica | Siliquant 4.5 bpw | Qwen2.5-1.5B BF16 |
|---|---|---|
| Perplejidad WikiText-2 | 12,782489 | 12,617995 |
| Acuerdo top-1 WikiText-2 | 91,8787 % | referencia |
| KL WikiText-2 | 0,022953 | referencia |
| Perplejidad CPython | 3,785311 | 3,739529 |
| Acuerdo top-1 CPython | 94,5939 % | referencia |
| KL CPython | 0,014898 | referencia |
| Errores de sindrome | 0 en 81.887.232 bloques | no aplica |

El autor reporta ademas una mejora del -1,41 % en perplejidad frente a Block-H2 y del -14,31 % frente a ordenacion global. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: ~1,3-1,6 GB para los pesos cuantizados en GPU; el checkpoint ocupa 1,23 GiB en disco. Con overhead de activaciones y contexto, se estima un uso practico por debajo de 2-3 GB en GPU consumer.
- GPU recomendadas: cualquier GPU CUDA con al menos 4 GB de VRAM (RTX 3050, RTX 4060, RTX 4090); tambien A100, H100 o L4 para pruebas de mayor throughput, aunque el modelo no esta pensado para produccion.
- Cabe en GPU consumer: si, en practicamente cualquier GPU moderna con 4 GB o mas; tambien en CPU.
- Opciones de despliegue: transformers con `from_pretrained` (custom_code, requiere `trust_remote_code`); los kernels PTX y AVX-512 incluidos son de referencia. No se documenta soporte en vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen2.5-1.5B-Siliquant 4.5 bpw | 1,05 B (1,31 B en capas lineales) | no disponible | safetensors siliquant, 1,23 GiB | Apache 2.0 | PPL WikiText-2 12,78 |
| Qwen/Qwen2.5-1.5B (BF16) | 1,5 B | no disponible en la informacion | safetensors BF16, ~3 GiB | Apache 2.0 | PPL WikiText-2 12,62 |
| Qwen2.5-1.5B cuantizado en GGUF (p. ej. Q4_K_M) | 1,5 B | no disponible | GGUF | Apache 2.0 | No se dispone de metricas en la informacion proporcionada |

La comparativa se limita al modelo base y a formatos GGUF genericos; no se dispone de datos de benchmarks de terceros en la informacion proporcionada.

## Limitaciones y advertencias

- El autor indica explicitamente que el modelo es para evaluacion en investigacion y no para servir en produccion.
- Solo soporta ingles segun la model card; el rendimiento en otros idiomas no esta documentado.
- Riesgo de alucinacion heredado de Qwen2.5-1.5B, agravado ligeramente por la perdida de fidelidad (91,88 % de acuerdo top-1 en WikiText-2).
- La cuantizacion introduce una degradacion medible: perplejidad WikiText-2 un 1,3 % superior a BF16.
- Requiere `custom_code` y `trust_remote_code` en transformers; los kernels PTX y AVX-512 son implementaciones de referencia, no optimizadas para produccion.
- No se documenta soporte en motores de inferencia habituales (vLLM, llama.cpp, Ollama, TGI), lo que limita su despliegue.
- La licencia Apache 2.0 se hereda del modelo base; conviene revisar los terminos de Qwen/Qwen2.5-1.5B para uso comercial.
- Los sesgos conocidos del modelo base no se reevaluan en la model card.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ahrazzle/Qwen2.5-1.5B-Siliquant-A16-BlockH4-QuadLPT-SharedNorm-4.5bpw
- Coleccion SiliQuant: https://huggingface.co/collections/ahrazzle/siliquant-stratified-lattice-quantized-llms-6b060e6988afd65942cd7768
- Repositorio GitHub: https://github.com/Moissanite-Labs/siliquant
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B
- Licencia: https://huggingface.co/Qwen/Qwen2.5-1.5B/blob/main/LICENSE
- Perfil del autor: https://huggingface.co/ahrazzle
