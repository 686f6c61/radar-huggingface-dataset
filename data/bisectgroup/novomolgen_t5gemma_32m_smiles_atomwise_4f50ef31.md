# bisectgroup/NovoMolGen_t5gemma_32m_smiles_atomwise_4f50ef31

## Resumen

NovoMolGen_t5gemma_32m_smiles_atomwise_4f50ef31 es un checkpoint preentrenado de un modelo de lenguaje quimico basado en la arquitectura t5gemma (encoder-decoder derivada de Gemma 2 adaptada a la familia T5), desarrollado por bisectgroup dentro del proyecto NovoMolGen. Resuelve la tarea de generacion de moleculas en notacion SMILES a partir de representaciones atomwise, es decir, la generacion condicionada por una descripcion o especificacion de atomos y enlaces, lo que lo hace util en pipelines de diseño molecular y quimica computacional.

El modelo tiene 30.829.056 parametros (aproximadamente 32 millones) y un ancho de modelo `d_model = 384`, lo que lo situa en la categoria de modelos pequenos entrenados bajo maximal-update parameterization (muP). La relevancia actual radica en que permite explorar generacion molecular en hardware muy modesto, con una licencia permisiva Apache 2.0 y pesos en safetensors compatibles con `transformers`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | t5gemma (encoder-decoder transformer derivado de Gemma) |
| Parametros totales | 30.829.056 (~32M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizable con herramientas estandar de transformers) |
| Idiomas soportados | no disponible (dominio quimico: SMILES) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura t5gemma, una variante encoder-decoder que combina el decoder de Gemma 2 con adaptaciones para tareas seq2seq. El checkpoint esta entrenado bajo maximal-update parameterization (muP) con ancho base `d_base = 384` y un factor de escala de lectura `logit_mult = 384 / d_model`; para este checkpoint concreto `d_model = 384`, por lo que `logit_mult = 1`. Segun la model card, es imprescindible cargar el modelo mediante `load_novomolgen`, que instala automaticamente el hook de escalado muP; muestrear directamente con `AutoModelForCausalLM` o `AutoModelForSeq2SeqLM` sin aplicar el multiplicador produce logits con temperatura efectiva incorrecta en anchos distintos de 384.

La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. El identificador del checkpoint indica un entrenamiento con representacion atomwise y SMILES como objetivo de generacion, dentro del proyecto NovoMolGen de bisectgroup.

## Capacidades

- Generacion de moleculas en notacion SMILES a partir de representaciones atomwise.
- Modelado de lenguaje quimico (chemical language model) dentro de la familia NovoMolGen.
- Tarea seq2seq (text2text-generation) con encoder-decoder.
- Compatible con `transformers` y con el cargador especifico `load_novomolgen`.
- No se documentan capacidades de tool calling, agentes, vision, audio ni modo de razonamiento explicito.
- Capacidades multilingues: no disponible (dominio especializado en SMILES).

## Casos de uso

- Generacion de moleculas candidatas en pipelines de diseño virtual: el modelo recibe una especificacion atomwise y produce SMILES candidatos que pueden filtrarse posteriormente con docking o simulacion molecular.
- Exploracion de espacio quimico en investigacion academica: con 32M de parametros es viable ejecutar barridos masivos de generacion en una sola GPU consumer.
- Generacion condicionada de librerias combinadas: permite muestrear rapidamente compuestos con restricciones estructurales codificadas en la entrada atomwise.
- Prototipado de pipelines de quimica computacional: sirve como componente base en herramientas de generacion de moleculas antes de escalar a modelos mayores de la familia NovoMolGen.
- Integracion en entornos de bajo recurso: su tamano permite desplegarlo en portatiles o GPUs de gama media para experimentacion docente.
- Base para fine-tuning especifico de dominio: al ser un checkpoint preentrenado con licencia Apache 2.0, puede adaptarse a subdominios quimicos concretos (farmacos, materiales, etc.).
- Evaluacion de tecnicas muP en modelos secuenciales: el checkpoint sirve como referencia para validar el escalado de lectura en anchos `d_model` distintos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 120 MB para los pesos (30,8M parametros x 4 bytes), mas overhead de activaciones y KV cache.
- VRAM estimada en fp16/bf16: aproximadamente 62 MB para los pesos.
- Cabe holgadamente en cualquier GPU consumer, incluidas GTX 1650, RTX 3060, RTX 4090, y tambien en CPU.
- GPU recomendadas: no se requiere GPU dedicada; cualquier GPU con al menos 1 GB de VRAM es suficiente.
- Opciones de despliegue: `transformers` con `load_novomolgen` (segun la model card); despliegue estandar via `AutoModelForSeq2SeqLM` desaconsejado por el escalado muP.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| NovoMolGen_t5gemma_32m_smiles_atomwise_4f50ef31 | 30,8M | no disponible | Apache 2.0 | t5gemma, muP, SMILES atomwise |
| Alternativas de generacion molecular (p. ej. ChemGPT, MolT5) | no disponible | no disponible | no disponible | No se dispone de datos comparativos en la informacion proporcionada |

No se dispone de datos de benchmarks ni de especificaciones detalladas de modelos comparables en la informacion proporcionada para establecer una comparativa cuantitativa fiable.

## Limitaciones y advertencias

- El uso directo con `AutoModelForCausalLM` o `AutoModelForSeq2SeqLM` sin aplicar el multiplicador muP produce logits con temperatura efectiva incorrecta en anchos `d_model` distintos de 384; es obligatorio usar `load_novomolgen`.
- Modelo de dominio muy especifico (SMILES atomwise); no es un modelo de proposito general y no debe usarse para tareas de lenguaje natural fuera de quimica.
- No se documentan sesgos conocidos, riesgo de alucinacion en terminos de validez quimica de los SMILES generados, ni evaluacion de propiedades farmacocineticas.
- No se especifican los datos de entrenamiento ni el numero de tokens, lo que dificulta evaluar cobertura y sesgos del espacio quimico aprendido.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias sobre la validez o seguridad de las moleculas generadas.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; no hay evidencia publica de validacion externa.
- No se documentan idiomas soportados; el modelo opera sobre notacion SMILES, no sobre texto natural multilingue.

## Enlaces

- Hugging Face: https://huggingface.co/bisectgroup/NovoMolGen_t5gemma_32m_smiles_atomwise_4f50ef31
- No se han encontrado en la informacion proporcionada otros enlaces a papers, blogs, repositorios o demos.
