# dubu-stack/NemoChonk-Nano-95B-A7B-Preview-DUBU

## Resumen

NemoChonk-Nano-95B-A7B-Preview-DUBU es una cuantizacion nativa en formato `.dubu` del modelo mistralai/NemoChonk-Nano-95B-A7B-Preview, publicada por el usuario dubu-stack en Hugging Face. El modelo base pertenece a la familia Mistral y sigue una arquitectura de mezcla de expertos (MoE) con 95B parametros totales y 7B activos por token, segun indican el nombre del repositorio y los metadatos del proyecto. La ficha no aporta detalles adicionales sobre la arquitectura interna ni sobre el proceso de entrenamiento.

La relevancia de esta publicacion es que ofrece pesos ya cuantizados en dos perfiles de 42 GB y 56 GB, pensados para ejecutarse con el motor Dubu en GPUs de 48 GB o 80 GB (o configuraciones multi-GPU), reduciendo el espacio en disco frente a los pesos originales. El repositorio ocupa 100 GB e incluye checksums SHA-256, un manifest y resultados de evaluacion en seis tareas de `lm-eval`.

Se trata de un modelo en fase de vista previa (Preview), con licencia Mistral 5 Ecosystem Open-Weight y con evaluaciones de muestra de tamano reducido (entre 25 y 28 preguntas), por lo que los resultados deben interpretarse como orientativos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mezcla de expertos) segun el identificador del modelo; detalles internos no disponibles |
| Parametros totales | 95B |
| Parametros activos | 7B |
| Longitud de contexto | 32.768 tokens en la configuracion de servicio documentada (`--ctx 32768`) |
| Tipos de cuantizacion | Perfiles nativos `.dubu` de 42 GB y 56 GB; KV cache en q8 |
| Idiomas soportados | no disponible |
| Licencia | mistral-5-ecosystem-open-weight-license (licencia "other" en Hugging Face) |
| Formato de pesos | `.dubu` (formato nativo del motor Dubu; no safetensors ni GGUF) |

Datos adicionales del repositorio:

| Dato | Valor |
|---|---|
| Modelo base | mistralai/NemoChonk-Nano-95B-A7B-Preview (commit 8b1fcd46) |
| Tamano del repositorio | 100,0 GB |
| Fecha de creacion | 2026-12-19 |
| Ultima actualizacion | 2026-12-24 |
| Descargas | 0 |
| Likes | 0 |

## Arquitectura y entrenamiento

La informacion disponible identifica el modelo base como un modelo de lenguaje de tipo Mezcla de Expertos (MoE) de 95B parametros totales con 7B activos por token. No se detalla la arquitectura interna del transformer, el numero de capas, la dimension oculta, el numero de expertos ni la estrategia de enrutamiento. Tampoco se especifica si la arquitectura es densa o dispersa en atencion, ni si incorpora tecnicas como atencion lineal o decodificacion especulativa.

Respecto al entrenamiento, la ficha no proporciona datos sobre el numero de tokens, la composicion del dataset, si hubo RLHF, DPO u otros metodos de alineacion. La unica informacion relevante es que el modelo base fue cuantizado de forma nativa para el motor Dubu, generando dos perfiles de pesos (42 GB y 56 GB) a partir del checkpoint upstream fijado en el commit 8b1fcd46. La model card menciona que el servicio se ejecuta con razonamiento activado (`--reasoning`) y KV cache cuantizada en q8, pero no describe el funcionamiento interno del modo de razonamiento ni el formato de las etiquetas que lo activan.

## Capacidades

- Generacion de texto en tareas de uso general, segun el pipeline `text-generation` declarado.
- Razonamiento con modo de razonamiento activado mediante la opcion `--reasoning` del motor Dubu.
- Matemáticas: evaluado en MATH-500 y GSM8K con resultados altos en muestras pequenas.
- Generacion de codigo: evaluado en HumanEval+.
- Razonamiento de multiples pasos: evaluado en BBH en modo chain-of-thought zero-shot.
- Seguimiento de instrucciones: evaluado en IFEval en modo estricto.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y multi-step reasoning: no disponible (solo se evalua BBH CoT).
- Capacidades multilingues: no disponible.
- Capacidades especiales (vision, audio): no disponible.

## Casos de uso

- Generacion de codigo en local: el perfil de 56 GB obtiene un 84% de pass@1 en HumanEval+ sobre una muestra de 25 tareas, lo que lo hace adecuado para autocompletado y resolucion de funciones en entornos con GPU de 48 GB o superiores y sin conexion a servicios en la nube.
- Asistentes tecnicos con razonamiento explicito: el motor Dubu permite activar `--reasoning`, util para descomponer problemas de ingenieria o depuracion en pasos intermedios antes de responder.
- Resolucion de problemas matematicos: con un 100% en MathVerify sobre MATH-500 (n=25), puede emplearse en herramientas de apoyo educativo o de verificacion de calculos siempre que se valide la salida con un interprete simbolico.
- Evaluacion y benchmarking interno: el repositorio publica checksums SHA-256, manifest y resultados en seis tareas, lo que permite integrarlo como linea base en pipelines de comparacion de cuantizaciones frente a GGUF.
- Prototipado con motores locales: el flujo `dubu pull` y `dubu serve` con `--ctx 32768` lo hace util para pruebas de concepto de asistentes conversacionales con ventana de 32K en maquinas propias.
- Investigacion sobre cuantizacion nativa: al ser un ejemplo de pesos `.dubu` derivados de un MoE de 95B, sirve para estudiar el impacto de cuantizaciones de 42 GB frente a 56 GB en el rendimiento de tareas reasoning-intensive (MMLU-Pro pasa de 60,7% a 71,4%).

## Benchmarks y rendimiento

Resultados declarados por el autor del modelo en la model card (suite `lm-eval` unificada de seis tareas, semilla 42, temperatura 0, KV en q8, razonamiento activado, `max_gen_toks=4096` en chat y `512` en HumanEval+). Las muestras son pequenas (entre 25 y 28 preguntas), por lo que los numeros tienen alta varianza.

| Perfil | MMLU-Pro (n=28) | IFEval strict (n=25) | MATH-500 math_verify (n=25) | GSM8K flex (n=25) | HumanEval+ (n=25) | BBH CoT (n=27) |
|---|---:|---:|---:|---:|---:|---:|
| Dubu 42gb | 60,7% | 88,0% | 96,0% | 64,0% | 80,0% | 55,6% |
| Dubu 56gb | 71,4% | 92,0% | 100,0% | 76,0% | 84,0% | 70,4% |

No se han publicado resultados frente a modelos similares ni comparativas GGUF completas; la model card indica que las comparativas de tamano equivalente estan en curso.

## Requisitos de hardware

- Los perfiles publicados ocupan 42 GB y 56 GB en disco.
- Para ejecutar el perfil de 56 GB con KV cache en q8 y contexto de 32.768 tokens se necesita una GPU de 80 GB (A100, H100) o un conjunto de GPUs con al menos 64-70 GB de VRAM util. No cabe en GPUs consumer de 24 GB como la RTX 4090 en configuracion estandar.
- El perfil de 42 GB puede caber en GPUs de 48 GB (L40S, A6000) con margen limitado o en configuraciones multi-GPU de 2x24 GB.
- Opciones de despliegue: motor Dubu mediante `dubu pull` y `dubu serve` (con `--ctx` y `--kv-dtype q8`). No se documenta soporte en vLLM, llama.cpp, Ollama ni TGI para el formato `.dubu`.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Preview-DUBU 56gb (este) | 95B | 7B | 32.768 tokens (config. de servicio) | Mistral 5 Ecosystem Open-Weight | `.dubu` |
| mistralai/NemoChonk-Nano-95B-A7B-Preview | 95B | 7B | no disponible | Mistral 5 Ecosystem Open-Weight | pesos originales de Mistral |
| Perfil DUBU 42gb | 95B | 7B | 32.768 tokens (config. de servicio) | Mistral 5 Ecosystem Open-Weight | `.dubu` |

No se dispone de comparativas verificadas con modelos de tamano o categoria equivalentes (por ejemplo, MoE de ~90-100B con ~7B activos). La unica comparativa disponible es interna entre los perfiles 42 GB y 56 GB.

## Limitaciones y advertencias

- Las evaluaciones se han realizado sobre muestras muy pequenas (n entre 25 y 28) y con un unico seed; los porcentajes no son fiables como estimaciones de rendimiento general.
- El modelo esta en fase Preview, por lo que el comportamiento y la disponibilidad pueden cambiar.
- El formato `.dubu` es propietario del motor Dubu; no hay evidencia en la ficha de conversion a GGUF, safetensors u otros formatos, lo que limita su portabilidad fuera de ese stack.
- La licencia Mistral 5 Ecosystem Open-Weight incluye condiciones especificas en las secciones 2 y 3 sobre uso comercial y evaluacion; es obligatorio revisarlas antes de redistribuir o desplegar en produccion.
- No se declaran los idiomas soportados ni capacidades de tool calling, agentes o multimodalidad, por lo que no deben asumirse.
- Riesgo de alucinacion y sesgos: no documentado por el autor, pero es un riesgo intrinseco en modelos de generacion de texto sin filtros publicados.
- Al ser un modelo cuantizado, se espera degradacion frente al checkpoint original; el propio autor muestra diferencias entre los perfiles 42 GB y 56 GB de hasta 14,8 puntos en BBH CoT y 10,7 en MMLU-Pro.
- Descargas y likes en cero en el momento de la consulta: no hay evidencia de uso comunitario ni de validacion independiente.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/dubu-stack/NemoChonk-Nano-95B-A7B-Preview-DUBU
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Checkpoint fijado del modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview/tree/8b1fcd46eae2d962c3ccdab0d1dc929990ac2a07
- Licencia Mistral 5 Ecosystem Open-Weight: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview/blob/8b1fcd46eae2d962c3ccdab0d1dc929990ac2a07/LICENSE.md
- Suite de evaluacion MMLU-Pro: https://huggingface.co/datasets/TIGER-Lab/MMLU-Pro
- IFEval: https://huggingface.co/datasets/google/IFEval
- MATH-500: https://huggingface.co/datasets/HuggingFaceH4/MATH-500
- GSM8K: https://huggingface.co/datasets/openai/gsm8k
- HumanEval+: https://huggingface.co/datasets/evalplus/humanevalplus
- BBH: https://huggingface.co/datasets/lukaemon/bbh
