# bisectgroup/NovoMolGen_qwen3_71m_smiles_atomwise_f98b5472

## Resumen

NovoMolGen_qwen3_71m_smiles_atomwise_f98b5472 es un modelo de lenguaje quimico preentrenado por bisectgroup, construido sobre la arquitectura Qwen3 y especializado en generacion de moleculas representadas como cadenas SMILES. El checkpoint tiene aproximadamente 70,2 millones de parametros y esta disenado para tareas de generacion molecular atomwise, es decir, la construccion de moleculas token a token a nivel de atomo.

El modelo se entrena bajo maximal-update parameterization (muP) con una anchura base de 384, lo que impone un requisito critico de inferencia: el multiplicador de readout `logit_mult = 384 / d_model` debe aplicarse obligatoriamente. Para este checkpoint, con `d_model = 512`, el multiplicador es 0,75. Si se carga directamente con `AutoModelForCausalLM` sin aplicar este escalado, la temperatura efectiva de los logits sera incorrecta.

Es relevante para investigadores en quimica computacional y drug discovery que necesiten un modelo ligero y de codigo abierto (licencia Apache 2.0) para generar o explorar espacios quimicos, con la ventaja de que puede ejecutarse en hardware modesto dado su tamano reducido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen3), parametrizacion muP con `d_base = 384` |
| Parametros totales | 70.202.240 (~70,2 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en safetensors; cuantizacion no documentada) |
| Idiomas soportados | No disponible (modelo de dominio quimico, no conversacional) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura transformer decoder-only de la familia Qwen3, adaptada al dominio quimico mediante una tokenizacion SMILES atomwise (token a nivel de atomo). La innovacion tecnica principal es el uso de maximal-update parameterization (muP): todos los modelos NovoMolGen se entrenan con `d_base = 384`, y el readout de logits se escala por `384 / d_model`. Para este checkpoint (`d_model = 512`), el factor es 0,75, y la model card insiste en que debe cargarse mediante `load_novomolgen`, que instala automaticamente el hook de escalado muP.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO. El identificador del checkpoint incluye el sufijo `f98b5472`, que probablemente corresponde a un hash de configuracion o experimento, pero no se documenta su significado.

## Capacidades

- Generacion de moleculas en notacion SMILES a nivel atomwise.
- Modelado de lenguaje quimico autoregresivo condicionado por prefijos SMILES.
- Exploracion y muestreo de espacios quimicos mediante decoding estocastico (con la correccion muP aplicada).
- Compatible con la libreria `transformers` y con text-generation-inference (tags de endpoints compatibles).
- No se documentan capacidades de tool calling, agentes, vision, audio ni razonamiento multi-paso.
- No se documentan capacidades multilingues (es un modelo de dominio especifico).

## Casos de uso

- Generacion de moleculas candidatas en drug discovery: muestrear SMILES validos para filtrar posteriormente por propiedades farmacocineticas o docking, aprovechando el tamano reducido del modelo para iterar rapido.
- Aumento de datos quimicos: generar variantes de moleculas existentes a partir de prefijos SMILES para ampliar datasets de entrenamiento de modelos predictivos de propiedades.
- Exploracion de espacios quimicos: realizar sampling estocastico sobre el modelo para analizar la distribucion aprendida y detectar regiones poco representadas.
- Prototipado en entornos con recursos limitados: al tener ~70 M de parametros, puede ejecutarse en GPU consumer o incluso CPU para experimentos preliminares.
- Investigacion en modelos de lenguaje quimico: servir como baseline reproducible bajo muP para comparar tecnicas de tokenizacion atomwise frente a otras representaciones.
- Integracion en pipelines de generacion condicionada: usar el modelo como componente autoregresivo dentro de un sistema mayor que aplique filtros de validez quimica (RDKit) y restricciones sinteticas.
- Estudio de escalado muP: al conocer `d_base = 384` y `d_model = 512`, es util para validar tecnicas de transferencia de hiperparametros entre anchuras.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: ~280 MB para pesos (70,2 M x 4 bytes) mas overhead de activaciones; en fp16/bf16: ~140 MB.
- Cabe holgadamente en cualquier GPU consumer (RTX 3060, RTX 4090, etc.) y probablemente en CPU para inferencia por lotes pequenos.
- GPU recomendadas: no se especifican; por tamano, cualquier GPU con >= 1 GB de VRAM es suficiente.
- Opciones de despliegue: `transformers` con `load_novomolgen` (obligatorio para aplicar el escalado muP); text-generation-inference segun los tags del Hub. No se documenta soporte para llama.cpp, Ollama ni vLLM.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| NovoMolGen_qwen3_71m_smiles_atomwise_f98b5472 | ~70,2 M | No disponible | Apache 2.0 | Modelo quimico muP, tokenizacion atomwise |
| Modelos quimicos comparables | No disponible | No disponible | No disponible | No se dispone de datos de alternativas en la informacion proporcionada |

No se dispone de informacion sobre modelos comparables de la misma categoria en la documentacion proporcionada.

## Limitaciones y advertencias

- Requisito critico de inferencia: no se debe muestrear directamente con `AutoModelForCausalLM` sin aplicar el multiplicador muP (`logit_mult = 0,75` para este checkpoint); de lo contrario, la temperatura efectiva de los logits sera incorrecta.
- Riesgo de generar SMILES quimicamente invalidos; se recomienda validacion con RDKit u otra herramienta antes de usar las moleculas generadas.
- No se documentan sesgos conocidos, pero al ser un modelo de dominio quimico entrenado sobre un dataset no especificado, puede reflejar sesgos de la distribucion de entrenamiento (por ejemplo, hacia ciertas familias de compuestos).
- No se documenta la longitud de contexto, lo que limita el diseno de tareas con prefijos SMILES largos.
- Licencia Apache 2.0 permite uso comercial, pero no se documentan restricciones adicionales ni terminos de uso responsable.
- El modelo no tiene capacidades conversacionales ni multilingues; no debe usarse como asistente general.
- No se documenta el proceso de entrenamiento (tokens, dataset, RLHF), lo que dificulta evaluar su robustez y generalizacion.

## Enlaces

- Hugging Face: https://huggingface.co/bisectgroup/NovoMolGen_qwen3_71m_smiles_atomwise_f98b5472
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion proporcionada.
