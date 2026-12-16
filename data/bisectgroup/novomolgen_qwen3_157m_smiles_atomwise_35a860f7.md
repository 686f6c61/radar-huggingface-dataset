# bisectgroup/NovoMolGen_qwen3_157m_smiles_atomwise_35a860f7

## Resumen

NovoMolGen es un modelo de lenguaje quimico preentrenado orientado a la generacion de moleculas, desarrollado por bisectgroup. Se trata de un checkpoint de la familia NovoMolGen basado en la arquitectura Qwen3, con 158.240.256 parametros totales y una dimension de modelo (d_model) de 768. El modelo esta especializado en representaciones SMILES con tokenizacion atomwise, lo que lo hace adecuado para tareas de generacion molecular y diseno de farmacos asistido por IA.

La particularidad tecnica mas relevante es que todos los modelos NovoMolGen se entrenan bajo parameterizacion de actualizacion maxima (muP, maximal-update parameterization) con anchura base d_base = 384. Esto implica que la lectura de logits requiere un multiplicador de escala (logit_mult = 384 / d_model = 0.5 para este checkpoint) que debe aplicarse obligatoriamente para obtener una temperatura efectiva correcta durante el muestreo. Cargar el modelo con AutoModelForCausalLM sin este ajuste produce logits con temperatura incorrecta.

El modelo se distribuye bajo licencia Apache 2.0 en formato safetensors, es compatible con transformers y text-generation-inference, y esta pensado para su uso en pipelines de generacion molecular dentro de entornos de investigacion quimica y descubrimiento de farmacos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3) |
| Parametros totales | 158.240.256 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de dominio quimico, no de lenguaje natural) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Qwen3, un transformer decoder-only con atencion por grupos (GQA) y mecanismos de atencion rotatoria (RoPE), adaptada al dominio de la quimica mediante tokenizacion atomwise sobre cadenas SMILES. La dimension del modelo es d_model = 768, coherente con los 158 millones de parametros reportados en los metadatos del Hub.

El entrenamiento se realiza bajo parameterizacion muP (maximal-update parameterization) con anchura base d_base = 384. Esta tecnica permite transferir hiperparametros optimos entre anchuras de modelo sin reajuste, pero exige aplicar un multiplicador de lectura de logits (logit_mult = 384 / d_model) en tiempo de inferencia para preservar la temperatura efectiva. Para este checkpoint, logit_mult = 0.5. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Generacion de moleculas en representacion SMILES con tokenizacion atomwise.
- Modelado de lenguaje quimico autoregresivo para muestreo de estructuras moleculares.
- Compatibilidad con la libreria transformers y con text-generation-inference.
- Integracion con el ecosistema NovoMolGen mediante la funcion load_novomolgen, que instala automaticamente el hook de escalado muP.
- No se dispone de informacion sobre soporte de tool calling, agentes, razonamiento multi-paso ni capacidades multilingues en lenguaje natural.

## Casos de uso

- Generacion de moleculas candidatas para descubrimiento de farmacos: el modelo muestrea cadenas SMILES validas que pueden filtrarse posteriormente por propiedades fisicoquimicas (Lipinski, QED, sintetizabilidad) en un pipeline de cribado virtual.
- Aumento de datos en quimioinformatica: generar moleculas sinteticas para ampliar datasets de entrenamiento de modelos predictivos de propiedades (ADMET, toxicidad, solubilidad).
- Exploracion de espacio quimico en investigacion academica: muestrear regiones del espacio SMILES para estudiar distribuciones de estructuras y sesgos del modelo.
- Fine-tuning especifico de dominio: al ser un checkpoint preentrenado bajo muP, sirve como base para ajuste fino en familias concretas de compuestos (por ejemplo, inhibidores de cinasas o compuestos heterociclicos).
- Generacion condicionada en pipelines de diseno molecular: integrado en bucles de optimizacion donde un modelo de recompensa puntua las moleculas generadas y se re-muestrea.
- Evaluacion comparativa de modelos quimicos: como referencia de 158M parametros en estudios de escalado bajo muP frente a checkpoints de mayor anchura de la misma familia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 0,32 GB solo para pesos (158M parametros x 2 bytes), mas overhead de activaciones y cache KV; en la practica, menos de 1 GB para secuencias cortas.
- VRAM estimada en cuantizacion de 8 bits: aproximadamente 0,16 GB para pesos.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) es sobradamente suficiente; tambien cabe en CPU para inferencia por lotes pequenos.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con al menos 2 GB de VRAM.
- Opciones de despliegue: transformers (via load_novomolgen), text-generation-inference; no se confirma soporte nativo de llama.cpp, Ollama o vLLM en la informacion disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| NovoMolGen_qwen3_157m_smiles_atomwise | 158M | no disponible | Apache 2.0 | Hugging Face (bisectgroup) |
| Alternativas de generacion molecular (p. ej. ChemGPT, MolGPT) | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos comparativos de rendimiento frente a otros modelos de generacion molecular en la informacion proporcionada.

## Limitaciones y advertencias

- El muestreo directo con AutoModelForCausalLM sin aplicar el multiplicador muP (logit_mult = 0.5 para d_model = 768) produce logits con temperatura efectiva incorrecta; es obligatorio usar load_novomolgen o aplicar manualmente el escalado.
- No se dispone de informacion sobre sesgos del modelo, tasas de validez de SMILES generados ni riesgo de alucinacion quimica (moleculas invalidas o no sintetizables).
- No se especifica la longitud de contexto soportada, lo que limita el diseno de pipelines con moleculas grandes o multiples SMILES concatenados.
- El modelo es de dominio quimico; no debe esperarse capacidad de lenguaje natural ni multilingue.
- Aunque la licencia es Apache 2.0 (permite uso comercial), no se documentan restricciones adicionales ni condiciones de atribucion especificas en la model card.
- El checkpoint tiene 0 descargas y 0 likes en el Hub en el momento de la consulta, por lo que no existe validacion comunitaria publica de su calidad.

## Enlaces

- Hugging Face: https://huggingface.co/bisectgroup/NovoMolGen_qwen3_157m_smiles_atomwise_35a860f7
