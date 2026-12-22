# bisectgroup/NovoMolGen_qwen3_300m_smiles_atomwise_b1f9529e

## Resumen

NovoMolGen_qwen3_300m_smiles_atomwise_b1f9529e es un checkpoint preentrenado de un modelo de lenguaje quimico de la familia NovoMolGen, publicado por el grupo bisectgroup. Se trata de un modelo de 298 millones de parametros basado en la arquitectura Qwen3 (transformer causal) y especializado en generacion de moleculas representadas como cadenas SMILES, con una tokenizacion de tipo "atomwise". El modelo resuelve el problema de generar estructuras moleculares validas y quimicamente plausibles mediante modelado autoregresivo de texto.

El checkpoint se ha entrenado bajo maximal-update parameterization (muP) con anchura base `d_base = 384`, lo que implica que la lectura de logits debe escalarse por el factor `logit_mult = 384 / d_model`. Para este modelo, con `d_model = 1024`, el multiplicador es `0.375`. Es relevante porque ilustra la aplicacion de muP a modelos de dominio cientifico y porque requiere una carga especifica mediante `load_novomolgen` para no obtener temperaturas efectivas incorrectas al muestrear.

El modelo se distribuye con licencia Apache 2.0, en formato safetensors y con integracion en la libreria transformers (pipeline text-generation). El repositorio ocupa 17.9 GB, un tamano notablemente superior al de los pesos puros (298 M de parametros), lo que sugiere la inclusion de multiples revisiones, checkpoints intermedios u otros artefactos de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (familia Qwen3) |
| Parametros totales | 298.415.360 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en safetensors; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | No disponible (modelo de dominio quimico; genera SMILES, no lenguaje natural) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura transformer causal de la familia Qwen3 con `d_model = 1024` y 298 M de parametros totales. La tokenizacion es "atomwise" sobre cadenas SMILES, lo que implica que la unidad de tokenizacion se corresponde con atomos o fragmentos atomicos en lugar de subpalabras de lenguaje natural. El entrenamiento se realizo bajo maximal-update parameterization (muP) con anchura base `d_base = 384`, una tecnica que permite transferir hiperparametros optimos entre anchuras de modelo y que aqui se materializa en un factor de escala de logits `logit_mult = 384 / 1024 = 0.375`.

No se dispone en la informacion proporcionada de datos sobre el numero de tokens de entrenamiento, la composicion del dataset, ni sobre si se aplicaron fases de RLHF, DPO o ajuste fino supervisado. Tampoco se documentan innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal. El identificador del checkpoint (`b1f9529e`) sugiere un hash de revision o experimento concreto dentro de una campana de entrenamiento mas amplia de la familia NovoMolGen.

## Capacidades

- Generacion autoregresiva de cadenas SMILES para diseno de moleculas.
- Modelado de lenguaje de dominio quimico con tokenizacion atomwise.
- Generacion de texto en sentido estricto (pipeline `text-generation`), orientada a secuencias SMILES.
- Compatibilidad con transformers y con text-generation-inference (tag `text-generation-inference` y `endpoints_compatible`).
- Soporte de carga mediante la utilidad `load_novomolgen`, que instala el hook de escalado muP en la lectura de logits.
- No se documentan capacidades de tool calling, function calling, agentes, razonamiento multi-paso, vision, audio ni modo de pensamiento.
- Capacidades multilingues: no disponibles (el dominio es quimico, no linguistico).

## Casos de uso

- Generacion de moleculas candidatas en pipelines de descubrimiento de farmacos: el modelo produce cadenas SMILES que pueden filtrarse posteriormente con validadores quimicos (RDKit) y herramientas de docking, lo que permite explorar el espacio quimico de forma automatizada.
- Aumento de datos para modelos predictivos de propiedades: generar moleculas sinteticas validas para ampliar datasets de entrenamiento de modelos de QSAR o de prediccion de ADMET.
- Optimizacion de moleculas guiada por prompts: condicionar la generacion mediante prefijos o plantillas SMILES para explorar derivados de un scaffold concreto.
- Generacion de librerias combinatorias virtuales: producir conjuntos de moleculas para cribado virtual masivo en entornos de quimica computacional.
- Integracion en pipelines de CI/CD de quimica computacional: al ser un modelo pequeno (298 M) y con licencia Apache 2.0, puede desplegarse en endpoints compatibles con text-generation-inference para servir generaciones bajo demanda.
- Investigacion en parameterizacion muP: el checkpoint sirve como caso de estudio para validar la transferencia de hiperparametros y el escalado de logits en modelos de dominio cientifico.
- Educacion y prototipado en generacion molecular: su tamano reducido permite ejecutarlo en hardware modesto para experimentos academicos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (fp32): aproximadamente 1,2 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica, entre 2 y 4 GB segun longitud de contexto.
- En fp16/bf16: aproximadamente 0,6 GB para pesos, con overhead adicional; cabe holgadamente en GPUs consumer.
- GPU recomendadas: cualquier GPU consumer con al menos 4 GB de VRAM (RTX 3060, RTX 4060, RTX 4090) es suficiente; para despliegue en produccion, A100 o H100 no son necesarias dado el tamano, pero pueden usarse para lotes grandes.
- Cabe en GPU consumer: si, en practicamente cualquier GPU moderna con 4 GB o mas.
- Opciones de despliegue: transformers (carga via `load_novomolgen`), text-generation-inference (tag `text-generation-inference`), endpoints compatibles. No se documentan soportes especificos para vLLM, llama.cpp u Ollama, y la necesidad de aplicar el hook muP complica el uso directo en runtimes que no ejecutan codigo Python personalizado.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Dominio | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NovoMolGen_qwen3_300m_smiles_atomwise_b1f9529e | 298 M | No disponible | Generacion molecular (SMILES) | Apache 2.0 | Hugging Face (25 descargas) |
| Qwen3 base (300 M, referencia) | ~300 M | No disponible | Lenguaje general | Apache 2.0 (segun familia Qwen3) | Hugging Face |
| Modelos de generacion molecular comparables | No disponible | No disponible | Quimica | No disponible | No disponible |

No se dispone en la informacion proporcionada de benchmarks ni de otros modelos de generacion molecular directamente comparables con datos verificables. La comparativa con Qwen3 base es estructural (misma arquitectura y orden de magnitud de parametros), pero el dominio y la tokenizacion difieren.

## Limitaciones y advertencias

- Riesgo de generar SMILES invalidos o quimicamente improbables; se recomienda validacion con RDKit u otras herramientas antes de cualquier uso en produccion.
- La carga directa con `AutoModelForCausalLM` sin aplicar el multiplicador muP (`logit_mult = 0.375`) produce temperaturas efectivas incorrectas; es obligatorio usar `load_novomolgen` o replicar el escalado manualmente.
- No se documentan datos de sesgo, composicion del dataset ni cobertura quimica, por lo que se desconoce el sesgo hacia ciertas familias de compuestos.
- No se documenta la longitud de contexto soportada, lo que limita el diseno de prompts largos o la generacion de moleculas muy grandes.
- Licencia Apache 2.0: permite uso comercial con atribucion y sin restricciones copyleft, pero conviene revisar las obligaciones de notificacion de cambios.
- El repositorio ocupa 17.9 GB frente a los ~0.6-1.2 GB de los pesos en fp16/fp32, lo que sugiere artefactos adicionales (checkpoints intermedios, optimizador, etc.); debe revisarse el contenido antes de descargar en entornos con almacenamiento limitado.
- No hay resultados de benchmarks publicados, por lo que el rendimiento real en tareas de generacion molecular valida no esta cuantificado.
- El numero de descargas (25) y likes (0) indica un modelo muy reciente y poco validado por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/bisectgroup/NovoMolGen_qwen3_300m_smiles_atomwise_b1f9529e
- No se han encontrado en la informacion proporcionada enlaces adicionales a papers, blogs, repositorios o demos.
