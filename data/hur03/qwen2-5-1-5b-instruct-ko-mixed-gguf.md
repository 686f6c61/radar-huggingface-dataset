# hur03/qwen2.5-1.5b-instruct-ko-mixed-gguf

## Resumen

`hur03/qwen2.5-1.5b-instruct-ko-mixed-gguf` es una coleccion de seis archivos GGUF derivados de Qwen2.5-1.5B-Instruct, el modelo instructivo de 1.540 millones de parametros de Alibaba Qwen. El autor, hur03, no reentrena ni modifica los pesos en precision completa: parte del modelo original y aplica cuantizacion mixta con el objetivo de reducir el coste de memoria en inferencia movil sin degradar en exceso la calidad en coreano.

La innovacion del repositorio no esta en el modelo base, sino en la estrategia de proteccion selectiva de tensores. Todos los candidatos usan Q4_0 como cuantizacion de partida (con una imatrix especifica para coreano) y mantienen en F16 un subconjunto de tensores considerados sensibles: la salida de atencion de la capa 0, determinadas capas FFN y ciertas proyecciones K y V. El candidato C7 aplica la misma proteccion pero mantiene esos tensores en Q8_0.

El resultado son archivos de entre 894 MiB (base Q4_0 sin proteccion) y 1068 MiB (C6_max), frente a los 2950 MiB de la referencia F16, con perdidas de perplejidad en coreano que bajan del 9,01 % del baseline al 7,33 % del candidato mas agresivo. Es material experimental orientado a evaluacion en telefono, no una release de produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5), derivado cuantizado del modelo base |
| Parametros totales | 1.543.714.304 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del modelo base Qwen2.5-1.5B-Instruct) |
| Tipos de cuantizacion | Q4_0 base con tensores selectivos en F16 (C3, C4, C5, C6) o Q8_0 (C7); imatrix en coreano |
| Idiomas soportados | no disponible oficialmente; el trabajo de cuantizacion se optimiza explicitamente para coreano, con evaluacion secundaria en ingles |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (multiples variantes en el mismo repo) |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen2.5-1.5B-Instruct, un transformer decoder-only con atencion causal estandar, normalizacion RMSNorm, activacion SwiGLU y sesgo en las proyecciones QKV. El autor no aporta detalles de entrenamiento del base; toda la contribucion del repo es post-entrenamiento de cuantizacion.

El procedimiento aplicado es cuantizacion mixta por capas sobre una base Q4_0 generada con una imatrix calibrada en coreano. Cada candidato define un conjunto distinto de tensores "protegidos" que se mantienen en mayor precision: C6_max protege la salida de atencion de la capa 0, las capas FFN 1, 26 y 27, las proyecciones V de las capas 23 y 18 y la proyeccion K de la capa 20; C5 y C7 reducen la proteccion FFN a las capas 1 y 27 (C7 ademas sube esos tensores a Q8_0); C3 concentra la proteccion FFN en las capas tardias 26 y 27; C4 solo protege la capa 0 y las FFN 1 y 27. No hay RLHF, DPO ni ajuste fino adicional en este repositorio.

## Capacidades

- Generacion de texto conversacional en el formato instruct de Qwen2.5 (heredado del base).
- Razonamiento basico y respuesta a instrucciones de complejidad media, limitado por el tamano de 1.5B.
- Generacion de codigo y matematicas sencillas, con la calidad propia de un modelo de 1.5B.
- Soporte de tool calling y function calling heredado de Qwen2.5-Instruct (no verificado en estas variantes cuantizadas).
- Capacidad multilingue del base, con enfasis practico en coreano e ingles segun la evaluacion del autor.
- No incluye vision, audio ni modo thinking explicito.

## Casos de uso

- Evaluacion en dispositivo movil: los archivos de 894-1068 MiB permiten probar inferencia local en telefonos de gama media con llama.cpp, midiendo perplejidad y RSS real frente a las cifras de referencia en Mac del autor.
- Asistente conversacional offline en coreano: el uso de imatrix coreana y la proteccion de capas sensibles reduce la perdida de perplejidad en coreano al 7,33-7,80 %, adecuado para chatbots embebidos sin conexion.
- Prototipado rapido de pipelines RAG: el formato GGUF y la compatibilidad con endpoints permiten montar un servidor de inferencia ligero (llama.cpp server, Ollama) para validar recuperacion y generacion antes de escalar a modelos mayores.
- Clasificacion y extraccion de informacion en lote: con 1.5B parametros y ~1 GB de pesos, se pueden procesar grandes volumenes de texto en CPU con coste energetico bajo.
- Traduccion y resumen coreano-ingles: el modelo base maneja ambos idiomas y la cuantizacion preserva mejor el coreano que el baseline Q4_0.
- Educacion y demos: el tamano reducido permite distribuir el modelo en entornos con hardware limitado para talleres o pruebas de concepto de IA local.
- Benchmarking de tecnicas de cuantizacion mixta: los seis candidatos sirven como conjunto de referencia para comparar estrategias de proteccion de tensores en modelos pequenos.

## Benchmarks y rendimiento

Datos publicados por el autor. La perdida de PPL es el incremento porcentual medio respecto a la referencia F16 en tres grupos de test en coreano o ingles. KoBEST en porcentaje de acierto. Velocidad y RSS medidos en CPU de Mac de referencia.

| Candidato | Tamano (MiB) | Perdida PPL coreano | Perdida PPL ingles | BoolQ | COPA | Decodificacion Mac (tok/s) | RSS pico Mac (MiB) |
|---|---:|---:|---:|---:|---:|---:|---:|
| F16 (referencia, no subido) | 2950,4 | 0,00 % | 0,00 % | 67,24 % | 58,50 % | 37,5 | 3181 |
| base | 894,1 | 9,01 % | 7,08 % | 66,38 % | 58,10 % | 75,5 | 1125 |
| C6_max | 1067,9 | 7,33 % | 6,32 % | 67,24 % | 57,90 % | 66,9 | 1298 |
| C5_core3_small | 1011,3 | 7,54 % | 6,46 % | 66,95 % | 58,20 % | 65,7 | 1242 |
| C7_core3_small_q8 | 934,3 | 7,53 % | 6,47 % | 67,17 % | 58,20 % | 66,1 | 1165 |
| C3_core_late | 1012,2 | 7,69 % | 5,95 % | 67,38 % | 58,40 % | 67,8 | 1243 |
| C4_core3 | 1009,7 | 7,80 % | 6,70 % | 67,31 % | 58,10 % | 68,2 | 1240 |

No se han publicado resultados de MMLU, HumanEval ni GSM8K en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: entre 1,0 y 1,3 GB segun candidato (RSS pico medido de 1125 a 1298 MiB en Mac CPU); en GPU el consumo es similar mas el overhead del runtime.
- GPU recomendadas: cualquier GPU consumer con 4 GB o mas de VRAM es suficiente; RTX 3060, RTX 4060, RTX 4090 y superiores sin problema. En A100/H100 el modelo esta infrautilizado pero funciona.
- Cabe en GPU consumer: si, en practicamente todas las GPU dedicadas de los ultimos ocho anos, y en iGPU con memoria unificada suficiente.
- Opciones de despliegue: llama.cpp (formato nativo GGUF), Ollama, LM Studio, servidores compatibles con endpoints segun el tag `endpoints_compatible`; vLLM y TGI no soportan GGUF de forma nativa sin conversion.
- Latencia y throughput: 65,7-75,5 tok/s de decodificacion en CPU de Mac de referencia; en GPU el throughput sera sustancialmente mayor, aunque el autor no publica cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| hur03/qwen2.5-1.5b-instruct-ko-mixed-gguf | 1,54B | no disponible | apache-2.0 | GGUF, 6 variantes | Cuantizacion mixta optimizada para coreano |
| Qwen/Qwen2.5-1.5B-Instruct | 1,54B | 32.768 tokens (segun model card oficial de Qwen) | apache-2.0 | safetensors, GGUF oficiales | Modelo base de referencia |
| Qwen/Qwen2.5-1.5B-Instruct-GGUF (oficial) | 1,54B | 32.768 tokens | apache-2.0 | GGUF Q2-Q8 | Cuantizacion estandar sin imatrix coreana |
| google/gemma-2-2b-it | 2,6B | 8.192 tokens | Gemma license | safetensors, GGUF comunitarios | Alternativa de tamano similar, licencia mas restrictiva |

La ventaja de este repo frente al GGUF oficial de Qwen es la imatrix coreana y la proteccion selectiva de tensores, que reduce la perdida de perplejidad en coreano en 1,2-1,7 puntos porcentuales respecto al Q4_0 plano a cambio de un 4-19 % mas de tamano.

## Limitaciones y advertencias

- Repositorio experimental: el propio autor indica que son derivados de cuantizacion para evaluacion en telefono y recomienda validar rendimiento y memoria en el dispositivo objetivo.
- Perdida de calidad medible: incluso el mejor candidato pierde un 7,33 % de perplejidad en coreano y un 5,95 % en ingles respecto a F16; no es apto para tareas que exijan fidelidad alta al modelo original.
- Sin datos de contexto, idiomas ni pipeline declarados en la model card; la informacion sobre el base debe consultarse en el repositorio de Qwen.
- Riesgo de alucinacion propio de un modelo de 1.5B, agravado por la cuantizacion Q4_0 en las capas no protegidas.
- La evaluacion se limita a perplejidad, BoolQ y COPA; no hay datos de generacion abierta, codigo ni matematicas.
- Cero descargas y cero likes en el momento de la consulta: no hay validacion de la comunidad.
- Licencia apache-2.0 permisiva para uso comercial, pero el autor no ofrece garantias sobre el comportamiento de las variantes cuantizadas en produccion.
- El tag `endpoints_compatible` sugiere compatibilidad con endpoints, pero no se documenta que runtime concreto se ha probado.

## Enlaces

- Hugging Face: https://huggingface.co/hur03/qwen2.5-1.5b-instruct-ko-mixed-gguf
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- GGUF oficial de Qwen2.5-1.5B-Instruct: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct-GGUF
- Repositorio de llama.cpp: https://github.com/ggml-org/llama.cpp
- No se han encontrado papers, blogs ni demos adicionales en la informacion disponible.
