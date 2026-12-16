# bisectgroup/NovoMolGen_qwen3_12m_smiles_atomwise_7dbaabbe

## Resumen

NovoMolGen_qwen3_12m_smiles_atomwise_7dbaabbe es un checkpoint preentrenado de un modelo de lenguaje quimico de la familia NovoMolGen, desarrollado por bisectgroup. Se trata de un modelo causal de generacion de texto basado en la arquitectura Qwen3, con 11,8 millones de parametros, especializado en generacion de moleculas representadas como cadenas SMILES mediante una tokenizacion atomwise (token a nivel de atomo). El modelo se distribuye bajo licencia Apache 2.0 en formato safetensors y es compatible con la libreria transformers y con text-generation-inference.

Su relevancia radica en que aplica la parametrizacion maximal-update (muP) con una anchura base de 384, lo que permite escalar el modelo a distintos tamanos manteniendo hiperparametros de entrenamiento transferibles. Para este checkpoint, con d_model = 256, el multiplicador de lectura muP es 1,5 (384 / 256), un detalle critico que debe aplicarse al muestrear; de lo contrario, la temperatura efectiva de los logits sera incorrecta. El modelo esta pensado para investigacion en generacion molecular y no para tareas generales de texto.

El modelo no declara idiomas soportados ni datos de entrenamiento detallados en la informacion disponible, y su repo ocupa 0,6 GB. No se han publicado resultados de benchmarks ni cifras de descargas o likes en el momento de redactar esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal basado en Qwen3, con parametrizacion muP (d_base = 384, d_model = 256) |
| Parametros totales | 11.847.616 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Tokenizacion | atomwise sobre cadenas SMILES |
| Multiplicador de lectura muP | 1,5 (384 / 256) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Qwen3, un transformer causal de decodificacion, configurado con una anchura de modelo d_model = 256 y 11,8 millones de parametros. Se entrena bajo parametrizacion maximal-update (muP) con anchura base d_base = 384, lo que implica que la salida de logits debe escalarse por 384 / d_model = 1,5 en este checkpoint. La tokenizacion es atomwise sobre cadenas SMILES, es decir, cada token representa un atomo o simbolo quimico de la representacion molecular, lo que condiciona tanto la longitud efectiva de las secuencias como la distribucion de probabilidad sobre el espacio quimico.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni sobre si se aplicaron tecnicas de RLHF, DPO o ajuste por instrucciones. Tampoco se documentan innovaciones adicionales como decodificacion especulativa o atencion lineal. El unico mecanismo tecnico destacable documentado es la escala muP del readout, que debe instalarse mediante la funcion `load_novomolgen` para garantizar una temperatura efectiva correcta.

## Capacidades

- Generacion de texto especializada en cadenas SMILES para diseno molecular.
- Generacion de moleculas validas bajo tokenizacion atomwise.
- Modelado de lenguaje causal autoregresivo sobre el espacio quimico.
- Compatibilidad con transformers y text-generation-inference.
- Soporte de la escala muP mediante `load_novomolgen` (hook de readout).
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, vision, audio ni modo thinking.
- Capacidades multilingues: no disponibles (el dominio es notacion SMILES, no lenguaje natural).

## Casos de uso

- Generacion de moleculas candidatas para cribado virtual: el modelo puede muestrear cadenas SMILES validas que se filtran posteriormente por propiedades fisicoquimicas (peso molecular, logP, reglas de Lipinski) antes de pasar a docking o simulacion.
- Aumento de datos en quimioinformatica: generar moleculas sinteticas para ampliar datasets de entrenamiento de modelos de prediccion de propiedades, con la ventaja de que la tokenizacion atomwise preserva la estructura atomica.
- Exploracion de espacio quimico en investigacion de farmacos: muestrear variantes estructurales alrededor de scaffolds conocidos para priorizar sintesis experimental.
- Integracion en pipelines de generacion condicionada: al ser un modelo causal, puede condicionarse con prefijos SMILES para generar derivados o completar fragmentos moleculares.
- Prototipado rapido en investigacion academica: con 11,8 millones de parametros y 0,6 GB de repo, es viable ejecutarlo en GPU de consumo para experimentos de generacion molecular.
- Evaluacion de tecnicas muP: sirve como caso de estudio para validar la transferencia de hiperparametros entre anchuras d_model bajo muP, dado que el checkpoint documenta explicitamente el multiplicador 1,5.
- Generacion de librerias combinatorias: producir conjuntos de moleculas para analisis de relaciones estructura-actividad (SAR) en entornos de descubrimiento temprano.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (fp32): aproximadamente 47 MB solo de pesos (11,8 M x 4 bytes), mas overhead de activaciones y KV cache; cabe holgadamente en cualquier GPU.
- VRAM estimada en fp16/bf16: aproximadamente 24 MB de pesos; el cuello de botella real es la longitud de secuencia SMILES y el tamano de batch.
- GPU recomendadas: cualquier GPU consumer (RTX 3060, RTX 4090) o profesional (A100, H100) es sobrada para este tamano; el modelo no requiere GPU de datacenter.
- Cabe en GPU consumer y en CPU; en CPU la latencia dependera de la longitud de generacion.
- Opciones de despliegue: transformers (via `load_novomolgen`), text-generation-inference (tag `text-generation-inference` y `endpoints_compatible`), y potencialmente llama.cpp/Ollama si se convierte a GGUF (no documentado).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| NovoMolGen_qwen3_12m_smiles_atomwise (este) | 11,8 M | no disponible | Apache 2.0 | Hugging Face | Tokenizacion atomwise SMILES, muP |
| Modelos quimicos tipo ChemGPT / MolGPT | no disponible | no disponible | no disponible | no disponible | No se dispone de datos verificados en la informacion proporcionada |
| Alternativas Qwen3 de menor tamano | no disponible | no disponible | no disponible | no disponible | No se dispone de datos verificados en la informacion proporcionada |

No se dispone de datos suficientes en la informacion proporcionada para establecer una comparativa cuantitativa con alternativas concretas.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; al entrenarse sobre datos quimicos, puede reflejar sesgos de la distribucion del dataset de entrenamiento (por ejemplo, sobrerrepresentacion de ciertas familias de compuestos).
- Riesgo de alucinacion: alto en el sentido de que puede generar cadenas SMILES sintacticamente validas pero quimicamente inestables o no sintetizables; se requiere validacion con RDKit u otras herramientas.
- Limitaciones de contexto o idioma: la longitud de contexto no esta documentada; el dominio es notacion SMILES, no lenguaje natural, por lo que no debe usarse para tareas de texto general.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribucion y sin garantia; revisar obligaciones de aviso de licencia.
- Caveat critico para produccion: no muestrear con `AutoModelForCausalLM` directamente sin aplicar el multiplicador muP (1,5 para d_model = 256); usar siempre `load_novomolgen` para instalar el hook de readout, o la temperatura efectiva sera incorrecta.
- El modelo es un checkpoint preentrenado, no ajustado por instrucciones; no se debe esperar seguimiento de instrucciones en lenguaje natural.
- Repo sin descargas ni likes en el momento de la ficha; madurez y soporte comunitario no verificables.

## Enlaces

- Hugging Face: https://huggingface.co/bisectgroup/NovoMolGen_qwen3_12m_smiles_atomwise_7dbaabbe
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion proporcionada.
