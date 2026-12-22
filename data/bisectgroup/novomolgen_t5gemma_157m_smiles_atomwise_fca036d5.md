# bisectgroup/NovoMolGen_t5gemma_157m_smiles_atomwise_fca036d5

## Resumen

NovoMolGen_t5gemma_157m_smiles_atomwise_fca036d5 es un checkpoint preentrenado de un modelo de lenguaje quimico de la familia NovoMolGen, desarrollado por bisectgroup. Se trata de un modelo text2text-generation basado en la arquitectura t5gemma (una variante encoder-decoder derivada de Gemma) con 156.052.992 parametros y una anchura de modelo (d_model) de 768. El modelo esta especializado en generacion de moleculas representadas como cadenas SMILES, con un enfoque de tokenizacion "atomwise" (a nivel de atomo).

El modelo se entrena bajo maximal-update parameterization (muP) con anchura base d_base = 384, lo que implica que la lectura de logits debe escalarse por el factor logit_mult = 384 / d_model = 0.5 para este checkpoint. Es un detalle critico: muestrear directamente con AutoModelForCausalLM o AutoModelForSeq2SeqLM sin aplicar ese multiplicador produce temperaturas efectivas incorrectas. La forma recomendada de carga es mediante la funcion load_novomolgen, que instala automaticamente el hook de escalado muP.

Su relevancia actual radica en que ofrece un modelo compacto (157M parametros) y de licencia permisiva (Apache 2.0) para tareas de diseno molecular generativo, ejecutable en hardware modesto, y con un pipeline de carga documentado que gestiona las particularidades del entrenamiento muP.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | t5gemma (encoder-decoder, transformer) |
| Parametros totales | 156.052.992 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de dominio quimico, salida en SMILES) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura t5gemma, una variante encoder-decoder de la familia Gemma adaptada al paradigma text2text-generation de T5, con 156 millones de parametros y d_model = 768. La tokenizacion es "atomwise", orientada a la representacion de moleculas en formato SMILES a nivel de atomo. El entrenamiento se realiza bajo maximal-update parameterization (muP) con anchura base d_base = 384, lo que requiere escalar los logits por logit_mult = 384 / d_model (0.5 en este checkpoint) para obtener una temperatura efectiva correcta.

No se dispone en la informacion proporcionada de datos sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO. La model card unicamente indica que es un checkpoint preentrenado de NovoMolGen y detalla el requisito de escalado muP en la lectura de logits, advirtiendo de no muestrear directamente con las clases estandar de AutoModel sin aplicar dicho multiplicador.

## Capacidades

- Generacion de moleculas en representacion SMILES (tokenizacion atomwise).
- Modelado de lenguaje quimico de dominio especifico (text2text-generation).
- Generacion condicionada a texto de entrada (encoder-decoder).
- Compatible con endpoints de Hugging Face (tag endpoints_compatible).
- Carga mediante la utilidad load_novomolgen, que aplica el escalado muP de logits.
- No se documentan capacidades de tool calling, agentes, vision, audio ni modo de razonamiento explicito.

## Casos de uso

- Generacion de moleculas candidatas en drug discovery: el modelo puede muestrear cadenas SMILES validas a partir de prompts textuales, sirviendo como generador de bibliotecas moleculares iniciales para cribado virtual.
- Filtrado y priorizacion de compuestos: integrado en pipelines de quimioinformatica, se usa para proponer estructuras que luego se validan con RDKit u otras herramientas antes de simulaciones de docking.
- Aumento de datos para modelos predictivos de propiedades: generar moleculas sinteticas para ampliar datasets de entrenamiento de modelos de ADMET o toxicidad.
- Diseno de moleculas guiado por texto: al ser encoder-decoder, permite condicionar la generacion a descripciones textuales (por ejemplo, clases quimicas o propiedades objetivo) en flujos de generacion condicionada.
- Prototipado en entornos con recursos limitados: con 157M parametros, es viable ejecutarlo en GPU de consumo para experimentos academicos de generacion molecular.
- Investigacion en parameterizacion muP: el checkpoint sirve como caso de estudio reproducible para validar tecnicas de escalado de logits en modelos de dominio especifico.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 156M parametros en fp32 serian aproximadamente 0,6 GB de pesos, y en fp16/bf16 alrededor de 0,3 GB, mas overhead de activaciones y KV cache.
- GPU recomendadas: no disponible; por tamano, cabe en cualquier GPU de consumo moderna (por ejemplo, RTX 3060, RTX 4090) y en GPUs de datacenter (A100, H100) sin problema.
- Cabe en consumer GPU: si, dado el reducido numero de parametros.
- Opciones de despliegue: transformers con la utilidad load_novomolgen (requerida para el escalado muP); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de modelos comparables en la informacion proporcionada. Como referencia estructural, el modelo pertenece a la categoria de modelos de lenguaje quimico para generacion de SMILES de tamano compacto (157M parametros, licencia Apache 2.0), pero no se han facilitado metricas que permitan una comparativa cuantitativa con alternativas.

## Limitaciones y advertencias

- Riesgo de alucinacion: como modelo generativo de SMILES, puede producir cadenas sintacticamente invalidas o moleculas quimicamente inestables; se recomienda validacion con RDKit u herramientas equivalentes.
- Requisito critico de escalado muP: muestrear directamente con AutoModelForCausalLM o AutoModelForSeq2SeqLM sin aplicar logit_mult = 384 / d_model = 0.5 produce temperaturas efectivas incorrectas. Es obligatorio usar load_novomolgen.
- Sesgos conocidos: no disponible; al ser un modelo de dominio quimico, puede estar sesgado hacia la distribucion de moleculas del dataset de entrenamiento (no documentado).
- Limitaciones de contexto o idioma: no disponible; la salida es SMILES, no lenguaje natural multilingue.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribucion y sin garantias; revisar obligaciones de la licencia.
- Caveat de produccion: el checkpoint tiene 1 descarga y 0 likes en el Hub, lo que sugiere un uso muy limitado y poca validacion comunitaria; conviene evaluar su calidad antes de desplegarlo.
- El tamano del repositorio (8,7 GB) es desproporcionado respecto a los 157M parametros, lo que puede indicar artefactos adicionales en el repo; verificar el contenido antes de descargar.

## Enlaces

- Hugging Face: https://huggingface.co/bisectgroup/NovoMolGen_t5gemma_157m_smiles_atomwise_fca036d5
