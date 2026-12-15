# bisectgroup/NovoMolGen_qwen3_5m_smiles_gpe_0588896a

## Resumen

NovoMolGen es una familia de modelos de lenguaje químico de tipo "chemical language model" entrenados para generar representaciones moleculares en formato SMILES. Este checkpoint concreto, `NovoMolGen_qwen3_5m_smiles_gpe_0588896a`, es un modelo de 4,9 millones de parametros con arquitectura Qwen3 adaptada al dominio quimico, publicado por el grupo bisectgroup bajo licencia Apache 2.0.

El modelo resuelve el problema de la generacion de moleculas validas y plausibles mediante modelado autoregresivo de cadenas SMILES, una tarea relevante en descubrimiento de farmacos y diseno computacional de materiales. Su interes tecnico radica en que se ha entrenado bajo maximal-update parameterization (muP) con ancho base `d_base = 384`, lo que impone un requisito critico de escalado del readout: para este checkpoint (`d_model = 192`) el multiplicador de logits es `384 / 192 = 2`, y debe aplicarse mediante el cargador `load_novomolgen` para no distorsionar la temperatura efectiva del muestreo.

El checkpoint se publico en diciembre de 2026, tiene un tamano de repositorio de 0,3 GB y, en el momento de la consulta, no registraba descargas ni likes en el Hub. Se distribuye en formato safetensors compatible con `transformers` y con text-generation-inference.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal tipo Qwen3 (adaptada a dominio quimico, entrenada con muP) |
| Parametros totales | 4.922.304 (~4,9 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el repo solo contiene safetensors en precision original) |
| Idiomas soportados | no disponible (dominio: SMILES quimicos) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura transformer causal de tipo Qwen3 con `d_model = 192`, reutilizando el tokenizador y los bloques de atencion de la familia Qwen3 pero adaptados al vocabulario SMILES. El entrenamiento se realizo bajo maximal-update parameterization (muP) con ancho base `d_base = 384`, una tecnica que permite transferir hiperparametros optimos entre anchos de modelo y estabilizar el escalado de learning rates. Como consecuencia, la capa de lectura (readout) debe escalarse con `logit_mult = 384 / d_model`; en este checkpoint concreto ese factor vale 2.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del corpus quimico (por ejemplo, ChEMBL, ZINC o PubChem), ni sobre si se aplicaron tecnicas de RLHF, DPO o ajuste fino supervisado adicional. El sufijo `gpe` del identificador sugiere algun tipo de preentrenamiento especifico, pero la model card no lo documenta. Tampoco se detallan innovaciones como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion autoregresiva de cadenas SMILES correspondientes a moleculas quimicas.
- Modelado de lenguaje de dominio especifico (chemical language modeling) para tareas de generacion, completado y puntuacion de secuencias SMILES.
- Compatibilidad con el ecosistema `transformers` (clase `AutoModelForCausalLM`) y con text-generation-inference.
- Carga mediante el helper `load_novomolgen`, que instala automaticamente el hook de escalado muP del readout.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, vision, audio ni modo de pensamiento.
- Capacidades multilingues: no disponibles; el dominio es exclusivamente notacion SMILES.

## Casos de uso

- Generacion de moleculas candidatas en descubrimiento de farmacos: el modelo muestrea SMILES validos que pueden filtrarse posteriormente con descriptores quimicos (Lipinski, QED, sintetizabilidad) para priorizar candidatos en fases tempranas de screening virtual.
- Aumento de datos para modelos predictivos de propiedades: generar moleculas sinteticas plausibles para ampliar datasets de entrenamiento de modelos de ADMET, toxicidad o solubilidad cuando los datos experimentales son escasos.
- Exploracion de espacio quimico en diseno de materiales: muestrear estructuras organicas fuera de los conjuntos habituales para identificar candidatos en aplicaciones de baterias, polimeros o liquidos ionicos.
- Puntuacion de likelihood de SMILES: usar el modelo como estimador de probabilidad para rankear o filtrar bibliotecas quimicas existentes segun su ajuste a la distribucion aprendida.
- Fine-tuning de dominio: al ser un checkpoint preentrenado de solo 4,9 M de parametros, es viable reentrenarlo en GPU consumer sobre conjuntos quimicos especificos (por ejemplo, una familia de compuestos o una patente concreta).
- Prototipado en pipelines de quimioinformatica: integrar el modelo via `transformers` o TGI en flujos de generacion masiva de SMILES con validacion mediante RDKit, aprovechando su bajo coste computacional.
- Investigacion en parameterizacion muP: servir como caso de estudio reproducible de transferencia de hiperparametros entre anchos en modelos de dominio cientifico.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 20 MB de pesos (4,9 M de parametros), mas overhead de activaciones y cache KV; cabe holgadamente en cualquier GPU.
- VRAM estimada en fp16/bf16: aproximadamente 10 MB de pesos.
- GPU recomendadas: cualquier GPU consumer (RTX 3060, RTX 4090), GPU de datacenter (A100, H100) o incluso CPU para inferencia por lotes pequenos; el modelo no requiere hardware especializado.
- Cabe en GPU consumer sin ninguna restriccion practica; tambien en Apple Silicon y en CPU.
- Opciones de despliegue: `transformers` con el helper `load_novomolgen` (obligatorio para aplicar el escalado muP del readout), text-generation-inference (el repo incluye el tag `text-generation-inference` y `endpoints_compatible`). No se documenta soporte GGUF ni llama.cpp.
- Latencia y throughput estimados: no disponibles; por el tamano del modelo se espera latencia de milisegundos por token en GPU consumer, pero no hay mediciones publicadas.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables en la documentacion proporcionada. Como referencia cualitativa, dentro de la categoria de chemical language models existen alternativas conocidas como ChemGPT, MolGPT o la familia MolT5, pero no se han encontrado datos en la informacion disponible para establecer una comparativa con cifras verificables.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| NovoMolGen_qwen3_5m_smiles_gpe_0588896a | 4,9 M | no disponible | Apache 2.0 | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Requisito critico de muP: si se carga directamente con `AutoModelForCausalLM` sin aplicar el multiplicador `logit_mult = 384 / 192 = 2`, la temperatura efectiva del muestreo sera incorrecta y la calidad de las moleculas generadas se degradara. Debe usarse `load_novomolgen`.
- Riesgo de generar SMILES sintacticamente invalidos o quimicamente inestables; se recomienda validacion obligatoria con RDKit u otra libreria de quimioinformatica antes de cualquier uso downstream.
- Sesgos potenciales derivados del corpus de entrenamiento (no documentado): el modelo puede sobrerrepresentar clases quimicas frecuentes en las bases de datos de origen y pobremente representar quimica organometalica, inorganica o macromoleculas.
- El modelo no tiene capacidades de razonamiento general, dialogo, codigo ni multilingues; su uso fuera del dominio SMILES no es adecuado.
- Al ser un checkpoint preentrenado de muy bajo numero de descargas y sin benchmarks publicados, no hay evidencia empirica de su calidad en produccion; se recomienda evaluacion propia antes de adoptarlo.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar si el entrenamiento bajo muP o el uso de datos de origen imponen obligaciones adicionales no documentadas en la model card.
- No se documenta la longitud de contexto soportada, lo que limita el diseno de aplicaciones que requieran secuencias SMILES largas (por ejemplo, peptidos o polimeros).

## Enlaces

- Hugging Face: https://huggingface.co/bisectgroup/NovoMolGen_qwen3_5m_smiles_gpe_0588896a
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion disponible.
