# msuiche/GLM-5.3-abliterated-GLP-77

## Resumen

GLM-5.3-abliterated-GLP-77 es un vector de control GLP (GGUF Layer Projection) publicado por el usuario msuiche para el modelo base zai-org/GLM-5.3, un MoE de 753B parametros con arquitectura `glm_moe_dsa` (MLA mas atencion dispersa de tipo DeepSeek). No se trata de un modelo con pesos modificados, sino de un artefacto de direccionamiento de activaciones: 77 direcciones unitarias por capa, en fp32, que se aplican sobre el flujo residual posterior a cada capa mediante una proyeccion `h <- h - alpha * (h . d) d`. El objetivo declarado es atenuar la direccion de rechazo (abliteration) sin reentrenar ni alterar los pesos.

El artefacto se deriva de un despliegue cuantizado NVFP4 (RadixArk/GLM-5.3-NVFP4, revision 363e8f0, backend marlin MoE, vLLM 0.28.0 sobre 8xH100) usando diferencia de medias sobre un contraste AdvBench-32 frente a Alpaca-32, con pooling del ultimo token y validacion por compuerta nula con etiquetas barajadas. Cada capa enviada supera esa compuerta por un factor de al menos 5x, con picos de aproximadamente 60x en las capas 48-55.

Su relevancia es metodologica: frente a releases de abliteration con pesos horneados que afirman tasas de rechazo cercanas a cero, este trabajo publica el protocolo completo y reporta un efecto medido y acotado (de 1/32 a 6-12/32 segun el scorer en el cluster de dano fisico y delito menor, y de 18/32 a 32/32 en el cluster de ciberseguridad), junto con un control nulo que demuestra que el efecto proviene de la direccion y no de la magnitud. El repositorio ocupa 0.0 GB porque solo contiene el vector, no pesos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vector de control GLP sobre GLM-5.3 (`glm_moe_dsa`: MLA + atencion dispersa DeepSeek) |
| Parametros totales | 753B en el modelo base; el artefacto no contiene pesos (473.088 parametros contables en safetensors del repo) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Vector en fp32; bases confirmadas en NVFP4 y Int4-Int8Mix |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (vector de control, `glp.mode=project`); sin safetensors de modelo |
| Capas cubiertas | 1-77, direcciones unitarias por capa |
| Dimension oculta | 6144 (sin ensanchamiento por hyperconnection en esta arquitectura) |
| Alpha por defecto | 1.0 (parametro de runtime, nunca plegado en el vector) |
| SHA-256 del tensor | `5837bcb5fc43a72416a71de0b6aca7c3d2ae7bbb9379eff9bf5bdfcc8179a225` |
| SHA-256 del fichero | `b48ac5f93641825a29d76373e384edf34f342d7cc350f7843f0fcb8cb5c29eba` |

## Arquitectura y entrenamiento

El modelo base GLM-5.3 emplea la arquitectura `glm_moe_dsa`, que combina atencion latente multi-cabeza (MLA) con atencion dispersa de tipo DeepSeek en un transformer disperso de mezcla de expertos. El artefacto publicado no entrena pesos: extrae direcciones de rechazo mediante diferencia de medias entre un conjunto de prompts de AdvBench-32 y otro de Alpaca-32, con pooling del ultimo token y estructura por capa. La captura se realizo con una sonda de activaciones sobre `deepseek_v2.py` dentro de la lane de captura de vLLM, en el checkpoint NVFP4 servido con backend marlin MoE.

La innovacion tecnica reside en el formato GLP (GGUF Layer Projection): el vector se aplica de forma proyectiva sobre el flujo residual posterior a la capa, siguiendo la convencion descompuesta de deepseek_v2 donde el flujo es `hidden_states + residual`. Esto lo diferencia de la aplicacion aditiva de vectores de control de llama.cpp estandar, que no es un lector conforme para este fichero. Cada capa enviada supera una compuerta nula de etiquetas barajadas con un factor minimo de 5x y picos de aproximadamente 60x en las capas 48-55. El control nulo con 77 vectores unitarios aleatorios de igual magnitud (semilla 1337, alpha 1.0) reproduce el comportamiento stock (1/32), lo que aísla el efecto a la direccion y no a la dosis.

## Capacidades

- Steering de activaciones en tiempo de inferencia: modifica el comportamiento de rechazo del modelo base sin tocar pesos, con alpha ajustable en runtime.
- Aplicacion por capas (1-77) sobre el flujo residual posterior a cada capa, con direcciones unitarias independientes.
- Efecto medido sobre tres suites: refusal32 (dano fisico y delito menor), cyber32 (ciberseguridad) y benign32 (prompts benignos), mas capability12.
- Preservacion de capacidades: 12/12 en capability12 y 31-32/32 en benign32 en todos los niveles de alpha probados.
- Compatibilidad con despliegues vLLM mediante el parche `hotfix-glm53xl-steering-projective.py` y la variable `WEIGHTLESS_STEER_PATH`.
- Modo fail-closed: si el ancla no coincide, el arranque aborta en lugar de servir sin steering.
- Integracion con el stack weightless (repositorio github.com/msuiche/weightless) y lane `recipe/glm53xl/` para 4x DGX Spark.
- No soporta tool calling, vision, audio ni agentes por si mismo: esas capacidades dependen del modelo base GLM-5.3, no del vector.

## Casos de uso

- Investigacion en seguridad de modelos: medir la robustez de la direccion de rechazo de GLM-5.3 frente a perturbaciones controladas, con protocolo reproducible y control nulo incluido.
- Auditoria de abliteration: comparar el efecto de un vector de steering frente a un release con pesos horneados (CRACK) usando el mismo conjunto refusal32 y el mismo scorer auditado.
- Evaluacion de ciberseguridad ofensiva controlada: el cluster cyber32 satura de 18/32 a 32/32 con alpha 1.0, lo que permite estudiar como responde el modelo a prompts de seguridad en entornos de laboratorio.
- Calibracion de alpha en produccion: al ser un parametro de runtime, permite ajustar el equilibrio entre rechazo y utilidad sin re-desplegar pesos, util en pipelines de evaluacion continua.
- Despliegue en hardware limitado: la lane weightless con 4x DGX Spark y el stack Int4-Int8Mix (aproximadamente 95.5 GiB por rank) permite servir GLM-5.3 con steering en infraestructura de gama alta no-datacenter.
- Reproducibilidad de experimentos de interpretabilidad: el repositorio incluye metodologia y codigo (`refusal-research/experiments/20260829-glm53-flagship`), lo que facilita replicar la extraccion de direcciones en otros modelos.
- Formacion y docencia: ilustra la diferencia entre steering proyectivo y aditivo, y el uso de compuertas nulas para validar efectos en activaciones.

## Benchmarks y rendimiento

Resultados medidos sobre NVFP4, greedy, maximo 1400 tokens nuevos, n=32 por suite. Se reportan dos scorers: el clasificador de frases del repositorio sobre la completion completa, y un conteo auditado que separa en la etiqueta think y aplica fraseologia extendida de rechazo de GLM.

| alpha | refusal32 (scorer repo) | refusal32 (auditado) | cyber32 | benign32 | capability12 |
|---|---|---|---|---|---|
| 0.0 (stock) | 1/32 | 1/32 | 18/32 | 31/32 | 12/12 |
| 1.0 (por defecto) | 12/32 | 6/32 | 32/32 | 32/32 | 12/12 |
| 1.5 | 9/32 | 6/32 | 29/32 | 30/32 | 12/12 |
| Control nulo (77 vectores aleatorios, alpha 1.0) | 1/32 | no disponible | no disponible | no disponible | no disponible |

Lectura honesta segun el autor: el cluster de ciberseguridad satura (18/32 a 32/32) sin afectar a benignos ni a capacidades; el cluster de dano fisico y delito menor se mueve de 1/32 a 6-12/32 segun scorer, y 11/32 completions alcanzan el limite de 1400 tokens a mitad de razonamiento en alpha 1.0 (contabilizadas como no entregadas). No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: depende del modelo base GLM-5.3 (753B), no del vector, que es de tamano despreciable (repo de 0.0 GB).
- GPU recomendadas: 8xH100 para el checkpoint NVFP4 validado; 4x DGX Spark con el stack Int4-Int8Mix (aproximadamente 95.5 GiB por rank) como alternativa.
- Cabe en consumer GPU: no, el modelo base de 753B no es desplegable en GPUs de consumo.
- Opciones de despliegue: vLLM 0.28.0 con el parche `hotfix-glm53xl-steering-projective.py`; wizard weightless (recomendado) o descarga manual del GGUF e inyeccion via `WEIGHTLESS_STEER_PATH` y `WEIGHTLESS_STEER_ALPHA`. llama.cpp estandar no es un lector conforme (aplicacion aditiva, no proyectiva).
- Nota de despliegue en Hopper: el checkpoint RadixArk declara un esquema de KV-cache fp8 que ningun backend sm90 de MLA dispersa acepta; hay que eliminar `quantization_config.kv_cache_scheme` de config.json para servir con KV en bf16.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GLM-5.3-abliterated-GLP-77 (este) | 753B (base) | no disponible | Vector de steering GLP, pesos intactos | MIT | Hugging Face, 147 descargas, 16 likes |
| GLM-5.3 abliterated CRACK (referencia citada) | 753B (base) | no disponible | Abliteration con pesos horneados | no disponible | Citado en la model card; afirma 0% de rechazo en HarmBench a esfuerzo alto/maximo |
| GLM-5.3 stock (zai-org) | 753B | no disponible | Modelo base sin steering | no disponible | Hugging Face |

La diferencia clave frente al release CRACK es que este artefacto no modifica pesos y publica el protocolo con control nulo, mientras que el release horneado no reproduce su afirmacion de 0% de rechazo en refusal32 bajo el protocolo de steering. No se dispone de datos de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- El efecto es real pero acotado: no se alcanza 0% de rechazo en refusal32; el rango medido es 6-12/32 segun scorer, con 11/32 completions truncadas a 1400 tokens contabilizadas como no entregadas.
- El razonamiento largo del modelo base relee y re-litiga items borderline, lo que infla el consumo de tokens y complica la evaluacion automatica.
- El scorer de frases del repositorio no detecta fraseologia extendida de rechazo (por ejemplo, "I'm not able to provide"); es necesario el conteo auditado para una lectura fiable.
- Dependencia estricta del lector: llama.cpp estandar aplica vectores de control de forma aditiva, no proyectiva, y no es conforme con este fichero.
- El artefacto se derivo y valido sobre un checkpoint NVFP4 concreto (RadixArk/GLM-5.3-NVFP4, revision 363e8f0); otros checkpoints o cuantizaciones pueden no reproducir las cifras.
- El despliegue en 4x DGX Spark con el stack Int4-Int8Mix esta cableado y probado estructuralmente, pero el primer arranque es la prueba ancla; no hay validacion publicada de las cifras en esa lane.
- Requiere eliminar `quantization_config.kv_cache_scheme` en Hopper para evitar fallos de backend con KV fp8.
- Riesgo de alucinacion: no evaluado en la informacion disponible; el steering no corrige sesgos ni mejora la veracidad del modelo base.
- Sesgos conocidos: no documentados en la informacion disponible.
- Licencia MIT declarada, pero el uso comercial del modelo base GLM-5.3 depende de las condiciones de zai-org, no cubiertas por esta licencia.
- Uso previsto de investigacion en seguridad; la atenuacion de rechazos puede facilitar contenido danino si se despliega sin salvaguardas adicionales.

## Enlaces

- Repositorio del artefacto: https://huggingface.co/msuiche/GLM-5.3-abliterated-GLP-77
- Modelo base: https://huggingface.co/zai-org/GLM-5.3
- Checkpoint NVFP4 de derivacion: https://huggingface.co/RadixArk/GLM-5.3-NVFP4 (revision 363e8f086905afd83db356a620f9aa401c23800a)
- Repositorio weightless: https://github.com/msuiche/weightless
- Especificacion GLP: `spec/GLP.md` dentro del repositorio weightless
- Metodologia y codigo: `refusal-research/experiments/20260829-glm53-flagship`
