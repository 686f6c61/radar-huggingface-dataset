# bisectgroup/NovoMolGen_qwen3_1b_smiles_atomwise_d6ae37b9

## Resumen

NovoMolGen_qwen3_1b_smiles_atomwise_d6ae37b9 es un checkpoint de lenguaje quimico preentrenado de la familia NovoMolGen, desarrollado por bisectgroup, construido sobre la arquitectura Qwen3 y orientado a la generacion de moleculas representadas como cadenas SMILES. El modelo cuenta con 992.388.608 parametros (aproximadamente 1B) y esta pensado para tareas de generacion molecular atomwise, es decir, la produccion secuencial de atomos y enlaces que componen una molecula valida.

Su relevancia tecnica radica en que se entrena bajo maximal-update parameterization (muP) con anchura base d_base = 384, lo que exige aplicar un multiplicador de lectura (logit_mult = 384 / d_model) durante la inferencia. Para este checkpoint, con d_model = 2048, dicho multiplicador es 0.1875. La model card advierte explicitamente de que no debe muestrearse directamente con AutoModelForCausalLM sin aplicar este factor, ya que la temperatura efectiva de los logits seria incorrecta; se recomienda cargar el modelo mediante la funcion load_novomolgen, que instala el hook de escalado automaticamente.

El modelo se distribuye bajo licencia Apache 2.0 en formato safetensors y es compatible con text-generation-inference y endpoints. Su publico objetivo son equipos de quimica computacional, descubrimiento de farmacos y generacion de materiales que necesitan un modelo de lenguaje quimico ajustable y con parametrizacion consistente al escalar la anchura.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (Qwen3) con parametrizacion muP |
| Parametros totales | 992.388.608 (~1B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de dominio quimico, genera SMILES) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |
| Anchura del modelo (d_model) | 2048 |
| Anchura base muP (d_base) | 384 |
| Multiplicador de lectura muP (logit_mult) | 0.1875 (384 / 2048) |
| Tamano del repositorio | 51.6 GB |
| Libreria | transformers |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura transformer causal de tipo Qwen3 con 992 millones de parametros y anchura d_model = 2048. Se entrena bajo maximal-update parameterization (muP) con anchura base d_base = 384, una tecnica que permite transferir hiperparametros optimos entre distintos tamanos de modelo sin reajustar la tasa de aprendizaje ni la inicializacion. La consecuencia practica es que los logits en la salida deben escalarse por el factor 384 / d_model; en este checkpoint, 0.1875.

La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron etapas de RLHF o DPO. El dominio declarado es la generacion molecular atomwise en formato SMILES, lo que sugiere un corpus de moleculas representadas como cadenas de texto y un objetivo de modelado de lenguaje autoregresivo sobre esas cadenas. La etiqueta "atomwise" indica que la generacion se realiza atomo a atomo, lo que permite construir moleculas de forma incremental.

## Capacidades

- Generacion de moleculas en formato SMILES mediante modelado de lenguaje autoregresivo.
- Generacion atomwise: construccion secuencial de atomos y enlaces.
- Modelado de lenguaje quimico de dominio especifico (no es un modelo generalista).
- Compatibilidad con el ecosistema transformers y con text-generation-inference.
- Compatibilidad con endpoints de Hugging Face.
- Soporte de carga mediante load_novomolgen con escalado muP automatico.
- No se documentan capacidades de tool calling, function calling, agentes, vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Generacion de moleculas candidatas para descubrimiento de farmacos: el modelo produce cadenas SMILES validas que pueden filtrarse por propiedades fisicoquimicas y enviarse a pipelines de docking o cribado virtual. Su naturaleza atomwise permite controlar la construccion incremental de la molecula.
- Aumento de datos en quimica computacional: generar moleculas sinteticas para ampliar datasets de entrenamiento de modelos predictivos de propiedades, reduciendo el coste de sintetizar y caracterizar compuestos reales.
- Exploracion de espacio quimico en diseno de materiales: muestrear SMILES para identificar estructuras novedosas con potencial en baterias, catalisis o polimeros, siempre que se aplique el escalado muP correcto durante la inferencia.
- Integracion en pipelines de generacion condicionada: al ser un modelo de lenguaje, puede combinarse con prefijos o prompts que codifiquen restricciones estructurales, aunque la model card no documenta mecanismos de condicionamiento especificos.
- Prototipado de modelos de lenguaje quimico en investigacion: servir como punto de partida para fine-tuning en tareas especificas (prediccion de propiedades, retrosintesis, optimizacion multiobjetivo) gracias a su licencia Apache 2.0 y tamano manejable.
- Evaluacion comparativa de parametrizaciones muP: el checkpoint es un caso de estudio para validar la transferencia de hiperparametros entre anchuras, dado que expone explicitamente el factor de lectura 384 / d_model.
- Generacion de librerias de compuestos para cribado in silico: producir lotes de moleculas que luego se evaluan con modelos de actividad o toxicidad, aprovechando la naturaleza autoregresiva para generar en paralelo con decodificacion por lotes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (fp32): aproximadamente 4 GB de pesos (992M parametros x 4 bytes), mas overhead de activaciones y KV cache.
- VRAM estimada en fp16/bf16: aproximadamente 2 GB de pesos, mas overhead.
- VRAM estimada en cuantizacion 8 bits: aproximadamente 1 GB de pesos.
- VRAM estimada en cuantizacion 4 bits: aproximadamente 0.5 GB de pesos.
- GPU recomendadas: cualquier GPU consumer con al menos 4-6 GB de VRAM (RTX 3060, RTX 4060, RTX 4090) es suficiente para inferencia en fp16; A100 o H100 solo serian necesarias para entrenamiento o fine-tuning a gran escala.
- Cabe en GPU consumer: si, en practicamente cualquier GPU moderna con 6 GB o mas de VRAM.
- Opciones de despliegue: transformers (carga mediante load_novomolgen), text-generation-inference (TGI) y endpoints de Hugging Face. No se documenta soporte para llama.cpp, Ollama ni vLLM en la informacion disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| NovoMolGen_qwen3_1b_smiles_atomwise_d6ae37b9 | ~1B | no disponible | Apache 2.0 | Hugging Face | Modelo de lenguaje quimico atomwise, muP |
| Qwen3 1B (base) | ~1B | no disponible | Apache 2.0 | Hugging Face | Modelo generalista, no especializado en quimica |
| Otros modelos de generacion molecular SMILES | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparables en la informacion proporcionada |

No se dispone de datos de benchmarks ni de especificaciones detalladas de modelos comparables en la informacion proporcionada, por lo que la comparativa se limita a la arquitectura base y la licencia.

## Limitaciones y advertencias

- Riesgo critico de inferencia incorrecta si no se aplica el multiplicador muP (logit_mult = 0.1875): usar AutoModelForCausalLM directamente produce logits con temperatura efectiva erronea. Es obligatorio cargar mediante load_novomolgen.
- No se documentan datos sobre sesgos, alucinacion ni calidad de las moleculas generadas (validez SMILES, sintetizabilidad, propiedades fisicoquimicas).
- No se especifica la longitud de contexto, lo que limita la generacion de moleculas muy grandes o el uso de prompts extensos.
- No se documentan idiomas soportados; el modelo esta orientado a SMILES, no a lenguaje natural.
- El modelo es de dominio especifico (quimica) y no debe usarse como modelo generalista de texto.
- La model card no detalla el dataset de entrenamiento ni si hubo etapas de alineacion (RLHF/DPO), lo que dificulta evaluar riesgos de sesgo.
- Aunque la licencia Apache 2.0 permite uso comercial, la ausencia de documentacion sobre el origen de los datos de entrenamiento impide verificar restricciones adicionales.
- El tamano del repositorio (51.6 GB) es desproporcionado respecto a los 992M parametros, lo que sugiere la presencia de multiples revisiones o artefactos adicionales; conviene revisar el contenido antes de descargarlo completo.

## Enlaces

- Hugging Face: https://huggingface.co/bisectgroup/NovoMolGen_qwen3_1b_smiles_atomwise_d6ae37b9
- Repositorio del autor en Hugging Face: https://huggingface.co/bisectgroup
- No se han encontrado en la informacion proporcionada enlaces adicionales a papers, blogs, repositorios de codigo o demos.
