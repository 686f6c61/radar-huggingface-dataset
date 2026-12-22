# bisectgroup/NovoMolGen_qwen3_5m_smiles_atomwise_f7e06f90

## Resumen

NovoMolGen (checkpoint `qwen3_5m_smiles_atomwise_f7e06f90`) es un modelo de lenguaje quimico preentrenado de tipo causal, publicado por el grupo bisectgroup en Hugging Face, orientado a la generacion de moleculas representadas como cadenas SMILES. Se construye sobre la arquitectura Qwen3 y se distribuye en formato `safetensors` compatible con `transformers` (pipeline `text-generation`), con 4.755.840 parametros totales y un tamano de repositorio de 0,3 GB.

Su relevancia practica radica en que esta entrenado bajo maximal-update parameterization (muP) con ancho base `d_base = 384`, lo que permite escalar el ancho del modelo sin reajustar hiperparametros de optimizacion. El checkpoint concreto tiene `d_model = 192`, por lo que requiere aplicar un multiplicador de lectura (`logit_mult = 384 / 192 = 2`) para que la temperatura efectiva de muestreo sea correcta. El modelo se ofrece bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal tipo Qwen3 (text-generation) |
| Parametros totales | 4.755.840 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (modelo de dominio quimico, salida en SMILES) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (compatible con transformers) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Qwen3 en configuracion causal de generacion de texto, con un ancho de modelo `d_model = 192` y un total de 4.755.840 parametros. El entrenamiento se realiza bajo maximal-update parameterization (muP) con ancho base `d_base = 384`, una tecnica que fija las tasas de aprendizaje y la inicializacion de forma independiente del ancho para que el ajuste de hiperparametros sea transferible entre tamanos. Como consecuencia, la lectura de logits debe escalarse con `logits = raw_logits * (384.0 / d_model)`; en este checkpoint el factor es exactamente 2.

La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron etapas de RLHF o DPO. El identificador del checkpoint (`smiles_atomwise`) sugiere un entrenamiento sobre cadenas SMILES con un esquema de tokenizacion o supervision atomo a atomo, pero no se proporciona documentacion adicional al respecto.

## Capacidades

- Generacion de texto autoregresiva en el dominio de la quimica computacional, con salida en notacion SMILES.
- Generacion de moleculas validas como cadenas SMILES cuando se muestrea con el factor muP correcto.
- Compatibilidad con el ecosistema `transformers` y con `text-generation-inference` (tags `endpoints_compatible`).
- Integracion con la utilidad `load_novomolgen`, que instala automaticamente el hook de escalado de lectura muP.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles (el dominio es SMILES, no lenguaje natural).
- Capacidades especiales (vision, audio, modo de razonamiento): no disponibles.

## Casos de uso

- Generacion de librerias virtuales de moleculas: muestrear decenas de miles de SMILES con el factor muP aplicado para construir conjuntos candidatos que alimenten cribados virtuales.
- Filtrado previo en descubrimiento de farmacos: generar propuestas iniciales de moleculas y pasarlas a herramientas de docking o a modelos de prediccion de propiedades para priorizar compuestos.
- Aumento de datos para modelos de quimica: producir moleculas sinteticas que amplien datasets pequenos de SMILES y mejoren el entrenamiento de clasificadores de propiedades.
- Inferencia ligera en CPU o GPU de consumo: con 4,7 millones de parametros, el modelo cabe en cualquier entorno y permite experimentar con generacion quimica sin infraestructura dedicada.
- Investigacion en parametrizacion muP: servir como punto de partida para estudiar transferencia de hiperparametros entre anchos (`d_model = 192` frente a `d_base = 384`).
- Integracion en pipelines de `transformers` y TGI: desplegar el checkpoint como endpoint de generacion de texto para servicios internos de generacion molecular, siempre cargandolo via `load_novomolgen`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precision completa (4,7 M de parametros) y del orden de decenas de MB en cuantizacion de 8 o 4 bits; el repositorio ocupa 0,3 GB.
- GPU recomendadas: cualquier GPU consumer (RTX 3060, RTX 4090) o incluso CPU; no requiere A100 ni H100.
- Cabe en GPU consumer: si, en practicamente cualquier modelo, incluidos portatiles con GPU integrada.
- Opciones de despliegue: `transformers` (via `load_novomolgen`), `text-generation-inference` (tag `endpoints_compatible`); no se documenta soporte GGUF, llama.cpp ni Ollama.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de modelos comparables documentados en la informacion proporcionada. Como referencia estructural, el checkpoint comparte arquitectura Qwen3 con otros modelos de la familia, pero no se ofrecen cifras de rendimiento que permitan una comparativa cuantitativa.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| NovoMolGen qwen3_5m_smiles_atomwise_f7e06f90 | 4,76 M | No disponible | Apache 2.0 | Hugging Face |
| Alternativas de generacion molecular | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Uso incorrecto de muP: muestrear directamente con `AutoModelForCausalLM` sin aplicar `logit_mult = 384 / 192 = 2` produce logits con temperatura efectiva incorrecta y degrada la calidad de las moleculas generadas.
- Sesgos conocidos: no documentados en la model card; al entrenarse sobre SMILES, hereda los sesgos de la distribucion quimica del dataset de entrenamiento.
- Riesgo de alucinacion: como modelo generativo de texto, puede producir SMILES sintacticamente invalidos o moleculas quimicamente inestables; se recomienda validacion con RDKit u herramientas equivalentes.
- Limitaciones de contexto e idioma: la longitud de contexto no esta documentada y el modelo no esta orientado a lenguaje natural.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribucion y sin garantias; no se documentan restricciones adicionales.
- Caveats de produccion: el checkpoint tiene 0 descargas y 0 likes en el momento de la consulta y no se acompanan de una evaluacion publicada; conviene validar su calidad antes de usarlo en pipelines criticos.
- Dependencia de codigo externo: la carga recomendada remite a `src.utils.runtime` (`download_revision`, `load_novomolgen`), que no forma parte del repositorio de pesos y debe obtenerse por separado.

## Enlaces

- Hugging Face: https://huggingface.co/bisectgroup/NovoMolGen_qwen3_5m_smiles_atomwise_f7e06f90
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la informacion disponible.
