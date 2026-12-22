# bisectgroup/NovoMolGen_qwen3_300m_smiles_atomwise_bcbd8412

## Resumen

NovoMolGen_qwen3_300m_smiles_atomwise_bcbd8412 es un modelo de lenguaje quimico preentrenado de tipo causal, construido sobre la arquitectura Qwen3 y especializado en generacion de moleculas representadas como cadenas SMILES. Lo desarrolla el grupo bisectgroup y se distribuye bajo licencia Apache 2.0. Con 298.415.360 parametros totales (aproximadamente 300 millones), se posiciona como un modelo compacto orientado a tareas de diseno molecular y quimica computacional.

El checkpoint ha sido entrenado bajo parametrizacion de actualizacion maxima (muP) con anchura base d_base = 384, y la model card advierte de forma explicita de que la lectura de logits requiere un multiplicador de escala (logit_mult = 384 / d_model = 0.375 para este checkpoint con d_model = 1024). Esta advertencia es critica para la inferencia correcta: cargar el modelo con AutoModelForCausalLM sin aplicar el escalado produce una temperatura efectiva incorrecta.

Su relevancia practica radica en que ofrece un modelo de generacion molecular pequeno, con pesos en safetensors y compatible con la libreria transformers, pensado para experimentacion en generacion de moleculas y como base para ajuste fino en tareas quimicas especificas. El repositorio ocupa 17,9 GB, muy por encima de lo que corresponderia a los pesos de 300 millones de parametros, lo que sugiere la presencia de multiples artefactos o revisiones en el mismo repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal basado en Qwen3, entrenado con muP (d_base = 384, d_model = 1024) |
| Parametros totales | 298.415.360 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos nativos en safetensors; no se documentan cuantizaciones GGUF/AWQ/GPTQ) |
| Idiomas soportados | no disponible (modelo de dominio quimico, no orientado a lenguaje natural) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Dimension del modelo (d_model) | 1024 |
| Multiplicador de lectura muP | 0.375 (384 / 1024) |
| Libreria | transformers |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Qwen3, un transformer causal con atencion por grupos (GQA) y mecanismos de normalizacion propios de la familia, adaptado aqui a un tamano de 300 millones de parametros con d_model = 1024. La innovacion tecnica principal es su entrenamiento bajo parametrizacion de actualizacion maxima (muP), que permite transferir hiperparametros optimos entre anchuras de modelo. Como consecuencia, la lectura final de logits debe escalarse por el factor 384 / d_model, que para este checkpoint es 0.375.

No se dispone de informacion publicada sobre el numero de tokens de entrenamiento, la composicion del dataset, ni sobre si se aplicaron tecnicas de RLHF o DPO. La especializacion quimica se deduce de las etiquetas del modelo (chemistry, molecular-generation) y del sufijo smiles_atomwise del identificador, que indica que el modelo opera sobre representaciones SMILES, presumiblemente con una tokenizacion atomica o atom-wise. La carga correcta debe realizarse mediante la funcion load_novomolgen, que instala automaticamente el hook de escalado de logits de muP.

## Capacidades

- Generacion de texto en el dominio de cadenas SMILES para representar moleculas.
- Generacion molecular condicionada por prefijos o prompts quimicos.
- Modelado de lenguaje quimico: prediccion de la siguiente unidad atomica en una cadena SMILES.
- Compatibilidad con la libreria transformers y con text-generation-inference (endpoints_compatible).
- No se documenta soporte de tool calling, function calling ni agentes.
- No se documenta modo de razonamiento (thinking) ni capacidades de vision o audio.
- No se documenta soporte multilingue ni capacidades de lenguaje natural general.

## Casos de uso

- Generacion de moleculas candidatas para cribado virtual: el modelo puede muestrear cadenas SMILES validas que se filtran despues por propiedades fisicoquimicas, acelerando la generacion de bibliotecas combinatorias para docking o simulacion.
- Ajuste fino para diseno de moleculas con propiedades objetivo: al ser un modelo de 300 millones de parametros, es viable reentrenarlo o hacer LoRA sobre conjuntos quimicos especificos (por ejemplo, inhibidores de una diana concreta) con recursos modestos.
- Complemento de pipelines de quimica computacional: integrado como generador de estructuras en un flujo que valida con RDKit, calcula descriptores y prioriza candidatos.
- Generacion condicionada por esqueleto o fragmento: el formato SMILES permite prefijar un fragmento y dejar que el modelo complete el resto de la molecula, util en optimizacion de leads.
- Experimentacion en parametrizacion muP: sirve como caso de estudio para reproducir y validar las reglas de escalado de muP en modelos de dominio cientifico.
- Modelo base para investigacion en modelos de lenguaje quimico: punto de partida para comparar tokenizaciones atomicas frente a tokenizaciones BPE en generacion molecular.
- Servicio de generacion via text-generation-inference: al estar marcado como endpoints_compatible, puede desplegarse detras de una API de generacion de texto para herramientas internas de quimica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (FP32): aproximadamente 1,2 GB solo para pesos, mas overhead de activaciones y KV cache; en BF16/FP16 se reduce a unos 0,6 GB de pesos.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM es suficiente para inferencia en BF16; modelos como RTX 3060, RTX 4090, A100 o H100 pueden ejecutarlo sin problemas.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer moderna con 4 GB o mas de VRAM, incluida una GTX 1650 o superior.
- Opciones de despliegue: transformers (con load_novomolgen para aplicar el escalado muP), text-generation-inference (marcado endpoints_compatible). No se documentan soportes de llama.cpp, Ollama ni vLLM.
- Latencia y throughput estimados: no disponibles. Al tratarse de un modelo de 300 millones de parametros, la latencia por token en GPU consumer deberia ser de milisegundos, pero no hay datos publicados.
- Nota sobre almacenamiento: el repositorio ocupa 17,9 GB, por lo que conviene descargar solo los archivos necesarios mediante la funcion download_revision.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Dominio | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NovoMolGen_qwen3_300m_smiles_atomwise | 298,4 M | no disponible | Quimica (SMILES) | Apache 2.0 | Hugging Face |
| Qwen3 base (familia) | desde 0,6 B | no disponible | Lenguaje general | Apache 2.0 | Hugging Face |
| MolT5 / modelos quimicos tipo T5 | no disponible | no disponible | Quimica | variable | Hugging Face |
| ChemGPT | no disponible | no disponible | Quimica (SMILES) | variable | Hugging Face |

Los modelos comparables de generacion molecular en SMILES (ChemGPT, MolT5, entre otros) no tienen datos de parametros o contexto confirmados en la informacion disponible, por lo que la comparativa numerica no puede completarse. La principal diferencia de NovoMolGen es su entrenamiento bajo muP y su base en la arquitectura Qwen3, que facilita la integracion con el ecosistema transformers y text-generation-inference.

## Limitaciones y advertencias

- Escalado muP obligatorio: cargar el modelo directamente con AutoModelForCausalLM sin aplicar logit_mult = 0.375 produce logits con temperatura efectiva incorrecta. Es imprescindible usar load_novomolgen.
- Riesgo de alucinacion quimica: como modelo generativo de SMILES, puede producir cadenas sintacticamente invalidas o estructuras quimicamente inverosimiles; se requiere validacion con RDKit u otra herramienta antes de cualquier uso.
- Sesgos de dominio: el modelo esta entrenado exclusivamente sobre datos quimicos; no es adecuado para lenguaje natural general ni para tareas fuera de su dominio.
- Idiomas: no se documenta soporte de idiomas naturales.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene revisar las condiciones de los datos de entrenamiento, no documentadas.
- Contexto: no se publica la longitud de contexto, lo que dificulta planificar tareas con moleculas grandes o multiples moleculas en un mismo prompt.
- Proyecto de baja adopcion: 12 descargas y 0 likes en el momento de la ficha; el soporte comunitario y la documentacion adicional son limitados.
- Repositorio de gran tamano (17,9 GB) frente a los pesos del modelo, lo que puede complicar la descarga y el almacenamiento en entornos con espacio limitado.

## Enlaces

- Hugging Face: https://huggingface.co/bisectgroup/NovoMolGen_qwen3_300m_smiles_atomwise_bcbd8412
- No se han encontrado otros enlaces (paper, blog, repositorio o demo) en la informacion disponible.
