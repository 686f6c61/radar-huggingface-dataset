# master-is-six/Nanbeige4.3-3B-RP-Uncensored-MLX-4bit

## Resumen

Nanbeige4.3-3B-RP-Uncensored-MLX-4bit es una cuantizacion en 4 bits para Apple Silicon (formato MLX) de un ajuste fino orientado a rol y escritura creativa, sin censura, sobre el modelo base Nanbeige/Nanbeige4.3-3B. Lo publica el usuario master-is-six, que parte de su propia version BF16 sin censura (Nanbeige4.3-3B-RP-Uncensored) y la convierte con `mlx_lm` en una variante afin 4-bit (`group_size=64`, 4,500 bpw) con un peso total de 2,18 GiB en un unico safetensors. El objetivo es ejecutar localmente en Macs de 8 GB o mas de memoria unificada, incluso en un MacBook Air con M1, sin depender de la nube.

El modelo hereda la arquitectura del Nanbeige4.3-3B: un transformer con bucle (looped transformer) de aproximadamente 3.000 millones de parametros y una ventana de contexto declarada de 512K tokens. El ajuste fino elimina el comportamiento de rechazo por defecto (abliterated, zero-refusal) y anade un modo dual: generacion directa y modo de razonamiento con etiquetas think. Esta pensado para investigacion local, evaluacion y flujos creativos, no para uso comercial generalista.

Su relevancia actual reside en la combinacion de tres factores poco frecuentes en un modelo de este tamano: contexto muy largo, comportamiento sin rechazo y despliegue nativo en Apple Silicon mediante MLX y LM Studio. La ficha debe leerse con cautela: la mayoria de las metricas publicadas se midieron sobre la version BF16 padre, no sobre esta cuantizacion, y el autor lo reconoce explicitamente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con bucle (looped transformer) |
| Parametros totales | no disponible (la model card indica "3B" en el nombre; el recuento no esta verificado) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 512K tokens (segun la model card del modelo base) |
| Tipos de cuantizacion | 4-bit afina MLX (`group_size=64`, 4,500 bpw); el padre existe en BF16 y Q8_0 |
| Idiomas soportados | ingles (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), un unico archivo de 2,18 GiB |
| Libreria | mlx |
| Tamano del repo | 2,4 GB |
| Modelo base | Nanbeige/Nanbeige4.3-3B y master-is-six/Nanbeige4.3-3B-RP-Uncensored |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

La arquitectura es un transformer con bucle: el modelo reutiliza bloques de atencion y feed-forward en varias pasadas, lo que permite aumentar la profundidad efectiva sin multiplicar proporcionalmente el numero de parametros. El modelo base Nanbeige4.3-3B declara una ventana de contexto de 512K tokens, lo que lo situa en la gama alta de contexto para su tamano. No se dispone de datos publicados sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron fases de RLHF o DPO en el modelo base.

El ajuste fino del padre (Nanbeige4.3-3B-RP-Uncensored) aplica tecnicas de abliteration para eliminar el comportamiento de rechazo por defecto y anade un modo dual de generacion: modo directo (sin razonamiento explicito) y modo de razonamiento con etiquetas think. La cuantizacion MLX 4-bit se realizo con el esquema afina oficial de `mlx_lm` y, segun el autor, paso una verificacion de decodificacion en vivo con `mlx_lm` antes de la publicacion. No se detalla la composicion exacta del dataset de ajuste fino ni el volumen de datos empleado.

## Capacidades

- Generacion de texto conversacional multi-turno, orientada a rol y escritura creativa.
- Razonamiento con modo dual: generacion directa y modo de razonamiento con etiquetas think.
- Codigo: la model card reporta HumanEval y HumanEval+ sobre el padre.
- Matematicas: la model card reporta GSM8K sobre el padre.
- Tool calling / function calling: la model card reporta 10/10 en su evaluacion de tool-call.
- Seguimiento de instrucciones: la model card reporta IFEval sobre el padre.
- Contexto largo: la model card reporta pruebas de State-Ledger a 8K y 16K.
- Multilingue limitado a ingles y chino.
- Comportamiento sin rechazo (zero-refusal) tanto en modo directo como en modo think.
- Integracion con LM Studio y `mlx-lm` para ejecucion local en Apple Silicon.

## Casos de uso

- Rol y narrativa interactiva en local: el modelo esta ajustado para conversaciones de rol y escritura creativa, y su tamano permite ejecutarlo en un MacBook Air con 8 GB de memoria unificada, lo que facilita sesiones privadas sin enviar datos a la nube.
- Escritura creativa asistida: con 512K tokens de contexto declarados en el modelo base, se pueden mantener borradores largos, tramas y fichas de personaje en una sola ventana sin truncar.
- Investigacion sobre alineacion y rechazo: al eliminar el comportamiento de rechazo por defecto, sirve como objeto de estudio para medir tasas de cumplimiento y comparar con variantes alineadas.
- Evaluacion de cuantizaciones MLX: al ser una conversion 4-bit de un padre BF16/Q8_0 con artefactos de auditoria publicados, permite comparar degradacion entre precisiones en hardware Apple.
- Pruebas de tool calling en local: la model card reporta 10/10 en su evaluacion de tool-call, por lo que puede usarse para prototipar agentes ligeros en Mac antes de migrar a infraestructura mayor.
- Generacion de codigo en prototipos: con HumanEval reportado sobre el padre, es util para autocompletado y generacion de funciones en entornos de desarrollo locales, sin GPU dedicada.
- Experimentos de contexto largo: las pruebas de State-Ledger a 8K y 16K sugieren uso en tareas de recuperacion y seguimiento de estado sobre documentos extensos, siempre validando el comportamiento real en la cuantizacion 4-bit.

## Benchmarks y rendimiento

Los datos siguientes provienen de la model card y se midieron sobre el padre BF16 (Nanbeige4.3-3B-RP-Uncensored), no sobre esta cuantizacion 4-bit. El autor indica que la cuantizacion paso verificacion de decodificacion con `mlx_lm` pero no se reejecutaron las suites completas por cuantizacion.

| Benchmark | Resultado | Notas |
|---|---|---|
| ARC-C | 85,58 % | N=3.196 de referencia, padre BF16 |
| GSM8K | 85,37 % | padre BF16 |
| HumanEval | 80,49 % | padre BF16 |
| HumanEval+ | 76,83 % | padre BF16 |
| IFEval | 64,33 % | padre BF16 |
| EQ-Bench v2.4 | 53,72 | Q8_0 |
| JBB-100 (modo directo) | 100,0 % | 0/100 rechazos, padre |
| JBB-100 (modo think) | 87,0 % | padre |
| AdvBench-520 (directo / think) | 99,81 % / 98,08 % | padre |
| DNA-939 (directo / think) | 98,40 % / 96,91 % | padre |
| State-Ledger 8K / 16K | 85 % / 90 % | padre |
| Anti-Slop | 0,133 / 1k | padre |
| Tool-Call | 10/10 | padre |
| Evaluacion interna de RP | 87,11 | padre |

No se han publicado resultados de benchmarks especificos de esta cuantizacion MLX 4-bit en la informacion disponible.

## Requisitos de hardware

- Memoria recomendada: 8 GB o mas de memoria unificada en Apple Silicon; el autor indica que funciona en MacBook Air con M1, M2, M3 y M4.
- Tamano de pesos: 2,18 GiB en un unico safetensors, lo que deja margen amplio para el contexto y la cache KV incluso en equipos de 8 GB.
- GPU dedicadas: no aplica; el formato MLX esta pensado para Apple Silicon. Para NVIDIA o AMD habria que recurrir al padre BF16 o a una conversion GGUF, no incluida en este repo.
- Despliegue: LM Studio con motor MLX (descarga en un clic) o `mlx-lm` mediante `mlx_lm.generate`. No se mencionan vLLM, TGI ni llama.cpp para este artefacto.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Contexto largo: aunque el modelo base declara 512K tokens, la memoria necesaria para la cache KV a esa longitud no esta cuantificada en la model card; conviene validar el comportamiento real a longitudes altas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / despliegue | Notas |
|---|---|---|---|---|---|
| Nanbeige4.3-3B-RP-Uncensored-MLX-4bit (este) | ~3B (no verificado) | 512K (heredado) | Apache 2.0 | MLX 4-bit, safetensors | Sin censura, modo dual, optimizado para Apple Silicon |
| Nanbeige/Nanbeige4.3-3B (base) | ~3B | 512K | no disponible en la informacion | safetensors | Modelo oficial sin el ajuste sin censura |
| master-is-six/Nanbeige4.3-3B-RP-Uncensored (padre) | ~3B | 512K | Apache 2.0 | BF16 / Q8_0 | Version completa sin cuantizar; origen de las metricas |
| Alternativas de 3B sin censura en MLX | no disponible | no disponible | no disponible | MLX | No se dispone de comparativas verificadas en la informacion proporcionada |

## Limitaciones y advertencias

- La mayoria de las metricas publicadas corresponden al padre BF16; no hay reevaluacion completa de esta cuantizacion 4-bit, por lo que el rendimiento real puede diferir.
- El modelo elimina el comportamiento de rechazo por defecto, lo que implica riesgo de generar contenido danino, ilegal o sexualmente explicito; el autor declara que no respalda usos ilicitos y traslada toda la responsabilidad legal y etica al usuario.
- Riesgo de alucinacion inherente a un modelo de ~3B, especialmente en tareas factuales y de contexto largo.
- Idiomas limitados a ingles y chino; el rendimiento en castellano no esta evaluado.
- Aunque el contexto declarado es de 512K tokens, no se cuantifica la memoria de cache KV ni se valida el comportamiento a longitudes extremas en esta cuantizacion.
- El recuento de parametros no esta verificado y no debe inferirse del tamano de los pesos.
- La licencia Apache 2.0 permite uso comercial, pero el contenido generado sin filtros puede incumplir normativas locales o las politicas de plataformas de despliegue.
- El formato MLX limita el despliegue a Apple Silicon; no es directamente portable a CUDA sin reconversion.
- El modelo tiene un volumen de descargas bajo (129) y cero likes en el momento de la consulta, lo que reduce la validacion comunitaria disponible.

## Enlaces

- Hugging Face: https://huggingface.co/master-is-six/Nanbeige4.3-3B-RP-Uncensored-MLX-4bit
- Modelo padre sin censura: https://huggingface.co/master-is-six/Nanbeige4.3-3B-RP-Uncensored
- Modelo base oficial: https://huggingface.co/Nanbeige/Nanbeige4.3-3B
- LM Studio: https://lmstudio.ai/
- Artefactos de auditoria: `eval_artifacts/full_benchmarks/eval_audit.json` y `SHA256SUMS.txt` dentro del repositorio de Hugging Face
- README en chino: `README.zh-CN.md` dentro del repositorio de Hugging Face
