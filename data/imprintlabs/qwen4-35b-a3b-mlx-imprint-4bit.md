# imprintlabs/Qwen4-35B-A3B-MLX-Imprint-4bit

## Resumen

`imprintlabs/Qwen4-35B-A3B-MLX-Imprint-4bit` es una cuantizacion a 4 bits del modelo `Qwen/Qwen4-35B-A3B`, publicada por el usuario `imprintlabs` y empaquetada en formato MLX para ejecucion en Apple Silicon. El modelo base es un transformer con arquitectura Mixture-of-Experts (etiqueta `qwen4_moe`) de 35 000 millones de parametros de los que 3 000 millones estan activos por token, lo que permite ejecutar inferencia en equipos de 32 GB de memoria unificada. La release se distribuye como pesos `safetensors` en precision mixta con un esquema de cuantizacion calibrado de extremo a extremo mediante `imatrix`, y su tag `4bit` convive con un tag `3-bit` que refleja el uso de precision reducida en capas seleccionadas (la model card afirma que todos los expertos enrutados por capa estan en 4 bits y que se elimino el tier de 3 bits).

El problema que resuelve no es solo de tamano: la model card describe que el checkpoint previo de 3 bits igualaba en perplejidad estatica a `unsloth/UD-IQ4_XS` pero generaba trazas de auto-verificacion (etiquetas think) aproximadamente el doble de largas en tareas de matematicas y programacion, lo que se traducia en mas cortes por `max_tokens` y mayor tiempo de pared. Esta variante de 4 bits busca reducir esa deriva de calibracion a costa de un checkpoint mas grande (29,7 GB frente a 27,0 GB), sacrificando contexto residente en RAM (245K-278K frente a 548K) a cambio de mejor perplejidad (`PPL 1.533`) y un 26,2 % menos de tiempo de pared en tareas duras. Es relevante ahora porque ofrece un compromiso concreto entre fidelidad y memoria para usuarios de MLX que quieren ejecutar un MoE de 35B en un Mac de 32 GB con Splash como motor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (`qwen4_moe`) |
| Parametros totales | 35B (etiqueta del nombre; recuento sin verificar) |
| Parametros activos | 3B por token (etiqueta `A3B`) |
| Longitud de contexto | `512K` configurado con derrame a SSD; `245K-278K` en RAM pura (inferencia en Splash con `--language-only`) |
| Tipos de cuantizacion | MLX cuantizado a 4 bits, precision mixta, calibracion con `imatrix`, con tag `3-bit` |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | `safetensors` (libreria `mlx`), repo de 29,7 GB |
| Pipeline | `image-text-to-text` |
| Motor recomendado | Splash 1.8.0+ (Apple Silicon), con modelo draft `incoai/Qwen4-35B-A3B-DFlash2` para decodificacion especulativa |

## Arquitectura y entrenamiento

El modelo base `Qwen/Qwen4-35B-A3B` es un transformer de tipo Mixture-of-Experts: 35B parametros totales con 3B activos por token, e incorpora una tabla de Per-Layer Embeddings (PLE) de 8,5 GiB que en Splash se transmite desde SSD. Esta release es exclusivamente una cuantizacion del modelo base: el autor no publica datos de entrenamiento propios, numero de tokens vistos, composicion del dataset ni si hubo RLHF o DPO; esa informacion corresponde al checkpoint original y no esta disponible en la documentacion proporcionada.

La innovacion tecnica de esta build es el esquema de cuantizacion: cuantizacion de 4 bits con pesos de calibracion `imatrix`, precision mixta y todos los expertos enrutados de las 40 capas en 4 bits (frente a la parte de 3 bits del tier inferior). La model card reporta `KL 0.0210` frente a `UD-IQ4_XS` como referencia y `PPL 1.533` en evaluacion teacher-forced en fp64 sobre 257 posiciones mixtas. El despliegue se apoya en decodificacion especulativa con el draft model `incoai/Qwen4-35B-A3B-DFlash2` en Splash.

## Capacidades

- Generacion de texto conversacional multi-turno con ventanas de contexto largas (hasta 245K-278K tokens en RAM en este checkpoint).
- Entrada multimodal de imagen y texto segun el pipeline declarado `image-text-to-text`.
- Razonamiento con modo de pensamiento extendido (etiquetas think) configurable por nivel de esfuerzo (`high`, `xhigh`).
- Programacion y matematicas multi-paso; la model card mide convergencia en un suite ejecutable de 12 tareas de matematicas y codigo.
- Llamada a herramientas en JSON (`JSON tool calling`) segun las pruebas descritas por el autor.
- Capacidades de agente y delegacion como sub-agente (el autor lo recomienda como planificador y asistente de investigacion, y sugiere el checkpoint Swift para sub-agentes con especificacion cerrada).
- Multilingue: no disponible (no se documentan idiomas).

## Casos de uso

- Planificacion y asistente de investigacion en local: la model card lo recomienda explicitamente para trabajo abierto sin forma fija de respuesta (planificacion, investigacion, verificacion multi-paso), con convergencia declarada de `4/8` en 55K con esfuerzo `xhigh` y mediana de 14 078 caracteres de pensamiento.
- Programacion asistida en un Mac de 32 GB: el autor midio 12 tareas ejecutables de matematicas y codigo con esfuerzo `high`, obteniendo `17/24` estrictas y `18/18` completadas, lo que indica un uso viable para tareas acotadas de codigo con verificacion.
- Herramientas y flujos JSON: el conjunto de benchmarks incluye llamadas a herramientas en JSON; al soportar tool calling, puede integrarse en pipelines locales que emiten acciones estructuradas.
- Atencion al cliente o chat multi-turno con contexto largo: con `245K-278K` tokens en RAM antes de derramar a SSD, permite conversaciones o analisis de documentos extensos sin trocear.
- Analisis de imagenes con texto de acompañamiento: al estar etiquetado como `image-text-to-text`, sirve para describir o interrogar imagenes dentro de un flujo conversacional en local.
- Sub-agente rapido controlado por un planificador: aunque el autor recomienda Swift para esta funcion, esta build puede usarse con el modelo draft DFlash2 en Splash para delegar tareas con entregable claro.
- Investigacion reproducible con MLX: util como objeto de estudio de esquemas de cuantizacion (comparativa de PPL, KL y deriva de trazas de pensamiento entre tier de 3 y 4 bits).

## Benchmarks y rendimiento

Los datos provienen de un benchmark de seis prompts (codigo, prosa y matematicas, tool calling en JSON y contexto de 4K) ejecutado cinco veces en orden aleatorio en un MacBook Air M4 sin ventilador de 32 GB, con el draft `incoai/Qwen4-35B-A3B-DFlash2`.

| Configuracion | Velocidad estandar | Velocidad con pensamiento (`high`) | Contexto en RAM | PPL |
|---|---|---|---|---|
| `llama.cpp` + `unsloch/UD-IQ4_XS` | 21,4 tok/s (n=1) | no disponible | 16K (slot probado) | 1,553 |
| `Splash` + `unsloth/UD-IQ4_XS` | 72,6 tok/s | 64,0 tok/s | 295K | 1,553 |
| `Splash` + `Imprint-3bit` | 83,7 tok/s | 76,1 tok/s | 548K | 1,551 |
| `Splash` + `Imprint-4bit` (este repo) | 79,6 tok/s | 76,12 tok/s | 245K-278K | 1,533 |
| `Splash` + `Swift-Imprint` | 85,8 tok/s | 77,4 tok/s | 548K | 1,541 |

Notas del propio autor: la fila estandar de este repo se midio en Splash 1.9.1 y el resto en 1.8.0 o 1.8.2, por lo que las comparaciones entre filas son aproximadas; el 27,6 % de los prompts de la fila estandar se ejecuto con estado termico `fair`; la velocidad decodificada ponderada fue 85,5 tok/s con mediana de 100,75.

Resultados adicionales reportados: `KL 0.0210` frente a `UD-IQ4_XS`; reduccion del 26,2 % en tiempo de pared en tareas duras (`571,8 s` frente a `775,2 s`, n=24); `6/24` cortes por `max_tokens` frente a `12/24` en el tier de 3 bits; paridad de `+0,12 %` en throughput con pensamiento respecto al tier de 3 bits. No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- Memoria: el checkpoint ocupa 29,7 GB en disco; la model card lo ejecuta en un MacBook Air M4 de 32 GB de memoria unificada. La tabla PLE de 8,5 GiB se transmite desde SSD en Splash.
- Contexto: `245K-278K` tokens de KV en RAM pura antes de derramar a la cache en SSD, configurada a 512K.
- GPU: disenado para Apple Silicon (etiqueta `apple-silicon`). No hay datos para NVIDIA A100, H100 ni RTX 4090 en la informacion proporcionada.
- Despliegue: Splash 1.8.0+ sobre MLX, con el draft model `incoai/Qwen4-35B-A3B-DFlash2` para decodificacion especulativa. `llama.cpp` aparece solo como referencia de la linea base `UD-IQ4_XS`.
- Latencia y throughput: 79,6 tok/s en modo estandar y 76,12 tok/s con `thinking=high` en el equipo citado, promediando N=5.
- Advertencia de la fuente: el recuento de parametros no esta verificado y no conviene inferir el tamano de pesos ni la VRAM a partir de la etiqueta del nombre.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Formato |
|---|---|---|---|---|---|
| `imprintlabs/Qwen4-35B-A3B-MLX-Imprint-4bit` | 35B totales / 3B activos (etiqueta) | 245K-278K en RAM (512K con derrame a SSD) | PPL 1,533; 79,6 tok/s estandar; 76,12 tok/s `high` | Apache-2.0 | MLX safetensors 4 bits |
| `imprintlabs/Qwen4-35B-A3B-MLX-Imprint-3bit` | 35B / 3B (etiqueta) | 548K en RAM | PPL 1,551; 83,7 tok/s estandar; 76,1 tok/s `high` | Apache-2.0 | MLX safetensors (mixto 3/4 bits) |
| `imprintlabs/Swift-Qwen4-35B-A3B-MLX-Imprint` | 35B / 3B (etiqueta) | 548K en RAM | PPL 1,541; 85,8 tok/s estandar; 77,4 tok/s `high` | Apache-2.0 | MLX safetensors |
| `unsloth/UD-IQ4_XS` (`Qwen4-35B-A3B`) | 35B / 3B (etiqueta) | 295K en Splash; 16K en llama.cpp | PPL 1,553; 72,6 tok/s estandar; 64,0 tok/s `high` | no disponible en la informacion proporcionada | GGUF (inferido por el nombre UD-IQ4_XS) |

## Limitaciones y advertencias

- Auto-declarado como build de cuantizacion: cualquier sesgo del modelo base `Qwen/Qwen4-35B-A3B` se hereda y puede amplificarse por la cuantizacion.
- Riesgo de alucinacion no medido de forma especifica; solo se miden PPL y KL frente a una referencia cuantizada, no frente al modelo en fp16.
- La ganancia en fidelidad tiene un coste explicito de contexto: 245K-278K en RAM frente a 548K del tier de 3 bits, con derrame a SSD a partir de ese punto que penaliza la latencia.
- La model card advierte de que ninguna evaluacion mide profundidad de planificacion abierta; la asignacion de roles (planificador frente a sub-agente) es guia del autor, no resultado de benchmarks.
- Las comparativas de velocidad entre filas de la tabla son aproximadas por cambios de version de Splash (1.8.0, 1.8.2, 1.9.1) y por estados termicos distintos del MacBook Air sin ventilador.
- La metrica geomean de la fila estandar aparece marcada como `claims_supported=False` porque el bucket agentico representa solo el 1,7 % de la masa de tokens.
- Licencia Apache-2.0: uso comercial permitido en principio, sin clausulas adicionales documentadas en la informacion disponible; consultar la model card del modelo base para condiciones heredadas.
- Solo soporte MLX/Apple Silicon: no hay pesos GGUF ni safetensors para CUDA en esta release.
- Idiomas soportados no documentados.

## Enlaces

- Hugging Face: https://huggingface.co/imprintlabs/Qwen4-35B-A3B-MLX-Imprint-4bit
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Tier de 3 bits: https://huggingface.co/imprintlabs/Qwen4-35B-A3B-MLX-Imprint-3bit
- Checkpoint Swift: https://huggingface.co/imprintlabs/Swift-Qwen4-35B-A3B-MLX-Imprint
- Motor Splash: https://github.com/incoai/splash
- Draft model referenciado en la model card: `incoai/Qwen4-35B-A3B-DFlash2` (sin URL directa en la informacion proporcionada)
