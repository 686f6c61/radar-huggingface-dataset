# AMAImediacom/Hy-MT3-30B-A3B-FP16-MLX-4bit

## Resumen
Hy-MT3-30B-A3B-FP16-MLX-4bit es una cuantizacion MLX en 4 bits publicada por AMAImediacom sobre el modelo de traduccion Hy-MT3-30B-A3B desarrollado por Tencent. El modelo original es un modelo especializado en traduccion automatica basado en arquitectura MoE (Mixture of Experts) con 30B de parametros totales y 3B activos por token, disenado para cubrir mas de 100 idiomas.

Esta version concreta es un empaquetado para Apple Silicon que usa MLX/Metal y almacena los pesos no cuantizados, escalas y sesgos en FP16, mientras que los pesos cuantizados usan almacenamiento entero afin agrupado (4-bit affine con group_size=64, con 338 overrides en 8-bit). El objetivo es reducir la huella de memoria manteniendo calidad de traduccion proxima al original para inferencia local en macOS.

Es relevante porque permite ejecutar un modelo de traduccion multilingue de gran escala en equipos Apple Silicon, algo limitado con las versiones oficiales en BF16, y se enmarca en la plataforma NOESIS de automatizacion de doblaje multilingue de AMAImedia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | HYV3ForCausalLM (model_type: hy_v3), transformer MoE, 48 capas, 128 expertos, 3 expertos activos por token |
| Parametros totales | 30B (segun nombre del modelo; no verificado en la informacion proporcionada) |
| Parametros activos | 3B (segun nombre del modelo; no verificado) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit affine (group_size=64) con 338 overrides por capa en 8-bit affine (group_size=64), incluyendo lm_head, embed_tokens y proyecciones MLP densas; pesos no cuantizados, escalas y sesgos en FP16 |
| Idiomas soportados | Mas de 100 idiomas, incluyendo zh, en, es, fr, de, it, pt, ru, ja, ko, ar, hi, etc. |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (4 shards, 1.724 tensores: F16=1245, BF16=0, U32=479) |

## Arquitectura y entrenamiento
El modelo original Hy-MT3-30B-A3B pertenece a la familia HYV3 y adopta una arquitectura de tipo Mixture of Experts (MoE) con 48 capas, 128 expertos y 3 expertos activos por token. Esto implica que, aunque los parametros totales rondan los 30B, solo se activan aproximadamente 3B por token, lo que reduce el coste computacional respecto a un modelo denso del mismo tamano.

La cuantizacion de AMAImediacom es una conversion especifica para MLX: no se trata de una conversion generica BF16 a 4 bits en MLX, sino que mantiene los pesos no cuantizados, escalas y sesgos en FP16, mientras que las matrices cuantizadas usan grupos afin compactos con desquantizacion en tiempo de ejecucion. Segun la model card, esto preserva una calidad de traduccion cercana a la original con menor huella de memoria.

No se dispone en la informacion proporcionada de detalles sobre el dataset de entrenamiento (numero de tokens, composicion, uso de RLHF/DPO) ni sobre innovaciones tecnicas adicionales del modelo original.

## Capacidades
- Traduccion automatica multilingue entre mas de 100 idiomas, incluyendo pares de bajo recursos (bo, ug, yue, ckb, sd, yi, etc.).
- Generacion de texto en tareas de traduccion (pipeline: translation).
- Soporte de chat mediante plantilla `chat_template.jinja`.
- No se documentan en la informacion disponible capacidades de vision, audio, tool calling, function calling ni modo de razonamiento explicito.
- No se documenta capacidad de agentes ni razonamiento multi-paso.

## Casos de uso
- Doblaje y localizacion audiovisual: integracion del modelo en pipelines de traduccion de guiones y subtitulos, aprovechando su cobertura de mas de 100 idiomas para produccion multilingue en la plataforma NOESIS descrita por el autor.
- Traduccion local en equipos Apple Silicon: desarrolladores que necesitan inferencia de traduccion privada sin conexion en Mac con M1 o superiores, usando el runtime MLX y la carpeta cuantizada directamente.
- Traduccion de documentacion tecnica en proyectos open source: uso de la API de transformers/MLX para traducir README, guias y textos tecnicos entre idiomas europeos y asiaticos.
- Atencion al cliente multilingue: traduccion en tiempo real de conversaciones entre operadores y clientes en mercados con idiomas poco habituales (catalan, euskera, cebuano, javanes, etc.).
- Localizacion de interfaces y contenido web: traduccion por lotes de cadenas de UI y articulos, con soporte para decenas de idiomas en un unico modelo.
- Investigacion en traduccion de bajo recursos: experimentacion con pares de idiomas con poca cobertura en otros modelos (ug, bo, sd, ckb) en un entorno local de Apple Silicon.
- Evaluacion comparativa de cuantizaciones: comparar la calidad de esta cuantizacion 4-bit FP16 frente al modelo original en BF16 para justificar despliegues en produccion.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La model card incluye imagenes de referencia (`main_result.png`, `efficiency.png`) que no contienen datos numericos extraidos en esta ficha.

## Requisitos de hardware
- La carpeta completa ocupa 17.36 GB, por lo que se requiere al menos ese espacio en disco.
- Al ser una cuantizacion MLX 4-bit con pesos no cuantizados en FP16, la memoria unificada necesaria en inferencia sera proxima al tamano de la carpeta mas overhead; no se proporciona un dato exacto de VRAM/unified memory.
- Dirigido a Apple Silicon (M1 Max y otros chips de la serie M) mediante MLX/Metal; no es una cuantizacion GGUF generica.
- Opciones de despliegue: `mlx_lm` en macOS (carga directa de la carpeta con `mlx_lm.load` / `generate`); no se indica soporte con vLLM, llama.cpp, Ollama ni TGI.
- No se dispone de datos de latencia ni throughput.

## Comparativa con modelos similares
No se dispone de datos suficientes en la informacion proporcionada para realizar una comparativa cuantitativa con modelos similares.

| Modelo | Parametros | Contexto | Licencia | Formato |
|---|---|---|---|---|
| Hy-MT3-30B-A3B-FP16-MLX-4bit (esta ficha) | ~30B totales / 3B activos (segun nombre) | no disponible | apache-2.0 | safetensors MLX 4-bit |
| tencent/Hy-MT3-30B-A3B (original) | ~30B totales / 3B activos (segun nombre) | no disponible | apache-2.0 | no disponible en la informacion |
| Otros modelos de traduccion | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias
- Solo funciona con MLX en macOS Apple Silicon; no es utilizable directamente con runtimes estandar como llama.cpp, vLLM u Ollama.
- El modelo esta especializado en traduccion; su uso como modelo general de generacion de texto o razonamiento no esta documentado.
- No se dispone de informacion sobre sesgos, tasas de alucinacion o comportamientos en produccion del modelo original.
- La cuantizacion 4-bit puede introducir degradacion de calidad en pares de idiomas poco representados, aunque la model card afirma calidad cercana al original.
- No se documenta la longitud de contexto maxima; para textos largos (guiones, documentos extensos) sera necesario trocear o verificar empiricamente.
- La licencia apache-2.0 se hereda del repositorio original; el autor indica que los autores upstream conservan todos los derechos sobre los pesos y arquitectura originales.
- La model card incluye banners de donacion y menciones a infraestructura de inferencia alquilada; no afectan al uso del modelo pero conviene separar el contenido promocional de la informacion tecnica.
- Numero de descargas y likes en Hugging Face es 0 en el momento de la consulta, lo que indica que la cuantizacion es reciente y poco validada por la comunidad.

## Enlaces
- Hugging Face (esta cuantizacion): https://huggingface.co/AMAImediacom/Hy-MT3-30B-A3B-FP16-MLX-4bit
- Repositorio original: https://huggingface.co/tencent/Hy-MT3-30B-A3B
- Coleccion Tencent Hy-MT3 en Hugging Face: https://huggingface.co/collections/tencent/hy-mt3
- Coleccion Tencent Hunyuan en ModelScope: https://modelscope.cn/collections/Tencent-Hunyuan/Hy-MT3
- Sitio de AMAImedia: https://www.amaimedia.com
- Perfil del autor en X: https://x.com/AMAImediacom
- Perfil del autor en LinkedIn: https://www.linkedin.com/in/ilia-bolotnikov
- Telegram: https://t.me/AMAImediacom
- Paper (arxiv, segun tags): arxiv:2611.27673 (no se ha verificado el enlace directo en la informacion proporcionada)
