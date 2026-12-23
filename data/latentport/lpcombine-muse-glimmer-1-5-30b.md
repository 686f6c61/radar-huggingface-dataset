# latentport/LPCombine-Muse-Glimmer-1.5-30B

## Resumen

LPCombine-Muse-Glimmer-1.5-30B es un perfil de runtime publicado por latentport que permite combinar dos estados de texto capturados de forma independiente con el modelo base Muse Glimmer 1.5 30B, ordenandolos de izquierda a derecha para producir un nuevo estado consultable, guardable o bifurcable. No es un modelo de lenguaje entrenado desde cero, sino un artefacto de gestion de contexto y reutilizacion de KV-cache que se apoya en los pesos originales de meta-models/Muse-Glimmer-1.5-30B.

Su relevancia reside en que resuelve un problema practico de inferencia: fusionar contextos precalculados sin recomputar la prefijacion completa, manteniendo equivalencia numerica con la concatenacion nativa. El artefacto incluye un readout compartido (en `model.safetensors`) entrenado para recuperar tokens desde la cache, compatible con backends BF16, NF4 y GGUF.

El repositorio tiene un tamano de 0.0 GB y 24.672 parametros de pesos completos segun los metadatos del Hub, lo que confirma que el fichero publicado es unicamente el readout auxiliar, no los pesos del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Perfil de runtime sobre transformer (Muse Glimmer 1.5); readout de proyeccion de atencion |
| Parametros totales | 24.672 (pesos publicados en el repo); el modelo base no se distribuye aqui |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (la validacion usa un estado derecho de 2.051 tokens) |
| Tipos de cuantizacion | BF16, NF4 (runtime), GGUF Q4_K_M |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (readout) + checkpoint BF16 de Meta o GGUF local |

## Arquitectura y entrenamiento

El componente entrenado es un readout compartido que proyecta los valores de atencion de la primera capa de 256 a 96 dimensiones. Este readout se entreno sobre proyecciones emparejadas en BF16 y NF4 en una NVIDIA L40S, y recupero el primer candidato correcto en los 4.096 tokens de validacion retenidos en cada formato. El runtime recupera tokens desde los canales de embedding de entrada guardados con el estado cuando la primera ventana deslizante se desplaza, y en GGUF utiliza esos canales de forma continua.

La combinacion se realiza con `method="cache"` (recuperacion solo desde cache), `method="tokens"` (historial de tokens registrado) o `method="auto"`, que usa el historial cuando esta disponible y recurre a la recuperacion solo desde cache en caso contrario. El runtime reproduce los tokens recuperados a traves del estado izquierdo para garantizar consistencia. No se dispone de informacion sobre el entrenamiento del modelo base Muse Glimmer 1.5 30B en la informacion proporcionada.

## Capacidades

- Combinacion de dos estados de texto capturados independientemente en orden izquierda-derecha.
- Consulta, guardado y bifurcacion de estados combinados.
- Reutilizacion de KV-cache y recuperacion de tokens sin recomputar la prefijacion.
- Compatibilidad con backends BF16, NF4 y GGUF (Q4_K_M en CPU y CUDA).
- Streaming de capas del decodificador desde memoria host en una sola GPU (BF16).
- Control de esfuerzo de razonamiento mediante `reasoning_effort` (valores observados: `low`, `xhigh`).
- Soporte de sesiones multi-turno sobre el estado combinado.
- Decodificacion de tokens con tokens especiales (`decode(..., special=True)`).

## Casos de uso

- Gestion de contexto en agentes multi-paso: capturar el estado de una conversacion previa, combinarlo con un nuevo bloque de contexto y consultar el resultado sin reprocesar el prefijo, reduciendo coste de prefijacion en flujos con muchos turnos.
- Memoria persistente entre sesiones: guardar un estado combinado en disco, recargarlo y anadir una sufijo nuevo; la validacion confirma logits identicos a la concatenacion nativa tras guardar, recargar y anadir sufijo.
- Recuperacion de informacion en prompts largos: el caso de validacion con estado derecho de 2.051 tokens demuestra que la combinacion mantiene equivalencia con append nativo en contextos extensos.
- Evaluacion de codigo y aritmetica: los prompts de evaluacion de Python y aritmetica produjeron secuencias de tokens identicas entre ejecucion combinada y nativa con presupuesto de 1.024 tokens.
- Despliegue en hardware limitado: el backend NF4 y GGUF Q4_K_M permiten ejecutar el modelo base en GPUs consumer o CPU, manteniendo la funcionalidad de combinacion de estados.
- Bifurcacion de exploraciones: a partir de un estado combinado se pueden crear varias ramas de consulta independientes sin duplicar el coste de prefijacion.
- Integracion en pipelines de inferencia con llama.cpp: el loader GGUF instala llama.cpp b12977 para Windows y Linux x64, con offload CUDA mediante `NativeOptions`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card reporta unicamente validaciones de equivalencia:

| Backend | Casos cortos | Caso largo |
|---|---:|---:|
| BF16 | 4/4 | 1/1 |
| NF4 | 4/4 | 1/1 |
| GGUF Q4_K_M en CUDA | 4/4 | 1/1 |
| GGUF Q4_K_M en CPU | 4/4 | No probado |

En 19 comparaciones solo desde cache, el estado combinado produjo exactamente los mismos logits que el append nativo en el mismo backend, tanto inmediatamente como tras guardar, recargar y anadir sufijo. En NF4, seis comparaciones de secuencias generadas completas (lookup en dos partes, aritmetica y evaluacion de Python) coincidieron token a token con presupuesto de 1.024 tokens.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; depende del checkpoint base Muse Glimmer 1.5 30B y del backend (BF16, NF4 o GGUF Q4_K_M).
- GPU recomendadas: no disponible; la validacion del readout se realizo en NVIDIA L40S.
- Compatibilidad con GPU consumer: no confirmada; el backend NF4 y GGUF Q4_K_M estan disenados para reducir huella, pero no se especifican requisitos minimos.
- Opciones de despliegue: runtime `latentport` (`pip install "latentport[muse]>=0.4.18"` o `latentport[muse-nf4]`), llama.cpp b12977 para GGUF en CPU Windows/Linux x64 y offload CUDA via `NativeOptions`.
- Streaming de capas del decodificador desde memoria host en una sola GPU para BF16.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se han identificado en la informacion proporcionada modelos comparables de combinacion de estados o reutilizacion de KV-cache con los que contrastar parametros, contexto, rendimiento y licencia.

## Limitaciones y advertencias

- El repositorio no contiene los pesos del modelo base: requiere descargar Muse Glimmer 1.5 30B (BF16 de Meta o GGUF de ggml-org) por separado.
- Ambos estados de entrada deben usar el mismo checkpoint, backend y ajustes de ejecucion; no se garantiza la combinacion entre backends distintos.
- La recuperacion solo desde cache depende de un readout entrenado en L40S; su comportamiento fuera de las condiciones validadas no esta documentado.
- En NF4 con esfuerzo de razonamiento `xhigh`, los prompts de lookup alcanzaron el presupuesto de generacion antes de terminar; con `low` respondieron correctamente.
- El caso largo en GGUF Q4_K_M sobre CPU no fue probado.
- El repositorio tiene 44 descargas y 1 like, con validacion limitada a un conjunto pequeno de prompts; no hay evidencia de robustez en produccion a gran escala.
- No se dispone de informacion sobre sesgos, idiomas soportados ni riesgo de alucinacion del modelo base.
- Licencia apache-2.0 en el perfil; las condiciones del modelo base deben verificarse en su propia ficha.

## Enlaces

- Hugging Face: https://huggingface.co/latentport/LPCombine-Muse-Glimmer-1.5-30B
- Pesos base de Meta: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Pesos GGUF: https://huggingface.co/ggml-org/Muse-Glimmer-1.5-30B-GGUF
- LatentPort: https://latentport.com/#combine
- Codigo del runtime: https://github.com/LatentPort/latentport
- PyPI: https://pypi.org/project/latentport/
- Metricas de entrenamiento: training.json (en el repositorio)
- Validacion y prompts: runtime-validation.json (en el repositorio)
