# bisectgroup/NovoMolGen_t5gemma_71m_smiles_atomwise_5c0bc724

## Resumen

NovoMolGen_t5gemma_71m_smiles_atomwise_5c0bc724 es un checkpoint preentrenado de un modelo de lenguaje quimico de la familia NovoMolGen, desarrollado por bisectgroup y publicado el 15 de diciembre de 2026. Se trata de un modelo encoder-decoder basado en la arquitectura t5gemma (una adaptacion de Gemma a la topologia T5) con aproximadamente 75,9 millones de parametros, disenado para generacion molecular a partir de representaciones SMILES con tokenizacion atomwise.

El modelo resuelve la tarea de generacion de moleculas validas en el dominio quimico, un problema central en descubrimiento de farmacos y diseno de materiales. Su relevancia tecnica inmediata radica en que se entrena bajo parametrizacion muP (maximal-update parameterization) con ancho base d_base = 384, lo que exige aplicar un multiplicador de readout de logits (logit_mult = 384/d_model = 0,75 para este checkpoint con d_model = 512) para obtener temperaturas de muestreo correctas. La licencia Apache 2.0 facilita su uso comercial y su integracion en pipelines de quimica computacional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | t5gemma (encoder-decoder basado en transformer, variante de Gemma adaptada a T5) |
| Parametros totales | 75.920.384 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (dominio quimico, SMILES) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura t5gemma, una variante encoder-decoder derivada de Gemma que combina el backbone de Gemma con la topologia seq2seq de T5. Con 75,9 millones de parametros y una dimension de modelo de 512 (d_model = 512), el checkpoint esta especializado en generacion molecular atomwise a partir de SMILES, segun indica el sufijo `smiles_atomwise` del identificador.

El entrenamiento se realizo bajo parametrizacion muP con ancho base d_base = 384, una tecnica de escalado de hiperparametros que permite transferir configuraciones optimas entre distintos anchos de modelo. Para este checkpoint concreto, el multiplicador de readout es logit_mult = 384 / 512 = 0,75, lo que significa que los logits crudos deben escalarse por 0,75 antes de muestrear. La model card advierte explicitamente de que no se debe muestrear directamente con `AutoModelForCausalLM` o `AutoModelForSeq2SeqLM` sin aplicar este multiplicador, ya que la temperatura efectiva seria incorrecta. Se recomienda cargar el modelo mediante `load_novomolgen`, que instala automaticamente el hook de escalado de readout muP. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplico RLHF o DPO.

## Capacidades

- Generacion de moleculas en formato SMILES a partir de texto o representaciones de entrada, con tokenizacion atomwise.
- Modelado de lenguaje quimico especializado en el dominio molecular.
- Arquitectura encoder-decoder (seq2seq), adecuada para tareas de traduccion entre representaciones (por ejemplo, texto a SMILES).
- Capacidad de generacion condicionada mediante prompts, sujeta al escalado muP de logits.
- No se dispone de informacion sobre soporte de tool calling, agentes, razonamiento multi-paso, capacidades multilingues, vision, audio o modo de razonamiento extendido.
- No se dispone de informacion sobre capacidades generales de generacion de texto fuera del dominio quimico.

## Casos de uso

- Generacion de moleculas candidatas en descubrimiento de farmacos: el modelo puede generar SMILES validos condicionados a prompts quimicos, sirviendo como generador en pipelines de cribado virtual donde se necesita un gran volumen de candidatos para posterior evaluacion con docking o simulaciones.
- Diseno de librerias combinatorias: al ser un modelo seq2seq de 75,9 M de parametros, puede desplegarse en bucles de generacion masiva para construir librerias de compuestos con propiedades deseadas, con coste computacional bajo por molecula.
- Traduccion entre representaciones quimicas: su naturaleza encoder-decoder permite mapear descripciones textuales de moleculas a SMILES, util en herramientas de conversion de formatos y normalizacion de entradas.
- Prototipado rapido en investigacion academica: el tamano reducido (75,9 M de parametros, repo de 3,0 GB) permite experimentar en una sola GPU consumer, facilitando la reproduccion de experimentos de generacion molecular.
- Generacion de datos sinteticos para entrenamiento: el modelo puede producir moleculas sinteticas para aumentar datasets de quimica computacional, siempre que se valide la validez quimica de las salidas.
- Integracion en pipelines de transformadores: al cargarse con la libreria `transformers` y pesos en safetensors, puede integrarse en flujos existentes de Hugging Face, aplicando el hook muP mediante `load_novomolgen`.
- Evaluacion comparativa de parametrizaciones: como checkpoint muP con d_model = 512, sirve para estudiar el efecto del escalado de readout en modelos quimicos de distinto ancho.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 75,9 M de parametros en precision completa (fp32) el modelo ocupa aproximadamente 0,3 GB de pesos, y en fp16/bf16 aproximadamente 0,15 GB. El tamano del repo (3,0 GB) incluye probablemente otros artefactos, no solo pesos del modelo.
- GPU recomendadas: no disponible. Por tamano, el modelo cabe holgadamente en cualquier GPU consumer moderna (RTX 3060, RTX 4090, etc.) y en GPUs de datacenter (A100, H100).
- Cabe en GPU consumer: si, dado el reducido numero de parametros.
- Opciones de despliegue: carga mediante `transformers` y la utilidad `load_novomolgen` del repositorio del autor (que instala el hook de escalado muP). No se dispone de informacion sobre soporte en vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables en la documentacion proporcionada. El checkpoint pertenece a la familia NovoMolGen de bisectgroup, pero no se han detallado otros miembros ni sus metricas, por lo que no es posible establecer una comparativa cuantitativa.

## Limitaciones y advertencias

- El muestreo directo con `AutoModelForCausalLM` o `AutoModelForSeq2SeqLM` sin aplicar el multiplicador muP (logit_mult = 0,75 para d_model = 512) produce logits con temperatura efectiva incorrecta; es obligatorio usar `load_novomolgen` o aplicar el escalado manualmente.
- No se dispone de informacion sobre sesgos conocidos, tasas de alucinacion ni validez quimica de las moleculas generadas.
- No se dispone de informacion sobre la longitud de contexto soportada ni sobre el comportamiento con secuencias SMILES largas.
- No se dispone de informacion sobre idiomas soportados; el dominio es quimico (SMILES) y no se documentan capacidades multilingues generales.
- Licencia Apache 2.0: permite uso comercial, modificacion y redistribucion con atribucion y sin garantia; conviene revisar las obligaciones de notificacion de cambios.
- El checkpoint tiene 0 descargas y 0 likes en el Hub en el momento de la consulta, lo que sugiere una validacion comunitaria limitada; se recomienda evaluar su calidad antes de usarlo en produccion.
- No se documentan datos de entrenamiento, composicion del dataset ni proceso de alineacion, lo que dificulta evaluar riesgos de sobreajuste o sesgos del dominio.

## Enlaces

- Hugging Face: https://huggingface.co/bisectgroup/NovoMolGen_t5gemma_71m_smiles_atomwise_5c0bc724
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la informacion disponible.
