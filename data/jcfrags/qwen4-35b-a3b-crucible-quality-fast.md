# JCFrags/Qwen4-35B-A3B-Crucible-Quality-Fast

## Resumen

Qwen4-35B-A3B-Crucible-Quality-Fast es una cuantizacion EXL3 del modelo Qwen4-35B-A3B, desarrollada por JCFrags mediante ExLlamaV3 v1.7.0. Se trata de un empaquetado de pesos orientado a inferencia local de agentes de codigo y uso de herramientas sobre hardware AMD Strix Halo con 128 GB de memoria unificada, servido a traves del motor Crucible. El objetivo declarado es maximizar la velocidad de decodificacion en esa plataforma manteniendo la fidelidad al modelo original BF16.

La cuantizacion promedia 5,07 bits por peso y emplea una asignacion de precision no uniforme: 5 bits para expertos enrutados, 6 bits para la atencion Gated DeltaNet, 8 bits para la atencion dispersa y los expertos compartidos, y embeddings de tokens en su precision original. El paquete ocupa 45,67 GB en disco, de los cuales 24,87 GB son pesos y 20,80 GB corresponden a una tabla de busqueda n-gram oficial incluida.

El modelo base es un MoE de Qwen con 35B de parametros nominales y 3B activos, aunque el repositorio safetensors declara 12.385.951.360 parametros reales. Soporta 262.144 tokens de contexto por defecto, ampliable a 1.048.576, incluye torre de vision en 8 bits y un cabezal de borrador (MTP) recalibrado con los pesos publicados por Qwen el 7 de diciembre de 2026. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer con atencion hibrida (Gated DeltaNet y atencion dispersa), cuantizada en EXL3 |
| Parametros totales | 12.385.951.360 (segun safetensors); el nombre comercial indica 35B-A3B |
| Parametros activos | 3B (segun denominacion del modelo base) |
| Longitud de contexto | 262.144 tokens por defecto; hasta 1.048.576 con `--ctx 1048576 --streams 1` |
| Tipos de cuantizacion | EXL3 a 5,07 bits por peso de media (5 bits expertos enrutados, 6 bits atencion Gated DeltaNet, 8 bits atencion dispersa y expertos compartidos, embeddings originales, torre de vision 8 bits) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (EXL3, requiere ExLlamaV3 / Crucible) |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos con atencion hibrida: combina capas de atencion Gated DeltaNet con capas de atencion dispersa, lo que reduce el coste de atencion en contextos largos. Esta version no reentrena el modelo, sino que cuantiza los pesos originales con ExLlamaV3 v1.7.0 aplicando un esquema de precision variable por tipo de tensor, reservando mas bits para las partes mas sensibles (atencion dispersa, expertos compartidos y embeddings) y menos para los expertos enrutados.

El trabajo de calidad se concentro en el ajuste de pesos y la calibracion: se calibro sobre sesiones largas de agentes de codigo y se ajusto cada experto con sus propios tokens. Incluye un cabezal de borrador (MTP) construido a partir de los pesos retrainados publicados por Qwen el 7 de diciembre de 2026, con las mismas anchuras y calibracion; segun el autor, el borrador no altera la salida porque el modelo principal verifica cada token propuesto. La decodificacion especulativa con este cabezal es la principal palanca de rendimiento del paquete.

## Capacidades

- Generacion de texto y razonamiento en modo thinking, con texto de llamadas a herramientas muestreado en la evaluacion de calidad.
- Generacion de codigo y soporte de agentes multi-paso, con calibracion especifica sobre sesiones reales de agentes de codigo.
- Tool calling y function calling, servido mediante API compatible con OpenAI en `http://127.0.0.1:8790/v1`.
- Entrada de imagenes mediante torre de vision en 8 bits, activada con el flag `--vision`.
- Contexto largo: 262.144 tokens por defecto y hasta 1.048.576 con un solo stream.
- Decodificacion especulativa con cabezal MTP integrado.
- Capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Agentes de codigo en local: el modelo esta calibrado sobre sesiones reales de agentes de codigo y mantiene un throughput mediano de 99,9 tokens/s en una sesion de 46 minutos, lo que lo hace adecuado para asistentes de programacion que iteran sobre repositorios durante horas.
- Servidor de inferencia personal en Strix Halo: con 128 GB de memoria unificada y el motor Crucible se puede servir un modelo de contexto largo con vision sin GPU dedicada, usando `CRUCIBLE_PLE_HOST=1` para alojar la tabla de busqueda de 20,80 GB en memoria de host.
- Automatizacion con tool calling: la API compatible con OpenAI permite integrarlo en pipelines existentes que ya hablan el protocolo de chat completions con herramientas.
- Analisis de documentos extensos: con 262.144 tokens por defecto (y hasta 1M) puede procesar bases de codigo, expedientes o documentacion tecnica completa en una sola pasada.
- Procesamiento de imagenes en flujos de trabajo: la torre de vision en 8 bits permite incorporar capturas, diagramas o documentos escaneados junto con texto en la misma conversacion.
- Prototipado e investigacion de cuantizacion: el repositorio publica tablas de KL y acuerdos top-1 frente al BF16 original, lo que sirve como referencia para estudiar el impacto de esquemas de precision variable en MoE.
- Despliegue con presupuesto de memoria ajustado: la opcion de mover la tabla n-gram a host libera VRAM y permite ejecutar el modelo en configuraciones con menos memoria de GPU.

## Benchmarks y rendimiento

Calidad frente al modelo BF16 original (KL mas bajo es mejor; acuerdo top-1 mas alto es mejor):

| Metrica | Este release | ProCreations 5.05 | turboderp 6.08 | Unsloth UD-Q4_K_XL |
|---|---:|---:|---:|---:|
| KL, texto corto (128 documentos) | 0,0607 | 0,0626 | — | 0,0808 |
| KL, contexto largo (24 documentos) | 0,0465 | 0,0483 | — | 0,0590 |
| KL, thinking y tool-call muestreados (43 muestras) | 0,0808 | 0,0782 | — | 0,0877 |
| KL, 42 documentos publicos a 32K | 0,0348 | 0,0338 | 0,0309 | — |
| Acuerdo top-1, mismos 42 documentos | 93,86% | 93,88% | 94,04% | — |
| KL, texto de agente (73 ventanas) | 0,0145 | 0,0148 | 0,0139 | — |
| Peor 1% KL, texto de agente | 0,399 | 0,389 | 0,417 | — |

Velocidad (tokens por segundo):

| Metrica | Este release | ProCreations 5.05 | turboderp 6.08 | Unsloth UD-Q4_K_XL |
|---|---:|---:|---:|---:|
| Decode, sin drafting, prompt 4K | 62,5 | 56,1 | 55,7 | 58,1 |
| Decode, sin drafting, prompt 32K | 61,4 | 55,2 | 54,7 | 57,8 |
| Decode, con drafting, prompt 4K | 147,0 | 102,2 | 101,1 | 110,1 |
| Decode, con drafting, prompt 32K | 85,6 | 76,7 | 78,5 | 81,0 |

El autor reporta ademas una mejora del 30% en decode con el nuevo cabezal de borrador sobre el prompt de 4K, del 17,7% en prompts de 74K tokens y del 13,1% en tres peticiones reales de agentes de codigo, respecto al cabezal anterior. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- Memoria: el paquete ocupa 45,67 GB en disco; en GPU se cargan 24,87 GB de pesos mas la tabla n-gram de 20,80 GB, salvo que se active `CRUCIBLE_PLE_HOST=1` para mantener la tabla en memoria de host.
- Plataforma objetivo: AMD Strix Halo con 128 GB de memoria unificada, segun el autor.
- GPU dedicadas: no se documentan requisitos ni pruebas en A100, H100 o RTX 4090; el formato EXL3 y el motor Crucible estan orientados a la plataforma Strix Halo.
- Opciones de despliegue: ExLlamaV3 v1.7.0 a traves de Crucible v0.42.13 (`python3 -m server ./qwen4-exl3`), con API compatible con OpenAI. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Throughput medido: 147,0 tokens/s con drafting a 4K de contexto, 85,6 tokens/s a 32K, 62,5 y 61,4 tokens/s sin drafting respectivamente; prefill de 3.500 tokens/s a 4K (dato truncado en la informacion disponible).
- Contexto maximo: 1.048.576 tokens con un solo stream mediante `--ctx 1048576 --streams 1`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Bits por peso | Licencia | Formato |
|---|---|---|---|---|---|
| Este release | 12,39B reales (nominal 35B-A3B) | 262.144 (hasta 1.048.576) | 5,07 | Apache 2.0 | safetensors EXL3 |
| ProCreations 5.05 | mismo base | no disponible | 5,05 | no disponible | EXL3 |
| turboderp 6.08 | mismo base | no disponible | 6,08 | no disponible | EXL3 |
| Unsloth UD-Q4_K_XL | mismo base | no disponible | Q4_K_XL | no disponible | GGUF |

Frente a ProCreations 5.05, este release es ligeramente peor en las filas de thinking y tool-call y en las 42 documentos a 32K, pero mejor en texto corto, contexto largo y texto de agente; en velocidad con drafting es claramente superior (147,0 frente a 102,2 tokens/s a 4K). Frente a turboderp 6.08, el paquete de mayor precision es mas fiel al BF16 en las filas comparadas, a costa de menor velocidad. Frente a Unsloth UD-Q4_K_XL, ambos EXL3 obtienen mejor KL en los tres conjuntos retenidos, aunque la comparacion con el pack GGUF se realizo con un motor distinto.

## Limitaciones y advertencias

- Solo funciona con ExLlamaV3 y el motor Crucible; no es compatible con vLLM, llama.cpp, Ollama ni TGI.
- El rendimiento medido corresponde a una maquina concreta (Strix Halo de 128 GB); no hay datos de latencia o throughput en GPU dedicadas.
- La cuantizacion a 5,07 bits introduce divergencia respecto al BF16 original: KL de 0,0607 en texto corto y 0,0808 en thinking y tool-calls, con un peor 1% de KL de 0,399 en texto de agente.
- El repositorio tiene 46 descargas y 0 likes, con fecha de creacion de diciembre de 2026; es un empaquetado reciente y con poca validacion externa.
- La tabla de busqueda n-gram ocupa 20,80 GB adicionales; sin `CRUCIBLE_PLE_HOST=1` se carga en GPU y reduce el presupuesto disponible.
- No se documentan sesgos conocidos, composicion del dataset de entrenamiento ni idiomas soportados.
- Riesgo de alucinacion inherente al modelo base; no se han publicado evaluaciones de fiabilidad en la informacion disponible.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen4-35B-A3B.
- El autor advierte que las comparaciones con Unsloth UD-Q4_K_XL se hicieron con un motor distinto, por lo que no son estrictamente equivalentes.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/JCFrags/Qwen4-35B-A3B-Crucible-Quality-Fast
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Motor Crucible: https://github.com/jaedync/crucible-strix-halo
- Guia Qwen4 de Crucible v0.42.13: https://github.com/jaedync/crucible-strix-halo/blob/v0.42.13/docs/QWEN4.md
- Cuantizacion ProCreations 5.05: https://huggingface.co/ProCreations/Qwen4-35B-A3B-EXL3-5.05bpw
- Cuantizacion turboderp 6.08: https://huggingface.co/turboderp/Qwen4-35B-A3B-exl3
- Cuantizacion Unsloth UD-Q4_K_XL: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Revision anterior del repositorio: `1360187386a296598af5a43e17d9443de029f7df`
