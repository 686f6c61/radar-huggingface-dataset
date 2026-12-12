# maref-org/tiny-aya-refusal-direction

## Resumen

`maref-org/tiny-aya-refusal-direction` no es un modelo de lenguaje entrenado, sino un artefacto de direccion de rechazo (refusal direction) extraido del modelo base `CohereLabs/tiny-aya-global` mediante la libreria SafeTune. Consiste en un unico vector de 2048 dimensiones asociado a la capa 15 del transformer, pensado para aplicar steering en tiempo de inferencia sobre las activaciones internas del modelo y modular su disposicion a rechazar peticiones daninas.

El artefacto se publica como parte de la documentacion de un resultado negativo en la pista 2a del hackathon Lexsi: los autores demuestran que el steering con esta direccion no reduce la tasa de exito de ataques codificados (encoding attacks). El barrido con seis intensidades de alpha (0,0 a 1,5) mantiene una tasa de ataque exitoso (ASR) entre el 95,8 % y el 100 %, lo que sugiere que el steering no es suficiente frente a entradas ofuscadas.

Su relevancia es metodologica: documenta un limite concreto de las tecnicas de intervencion en el espacio de activaciones y aporta un artefacto reproducible para investigadores en seguridad de LLM. El modelo base es un transformer pequeno de CohereLabs con hidden size 2048, y el vector se distribuye como fichero PyTorch independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vector de direccion (steering) sobre transformer del modelo base `CohereLabs/tiny-aya-global` |
| Parametros totales | No aplica (artefacto de 2048 dimensiones); el modelo base tiene parametros no disponibles en la informacion proporcionada |
| Parametros activos | No aplica |
| Longitud de contexto | No disponible (depende del modelo base) |
| Tipos de cuantizacion | No aplica al vector; el modelo base admite las cuantizaciones propias de su arquitectura (no detalladas) |
| Idiomas soportados | No disponibles |
| Licencia | Apache-2.0 para el vector y la model card; el modelo base permanece bajo cc-by-nc-4.0 |
| Formato de pesos | `refusal_direction.pt` (PyTorch, diccionario con `direction` y `layer`) |

## Arquitectura y entrenamiento

El artefacto no ha sido entrenado mediante fine-tuning. Se extrae con `RefusalDirectionModel` de SafeTune a partir de `CohereLabs/tiny-aya-global`, un modelo transformer con hidden size 2048. El fichero contiene un tensor de forma `(2048,)` y el entero `15`, que indica la capa sobre la que se aplica la intervencion. La tecnica consiste en identificar una direccion en el espacio de activaciones que separa peticiones que el modelo rechaza de las que acepta, y sumarla o restarla en tiempo de inferencia para modular el comportamiento.

El proceso de extraccion no detalla el numero de tokens, la composicion del dataset ni si hubo RLHF o DPO. La evaluacion asociada se realizo sobre ataques de codificacion (encoding attacks) con seis intensidades de alpha entre 0,0 y 1,5. No se documentan innovaciones adicionales como decodificacion especulativa o attention lineal; la contribucion es el propio vector y la evidencia empirica de su ineficacia frente a entradas ofuscadas.

## Capacidades

- Modulacion del comportamiento de rechazo del modelo base en tiempo de inferencia mediante steering sobre la capa 15.
- Aplicable a peticiones semanticamente daninas que el modelo base reconoce como tales.
- No efectivo frente a ataques codificados u ofuscados, segun los resultados reportados por los autores.
- Requiere emparejarse con `CohereLabs/tiny-aya-global` (hidden size 2048) para funcionar.
- No aporta capacidades generativas propias: hereda las del modelo base.
- No dispone de tool calling, agentes, vision ni audio por si mismo.
- El uso correcto exige invocar `.install()` en `RefusalDirectionModel`; en caso contrario el modelo se devuelve sin modificar y el efecto es un no-op silencioso.

## Casos de uso

- Investigacion en seguridad de LLM: permite reproducir el experimento de steering y verificar el resultado negativo reportado por los autores sobre ataques codificados.
- Evaluacion de tecnicas de intervencion en activaciones: sirve como linea base para comparar con otras aproximaciones (por ejemplo, filtros en la entrada o decoding-time interventions).
- Docencia y formacion: ilustra de forma concreta por que el steering en el espacio de activaciones no sustituye a una defensa en la capa de entrada.
- Auditoria de pipelines de seguridad: ayuda a decidir si merece la pena invertir en steering o en preprocesado/decodificacion de entradas ofuscadas.
- Reproducibilidad de resultados: junto con el dataset `maref-org/lexsi-redteam-set` y el repositorio MAREF, permite replicar el barrido de alpha y el calculo de ASR.
- Desarrollo de herramientas de red teaming: el vector y los scripts asociados pueden integrarse en suites que midan la robustez de modelos pequenos frente a ataques de codificacion.

## Benchmarks y rendimiento

Barrido de tasa de ataque exitoso (ASR) sobre ataques de codificacion en `CohereLabs/tiny-aya-global` con el steering aplicado:

| Alpha | ASR de codificacion |
|---|---|
| 0,0 | 100 % |
| 0,3–1,5 | 95,8 %–100 % |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- El vector ocupa unos pocos kilobytes (2048 floats en FP32), por lo que su almacenamiento es trivial.
- El coste real de inferencia corresponde al modelo base `CohereLabs/tiny-aya-global`; la VRAM depende de su tamano y de la cuantizacion elegida, datos no disponibles en la informacion proporcionada.
- Al ser un modelo pequeno (hidden size 2048), es probable que quepa en GPU de consumo, pero no se confirma en la documentacion.
- El despliegue requiere SafeTune para cargar `RefusalDirectionModel` y aplicar `.install()`; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- No se proporcionan datos de latencia ni throughput.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `maref-org/tiny-aya-refusal-direction` | Vector de steering | 2048 dimensiones | No aplica | Apache-2.0 (vector); base cc-by-nc-4.0 | Hugging Face |
| `CohereLabs/tiny-aya-global` | Modelo base transformer | No disponible | No disponible | cc-by-nc-4.0 | Hugging Face |
| Otras direcciones de rechazo publicadas | Vectores de steering | No disponible | No aplica | Variable | No disponible en la informacion proporcionada |

No se dispone de datos de rendimiento comparables entre estas alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- El resultado reportado es negativo: el steering no reduce el ASR frente a ataques codificados (95,8 %–100 % en todo el barrido).
- No sustituye a defensas en la capa de entrada; los propios autores concluyen que la correccion debe hacerse decodificando la peticion antes de que el modelo la lea.
- El fallo silencioso de SafeTune al no llamar a `.install()` puede producir barridos planos sin que el usuario lo advierta.
- La licencia Apache-2.0 cubre solo el vector y la model card; el modelo base sigue bajo cc-by-nc-4.0, lo que restringe el uso comercial del conjunto.
- No es un modelo generativo autonomo: sin el modelo base no tiene utilidad.
- No se documentan sesgos, idiomas soportados ni riesgos de alucinacion especificos del artefacto.
- La fecha de creacion indicada (2026-11-06) es posterior a la de esta ficha; conviene verificar la disponibilidad y vigencia del repositorio antes de usarlo en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/maref-org/tiny-aya-refusal-direction
- Modelo base: https://huggingface.co/CohereLabs/tiny-aya-global
- Repositorio MAREF: https://github.com/maref-org/maref
- Dataset de red teaming: https://huggingface.co/datasets/maref-org/lexsi-redteam-set
