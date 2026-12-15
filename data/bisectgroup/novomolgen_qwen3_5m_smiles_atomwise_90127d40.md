# bisectgroup/NovoMolGen_qwen3_5m_smiles_atomwise_90127d40

## Resumen

NovoMolGen es una familia de modelos de lenguaje quimico preentrenados orientados a la generacion de moleculas representadas como cadenas SMILES. El checkpoint `NovoMolGen_qwen3_5m_smiles_atomwise_90127d40`, publicado por el grupo bisectgroup, instancia la variante `qwen3` con aproximadamente 4,76 millones de parametros y una anchura de modelo (`d_model`) de 192. Su proposito es servir como base para tareas de generacion molecular, cribado virtual y diseno de moleculas asistido por modelos de lenguaje.

El modelo se entrena bajo parametrizacion de actualizacion maxima (muP) con anchura base `d_base = 384`, lo que permite escalar hiperparametros de forma transferible entre distintos tamanos de la familia. Un detalle critico es que la lectura de logits requiere aplicar un multiplicador muP (`logit_mult = 384 / d_model = 2` en este checkpoint) que el cargador `load_novomolgen` instala automaticamente; usar `AutoModelForCausalLM` directamente produce temperaturas efectivas incorrectas.

Es relevante ahora porque los modelos de lenguaje quimico de escala reducida permiten entrenamiento e inferencia en hardware modesto, facilitando experimentacion academica y despliegues especializados en descubrimiento de farmacos y materiales, un area donde los LLM generalistas presentan un rendimiento limitado en sintaxis SMILES valida.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Qwen3 (causal LM) |
| Parametros totales | 4.755.840 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo especializado en SMILES) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Qwen3, un transformer decoder-only con atencion causal estandar, adaptada a un regimen de escala muy reducido (4,76 M de parametros, `d_model = 192`). Se entrena bajo parametrizacion muP con anchura base 384, lo que implica que los hiperparametros optimos (learning rate, inicializacion, escalado de logits) son transferibles a otros anchos de la familia NovoMolGen. La lectura final de logits se escala por `384 / d_model`, un factor que debe aplicarse en inferencia para preservar la temperatura efectiva.

La especializacion quimica se refleja en la denominacion `smiles_atomwise`, que sugiere tokenizacion atomo a atomo de cadenas SMILES, aunque la model card no detalla la composicion del dataset de entrenamiento, el numero de tokens vistos ni si se emplearon tecnicas de RLHF o DPO. No se documentan innovaciones adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto autoregresiva especializada en cadenas SMILES de moleculas.
- Generacion molecular condicionada por prefijos o prompts quimicos.
- Modelado de lenguaje sobre vocabulario quimico atomo a atomo.
- Compatible con la libreria `transformers` y con text-generation-inference (tag `endpoints_compatible`).
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles; el dominio es SMILES, no lenguaje natural.
- Capacidades especiales (vision, audio, thinking mode): no disponibles.

## Casos de uso

- Generacion de moleculas candidatas en cribado virtual: el modelo puede muestrear cadenas SMILES validas condicionadas a un prefijo estructural, sirviendo como generador previo a filtros de docking o propiedades ADME.
- Aumento de datos para quimioinformatica: generar variantes SMILES de una familia quimica para ampliar datasets de entrenamiento de modelos de propiedad o toxicidad.
- Exploracion de espacio quimico en investigacion academica: con 4,76 M de parametros, cabe en una GPU consumer y permite experimentar con tecnicas de muestreo, temperatura y decodificacion restringida sin gran infraestructura.
- Fine-tuning especifico de dominio: al ser un checkpoint preentrenado bajo muP, sirve como base para ajuste fino en subdominios (por ejemplo, moleculas con scaffolds concretos) transfiriendo hiperparametros desde la anchura base 384.
- Integracion en pipelines de descubrimiento de farmacos: el tag `endpoints_compatible` permite desplegarlo tras una API compatible con TGI y encadenarlo con validadores de validez SMILES y predictores de propiedades.
- Prototipado de modelos de lenguaje quimico: util como referencia didactica para estudiar el efecto de muP en modelos pequenos y comparar estrategias de tokenizacion atomo a atomo.
- Generacion condicionada en diseno de materiales: prompts con motivos estructurales para proponer variantes de ligandos o compuestos organicos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 20 MB de pesos, mas overhead de activaciones y cache KV; en la practica cabe en cualquier GPU con 1 GB o mas.
- GPU recomendadas: cualquier GPU consumer (RTX 3060, RTX 4090), asi como A100 o H100 para despliegues por lotes; tambien es viable en CPU.
- Cabe en GPU consumer: si, en practicamente cualquier modelo con soporte CUDA.
- Opciones de despliegue: `transformers` con el cargador `load_novomolgen` (obligatorio para aplicar el escalado muP), text-generation-inference (tag `endpoints_compatible`), y en principio llama.cpp u Ollama si se convierte a GGUF, aunque no se documenta soporte oficial.
- Latencia y throughput estimados: no disponibles; por el tamano (4,76 M de parametros) se espera una latencia muy baja por token en GPU consumer, pero no hay cifras publicadas.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de una comparativa publicada con otros modelos de lenguaje quimico (por ejemplo, variantes de ChemGPT, MolGPT o modelos SMILES basados en GPT-2). La informacion disponible solo permite comparar parametros y licencia frente a alternativas genericas:

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| NovoMolGen qwen3 5m | 4,76 M | no disponible | apache-2.0 | Especializado en SMILES, muP |
| Modelos de lenguaje quimico tipo GPT-2 pequeno | orden de 10-100 M | no disponible | variable | No verificado en esta ficha |
| LLM generalistas (Qwen3, Llama) | miles de millones | 32k+ | variable | No especializados en SMILES |

## Limitaciones y advertencias

- Riesgo de generar cadenas SMILES sintacticamente invalidas o quimicamente inestables; se recomienda validacion con RDKit antes de cualquier uso downstream.
- El escalado muP de logits es obligatorio: usar `AutoModelForCausalLM` sin el hook de `load_novomolgen` produce temperaturas efectivas incorrectas y muestras sesgadas.
- Sesgos conocidos: no disponibles; al entrenarse sobre un dataset quimico no documentado, puede sobrerrepresentar clases de moleculas presentes en el corpus.
- Limitaciones de contexto e idioma: la longitud de contexto no esta documentada y el modelo no maneja lenguaje natural fuera de SMILES.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar la procedencia de los datos de entrenamiento, no detallada en la model card.
- Caveat de produccion: el checkpoint tiene 0 descargas y 0 likes en el Hub y fue creado en diciembre de 2026; no hay evidencia publica de validacion externa ni de calidad de generacion.
- El codigo de carga referenciado (`src.utils.runtime`) no parece estar incluido en el repositorio del modelo, por lo que el usuario debe obtenerlo del repositorio del proyecto NovoMolGen.

## Enlaces

- Hugging Face: https://huggingface.co/bisectgroup/NovoMolGen_qwen3_5m_smiles_atomwise_90127d40
- Repositorio del proyecto NovoMolGen: no disponible en la informacion proporcionada
- Paper o blog del modelo: no disponible en la informacion proporcionada
- Demo: no disponible en la informacion proporcionada
