# Mihai-LeanZero/Qwen3.8-27B-Atlassian-Q8-base-mlx

## Resumen

Qwen3.8-27B-Atlassian-Q8-base-mlx es un checkpoint base cuantizado en 8 bits (afin, group size 64) del modelo Qwen/Qwen3.8-27B, publicado por LeanZero (Mihai-LeanZero) en formato MLX para Apple Silicon. No incorpora ningún entrenamiento adicional: es la base sin tocar sobre la que se construyen los modelos de la familia Atlassian de LeanZero, y se publica por motivos de reproducibilidad y para quien quiera aplicar el adaptador LoRA `Qwen3.8-27B-Atlassian-lora` o entrenar el suyo propio.

El elemento diferencial frente a otras cuantizaciones de la misma clase de pesos (por ejemplo `lmstudio-community/Qwen3.8-27B-MLX-8bit`) es el fichero `mtp.safetensors`, que contiene la cabeza de multi-token prediction (MTP) del modelo original en bf16 como sidecar. Los motores que implementan MTP (Rapid-MLX, el fork de LeanZero, y Elzi) obtienen decodificación especulativa sin coste adicional; los que no lo implementan simplemente ignoran el fichero.

El modelo tiene 27.356.728.560 parámetros (unos 27,36 mil millones), ocupa 32,7 GB en el repositorio y se distribuye bajo licencia Apache-2.0. Está pensado para ejecutarse en un Apple Silicon Mac Studio, con un rendimiento medido de 22,6 tok/s en decodificación plana y 35,1 tok/s con MTP en contexto corto. Al ser una base sin entrenar, no conoce los detalles del ecosistema Atlassian (Forge, Jira, Confluence) más allá de lo que el modelo original Qwen3.8-27B ya sabe.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (receta `qwen3_5` de mlx-node), con cabeza de multi-token prediction (MTP) en bf16 como sidecar |
| Parametros totales | 27.356.728.560 (≈27,36 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (el modelo base Qwen3.8-27B no la especifica en la informacion proporcionada; se midio rendimiento a 32k) |
| Tipos de cuantizacion | 8 bits afin, group size 64 (Q8); la familia incluye variantes Q6 y Q4 |
| Idiomas soportados | en (ingles) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX), mas `mtp.safetensors` como sidecar |

## Arquitectura y entrenamiento

El modelo es una cuantizacion 8-bit afin (group size 64) del checkpoint bf16 Qwen/Qwen3.8-27B, generada con la receta `qwen3_5` de mlx-node y las herramientas mlx-lm. La arquitectura subyacente es la del Qwen3.8-27B original, un transformer; la particularidad del release es que la cabeza de multi-token prediction (MTP) del modelo se conserva en bf16 como fichero independiente (`mtp.safetensors`), de modo que los motores compatibles pueden usarla para decodificacion especulativa mientras que los que no la implementan la ignoran sin efectos secundarios.

No hubo entrenamiento: es la base cuantizada, sin anadir ni eliminar nada salvo la disposicion de la cabeza MTP. La calidad frente al profesor bf16 se midio con divergencia KL top-1024 sobre 200 prompts congelados (100 de Atlassian/Forge y 100 generales de codigo y chat), con un KLD medio de 0,0446 y una concordancia top-1 del 99,35%. La cuantizacion se realizo integramente en un Apple Silicon Mac Studio, y el autor advierte de que no debe ejecutarse `mlx convert` sobre la carpeta sin la opcion `-q`, ya que mlx-node documenta que elimina el zero-point e inutiliza la carga; tampoco debe renombrarse `mtp.safetensors` para que coincida con `model*.safetensors`, porque mlx-lm lo leeria en el backbone y desplazaria las normas dos veces.

## Capacidades

- Generacion de texto y conversacion multi-turno, heredadas del modelo base Qwen3.8-27B.
- Razonamiento en modo thinking, con etiquetas think, y modo instruct; el autor documenta parametros de muestreo distintos para cada uno.
- Soporte de tool calling y function calling mediante el parser `qwen3_coder_xml` en Rapid-MLX.
- Soporte de agentes y razonamiento multi-paso (parser de razonamiento `qwen3`).
- Decodificacion especulativa mediante la cabeza MTP, con una tasa de aceptacion de borradores del 53%.
- Capacidades multilingues limitadas al ingles segun la model card.
- No se documentan capacidades de vision ni de audio.

## Casos de uso

- Punto de partida para entrenar adaptadores LoRA sobre Qwen3.8-27B: el modelo se publica precisamente para aplicar el adaptador `Qwen3.8-27B-Atlassian-lora` o para entrenar uno propio sobre una base reproducible y con calidad medida frente al profesor bf16.
- Reproduccion de experimentos: sirve como control en evaluaciones de los modelos Atlassian entrenados, ya que el autor lo incluye como fila de control en las tablas de evidencia de los modelos ajustados.
- Inferencia local en Apple Silicon: con 32,7 GB de pesos y un rendimiento de 22,6 tok/s planos en un Mac Studio M3 Ultra, es adecuado para prototipos y desarrollo en escritorio sin GPU dedicada.
- Servicio de generacion de texto con decodificacion especulativa: en Rapid-MLX con MTP alcanza 35,1 tok/s en contexto corto (1,55x) y 1,22x a 32k, lo que lo hace util para servidores de un solo usuario con latencia interactiva.
- Evaluacion de cuantizaciones: su KLD de 0,0446 y su concordancia top-1 del 99,35% permiten comparar recetas de cuantizacion (frente a 0,0453/99,34% de la 8-bit de lmstudio-community y 0,0591/98,90% de una 6-bit con imatrix de Unsloth).
- Base para pipelines de codigo y chat general: los 100 prompts generales de la evaluacion cubren codigo y conversacion, por lo que es valido como modelo de proposito general antes de especializarlo.
- Integracion en LM Studio: la carpeta se coloca en el directorio de modelos (por ejemplo `models/leanzero/<folder>`) y carga con el motor MLX como cualquier modelo de `mlx-community`.

## Benchmarks y rendimiento

| Metrica | Este modelo (Q8) | lmstudio-community 8-bit | Unsloth 6-bit con imatrix |
|---|---|---|---|
| KLD medio top-1024 (200 prompts) | 0,0446 | 0,0453 | 0,0591 |
| Concordancia top-1 | 99,35% | 99,34% | 98,90% |
| Decodificacion plana (Mac Studio M3 Ultra) | 22,6 tok/s | no disponible | no disponible |
| Decodificacion con MTP, contexto corto | 35,1 tok/s (1,55x) | no disponible | no disponible |
| Decodificacion con MTP, 32k | 1,22x | no disponible | no disponible |
| Aceptacion de borradores MTP | 53% | no disponible | no disponible |
| DFlash2 drafter (servidor de un usuario) | 2,08x en contexto corto | no disponible | no disponible |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/espacio estimado: 32,7 GB de pesos en el repositorio; el autor indica aproximadamente 30 GB para el checkpoint de 8 bits. En Apple Silicon la memoria unificada debe acomodar los pesos mas el contexto.
- GPU recomendadas: el modelo esta empaquetado para MLX, por lo que el hardware objetivo es Apple Silicon; el autor midio en un Mac Studio M3 Ultra.
- Cabe en GPU de consumo: no se documenta soporte para GPUs NVIDIA o AMD; el formato MLX esta orientado a Apple Silicon. No hay datos de ejecucion en RTX 4090 u otras GPU de consumo.
- Opciones de despliegue: Rapid-MLX (fork de LeanZero, con soporte MTP y parsers `qwen3_coder_xml` y `qwen3`), LM Studio con motor MLX y mlx-lm (`mlx_lm.generate`). No se documenta vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 22,6 tok/s en decodificacion plana, 35,1 tok/s con MTP en contexto corto (1,55x), 1,22x a 32k y 2,08x con el drafter DFlash2 en contexto corto, todo medido en un Mac Studio M3 Ultra con Rapid-MLX.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad (KLD / top-1) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-27B-Atlassian-Q8-base-mlx | 27,36B | no disponible | 0,0446 / 99,35% | Apache-2.0 | MLX, Hugging Face |
| lmstudio-community/Qwen3.8-27B-MLX-8bit | 27,36B (misma clase) | no disponible | 0,0453 / 99,34% | Apache-2.0 (hereda) | MLX, Hugging Face |
| Unsloth 6-bit con imatrix (misma fuente) | 27,36B (misma clase) | no disponible | 0,0591 / 98,90% | Apache-2.0 (hereda) | no disponible |
| Qwen/Qwen3.8-27B (bf16, profesor) | 27,36B | no disponible | referencia | Apache-2.0 | Hugging Face |

La diferencia frente a la 8-bit de lmstudio-community es marginal en calidad y se centra en el sidecar MTP, que habilita decodificacion especulativa en motores compatibles.

## Limitaciones y advertencias

- Base sin entrenar: no conoce el ecosistema Atlassian. En la sonda de identificadores del autor obtuvo 2 de 13 y 3 de 13 en las dos porciones, y 0 de 25 manifiestos validos. No debe usarse como modelo de Forge, Jira o Confluence sin aplicar el adaptador o entrenar.
- Riesgo de alucinacion: al ser un modelo de lenguaje general sin ajuste, puede generar respuestas plausibles pero incorrectas, especialmente sobre APIs y productos especificos.
- Idioma: solo se declara soporte de ingles; el rendimiento en castellano no esta documentado.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero se heredan las condiciones del modelo base Qwen3.8-27B; conviene revisar la licencia del base.
- Operaciones peligrosas: no ejecutar `mlx convert` sobre la carpeta sin `-q` (elimina el zero-point e inutiliza la carga) ni renombrar `mtp.safetensors` para que coincida con `model*.safetensors` (mlx-lm lo cargaria en el backbone y desplazaria las normas dos veces).
- Ecosistema limitado: el formato MLX restringe el despliegue a Apple Silicon; no hay soporte documentado para vLLM, llama.cpp, Ollama o TGI.
- Adopcion muy baja: 72 descargas y 0 likes en el momento de la consulta, lo que implica poca validacion externa.
- Muestreo especifico: el autor recomienda temperature 1.0, top_p 0.95 y top_k 20 en modo thinking, y temperature 0.7, top_p 0.8, top_k 20 con presencia 1.5 en instruct; desviarse puede degradar la calidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Mihai-LeanZero/Qwen3.8-27B-Atlassian-Q8-base-mlx
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Pagina del proyecto Atlassian Models de LeanZero: https://leanzero.net/portfolio/atlassian-models
- LeanZero: https://leanzero.net
- CogniRunner: https://leanzero.net/portfolio/cognirunner
- Sentinel Vault: https://leanzero.net/portfolio/sentinel-vault
- LeanZero Management: https://leanzero.net/portfolio/leanzero-management
- Servicios de migraciones Atlassian: https://leanzero.net/services/atlassian-migrations
- Elzi (aplicacion de escritorio): https://leanzero.net/portfolio/elzi
- Wheel del motor Rapid-MLX: https://downloads.leanzero.net/engine/leanzero_engine-0.14.3%2Blz.29-py3-none-any.whl
