# DenizDius/Bilge-9B-Talimat-MLX-5bit

## Resumen

Bilge-9B-Talimat-MLX-5bit es la build cuantizada a 5 bits para Apple Silicon del modelo instruct Bilge-9B-Talimat v1.9, publicado por el usuario DenizDius sobre el modelo base BILGEM-AI/Bilge-9B-base de TÜBİTAK BİLGEM. Resuelve el despliegue local de un modelo de 9.000 millones de parametros en Macs con 16 GB de memoria unificada, empleando el framework MLX de Apple y un esquema de cuantizacion de 5 bits con grupo de 64 (5,5 bits por peso) que ocupa aproximadamente 6,2 GB.

El modelo esta orientado a generacion de texto conversacional e instruct en turco (tr) e ingles (en), con soporte de tool calling y un modo de razonamiento activado mediante el token /think. Su relevancia actual reside en la combinacion de licencia comunitaria propia (bilge-community-1.0), soporte bilingue turco-ingles y una cuantizacion de 5 bits que, segun las mediciones del autor, conserva fidelidad idiomatica que las versiones de 4 bits pierden.

La ficha describe las caracteristicas verificables en la model card y los metadatos de Hugging Face; los datos no publicados se indican como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Qwen3 (familia del modelo base Bilge-9B / etiqueta qwen3), cuantizado para MLX |
| Parametros totales | 9B (etiqueta nominal del nombre del modelo; no se verifica el recuento exacto de parametros) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible en la model card de esta build; inherits la del modelo base Bilge-9B-Talimat |
| Tipos de cuantizacion | MLX 5-bit, grupo 64 (5,5 bits/peso), ~6,2 GB de pesos |
| Idiomas soportados | Turco (tr) e ingles (en) |
| Licencia | bilge-community-1.0 (Bilge Community License 1.0), categorizada como "other" |
| Formato de pesos | MLX (safetensors), libreria `mlx` |

## Arquitectura y entrenamiento

La build es una cuantizacion de la linea Bilge-9B-Talimat v1.9, que a su vez es un fine-tune instruct independiente del modelo base BILGEM-AI/Bilge-9B-base de TÜBİTAK BİLGEM. La arquitectura corresponde a un transformer de la familia Qwen3, según la etiqueta `qwen3` del repo, aunque la model card de esta build no detalla la composicion del entrenamiento ni la configuracion interna del transformer.

La cuantizacion MLX emplea pesos de 5 bits con grupo de 64 (5,5 bits por peso), lo que da un tamano de aproximadamente 6,2 GB. La model card justifica la eleccion de 5 bits con un experimento sobre 15 preguntas en ingles con /think en modo greedy, midiendo cuantas respuestas salen en turco por contaminacion linguistica: BF16 (18 GB) dio 0/15, MLX 4-bit grupo 64 (5,1 GB) 13/15, MLX 4-bit grupo 32 (5,6 GB) 2/15, MLX mixto 4/6-bit (5,5 GB) 12/15, MLX 5-bit (6,2 GB) 0/15 y MLX 8-bit (9,6 GB) 0/15. Ese experimento se midio con los ficheros de v1.8 y no se ha repetido para v1.9, segun el propio autor.

Respecto al entrenamiento del modelo base (tokens de entrenamiento, composicion del dataset, RLHF/DPO), la model card no proporciona informacion; no disponible.

## Capacidades

- Generacion de texto conversacional e instruct en turco e ingles.
- Modo de razonamiento activado mediante el token /think en el prompt (las etiquetas think del modelo base estan habilitadas con ese token).
- Tool calling / function calling: la plantilla de chat desactiva el pensamiento cuando se pasan herramientas.
- Capacidad bilingue turco-ingles, con especial atencion a no derivar las respuestas inglesas hacia el turco (medido en el experimento de 4/5/8 bits).
- Chat multi-turno mediante plantilla de chat de `mlx_lm`.
- Compatible con LM Studio (motor MLX) y `mlx-lm` en Macs con Apple Silicon.
- No se mencionan capacidades de vision, audio ni agentes autonomos de multiples pasos en la model card.

## Casos de uso

- Asistente conversacional local en turco: usuarios de Mac con 16 GB que necesiten un chat instruct bilingue sin conexion a la nube, usando las recomendaciones del autor (temperature 0.6, top-p 0.9, repeat penalty 1.0).
- Asistente conversacional local en ingles con modo /think para preguntas que requieran razonamiento intermedio, en escenarios de privacidad donde no se quiera enviar datos a un servicio externo.
- Integracion en aplicaciones de escritorio para macOS mediante `mlx-lm`: embeddings de chat local con la API de Python `load`/`generate`, aprovechando el uso de memoria unificado.
- Agentes simples con tool calling: cuando se pasan herramientas a la plantilla, el modelo desactiva el modo de pensamiento y llama a funciones, lo que encaja con asistentes que consultan APIs o base de datos locales.
- Desarrollo con LM Studio: el modelo funciona en el motor MLX de LM Studio con los mismos ajustes que el modelo principal, permitiendo pruebes sin escribir codigo.
- Prototipado e investigacion en procesamiento de lengua turca: util para evaluar calidad bilingue en entornos locales antes de escalar a GPU dedicada.
- Uso educativo en Apple Silicon: ejemplo practico de cuantizacion MLX de 5 bits, siendo una referencia de como la precision de cuantizacion afecta a la consistencia idiomatica.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.). Solo hay una medicion propia de deriva linguistica en preguntas /think en ingles (15 prompts, greedy), medida con los ficheros de v1.8:

| Build | Tamano | Respuestas en turco (↓ mejor) |
|---|---|---|
| BF16 (precision completa) | 18 GB | 0/15 |
| MLX 4-bit, grupo 64 | 5,1 GB | 13/15 |
| MLX 4-bit, grupo 32 | 5,6 GB | 2/15 |
| MLX mixto 4/6-bit | 5,5 GB | 12/15 |
| MLX 5-bit (este repo) | 6,2 GB | 0/15 |
| MLX 8-bit | 9,6 GB | 0/15 |

Ademas, el autor reporta una prueba en un M2 MacBook Air (16 GB, mlx-lm 0.31.4, con bateria): unos 15 tokens/s de velocidad, bajando a unos 10 tras varios minutos de uso continuo, con un pico de memoria de 6,5 GB. Se comprobaron brevemente identidad, turco/ingles con /think y llamadas a herramientas. No se reportan resultados de benchmarks publicos estandar.

## Requisitos de hardware

- Memoria: los pesos ocupan aproximadamente 6,2 GB; la model card indica que cabe comodamente en un Mac de 16 GB (pico medido de 6,5 GB en M2 MacBook Air).
- GPU recomendadas: Macs con Apple Silicon de la serie M (la build es especifica para MLX en Apple Silicon); no esta pensada para GPU NVIDIA/AMD.
- Cabe en GPU de consumo: si, en equipos Apple Silicon con 16 GB o mas de memoria unificada; el autor confirma ejecucion estable en un M2 MacBook Air de 16 GB.
- Despliegue: `mlx-lm` (CLI `mlx_lm.chat` y API Python `load`/`generate`) y LM Studio con motor MLX. No es compatible con vLLM, llama.cpp, Ollama ni TGI, al estar en formato MLX.
- Rendimiento medido: ~15 tokens/s en M2 MacBook Air 16 GB, bajando a ~10 tokens/s tras uso prolongado; pico de memoria ~6,5 GB.
- Configuracion de muestreo recomendada por el autor: temperature 0.6, top-p 0.9, repeat penalty desactivado (1.0); `presence_penalty 0.5` ayuda en respuestas /think largas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato | Rendimiento publicado |
|---|---|---|---|---|---|---|
| Bilge-9B-Talimat-MLX-5bit (este) | 9B (nominal) | no disponible | tr, en | bilge-community-1.0 | MLX safetensors | 0/15 deriva linguistica; ~15 tok/s en M2 16 GB |
| Bilge-9B-Talimat-MLX-4bit | 9B (nominal) | no disponible | tr, en | bilge-community-1.0 | MLX safetensors | 13/15 deriva linguistica (v1.8), ~5,1-5,6 GB |
| Bilge-9B-Talimat-MLX-8bit | 9B (nominal) | no disponible | tr, en | bilge-community-1.0 | MLX safetensors | 0/15 deriva linguistica, ~9,6 GB |
| Bilge-9B-Talimat (modelo base, BF16) | 9B (nominal) | no disponible | tr, en | bilge-community-1.0 | safetensors | 0/15 deriva linguistica, ~18 GB |
| BILGEM-AI/Bilge-9B-base (modelo base original) | 9B (nominal) | no disponible | tr, en | no disponible en esta informacion | safetensors | no disponible |

Esta comparativa se limita a la propia familia Bilge, ya que la informacion disponible no incluye datos de modelos comparables de otros autores para arquitectura, contexto y rendimiento.

## Limitaciones y advertencias

- Licencia bilge-community-1.0 (Bilge Community License 1.0): antes de uso comercial hay que revisar LICENSE, NOTICE y TRADEMARK.md del repositorio; no es una licencia permisiva generica.
- No es una publicacion oficial de BILGEM; es un fine-tune independiente del modelo base BILGEM-AI/Bilge-9B-base de TÜBİTAK BİLGEM.
- La medicion de deriva linguistica se realizo con los ficheros de v1.8 y no se ha repetido para v1.9; los datos pueden no reflejar exactamente el comportamiento actual.
- Exclusiva para Apple Silicon con MLX: no se puede desplegar en servidores Linux con GPU NVIDIA sin reconvertir pesos; el formato MLX solo funciona en `mlx-lm` y LM Studio (motor MLX).
- Sin datos publicados de benchmarks estandar (MMLU, HumanEval, GSM8K), lo que dificulta compararla con modelos generales.
- Con herramientas proporcionadas, la plantilla de chat desactiva el pensamiento: el model no razonara en esos turnos.
- Riesgo de alucinacion no cuantificado por el autor; sin datos de composicion de entrenamiento no se pueden evaluar sesgos.
- La identificacion de arquitectura como familia Qwen3 procede de las etiquetas del repo; la model card no detalla la configuracion del transformer.
- Descargas y visibilidad bajas (131 descargas, 1 like en la fecha de la ficha), lo que reduce el respaldo comunitario disponible.

## Enlaces

- Hugging Face (esta build): https://huggingface.co/DenizDius/Bilge-9B-Talimat-MLX-5bit
- Modelo base Bilge-9B-Talimat: https://huggingface.co/DenizDius/Bilge-9B-Talimat
- Modelo base original BILGEM-AI/Bilge-9B-base: https://huggingface.co/BILGEM-AI/Bilge-9B-base
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/DenizDius/Bilge-9B-Talimat-Demo
- MLX (repositorio oficial): https://github.com/ml-explore/mlx
- Ficheros de licencia (LICENSE, NOTICE, TRADEMARK.md): https://huggingface.co/DenizDius/Bilge-9B-Talimat-MLX-5bit
