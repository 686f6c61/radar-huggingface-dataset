# bisectgroup/NovoMolGen_qwen3_157m_smiles_atomwise_8677695b

## Resumen

NovoMolGen_qwen3_157m_smiles_atomwise_8677695b es un checkpoint preentrenado de un modelo de lenguaje quimico de la familia NovoMolGen, desarrollado por bisectgroup. Se trata de un modelo causal de 158.240.256 parametros construido sobre la arquitectura Qwen3 (transformer decoder-only) y especializado en generacion de moleculas representadas como cadenas SMILES con tokenizacion atomwise. El modelo se distribuye como checkpoint de text-generation en formato transformers y safetensors bajo licencia Apache 2.0.

Su relevancia radica en que aplica parametrizacion muP (maximal-update parameterization) con anchura base `d_base = 384`, lo que permite escalar la anchura del modelo sin reajustar hiperparametros de entrenamiento. El checkpoint tiene `d_model = 768`, por lo que requiere aplicar un multiplicador de readout `logit_mult = 384 / 768 = 0.5` sobre los logits antes de muestrear; de lo contrario, la temperatura efectiva de la distribucion generada es incorrecta.

El modelo esta pensado para tareas de generacion molecular en quimica computacional, no como asistente conversacional general. No se dispone de informacion sobre idiomas soportados ni sobre datos de entrenamiento detallados en la model card publicada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen3) |
| Parametros totales | 158.240.256 |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Qwen3, un transformer causal decoder-only con atencion por query/key/value estandar, y se entrena bajo parametrizacion muP con anchura base `d_base = 384`. En este checkpoint la anchura es `d_model = 768`, lo que implica un factor de escala de readout `logit_mult = 384 / 768 = 0.5`. La model card insiste en que no se debe muestrear directamente con `AutoModelForCausalLM` sin aplicar ese multiplicador, ya que los logits tendrian una temperatura efectiva incorrecta; la carga debe hacerse mediante `load_novomolgen`, que instala el hook de escalado de readout automaticamente.

La especializacion quimica se refleja en la tokenizacion atomwise de cadenas SMILES y en el objetivo de generacion molecular. No se han publicado en la informacion disponible datos sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron fases de RLHF, DPO o ajuste por instrucciones. El modelo se presenta como un checkpoint preentrenado (pretrained), no como un modelo afinado para instrucciones.

## Capacidades

- Generacion de moleculas en representacion SMILES mediante tokenizacion atomwise.
- Modelado de lenguaje causal sobre secuencias quimicas (prediccion del siguiente token).
- Generacion condicionada por prefijo o prompt de SMILES, util para exploracion de espacio quimico.
- Escalado muP que permite transferir hiperparametros entre anchuras del modelo.
- Integracion con el ecosistema transformers y text-generation-inference (endpoints compatibles).
- No se documentan capacidades de tool calling, function calling, agentes, vision, audio ni modo de razonamiento extendido.
- No se documenta soporte multilingue ni capacidad conversacional general.

## Casos de uso

- Generacion de moleculas candidatas en descubrimiento de farmacos: el modelo puede muestrear cadenas SMILES validas condicionadas por un prefijo molecular, lo que permite explorar analogos de un compuesto lider dentro de un espacio quimico acotado.
- Filtrado y priorizacion de bibliotecas quimicas: generando moleculas con propiedades deseadas y aplicando filtros posteriores (reglas de Lipinski, toxicidad predicha) para reducir el espacio de busqueda antes de sintesis.
- Aumento de datos para modelos predictivos de propiedades: las moleculas generadas pueden alimentar modelos de QSAR o de prediccion de actividad, ampliando la cobertura del dataset de entrenamiento.
- Exploracion de espacio quimico en diseno de materiales: generacion de estructuras organicas candidatas para aplicaciones en materiales, con evaluacion posterior mediante simulacion o calculo cuantico.
- Investigacion en modelos de lenguaje quimico: el checkpoint sirve como base para estudiar tokenizacion atomwise, escalado muP y transferencia de hiperparametros en dominios cientificos.
- Generacion de moleculas en pipelines de quimica computacional: integrable via transformers o text-generation-inference para producir lotes de SMILES que se procesan con RDKit u otras herramientas de quimioinformatica.
- Estudio de calibracion y temperatura en modelos muP: al requerir el multiplicador de readout, es un caso de estudio para validar implementaciones de escalado de logits en produccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en precision completa (fp32) los 158,2 M de parametros ocupan aproximadamente 0,63 GB de pesos; en fp16/bf16, unos 0,32 GB; en cuantizacion de 8 bits, unos 0,16 GB, y en 4 bits, unos 0,08 GB. A esto hay que sumar la memoria del contexto y de activaciones, no documentada.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM libre es suficiente para el checkpoint en fp16; no se requieren A100 ni H100.
- Cabe en GPU de consumo: si, en tarjetas como RTX 3060, RTX 4060, RTX 4090 o incluso GPUs integradas con suficiente memoria compartida.
- Opciones de despliegue: transformers (carga obligatoria via `load_novomolgen` para aplicar el escalado muP), text-generation-inference (endpoints compatibles segun los tags del Hub). No se documenta soporte para llama.cpp, Ollama ni vLLM.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de modelos comparables documentados en la informacion proporcionada. Como referencia estructural, el checkpoint comparte arquitectura con la familia Qwen3, pero su especializacion quimica y su parametrizacion muP lo diferencian de los modelos Qwen3 generalistas. No se han encontrado en la informacion disponible alternativas comparables de generacion molecular con tokenizacion atomwise y escalado muP.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| NovoMolGen_qwen3_157m_smiles_atomwise_8677695b | 158,2 M | No disponible | Apache 2.0 | Hugging Face (bisectgroup) |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Riesgo de generar SMILES invalidos o quimicamente inestables: al ser un modelo de lenguaje causal, no garantiza validez quimica; es necesario validar con RDKit u herramientas equivalentes.
- Sesgos derivados del dataset de entrenamiento: no se documenta la composicion del corpus, por lo que el modelo puede sobrerrepresentar ciertas clases de moleculas.
- Requisito critico de escalado muP: muestrear con `AutoModelForCausalLM` sin aplicar `logit_mult = 0.5` produce una temperatura efectiva incorrecta y degrada la calidad de las muestras.
- No es un modelo conversacional ni de instrucciones: no debe usarse como asistente general ni para tareas fuera de la generacion molecular.
- Longitud de contexto no documentada: se desconoce el maximo de tokens soportado, lo que limita el diseno de prompts largos.
- Idiomas no documentados: la model card no especifica soporte linguistico; el uso esperado es sobre cadenas SMILES, no texto natural.
- Licencia Apache 2.0: permite uso comercial con atribucion y sin restricciones copyleft, pero conviene revisar las obligaciones de notificacion de cambios.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia publica de validacion por la comunidad.
- Tamano del repo de 7,0 GB frente a 158,2 M de parametros: sugiere la presencia de artefactos adicionales (posibles checkpoints intermedios o ficheros auxiliares) que deben revisarse antes de desplegar.

## Enlaces

- Hugging Face: https://huggingface.co/bisectgroup/NovoMolGen_qwen3_157m_smiles_atomwise_8677695b
- No se han encontrado en la informacion disponible otros enlaces a papers, blogs, repositorios o demos.
