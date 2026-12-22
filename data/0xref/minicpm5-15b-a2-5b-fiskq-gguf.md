# 0xref/MiniCPM5-15B-A2.5B-FiskQ-GGUF

## Resumen

MiniCPM5-15B-A2.5B-FiskQ-GGUF es una cuantizacion GGUF en formato Q4_K del modelo openbmb/MiniCPM5-15B-A2.5B, un transformer de arquitectura MoE (mixture of experts) con 15.000 millones de parametros totales y 2.500 millones activos por token. La cuantizacion la publica el usuario 0xref mediante su herramienta FiskQ, que genera ficheros GGUF 100 % compatibles con llama.cpp sin forks personalizados.

El objetivo de esta publicacion es ofrecer una version de 9,12 GB que cabe en GPUs de 12 GB de VRAM (RTX 3080 Ti, RTX 4070, RTX 5070 o Mac de 16 GB) manteniendo una calidad cercana al BF16 original: KL media de 0,02218 y 96,67 % en AIME 2025 frente al 97,3 % reportado para el modelo en BF16. El autor reporta 177 tok/s en una RTX 3080 Ti.

Es relevante ahora porque permite ejecutar un MoE de 15B en hardware de consumo con perdida de calidad muy baja, y porque el modelo base esta orientado a razonamiento y generacion de texto conversacional con soporte de tool calling. La licencia del modelo base y de esta cuantizacion es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mixture of experts) |
| Parametros totales | 15.002.556.640 (15B) |
| Parametros activos | 2.5B |
| Longitud de contexto | no disponible (el ejemplo de llama-server usa -c 32768, no confirmado como maximo oficial) |
| Tipos de cuantizacion | Q4_K (K-quant puro de llama.cpp); unica variante publicada en este repo |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo base es un transformer con arquitectura de mezcla de expertos: 15B parametros totales con 2,5B activos por token, lo que reduce el coste computacional de inferencia respecto a un denso de 15B. No se dispone en la informacion proporcionada de detalles sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplico RLHF, DPO u otras tecnicas de alineamiento.

La cuantizacion FiskQ aplica K-quant puro sobre el modelo BF16 de 30,03 GB y produce un fichero de 9,12 GB (Q4_K). El autor reporta metricas de divergencia KL por dominio frente al BF16: 0,02103 en FineWeb, 0,02350 en WT2 OOD, 0,02809 en Code+Math y 0,01609 en LongCtx, con una media de 0,02218. La herramienta FiskQ es de codigo abierto y genera GGUF estandar de llama.cpp, sin necesidad de forks.

## Capacidades

- Generacion de texto conversacional y razonamiento (el autor etiqueta el modelo como "reasoning").
- Razonamiento matematico avanzado: 29/30 (96,67 %) en AIME 2025 con la cuantizacion Q4_K.
- Generacion de codigo y resolucion de problemas de matematicas (dominio Code+Math evaluado en la tabla de KL).
- Soporte de tool calling / function calling: el ejemplo de llama-server usa `--jinja`, lo que habilita plantillas de chat con herramientas.
- Capacidades de agente y razonamiento multi-paso: no confirmadas explicitamente en la informacion disponible.
- Capacidades multilingues: no disponibles.
- Capacidades especiales (modo thinking, vision, audio): no disponibles en la informacion proporcionada.

## Casos de uso

- Atencion al cliente automatizada: el modelo gestiona conversaciones multi-turno y, segun el ejemplo de llama-server con `-c 32768`, puede operar con ventanas de hasta 32K tokens, adecuadas para historiales largos e integracion de base de conocimiento.
- Asistente de programacion en local: con tool calling habilitado via `--jinja`, puede integrarse en editores o pipelines de CI/CD para revision de codigo, generacion de tests y correccion de errores en maquinas con 12 GB de VRAM.
- Resolucion de problemas matematicos y razonamiento: su rendimiento de 96,67 % en AIME 2025 lo hace apto para tutoria matematica, generacion de problemas y verificacion de soluciones en entornos educativos.
- Despliegue en estaciones de trabajo de consumo: al caber en 12 GB de VRAM, permite servir un MoE de 15B en RTX 4070/5070 o Mac de 16 GB para prototipado y desarrollo sin depender de la nube.
- Procesamiento de documentos largos: la evaluacion LongCtx (KL 0,01609) sugiere degradacion baja en contextos largos, util para resumen y extraccion de informacion sobre documentos extensos.
- Generacion de codigo en produccion: el modelo base puede integrarse en pipelines de generacion de codigo y documentacion tecnica; la cuantizacion Q4_K reduce el coste de despliegue manteniendo calidad cercana al BF16.
- Chatbot conversacional embebido: el pipeline es text-generation con etiqueta conversational, apto para asistentes integrados en aplicaciones con requisitos de privacidad y ejecucion local.

## Benchmarks y rendimiento

| Modelo | Tamano | FineWeb KL | WT2 OOD KL | Code+Math KL | LongCtx KL | Mean KL | AIME 2025 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Base BF16 (reportado) | 30,03 GB | 0,00000 | 0,00000 | 0,00000 | 0,00000 | 0,00000 | 97,3 % |
| FiskQ Q4_K | 9,12 GB | 0,02103 | 0,02350 | 0,02809 | 0,01609 | 0,02218 | 96,67 % (29/30) |

El autor reporta ademas 177 tok/s en una RTX 3080 Ti con el fichero Q4_K. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 12 GB para el fichero Q4_K de 9,12 GB con overhead de contexto y KV cache; el autor indica que cabe en 12 GB de VRAM.
- GPUs recomendadas: RTX 3080 Ti, RTX 4070, RTX 5070; tambien Mac de 16 GB de memoria unificada.
- Cabe en GPU de consumo: si, en tarjetas de 12 GB o superiores con la cuantizacion Q4_K.
- Opciones de despliegue: llama.cpp (llama-server con `-ngl 99 -fa on -c 32768 --jinja`); al ser GGUF estandar, es compatible con el ecosistema llama.cpp (Ollama, LM Studio y otros frontends basados en GGUF). No se mencionan vLLM ni TGI para este formato.
- Latencia y throughput: 177 tok/s reportados en RTX 3080 Ti con Q4_K.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MiniCPM5-15B-A2.5B (BF16) | 15B totales / 2,5B activos | no disponible | 97,3 % AIME 2025 | Apache 2.0 | Hugging Face (openbmb) |
| MiniCPM5-15B-A2.5B FiskQ Q4_K | 15B totales / 2,5B activos | no disponible | 96,67 % AIME 2025, KL media 0,02218 | Apache 2.0 | Hugging Face (0xref) |
| Alternativas de misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone en la informacion proporcionada de datos de otros modelos comparables de la misma categoria (MoE de ~15B con ~2,5B activos) para realizar una comparativa cuantitativa adicional.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: no evaluado en la informacion disponible; como todo modelo de lenguaje, puede generar contenido incorrecto, especialmente en dominios fuera de los evaluados.
- Limitaciones de contexto o idioma: los idiomas soportados no estan documentados; el contexto maximo no esta confirmado (el ejemplo usa 32K tokens).
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion y aviso de cambios; revisar las obligaciones de la licencia antes de redistribuir la cuantizacion.
- Caveats para produccion: la cuantizacion Q4_K introduce una divergencia KL media de 0,02218 frente al BF16; para tareas sensibles a precision puede ser preferible el modelo base. El repositorio solo contiene una variante (Q4_K), sin opciones de mayor o menor precision. La model card no documenta el proceso de cuantizacion en detalle ni incluye evaluaciones de seguridad.

## Enlaces

- Repositorio Hugging Face de la cuantizacion: https://huggingface.co/0xref/MiniCPM5-15B-A2.5B-FiskQ-GGUF
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B
- Codigo de FiskQ: https://github.com/daboisadasd/fiskq
- Referencia ISTA-DASLab: https://huggingface.co/ISTA-DASLab
