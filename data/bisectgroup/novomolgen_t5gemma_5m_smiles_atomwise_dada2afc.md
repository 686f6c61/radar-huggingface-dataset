# bisectgroup/NovoMolGen_t5gemma_5m_smiles_atomwise_dada2afc

## Resumen

NovoMolGen_t5gemma_5m_smiles_atomwise_dada2afc es un checkpoint preentrenado de un modelo de lenguaje quimico basado en la arquitectura T5Gemma (encoder-decoder de la familia Gemma adaptada a seq2seq) desarrollado por bisectgroup dentro del proyecto NovoMolGen. Con 4.855.040 parametros totales y un ancho de modelo (`d_model`) de 160, esta orientado a la generacion de moleculas representadas en formato SMILES, concretamente en una variante atomwise (tokenizacion a nivel de atomo).

El modelo se entrena bajo maximal-update parameterization (muP) con ancho base `d_base = 384`, lo que implica que para este checkpoint el multiplicador de readout es `logit_mult = 384 / 160 = 2.4`. Es un detalle critico: si se carga directamente con `AutoModelForSeq2SeqLM` sin aplicar ese factor, la temperatura efectiva de los logits sera incorrecta. La model card indica que debe cargarse mediante `load_novomolgen`, que instala automaticamente el hook de escalado muP.

Por su tamano reducido (repo de 0,3 GB, licencia Apache 2.0) y su especializacion en quimica computacional, el modelo es relevante para experimentacion rapida en generacion molecular, screening de candidatos y prototipado de pipelines de diseno de farmacos en entornos con recursos limitados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | T5Gemma (transformer encoder-decoder, familia Gemma adaptada a seq2seq) |
| Parametros totales | 4.855.040 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (dominio quimico; SMILES) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura T5Gemma, una adaptacion encoder-decoder de los bloques de Gemma para tareas de generacion texto-a-texto. El checkpoint tiene `d_model = 160` y fue entrenado bajo maximal-update parameterization (muP) con ancho base `d_base = 384`, una tecnica de parametrizacion que permite transferir hiperparametros de entrenamiento entre anchos de modelo distintos. El readout de logits requiere el factor `logit_mult = 384 / 160 = 2.4` para mantener la temperatura efectiva correcta.

La tarea objetivo es generacion molecular en notacion SMILES con tokenizacion atomwise. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO. El sufijo `dada2afc` del identificador sugiere un hash o identificador de configuracion/experimento, pero no se detalla su significado en la model card.

## Capacidades

- Generacion de moleculas en formato SMILES a partir de texto o condicionamiento (pipeline text2text-generation).
- Tokenizacion atomwise, adecuada para representaciones quimicas a nivel de atomo.
- Modelo preentrenado (pretrained), pensado como base para fine-tuning en tareas quimicas especificas.
- Compatible con la libreria transformers y con endpoints (tag `endpoints_compatible`).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles; el dominio es quimico (SMILES).
- Capacidades especiales (vision, audio, thinking mode): no disponibles.

## Casos de uso

- Generacion de candidatos moleculares para screening virtual: el modelo puede muestrear moleculas SMILES como punto de partida en pipelines de descubrimiento de farmacos, aprovechando su bajo coste computacional para generar grandes lotes de candidatos.
- Fine-tuning en quimica medicinal: al ser un checkpoint preentrenado de 4,85 M de parametros, sirve como base para ajuste fino en tareas como generacion condicionada a propiedades (logP, solubilidad) o a dianas concretas.
- Prototipado de pipelines de diseno molecular en entornos con recursos limitados: cabe en CPU o en GPUs consumer, lo que permite iterar rapidamente en investigacion academica.
- Aumento de datos para modelos quimicos: generar moleculas sinteticas validas para ampliar datasets de entrenamiento de modelos de prediccion de propiedades.
- Experimentacion con parametrizacion muP: el checkpoint sirve como caso de estudio para validar tecnicas de transferencia de hiperparametros entre anchos de modelo en dominios cientificos.
- Educacion e investigacion en modelos de lenguaje para quimica: su tamano reducido facilita la inspeccion de representaciones internas y el analisis de como un modelo seq2seq aprende sintaxis SMILES.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 para 4,85 M de parametros (los pesos ocupan aproximadamente 19 MB en fp32); el repo completo ocupa 0,3 GB.
- GPU recomendadas: cualquier GPU consumer (RTX 3060, RTX 4090, etc.) es sobrada; tambien funciona en CPU.
- Cabe en consumer GPU: si, en practicamente cualquier GPU moderna e incluso en CPU.
- Opciones de despliegue: transformers con `load_novomolgen` (requerido para el escalado muP); no se documentan opciones para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponibles; por el tamano del modelo se espera baja latencia, pero no hay datos publicados.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables en la informacion proporcionada. Como referencia de categoria, existirian modelos de generacion molecular basados en transformers (por ejemplo, variantes de ChemGPT o MolT5), pero no se han facilitado datos de parametros, contexto, rendimiento ni licencia para establecer una comparativa rigurosa.

## Limitaciones y advertencias

- **Escalado muP obligatorio**: cargar el modelo con `AutoModelForSeq2SeqLM` sin aplicar `logit_mult = 384 / 160 = 2.4` produce logits con temperatura efectiva incorrecta. Debe usarse `load_novomolgen`.
- Sesgos conocidos: no disponibles; al ser un modelo de dominio quimico, puede heredar sesgos de los datasets de moleculas utilizados en el preentrenamiento.
- Riesgo de alucinacion: como todo modelo generativo, puede producir SMILES sintacticamente invalidos o moleculas quimicamente inestables; se recomienda validacion con RDKit u herramientas equivalentes.
- Limitaciones de contexto o idioma: longitud de contexto no disponible; el dominio es SMILES atomwise, no texto natural multilingue.
- Restricciones de licencia: Apache 2.0, permite uso comercial con atribucion y sin garantias.
- Caveats para produccion: es un checkpoint preentrenado sin benchmarks publicados; no se recomienda su uso directo en produccion sin evaluacion previa y fine-tuning en la tarea concreta. El identificador `dada2afc` no se documenta, lo que dificulta la trazabilidad del experimento.

## Enlaces

- Hugging Face: https://huggingface.co/bisectgroup/NovoMolGen_t5gemma_5m_smiles_atomwise_dada2afc
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion proporcionada.
