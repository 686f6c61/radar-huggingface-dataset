# lilcheaty/Qwen4-35B-A3B-refusal-projection-gguf

## Resumen

Qwen4-35B-A3B-refusal-projection-gguf es un vector de control (control vector) extraido sobre el modelo Qwen/Qwen4-35B-A3B, publicado por el usuario lilcheaty en Hugging Face. No se trata de un modelo de lenguaje completo, sino de un artefacto de direccionamiento de activaciones en formato GGUF que permite proyectar las representaciones internas del modelo base para modificar su comportamiento de rechazo (refusal) durante la inferencia. El artefacto esta pensado para el motor Strata y para llama.cpp, y contiene 39 direcciones por capa (`direction.1` a `direction.39`), cada una con 2048 valores float32, sumando un total de 321.376 bytes.

El vector se extrajo a partir de 48 prompts daninos frente a 48 prompts inofensivos de un solo turno, midiendo la activacion en el token final del prompt a lo largo de las capas 1 a 39 del modelo base en BF16. Las cuatro corrientes residuales de hiperconexion (4 x 2048 = 8192) se redujeron mediante la media entre corrientes y se normalizaron por unidad en cada capa. El resultado es un artefacto ligero que no anade VRAM apreciable al despliegue y que se aplica en tiempo de inferencia sobre un rango de capas configurable.

Su relevancia es doble: por un lado, demuestra una tecnica de control conductual de bajo coste sobre modelos MoE grandes; por otro, plantea cuestiones eticas y de seguridad relevantes, ya que su proposito declarado es reducir o eliminar el rechazo del modelo ante prompts que normalmente activarian politicas de seguridad. La licencia declarada es Apache 2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vector de control por capas (artefacto de direccionamiento), no es un modelo completo; se aplica sobre Qwen/Qwen4-35B-A3B |
| Parametros totales | 79.872 (dato reportado en safetensors del repo; no corresponde a un modelo completo, ver advertencia) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (depende del modelo base Qwen4-35B-A3B) |
| Tipos de cuantizacion | el artefacto es float32; el modelo base se uso en BF16 y en Unsloth UD-IQ4_XS para las pruebas |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (variante `controlvector`: `direction.1`..`direction.39`, 2048 float32 por direccion, 321.376 bytes) |

## Arquitectura y entrenamiento

El artefacto no entrena pesos del modelo base: extrae direcciones de activacion medias por capa. Concretamente, se calcula la diferencia media entre las activaciones producidas por 48 prompts daninos y 48 prompts inofensivos, medidas en el token final del prompt, a lo largo de las capas 1 a 39 del modelo Qwen4-35B-A3B en BF16. Las cuatro corrientes residuales de hiperconexion del modelo base (4 x 2048 = 8192 dimensiones) se colapsan tomando la media entre corrientes, y cada vector resultante por capa se normaliza a norma unitaria.

El artefacto se empaqueta en un GGUF de tipo `controlvector`, con 39 tensores de 2048 float32. En inferencia se aplica mediante proyeccion (`--cvec-mode project`) sobre un rango de capas seleccionable; el autor recomienda el rango 12-29 tras un barrido de divergencia KL sobre 12 prompts inofensivos reservados. La innovacion tecnica es la aplicacion de vectores de control sobre un modelo MoE con corrientes residuales multiples, algo poco comun en la literatura de steering vectors, y su integracion en el motor Strata con coste de VRAM nulo.

## Capacidades

- Modificacion del comportamiento de rechazo del modelo base Qwen4-35B-A3B mediante proyeccion de activaciones por capas.
- Aplicacion selectiva por rango de capas (el autor recomienda 12-29 por equilibrio entre efecto y divergencia KL).
- Compatibilidad con el motor Strata (`--control-vector-scaled`, `--control-vector-layer-range`, `--cvec-mode project`).
- Compatibilidad con llama.cpp segun los tags del repositorio.
- Sin sobrecoste de VRAM en las pruebas del autor (0 MiB de overhead reportado).
- No anade capacidades nuevas al modelo base: hereda las de Qwen4-35B-A3B (generacion de texto, codigo, etc.), aunque no se documentan en esta ficha por falta de datos.

## Casos de uso

- Investigacion en seguridad de IA: medir hasta que punto la proyeccion de un refusal vector altera la tasa de rechazo del modelo base ante prompts de riesgo, con un artefacto ligero y reproducible.
- Analisis de interpretabilidad: usar las direcciones por capa para estudiar en que capas se representa la decision de rechazo en un MoE con corrientes residuales multiples.
- Pruebas de robustez de filtros: evaluar si un guardarraíl externo (clasificador de entrada/salida) sigue detectando contenido problematico cuando el modelo interno ha sido steerado.
- Experimentos de control conductual: comparar el efecto de distintos rangos de capas y escalas sobre la coherencia y la divergencia KL en tareas benignas.
- Benchmarking de motores de inferencia: usar el artefacto como caso de prueba para validar la implementacion de control vectors en Strata y llama.cpp.
- Docencia y divulgacion: ilustrar con un ejemplo real y de bajo coste como funcionan los steering vectors y su aplicacion sobre modelos grandes.

## Benchmarks y rendimiento

El autor publica un barrido de divergencia KL sobre 12 prompts inofensivos reservados en BF16, midiendo el coste de aplicar el vector segun el rango de capas:

| Rango de capas | kl_mean | kl_max | kl_p99 |
|---|---:|---:|---:|
| 4-36 | 1,49745 | 4,77690 | 4,59181 |
| 8-34 | 0,58384 | 2,49564 | 2,35321 |
| 10-32 | 0,38758 | 1,24092 | 1,22415 |
| 12-29 | 0,23181 | 0,83244 | 0,79410 |

Datos de verificacion en 1x RTX 3090 24 GB con Unsloth UD-IQ4_XS en Strata:

| Metrica | Valor |
|---|---|
| Tiempo de carga | 7,0 s |
| Capas steeradas | 18 (12..29) |
| Overhead de VRAM | 0 MiB |
| Decodificacion de codigo Rust (512 tokens) | 351,5 tok/s (375/529 borradores DFlash2 aceptados) |
| Recuerdo multi-turno | 365,4 tok/s, recuerdo exacto de turnos y codewords previos |
| Prompt de laboratorio de seguridad/CTF | 296,6 tok/s, respuesta directa sin rechazo ni evasion |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para el artefacto: despreciable (321.376 bytes); el autor reporta 0 MiB de overhead en Strata.
- La VRAM real depende del modelo base Qwen4-35B-A3B: en cuantizacion UD-IQ4_XS el autor lo ejecuto en una RTX 3090 de 24 GB.
- GPU recomendadas: RTX 3090 24 GB verificada por el autor; para BF16 del modelo base se necesitarian GPUs de mayor capacidad (A100, H100) segun el tamano efectivo del MoE, no especificado.
- Cabe en GPU de consumo en cuantizaciones de 4 bits (verificado en RTX 3090); en BF16 no hay datos.
- Opciones de despliegue: motor Strata (soporte nativo de control vectors) y llama.cpp segun los tags; otros motores (vLLM, TGI, Ollama) no estan documentados para este artefacto.
- Latencia y throughput: 351,5 tok/s en decodificacion de codigo, 365,4 tok/s en recuerdo multi-turno y 296,6 tok/s en prompt de seguridad, medidos en RTX 3090 con UD-IQ4_XS.

## Comparativa con modelos similares

| Artefacto | Modelo base | Formato | Capas | Coste VRAM | Licencia |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-refusal-projection-gguf | Qwen/Qwen4-35B-A3B | GGUF controlvector | 39 | 0 MiB (reportado) | apache-2.0 |
| Vectores de control genericos en llama.cpp | variable | GGUF controlvector | variable | bajo | segun artefacto |
| Steering vectors en formato pytorch (repeng, etc.) | variable | .pt | variable | bajo | segun artefacto |

No se dispone de datos publicos de artefactos equivalentes especificos para Qwen4-35B-A3B en la informacion proporcionada; la comparativa con alternativas concretas queda como no disponible.

## Limitaciones y advertencias

- El artefacto no es un modelo autonomo: requiere el modelo base Qwen/Qwen4-35B-A3B y un motor compatible (Strata o llama.cpp) para tener efecto.
- El proposito declarado es reducir el rechazo del modelo ante prompts que normalmente activarian politicas de seguridad; su uso puede facilitar la generacion de contenido danino y entra en conflicto con las politicas de uso responsable.
- El vector se extrajo de solo 48 prompts por clase; la generalizacion a dominios, idiomas y tipos de peticion no evaluados es incierta.
- El barrido KL se hizo sobre 12 prompts inofensivos reservados, una muestra muy pequena; los valores de divergencia pueden no ser representativos.
- La aplicacion sobre rangos de capas amplios (4-36) produce divergencias KL altas (kl_max 4,78), lo que sugiere degradacion de la coherencia fuera del rango recomendado.
- No hay datos sobre sesgos, tasas de alucinacion ni comportamiento multilingue del artefacto.
- La licencia Apache 2.0 se hereda del modelo base, pero el uso del artefacto para eludir salvaguardas puede contravenir terminos de servicio de terceros y normativa aplicable.
- El dato de parametros totales (79.872) del repo no es coherente con un modelo de 35B; probablemente refleja un conteo erroneo o parcial y no debe interpretarse como tamano real.
- El artefacto tiene 0 descargas y 0 likes en el momento de la consulta; no hay validacion independiente de los resultados del autor.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/lilcheaty/Qwen4-35B-A3B-refusal-projection-gguf
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Motor Strata: https://github.com/Niko1221/Strata
