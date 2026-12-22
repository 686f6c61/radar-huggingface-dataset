# bisectgroup/NovoMolGen_qwen3_300m_smiles_atomwise_92dbec4c

## Resumen

NovoMolGen (`qwen3_300m_smiles_atomwise_92dbec4c`) es un modelo de lenguaje quimico preentrenado por bisectgroup, construido sobre la arquitectura Qwen3, orientado a la generacion de moleculas representadas como cadenas SMILES con tokenizacion atomwise. El checkpoint tiene 298.415.360 parametros y se distribuye en formato safetensors bajo licencia Apache 2.0, con integracion para la libreria `transformers` y compatibilidad con text-generation-inference.

Su relevancia tecnica principal es el uso de maximal-update parameterization (muP) con anchura base `d_base = 384`: los logits deben escalarse por `logit_mult = 384 / d_model = 0.375` para este checkpoint (`d_model = 1024`). Si se carga directamente con `AutoModelForCausalLM` sin aplicar ese multiplicador, la temperatura efectiva del muestreo es incorrecta. Por ello el autor exige cargar mediante `load_novomolgen`, que instala el hook de escalado automaticamente.

El modelo esta especializado en generacion de moleculas y no es un modelo de proposito general: su pipeline es `text-generation`, pero el dominio declarado en las etiquetas es quimica y generacion molecular. No se dispone de datos sobre idiomas soportados ni de resultados de benchmarks publicados en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal tipo Qwen3 (text-generation), con parameterizacion muP |
| Parametros totales | 298.415.360 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |
| Anchura del modelo (d_model) | 1024 |
| Anchura base muP (d_base) | 384 |
| Multiplicador de logits muP | 0.375 (384 / 1024) |
| Tamano del repositorio | 17.9 GB |
| Libreria | transformers |
| Pipeline | text-generation |
| Descargas / likes | 12 / 0 |
| Fecha de creacion | 2026-12-22 |
| Fecha de actualizacion | 2026-12-22 |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Qwen3, un transformer causal de tipo decoder-only para generacion de texto, adaptado al dominio quimico mediante tokenizacion atomwise sobre cadenas SMILES. El checkpoint esta etiquetado como preentrenado (`Pretrained NovoMolGen chemical language model checkpoint`) y se entrena bajo maximal-update parameterization (muP), una tecnica que permite transferir hiperparametros optimos entre anchuras de modelo y que en este caso obliga a escalar los logits de salida por `384 / d_model`.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF o DPO, ni sobre innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal. La unica innovacion documentada explicitamente es el mecanismo de readout scaling de muP y su implementacion mediante el hook de `load_novomolgen`. El sufijo `92dbec4c` del identificador sugiere un hash de configuracion o experimento, pero no se detalla su significado.

## Capacidades

- Generacion de moleculas en representacion SMILES con tokenizacion atomwise.
- Modelado de lenguaje quimico: el modelo predice la siguiente unidad atomica en una secuencia SMILES.
- Generacion de texto autoregresiva mediante el pipeline `text-generation` de `transformers`.
- Compatibilidad con text-generation-inference (TGI) y con endpoints compatibles, segun las etiquetas del repositorio.
- Carga mediante `load_novomolgen`, que aplica automaticamente el escalado de logits muP.
- No se documenta soporte de tool calling, function calling, razonamiento multi-paso, agentes, vision, audio ni modo de razonamiento extendido.
- Capacidades multilingues: no disponible.

## Casos de uso

- Generacion de candidatos moleculares en cribado virtual: el modelo muestrea secuencias SMILES validas que pueden filtrarse por propiedades fisicoquimicas antes de sintesis o simulacion, aprovechando su entrenamiento especifico en lenguaje quimico.
- Exploracion de espacio quimico en descubrimiento de farmacos: generacion de bibliotecas de moleculas diversas a partir de prompts SMILES parciales para alimentar pipelines de docking o prediccion de actividad.
- Aumento de datos para modelos predictivos de quimica: sintetizar moleculas adicionales para entrenar o validar modelos de propiedades (solubilidad, toxicidad, afinidad) cuando el dataset real es limitado.
- Diseno de moleculas con restricciones de fragmento: dado un prefijo SMILES que representa un farmacoforo, completar la estructura respetando la sintaxis quimica aprendida por el tokenizador atomwise.
- Integracion en pipelines de generacion masiva via TGI: el checkpoint es compatible con text-generation-inference y endpoints compatibles, lo que permite desplegarlo como servicio HTTP para generar lotes de moleculas desde un orquestador.
- Investigacion en parameterizacion muP aplicada a dominios cientificos: el checkpoint sirve como caso de estudio reproducible de transferencia de hiperparametros entre anchuras (`d_base = 384`, `d_model = 1024`) en modelos de lenguaje especializados.
- Prototipado de modelos quimicos pequenos en entornos con recursos limitados: con ~298M parametros, es viable ajustarlo (fine-tuning) o ejecutarlo en una unica GPU consumer para experimentos academicos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (fp32): aproximadamente 1,2 GB solo para pesos (298M parametros x 4 bytes), mas overhead de activaciones y cache KV.
- VRAM estimada en fp16/bf16: aproximadamente 0,6 GB para pesos, mas overhead; cabe holgadamente en cualquier GPU consumer moderna.
- VRAM estimada en cuantizacion de 8 bits: aproximadamente 0,3 GB para pesos; en 4 bits, aproximadamente 0,15 GB. No se documentan formatos de cuantizacion especificos para este checkpoint.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM es suficiente para inferencia en fp16; RTX 3060, RTX 4090, A100 o H100 son validas, aunque el modelo es demasiado pequeno para aprovechar GPUs de datacenter.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer con soporte CUDA y al menos 4 GB de VRAM.
- Opciones de despliegue: `transformers` con `load_novomolgen` (obligatorio para el escalado muP), text-generation-inference (TGI) segun las etiquetas del repositorio, y endpoints compatibles. No se documenta soporte de llama.cpp, Ollama ni vLLM.
- Latencia y throughput estimados: no disponible.
- Nota de despliegue: el repositorio ocupa 17.9 GB, muy por encima de lo que ocupan los pesos (~1,2 GB en fp32), lo que sugiere la presencia de artefactos adicionales (posiblemente checkpoints intermedios o ficheros auxiliares) que conviene revisar antes de descargar.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Dominio | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NovoMolGen qwen3_300m_smiles_atomwise | 298M | no disponible | Quimica (SMILES) | Apache 2.0 | Hugging Face (12 descargas) |
| Qwen3 base (familia) | variable (incluye ~0.6B) | no disponible en esta ficha | Texto general | Apache 2.0 en la mayoria de variantes | Hugging Face |
| Modelos quimicos SMILES de proposito general | no disponible | no disponible | Quimica | variable | no disponible |

La comparativa con alternativas especificas de generacion molecular (por ejemplo, modelos basados en GPT-2 o LSTM entrenados en SMILES) no se puede completar con datos verificados en la informacion proporcionada. El modelo se distingue de la familia Qwen3 general por su especializacion quimica, su tokenizacion atomwise y el uso de muP con readout scaling obligatorio.

## Limitaciones y advertencias

- Carga incorrecta silenciosa: usar `AutoModelForCausalLM` sin aplicar `logit_mult = 0.375` produce logits con temperatura efectiva erronea. Es obligatorio cargar con `load_novomolgen`.
- Sesgos conocidos: no disponibles; al ser un modelo entrenado en un dataset quimico no documentado, puede reproducir sesgos de la fuente de datos (sobrerrepresentacion de ciertas clases de moleculas).
- Riesgo de alucinacion: como todo modelo generativo de SMILES, puede producir cadenas sintacticamente validas pero quimicamente invalidas o inestables; se recomienda validacion con RDKit u otra herramienta antes de cualquier uso downstream.
- Limitaciones de contexto o idioma: no se documenta la longitud de contexto ni los idiomas soportados; el dominio es exclusivamente quimico.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion y aviso de cambios; no hay restricciones adicionales documentadas.
- Caveat de produccion: el modelo es un checkpoint preentrenado, no ajustado para instrucciones; no se documenta soporte de chat, tool calling ni agentes.
- El identificador incluye un hash (`92dbec4c`) y el repositorio pesa 17.9 GB, lo que sugiere que puede haber ficheros auxiliares o checkpoints adicionales; conviene inspeccionar el repositorio antes de descargarlo completo.
- No se han publicado benchmarks, por lo que no hay evidencia cuantitativa de calidad de generacion molecular en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/bisectgroup/NovoMolGen_qwen3_300m_smiles_atomwise_92dbec4c
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la informacion proporcionada.
