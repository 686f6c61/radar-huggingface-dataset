# bisectgroup/NovoMolGen_qwen3_300m_safe_atomwise_bcbd8412

## Resumen

NovoMolGen es un modelo de lenguaje quimico preentrenado de tipo causal, basado en la arquitectura Qwen3, desarrollado por bisectgroup. Con aproximadamente 298 millones de parametros, esta pensado para la generacion de moleculas representadas como cadenas de texto (SMILES u otras notaciones quimicas), un paradigma conocido como lenguaje quimico o chemical language model. El checkpoint concreto publicado corresponde a la variante `safe_atomwise_bcbd8412`, entrenada bajo parametrizacion muP (maximal-update parameterization) con ancho base `d_base = 384`.

El modelo resuelve el problema de generar estructuras moleculares validas y quimicamente plausibles mediante modelado autoregresivo sobre secuencias de atomos y enlaces. Su relevancia radica en que permite aplicar tecnicas modernas de LLM (tool calling, cuantizacion, despliegue con TGI o transformers) al diseno molecular, aunque con un caveat tecnico importante: el escalado de logits muP debe aplicarse obligatoriamente mediante `load_novomolgen` para que la temperatura efectiva sea correcta fuera del ancho base.

La ficha se basa exclusivamente en los metadatos del Hub y en la model card disponible; no hay informacion publicada sobre datasets de entrenamiento, benchmarks ni idiomas soportados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal decoder-only (Qwen3) con parametrizacion muP |
| Parametros totales | 298.415.360 (~298M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; compatible con cuantizacion estandar de transformers) |
| Idiomas soportados | no disponible (modelo de dominio quimico, no de lenguaje natural) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Ancho de modelo (d_model) | 1024 |
| Ancho base muP (d_base) | 384 |
| Factor de escala de logits (logit_mult) | 0.375 (384 / 1024) |
| Tamano del repo | 17.9 GB |
| Libreria | transformers |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Qwen3, un transformer causal decoder-only, adaptada al dominio quimico mediante la familia NovoMolGen. El entrenamiento se realiza bajo maximal-update parameterization (muP) con ancho base `d_base = 384`, lo que permite transferir hiperparametros entre anchos de modelo. Para este checkpoint, con `d_model = 1024`, el factor de escala de logits es `logit_mult = 384 / 1024 = 0.375`.

La variante `safe_atomwise_bcbd8412` sugiere un entrenamiento atomo a atomo ("atomwise") con una restriccion de seguridad ("safe"), aunque la model card no detalla la composicion del dataset, el numero de tokens de entrenamiento ni si hubo fases de RLHF o DPO. Tampoco se documentan innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal. El unico detalle tecnico explicito es la necesidad de aplicar el multiplicador muP en la cabeza de lectura de logits; saltarse este paso produce temperaturas efectivas incorrectas al muestrear.

## Capacidades

- Generacion autoregresiva de texto en el dominio quimico: cadenas de moleculas (SMILES u otras notaciones) a partir de prompts.
- Generacion atomo a atomo con restriccion de seguridad ("safe atomwise"), orientada a evitar estructuras invalidas o no deseadas.
- Compatible con el pipeline `text-generation` de transformers y con text-generation-inference (endpoints compatibles).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles; el dominio es quimico, no lenguaje natural.
- Capacidades especiales (modo thinking, vision, audio): no disponibles.

## Casos de uso

- Generacion de moleculas candidatas para cribado virtual: el modelo puede muestrear cadenas SMILES condicionadas a un prompt quimico, generando librerias de candidatos que luego se filtran con docking o propiedades ADMET.
- Diseno de analogos estructurales: dado un fragmento o esqueleto molecular como prefijo, el modelo completa la estructura para explorar variantes cercanas de un compuesto lider.
- Aumento de datos en pipelines de quimioinformatica: generar moleculas sinteticas validas para equilibrar datasets de entrenamiento de modelos predictivos de propiedades.
- Integracion en pipelines de CI/CD para validacion quimica: al exponerse como endpoint compatible con TGI, puede integrarse en servicios de generacion y validacion automatica de estructuras.
- Exploracion de espacio quimico en investigacion: muestreo masivo con distintas temperaturas (aplicando el factor muP 0.375) para estudiar la cobertura del espacio de moleculas generadas.
- Prototipado rapido en entornos con GPU consumer: con ~298M de parametros, el checkpoint cabe en GPUs de gama media para experimentacion y evaluacion de prompts quimicos.
- Fine-tuning especifico de dominio: al ser Apache 2.0 y estar en safetensors, sirve como base para ajuste fino en tareas como generacion condicionada a propiedades o familias quimicas concretas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint en safetensors ocupa parte de los 17.9 GB del repo (el resto puede incluir optimizador u otros artefactos); en fp16/bf16 los ~298M de parametros requieren aproximadamente 0.6 GB de pesos, mas overhead de activaciones y cache KV.
- GPU recomendadas: cualquier GPU con al menos 4-8 GB de VRAM para inferencia en precision reducida; A100, H100 o RTX 4090 son sobradas para este tamano.
- Cabe en GPU consumer: si, en GPUs como RTX 3060, RTX 4070 o superiores, e incluso en GPUs de 8 GB con cuantizacion.
- Opciones de despliegue: transformers (via `load_novomolgen`), text-generation-inference (TGI, segun tags), endpoints compatibles; llama.cpp/Ollama no estan confirmados en la informacion disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Dominio | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NovoMolGen qwen3 300m (este) | ~298M | no disponible | Quimico (SMILES) | Apache 2.0 | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de informacion sobre modelos comparables en la documentacion proporcionada.

## Limitaciones y advertencias

- **Escalado muP obligatorio**: no se debe muestrear directamente con `AutoModelForCausalLM` sin aplicar `logit_mult = 384 / 1024 = 0.375`; de lo contrario, la temperatura efectiva sera incorrecta. Usar siempre `load_novomolgen`.
- Sesgos conocidos: no disponibles en la informacion proporcionada; al ser un modelo de dominio quimico, puede reflejar sesgos de los datasets de moleculas usados en el preentrenamiento.
- Riesgo de alucinacion: como todo modelo generativo, puede producir cadenas SMILES sintacticamente invalidas o quimicamente implausibles; se recomienda validacion con RDKit u otras herramientas de quimioinformatica.
- Limitaciones de contexto o idioma: la longitud de contexto no esta documentada; el modelo no esta orientado a lenguaje natural.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribucion y sin garantias; revisar los terminos del repo.
- Caveat de produccion: el repo ocupa 17.9 GB, lo que puede indicar artefactos adicionales al checkpoint; verificar que solo se descargan los pesos necesarios.
- El checkpoint tiene muy pocas descargas (9) y likes (0), por lo que su validacion comunitaria es practicamente inexistente.

## Enlaces

- Hugging Face: https://huggingface.co/bisectgroup/NovoMolGen_qwen3_300m_safe_atomwise_bcbd8412
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion proporcionada.
