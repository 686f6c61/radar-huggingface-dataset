# bisectgroup/NovoMolGen_qwen3_5m_smiles_atomwise_171f155c

## Resumen

NovoMolGen_qwen3_5m_smiles_atomwise_171f155c es un checkpoint preentrenado de un modelo de lenguaje químico de la familia NovoMolGen, desarrollado por bisectgroup. Se trata de un modelo de generacion de texto basado en la arquitectura Qwen3, especializado en la generacion de moleculas representadas como cadenas SMILES mediante una tokenizacion atomwise. Con 4.755.840 parametros, es un modelo muy compacto orientado a tareas de quimica computacional y diseno molecular generativo.

El modelo se entrena bajo parametrizacion de actualizacion maxima (muP) con anchura base `d_base = 384`, lo que impone una escala especifica en la lectura de logits (`logit_mult = 384 / d_model`). Para este checkpoint, con `d_model = 192`, el multiplicador es 2, por lo que debe cargarse mediante el helper `load_novomolgen` para aplicar correctamente la escala de temperatura efectiva. Su licencia Apache 2.0 y su reducido tamano lo hacen adecuado para experimentacion en entornos con recursos limitados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen3) |
| Parametros totales | 4.755.840 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Qwen3, un transformer decoder-only con atencion causal estandar, configurado con una anchura de modelo `d_model = 192`. El entrenamiento se realiza bajo parametrizacion muP (maximal-update parameterization) con anchura base `d_base = 384`, una tecnica que permite transferir hiperparametros optimos entre modelos de distinto tamano y estabiliza el entrenamiento a diferentes escalas. La lectura de logits requiere aplicar un multiplicador `logit_mult = 384 / d_model`, que en este checkpoint equivale a 2.

La tokenizacion es atomwise sobre cadenas SMILES, es decir, el modelo procesa representaciones textuales de moleculas descompuestas en atomos y simbolos quimicos. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO. El identificador del checkpoint (`171f155c`) sugiere un hash de revision o experimento interno del autor.

## Capacidades

- Generacion de texto especializado en quimica: produce cadenas SMILES validas que representan moleculas.
- Generacion molecular atomwise: trabaja a nivel de atomos y simbolos quimicos en la representacion SMILES.
- Modelado de lenguaje autoregresivo condicionado por prefijos (scaffold, fragmentos o prompts quimicos).
- Compatible con la libreria `transformers` y con text-generation-inference (TGI) segun los tags del Hub.
- Soporte de endpoints compatibles con la API de inferencia de Hugging Face.
- No se documentan capacidades de tool calling, agentes, vision, audio ni modo de razonamiento extendido.
- Capacidades multilingues: no disponibles (el dominio es notacion quimica, no lenguaje natural).

## Casos de uso

- Generacion de bibliotecas moleculares virtuales: el modelo puede muestrear cientos o miles de cadenas SMILES a partir de un prompt o prefijo, util para cribado virtual en descubrimiento de farmacos temprano.
- Optimizacion de scaffolds: dado un esqueleto molecular parcial en SMILES, el modelo completa decoraciones y sustituyentes, acelerando la exploracion de analogos.
- Aumento de datos para modelos predictivos de propiedades: generar moleculas sinteticas para entrenar o aumentar modelos de QSAR/QSPR cuando el dataset real es escaso.
- Filtrado de espacio quimico en pipelines de diseno generativo: usar el modelo como generador de propuestas que luego se filtran por reglas de validez SMILES, Lipinski o toxicidad.
- Experimentacion educativa y de investigacion en modelos de lenguaje quimico: su tamano de 4,7M parametros permite entrenar, ajustar y evaluar en una unica GPU consumer, ideal para prototipos academicos.
- Integracion en servicios de generacion via TGI: al estar etiquetado como endpoints_compatible, puede desplegarse detras de una API de text-generation para servir propuestas moleculares a aplicaciones de quimica.
- Estudio de escalado muP: al ser un checkpoint con `d_model = 192` y `d_base = 384`, sirve como punto de comparacion en estudios de transferencia de hiperparametros entre anchuras.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 19 MB solo de pesos (4,76M parametros x 4 bytes); en fp16/bf16 unos 9,5 MB. El overhead de activaciones y KV cache es minimo para contextos cortos.
- Cabe holgadamente en cualquier GPU consumer, incluidas GTX 1060, RTX 2060, RTX 3060, RTX 4090, y tambien en CPU.
- GPU recomendadas: no requiere GPU dedicada; cualquier GPU con al menos 1 GB de VRAM es suficiente. Para lotes grandes de generacion conviene una RTX 3090/4090 o A100 por throughput, no por memoria.
- Opciones de despliegue: `transformers` con `load_novomolgen` (obligatorio para aplicar la escala muP), text-generation-inference (TGI) segun los tags, y potencialmente llama.cpp/Ollama si se convierte a GGUF (no confirmado en la informacion disponible).
- Latencia y throughput estimados: no disponibles. Dado el tamano, se espera generacion en milisegundos por token en GPU consumer, pero no hay cifras publicadas.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de una lista de modelos comparables en la informacion proporcionada. Como referencia estructural, otros modelos de lenguaje quimico de tamano similar (por ejemplo, variantes pequenas de MolT5 o ChemGPT) operan en el rango de millones a decenas de millones de parametros, pero no se han encontrado metricas comparativas en la informacion disponible.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| NovoMolGen_qwen3_5m_smiles_atomwise_171f155c | 4.755.840 | no disponible | Apache 2.0 | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Escala muP obligatoria: si se carga con `AutoModelForCausalLM` sin aplicar `logit_mult = 384 / 192 = 2`, la temperatura efectiva de muestreo sera incorrecta y las moleculas generadas pueden ser de baja calidad. Usar siempre `load_novomolgen`.
- Riesgo de alucinacion quimica: como todo modelo generativo de SMILES, puede producir cadenas sintacticamente invalidas o moleculas quimicamente inestables; es imprescindible validar con RDKit u otra herramienta antes de cualquier uso downstream.
- Sesgos del dataset de entrenamiento: no se documenta la composicion del corpus, por lo que el modelo puede estar sesgado hacia ciertas clases quimicas (por ejemplo, farmacos o moleculas organicas pequenas) y tener cobertura pobre en otras.
- Contexto e idiomas no documentados: se desconoce la longitud maxima de contexto soportada y no hay soporte de lenguaje natural multilingue.
- Licencia Apache 2.0: permite uso comercial y modificacion, pero se recomienda revisar las obligaciones de atribucion y las condiciones del autor del repositorio.
- Modelo de 0 descargas y 0 likes en el momento de la consulta: no hay evidencia publica de validacion por la comunidad; tratar como checkpoint de investigacion, no como modelo listo para produccion.
- Dependencia de codigo externo: el ejemplo de la model card referencia `src.utils.runtime`, un modulo que no forma parte del paquete `transformers` estandar; es necesario obtenerlo del repositorio del autor.

## Enlaces

- Hugging Face: https://huggingface.co/bisectgroup/NovoMolGen_qwen3_5m_smiles_atomwise_171f155c
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion disponible.
