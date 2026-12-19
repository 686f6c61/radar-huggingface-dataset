# Avifenesh/Muse-Glimmer-1.5-30B-INT4-MLX

## Resumen

Muse Glimmer 1.5 30B INT4 en formato MLX es una conversion de los pesos INT4 entrenados por Meta (repo `meta-models/Muse-Glimmer-1.5-30B-INT4`, revision `a40eef96`) al layout de MLX, realizada por el usuario Avifenesh. El modelo original es multimodal de tipo image-text-to-text, con 30B de parametros nominales y cuantizacion INT4 obtenida mediante quantization-aware-training, de modo que los codigos de 4 bits no son un redondeo posterior de los pesos BF16 sino el resultado del entrenamiento. Esta version conserva esos codigos byte a byte y solo reempaqueta escalas y sesgos para que encajen en los grupos de 32, 64 o 128 que exige MLX.

La relevancia practica es que permite ejecutar en Apple Silicon (via MLX) un modelo de 30B en 4 bits con un peso total de 4,64 bits por parametro y unos 16 GB en disco, sin degradar la calidad respecto a los pesos INT4 originales de Meta (KL frente a BF16 de 0,0561 frente a 0,0559 del original). Incluye tambien la torre de vision cuantizada (modulos INT4 e INT8) importada del mismo modo, y soporta decodificacion especulativa con un drafter DFlash-2 que casi duplica el throughput de generacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo multimodal image-text-to-text; torre de vision con modulos INT4 e INT8) |
| Parametros totales | 30B (segun el nombre del modelo; recuento no verificado) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (se ha probado un prompt de 116.180 tokens) |
| Tipos de cuantizacion | INT4 con quantization-aware-training; pesos a 4,64 bits por parametro; KV cache opcional en 8 bits |
| Idiomas soportados | no disponibles (la evaluacion de calidad cubre 8 idiomas) |
| Licencia | apache-2.0 (licencia y politica de uso de Meta, sin cambios) |
| Formato de pesos | safetensors en layout MLX (libreria `mlx`) |
| Tamano en disco | aproximadamente 16 GB (repo de 17,4 GB) |
| Modelo base | meta-models/Muse-Glimmer-1.5-30B-INT4 (revision a40eef96) |
| Pipeline | image-text-to-text |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna (tipo de transformer, configuracion de capas, datos de entrenamiento, numero de tokens ni si hubo RLHF o DPO). Lo que si se documenta es el proceso de cuantizacion: Meta entreno el modelo directamente para operar a 4 bits (quantization-aware-training) y publico esos pesos; este repositorio no vuelve a redondear nada. Meta almacena una escala y un offset por cada 256 pesos, mientras que MLX trabaja con grupos de 32, 64 o 128, por lo que el importador repite cada escala y sesgo sobre grupos de 64. Las escalas y sesgos se guardan en BF16 y se reajustan por grupo, con un error frente a los pesos decodificados de Meta de 0,014 de un paso de cuantizacion en RMS.

La torre de vision tambien procede de la version cuantizada de Meta, con modulos INT4 e INT8 importados del mismo modo. La importacion se realizo con la herramienta `myron quant import-glimmer` (repositorio `avifenesh/myron`), que relee origen y salida tras escribir y falla si algun codigo difiere; el recibo con los hashes de origen esta en `myron-import.json`. Como innovacion de inferencia, el modelo admite decodificacion especulativa con un drafter DFlash-2 publicado por el mismo autor, con salida greedy identica a la inferencia sin drafter.

## Capacidades

- Generacion de texto conversacional multi-turno (pipeline `image-text-to-text`, tag `conversational`).
- Comprension de imagenes: lectura de texto en imagenes, posiciones, colores y manejo de imagenes anchas y altas (verificado en tarjetas de layout).
- Generacion de codigo y prosa (la evaluacion de calidad se hizo sobre posiciones de prosa, codigo y llamadas a herramientas).
- Soporte de tool calls / function calling (incluido en el conjunto de evaluacion de calidad).
- Capacidades multilingues: la evaluacion cubre 8 idiomas.
- Decodificacion especulativa con drafter DFlash-2 (hasta 34,5 tok/s frente a 16,4 tok/s sin el).
- KV cache en 8 bits para reducir a la mitad la memoria de cache.
- Procesamiento de video: no verificado segun la model card.

## Casos de uso

- Asistente multimodal local en Mac Apple Silicon: el modelo cabe en unos 16 GB de disco y se ejecuta con oMLX 0.8.7 o superior; es adecuado para prototipos y uso personal en equipos con 64 GB de memoria unificada (configuracion medida: M5 Pro, 64 GB).
- Lectura y extraccion de informacion de imagenes de documentos: la torre de vision cuantizada permite leer texto, posiciones y colores en tarjetas de layout, util para digitalizar formularios, etiquetas o capturas.
- Generacion de codigo asistida con tool calling: el modelo ha sido evaluado en posiciones de codigo y llamadas a herramientas, y puede integrarse en flujos de edicion de codigo con funciones externas.
- Atencion al cliente multilingue: con soporte de 8 idiomas en la evaluacion y capacidad conversacional, sirve para dialogos multi-turno en varios idiomas; la ventana de contexto exacta no esta publicada, aunque se ha probado con prompts de 116.180 tokens.
- Procesamiento de prompts muy largos en local: con KV cache de 8 bits el modelo procesa un prompt de 116.180 tokens a 332 tok/s de prefill y 14,9 tok/s de decode, adecuado para resumir o consultar documentos extensos.
- Inferencia de baja latencia con decodificacion especulativa: usando el drafter DFlash-2 se alcanzan hasta 34,5 tok/s de decode sin cambiar la salida greedy, util para aplicaciones interactivas en tiempo real.
- Despliegue en pipelines de investigacion sobre cuantizacion: al conservar los codigos INT4 entrenados por Meta con error minimo frente al original, sirve como referencia reproducible para estudios de QAT y comparativas de layouts.

## Benchmarks y rendimiento

Calidad medida sobre 32.704 posiciones reservadas (prosa, codigo, 8 idiomas, tool calls) frente a la version BF16:

| Version | KL a BF16 | Mismo token top-1 | Perplejidad |
|---|---|---|---|
| BF16 | 0 | 100% | 3,999 |
| INT4 de Meta tal como se entreno | 0,0559 | 92,30% | 4,137 |
| Este repositorio (MLX) | 0,0561 | 92,22% | 4,138 |
| BF16 redondeado a 4 bits sin entrenamiento | 0,0529 | 92,38% | 4,156 |

Rendimiento medido en M5 Pro, 64 GB, oMLX 0.8.7, MLX 0.32.5:

| Escenario | Prefill | Decode |
|---|---|---|
| Generacion estandar | no disponible | 16,4 tok/s |
| Con drafter DFlash-2 | no disponible | hasta 34,5 tok/s |
| Prompt de 116.180 tokens | 339 tok/s | 13,2 tok/s |
| Prompt de 116.180 tokens con KV en 8 bits | 332 tok/s | 14,9 tok/s |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria: aproximadamente 16 GB en disco para los pesos (4,64 bits por parametro); la memoria de inferencia depende ademas de la KV cache, que se reduce a la mitad con KV en 8 bits.
- Hardware recomendado: Apple Silicon con MLX; la medicion publicada usa un M5 Pro con 64 GB de memoria unificada. No se documenta soporte para GPU NVIDIA ni AMD.
- GPU de consumo: no hay datos de ejecucion en RTX 4090 u otras GPU consumer; el formato MLX esta orientado a Apple Silicon.
- Opciones de despliegue: oMLX 0.8.7 o superior (unica via documentada); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 16,4 tok/s de decode sin drafter y hasta 34,5 tok/s con el drafter DFlash-2; prefill de 339 tok/s en un prompt de 116.180 tokens.
- Parametros de muestreo recomendados: temperature 1.0, top_p 0.95, top_k 64.

## Comparativa con modelos similares

| Modelo | Parametros | Cuantizacion | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| Este repo (Muse-Glimmer-1.5-30B-INT4-MLX) | 30B | INT4 QAT, 4,64 bits/peso | no disponible | apache-2.0 | safetensors MLX |
| meta-models/Muse-Glimmer-1.5-30B-INT4 | 30B | INT4 QAT | no disponible | apache-2.0 | no disponible |
| Muse-Glimmer-1.5-30B BF16 (referencia de calidad) | 30B | BF16 | no disponible | apache-2.0 | no disponible |
| Muse-Glimmer-1.5-30B-INT4-assistant-MLX (drafter DFlash-2) | no disponible | INT4 | no disponible | no disponible | safetensors MLX |

No se dispone de datos de otros modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Solo funciona con MLX en Apple Silicon; no hay soporte documentado para CUDA, ROCm ni otros backends.
- Requiere oMLX 0.8.7 o superior; no se documentan alternativas de despliegue.
- La longitud de contexto maxima no esta publicada; el unico dato es una prueba con 116.180 tokens.
- El procesamiento de video no esta verificado; solo se comprobo entrada de imagen en tarjetas de layout.
- Los parametros totales (30B) provienen del nombre del modelo y el recuento no esta verificado; no se infiere tamano de pesos ni VRAM a partir de el.
- Riesgo de alucinacion y sesgos: no se documentan en la model card; al ser una conversion de pesos de Meta, hereda los sesgos y limitaciones del modelo original.
- Licencia Apache 2.0, pero la model card indica que la licencia y la politica de uso son las de Meta sin cambios (`LICENSE`, `USAGE_POLICY.md`); conviene revisar `USAGE_POLICY.md` antes de uso comercial.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta, lo que indica validacion comunitaria muy limitada.
- La calidad se evaluo en 32.704 posiciones; la perplejidad de este repo (4,138) es ligeramente superior a la del INT4 original de Meta (4,137) y al BF16 redondeado sin entrenamiento (4,156), una diferencia pequena pero real.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Avifenesh/Muse-Glimmer-1.5-30B-INT4-MLX
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-INT4 (revision `a40eef96`)
- Drafter DFlash-2: https://huggingface.co/Avifenesh/Muse-Glimmer-1.5-30B-INT4-assistant-MLX
- Herramienta de importacion myron: https://github.com/avifenesh/myron
