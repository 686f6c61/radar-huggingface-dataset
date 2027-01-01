# luxfi/zen1

## Resumen

Zen 1 (7B) es un modelo de lenguaje fundacional de tipo denso, de codigo abierto y pesos abiertos, desarrollado por Hanzo AI, Inc. junto con la Zoo Labs Foundation, y distribuido en esta variante como "Lux Network Edition" bajo el identificador `luxfi/zen1`. Se trata de un finetune cuantizado a partir del checkpoint canonico `zenlm/zen1` en BF16 de 16 bits, convertido a formato MLX 4-bit para su ejecucion en Apple Silicon. Resuelve la necesidad de un modelo de 7B parametros con ventana de contexto de 32.768 tokens que pueda desplegarse en hardware de consumo y en nodos de la red Lux (L0/L1) con atestacion post-cuantica e inferencia verificable on-chain.

La arquitectura es un transformer denso con atencion de consultas agrupadas (GQA), 28 capas y un tamano oculto de 3.584, etiquetado internamente como "Qwen2" en los tags del repositorio. El artefacto ocupa 5,85 GB repartidos en 4 shards de `safetensors` con cuantizacion afina de 4 bits (`group_size=64`).

Su relevancia actual radica en que combina una licencia permisiva (Apache 2.0) con una huella de pesos inferior a 6 GB, lo que permite inferencia local en Mac con `mlx-lm` o mediante el servidor propio `hanzo-engine`, y lo hace apto para distribucion como modelo de primera capa en infraestructura de inferencia descentralizada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso con GQA (familia Qwen2) |
| Parametros totales | 7B (segun model card) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 32.768 tokens |
| Tipos de cuantizacion | Apple MLX afina 4-bit (`group_size=64`); checkpoint origen BF16 |
| Idiomas soportados | Ingles, chino y multilingue (segun tags) |
| Licencia | Apache 2.0 |
| Formato de pesos | `safetensors` (4 shards, 5,85 GB) mediante libreria `mlx` |
| Capas / tamano oculto | 28 capas / 3.584 |
| Modelo base | `zenlm/zen1` (finetune) |
| Pipeline | text-generation |
| Tamano del repositorio | 5,9 GB |

## Arquitectura y entrenamiento

Zen 1 es un transformer denso con atencion de consultas agrupadas (GQA), 28 capas y dimension oculta de 3.584, con una ventana de contexto de 32.768 tokens. Los tags del repositorio lo clasifican como `qwen2`, por lo que la arquitectura sigue la familia Qwen2. El modelo se distribuye como un finetune del checkpoint canonico `zenlm/zen1`, cuya naturaleza (entrenamiento desde cero o derivacion de un modelo previo) no se detalla en la informacion disponible.

No se han publicado en la informacion disponible datos sobre el numero de tokens de entrenamiento, la composicion del dataset, ni sobre el uso de RLHF, DPO o tecnicas de alineacion. Esta variante concreta no reentrena el modelo: aplica cuantizacion afina de 4 bits por grupos de 64 elementos sobre el checkpoint BF16 original. La innovacion tecnica destacable de este artefacto es la cuantizacion optimizada para el stack MLX de Apple, que reduce la huella a 5,85 GB manteniendo el formato `safetensors` y suma verificacion por SHA256SUMS, orientada a la atestacion y la verificabilidad de los pesos en nodos de la red Lux.

## Capacidades

- Generacion de texto conversacional en un unico turno y en multiples turnos con hasta 32.768 tokens de contexto.
- Modelo de base (completion) y ajuste conversacional, segun el pipeline declarado `text-generation`.
- Capacidad multilingue limitada a ingles, chino y un etiquetado generico "multilingual".
- Cuantizacion nativa para inferencia en Apple Silicon mediante MLX.
- Despliegue como servicio con `hanzo-engine serve` y ejecucion directa con `mlx_lm.generate`.
- Verificacion de integridad de pesos mediante `SHA256SUMS`.
- No se documentan en la informacion disponible capacidades de tool calling, function calling, razonamiento multi-paso, agentes, vision, audio ni modo de pensamiento.

## Casos de uso

- Asistente conversacional local en estaciones de trabajo Apple Silicon: con 5,85 GB de pesos y cuantizacion 4-bit cabe en la memoria unificada de un Mac con 16 GB, gestionando conversaciones multi-turno gracias a la ventana de 32.768 tokens.
- Procesamiento de documentos largos en cliente: resumen, extraccion de entidades y preguntas y respuestas sobre contratos o informes de hasta 32.768 tokens sin salir del dispositivo, util cuando la confidencialidad exige inferencia local.
- Servicio de generacion de texto en nodos de la red Lux: el artefacto incluye `SHA256SUMS` y esta orientado a atestacion post-cuantica, lo que permite alojarlo en nodos L0/L1 con verificacion del modelo y trazabilidad de la inferencia.
- Generacion de texto bilingue ingles-chino: soporte declarado para ambos idiomas, adecuado para traduccion asistida, resenas y atencion al cliente en esos dos mercados.
- Prototipado rapido de aplicaciones de LLM en investigacion: la licencia Apache 2.0 y el formato `safetensors` permiten integrarlo sin friccion en pipelines experimentales y compararlo frente a checkpoints BF16 con `mlx-lm`.
- Servidor de inferencia en entornos sin GPU NVIDIA: al depender de MLX, funciona en portatiles y equipos de escritorio con chips de la serie M, evitando el coste de un cluster CUDA para cargas de baja concurrencia.
- Base para ajuste fino ligero (LoRA/QLoRA) en tareas de dominio: el checkpoint es un finetune declarado sobre `zenlm/zen1` y su licencia permite derivados y uso comercial.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada: aproximadamente 5,85 GB de pesos en 4-bit; con overhead de contexto y cache KV para 32.768 tokens, se recomienda un minimo de 10-12 GB de memoria unificada.
- Hardware recomendado: Apple Silicon (M1/M2/M3/M4 con 16 GB o mas de memoria unificada). No se proporcionan requisitos para GPU NVIDIA, ya que el formato publicado es MLX.
- GPU de consumo: no aplicable en el sentido convencional; el artefacto esta pensado para chips de Apple. No se documenta compatibilidad con RTX 4090 ni con tarjetas CUDA en la informacion disponible.
- Opciones de despliegue: `mlx-lm` y `hanzo-engine serve --model luxfi/zen1`. No se menciona soporte de vLLM, llama.cpp, Ollama ni TGI para esta variante.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Requiere descarga y verificacion previas con `hf download` y `shasum -a 256 -c SHA256SUMS` sobre el directorio del modelo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / despliegue | Notas |
|---|---|---|---|---|---|
| luxfi/zen1 (este) | 7B denso | 32.768 | Apache 2.0 | MLX 4-bit (`safetensors`) | Finetune de `zenlm/zen1`, orientado a Apple Silicon y nodos Lux |
| zenlm/zen1 (canonico) | 7B denso | 32.768 | Apache 2.0 | BF16 | Checkpoint maestro del que deriva este artefacto |
| Alternativas de la misma categoria | No disponible | No disponible | No disponible | No disponible | No se han identificado modelos comparables en la informacion proporcionada |

No hay datos de rendimiento comparativo en la informacion disponible para contrastar zen1 frente a otros modelos de 7B con contexto de 32K.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la informacion disponible; al ser un modelo base con soporte declarado de ingles y chino, es previsible una cobertura desigual en castellano y otros idiomas.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad ni calibracion; en tareas factuales o de codigo debe tratarse como modelo de base sin garantias de alineacion documentadas.
- Limitacion de contexto e idioma: la ventana maxima es de 32.768 tokens; el etiquetado multilingue es generico y el artefacto solo declara ingles y chino de forma explicita.
- Licencia: Apache 2.0 permite uso comercial y derivados, siempre que se conserven avisos de licencia y atribucion (NOTICE); las noticias reproducidas citan dos organizaciones (Hanzo AI y Zoo Labs) y conviene revisar el NOTICE antes de redistribuir.
- Restriccion de plataforma: el artefacto esta cuantizado en MLX y va dirigido a Apple Silicon; ejecutarlo en GPU NVIDIA requiere el checkpoint BF16 canonico u otra cuantizacion no incluida aqui.
- Verificacion obligatoria: la model card indica comprobar `SHA256SUMS`; no hacerlo invalida la atestacion de pesos que el propio autor propone.
- Estado del repositorio: 0 descargas y 0 likes en el momento de la consulta, y el recuento de parametros figura sin verificar segun los metadatos de Hugging Face; tratese el tamano de 7B con cautela.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/luxfi/zen1
- Checkpoint canonico: https://huggingface.co/zenlm/zen1
- Licencia: https://huggingface.co/zenlm/zen1/raw/main/LICENSE
- NOTICE: https://huggingface.co/zenlm/zen1/raw/main/NOTICE
- Sitio del modelo: https://zenlm.io
- Hanzo AI, Inc.: https://hanzo.ai
- Zoo Labs Foundation: https://zoo.ngo
- Zoo Network: https://zoo.network
- Lux Network: https://lux.network
- Perfil profesional de la CEO: https://www.linkedin.com/in/antje-worring/
- Perfil profesional del CTO: https://www.linkedin.com/in/zeekay/
