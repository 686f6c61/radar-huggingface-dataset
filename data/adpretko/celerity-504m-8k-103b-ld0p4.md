# adpretko/celerity-504m-8k-103b-ld0p4

## Resumen

Celerity 504M 8K es un checkpoint de investigacion de un modelo de lenguaje de aproximadamente 504 millones de parametros, publicado por el usuario adpretko en Hugging Face. La nomenclatura del repositorio indica un entrenamiento experimental identificado como `cp_504_msl8k_103b/ld_0.4_cbcore2.6.0`, con una longitud de secuencia maxima de 8K tokens (msl8k) y un presupuesto de entrenamiento de 103B tokens, segun refleja el nombre del experimento.

El modelo se distribuye en bfloat16, en un repositorio de aproximadamente 1,0 GB, bajo una implementacion de arquitectura propia denominada "celerity" que requiere codigo remoto (`trust_remote_code=True`). No se especifican en la model card la licencia, los idiomas soportados ni resultados de evaluacion.

Su relevancia es acotada y de caracter experimental: se trata de un checkpoint intermedio de un proceso de entrenamiento, con numero de descargas y likes nulo en el momento de la consulta, y sin documentacion publica sobre el corpus ni sobre el rendimiento obtenido. Es util, por tanto, principalmente como material de reproducibilidad de un experimento de entrenamiento concreto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de implementacion propia ("celerity"), segun tags del repositorio; detalles no disponibles |
| Parametros totales | 504M (segun el identificador del modelo) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 8K tokens (segun el identificador: msl8k) |
| Tipos de cuantizacion | no disponible; el checkpoint se distribuye en bfloat16 |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | Pesos en bfloat16 dentro de un repositorio de ~1,0 GB; extension `.mdl` en el checkpoint original (`checkpoint_18608.mdl`), convertido para inferencia |

## Arquitectura y entrenamiento

La model card identifica el experimento como `cp_504_msl8k_103b/ld_0.4_cbcore2.6.0`. La nomenclatura sugiere un modelo de 504M parametros, con longitud de secuencia maxima de 8K tokens, entrenado sobre un presupuesto de 103B tokens. El valor "LD 0.4" corresponde al parametro de learning dropout o similar del experimento, y los valores de ILD indican probabilidades maximas de dropout, segun la propia model card.

El checkpoint final es `checkpoint_18608.mdl`, convertido a bfloat16 para inferencia mediante una revision concreta del convertidor (hash `0e3d5d375695293479df9d2a3717f05f71a345b4`). No se documentan en la informacion disponible el tipo exacto de atencion, los datos de entrenamiento (composicion del corpus, tokens efectivos por parametro), ni si se aplicaron fases de ajuste como SFT, RLHF o DPO.

## Capacidades

- Generacion de texto autoregresiva como capacidad base, dado que se trata de un modelo de lenguaje de tipo transformer.
- No hay informacion disponible sobre capacidades de razonamiento, codigo, matematicas o vision.
- No se documenta soporte de tool calling, function calling ni modo de agentes.
- No se documenta capacidad multilingue especifica.
- No se documenta ninguna capacidad especial (modo de razonamiento, vision, audio, etc.).

## Casos de uso

- Reproductibilidad de investigacion: permite auditar el estado del experimento `cp_504_msl8k_103b/ld_0.4_cbcore2.6.0` en el paso 18608, compararlo con checkpoints intermedios y verificar la curva de entrenamiento con el archivo `training_provenance.json`.
- Desarrollo y depuracion de la implementacion "celerity": el modelo sirve como fixture de pruebas para el codigo de inferencia propio cargado con `trust_remote_code=True`, validando carga de pesos en bfloat16, gestion de contexto de 8K tokens y modo `eval()`.
- Estudio de dinamica de entrenamiento: la pareja de hiperparametros documentada (LD 0.4 e ILD como dropout maximo) lo convierte en un caso concreto para analizar el efecto del dropout en modelos de ~500M parametros entrenados sobre 103B tokens.
- Prototipado de pipelines de inferencia locales: por su tamano (504M parametros en bfloat16, ~1 GB), puede servir para probar frameworks personalizados de decodificacion y batching antes de escalar a modelos mayores.
- Linea base interna de comparacion: util como referencia de perdida o perplejidad frente a otros experimentos de la misma familia Celerity con distintos presupuestos de tokens o longitudes de contexto.
- Evaluacion de riesgos de `trust_remote_code`: permite a equipos de seguridad analizar en un entorno aislado el codigo personalizado que ejecuta el modelo al cargarse, algo relevante dado que no se publica licencia ni procedencia del modelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 1,2 y 1,5 GB para los pesos en bfloat16 (504M parametros) mas la memoria de la cache KV para 8K tokens, no cuantificada en la informacion disponible.
- GPU recomendadas: no disponibles. Cualquier GPU con soporte bfloat16 (Ampere o posterior) deberia poder cargar los pesos, aunque no hay datos de rendimiento.
- Cabe en GPU de consumo: si, por tamano de pesos (1,0 GB de repositorio), en tarjetas tipo RTX 3090, 4090 o inferiores con suficiente VRAM; no hay mediciones confirmadas.
- Opciones de despliegue: la model card indica cargar con `trust_remote_code=True` y `model.eval()`; no se mencionan vLLM, llama.cpp, Ollama ni TGI, y la extension `.mdl` del checkpoint original sugiere un formato propio no compatible con esos servidores sin conversion adicional.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Celerity 504M 8K (adpretko) | 504M | 8K | no disponible | bfloat16, codigo remoto | Checkpoint experimental, sin benchmarks ni licencia publicados |
| Modelos de ~500M tipo GPT-2 / Pythia | 410M-560M | 1K-2K | permisivas en algunos casos | safetensors, GGUF | Comparativas habituales de la categoria; no usados aqui como medicion directa |
| Alternativas con contexto de 8K en el rango 500M | no disponible | no disponible | no disponible | no disponible | No se dispone de comparaciones documentadas |

No hay datos de rendimiento del modelo que permitan una comparacion numerica con alternativas de la misma categoria; la comparativa se limita a dimensiones estructurales.

## Limitaciones y advertencias

- Ausencia de licencia publicada: sin licencia explicita no se puede asumir permiso de uso comercial ni redistribucion.
- Procedencia y datos de entrenamiento no documentados: se desconoce la composicion del corpus de 103B tokens, con el consiguiente riesgo de sesgos y de contenido no filtrado.
- Riesgo de alucinacion: probable en un modelo de 504M parametros sin fases de ajuste documentadas, y sin evaluaciones que lo cuantifiquen.
- Idiomas soportados no disponibles: no se puede garantizar calidad ni cobertura linguistica en castellano ni en otros idiomas.
- Requiere `trust_remote_code=True`: implica ejecutar codigo arbitrario del autor al cargar el modelo; debe hacerse en un entorno aislado y revisando el codigo remoto.
- Formato de pesos propietario (`.mdl` como checkpoint original): puede complicar la integracion con herramientas estandar de despliegue.
- Contexto de 8K tokens segun el identificador: no hay verificacion publicada de la calidad efectiva de atencion mas alla de esa longitud.
- Estado experimental: numero de descargas y likes nulo, creado y actualizado el 2026-12-30, sin senales de mantenimiento ni de soporte.
- Uso en produccion no recomendado a partir de la informacion disponible.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/adpretko/celerity-504m-8k-103b-ld0p4
- Archivo de procedencia citado en la model card: `training_provenance.json` (dentro del repositorio)
- Revision del convertidor citada: `0e3d5d375695293479df9d2a3717f05f71a345b4`
- Paper, blog, demo o repositorio adicional: no disponibles en la informacion proporcionada.
