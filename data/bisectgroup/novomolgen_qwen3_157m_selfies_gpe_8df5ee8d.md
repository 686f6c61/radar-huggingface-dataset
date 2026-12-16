# bisectgroup/NovoMolGen_qwen3_157m_selfies_gpe_8df5ee8d

## Resumen

NovoMolGen_qwen3_157m_selfies_gpe_8df5ee8d es un checkpoint preentrenado de un modelo de lenguaje quimico de la familia NovoMolGen, publicado por bisectgroup y disponible en Hugging Face bajo licencia Apache 2.0. Se basa en la arquitectura Qwen3 y esta especializado en generacion de moleculas representadas en formato SELFIES, con un total de 162.511.104 parametros y un tamano de repositorio de 5,2 GB. El modelo se distribuye en formato safetensors y es compatible con la libreria transformers y con text-generation-inference.

Su relevancia radica en que aplica parametrizacion muP (maximal-update parameterization) con anchura base d_base = 384, lo que exige escalar los logits de salida mediante el multiplicador logit_mult = 384 / d_model. Para este checkpoint, con d_model = 768, el multiplicador es 0,5. La model card advierte explicitamente de que no debe muestrearse directamente con AutoModelForCausalLM o AutoModelForSeq2SeqLM sin aplicar dicho escalado, ya que la temperatura efectiva de los logits seria incorrecta en anchuras distintas de 384. Por ello, el uso previsto es cargar el modelo mediante la funcion load_novomolgen, que instala automaticamente el hook de escalado del readout muP.

El modelo esta orientado a tareas de generacion molecular y quimica computacional, no a proposito general. No se dispone de informacion sobre idiomas soportados, datos de entrenamiento ni resultados de benchmarks en la documentacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3 (transformer) con parametrizacion muP |
| Parametros totales | 162.511.104 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |
| Anchura del modelo (d_model) | 768 |
| Anchura base muP (d_base) | 384 |
| Multiplicador de readout muP | 0,5 (384 / 768) |
| Tamano del repositorio | 5,2 GB |
| Libreria | transformers |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura Qwen3, un transformer de tipo decoder-only para generacion de texto, adaptado al dominio quimico mediante representaciones SELFIES (Self-Referencing Embedded Strings), un formato de cadena de caracteres que garantiza la validez sintactica de las moleculas generadas. El checkpoint tiene 162.511.104 parametros y una anchura de modelo d_model = 768.

El entrenamiento se realizo bajo parametrizacion muP (maximal-update parameterization) con anchura base d_base = 384. Esta tecnica permite transferir hiperparametros de aprendizaje entre anchuras de modelo distintas, de modo que los logits de salida deben escalarse con el factor 384 / d_model. Para este checkpoint el factor es 0,5. La model card insiste en que el modelo debe cargarse a traves de load_novomolgen para que el hook de escalado del readout muP se instale automaticamente; de lo contrario, la temperatura efectiva de los logits seria incorrecta. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Generacion de texto especializada en quimica: produce cadenas SELFIES que representan moleculas validas sintacticamente.
- Generacion molecular: el sufijo "selfies" del identificador indica que el modelo trabaja con representaciones SELFIES en lugar de SMILES.
- Compatibilidad con transformers: puede cargarse con la libreria transformers y es compatible con text-generation-inference.
- Compatibilidad con endpoints: el tag endpoints_compatible indica que puede desplegarse en infraestructura de inferencia de Hugging Face.
- No se dispone de informacion sobre soporte de tool calling, function calling, agentes, razonamiento multi-paso, capacidades multilingues, vision, audio ni modo de pensamiento.

## Casos de uso

- Generacion de moleculas candidatas en descubrimiento de farmacos: el modelo genera cadenas SELFIES validas que pueden convertirse a SMILES y evaluarse con herramientas de quimioinformatica para filtrar candidatos por propiedades farmacocineticas.
- Exploracion de espacio quimico: al muestrear multiples cadenas SELFIES con temperatura controlada, se pueden generar bibliotecas de moleculas diversas para cribado virtual.
- Aumento de datos para modelos de prediccion de propiedades: las moleculas generadas pueden usarse para ampliar conjuntos de entrenamiento de modelos de regresion de propiedades quimicas.
- Diseno de moleculas con restricciones: mediante prompting condicionado, el modelo puede orientarse hacia familias de compuestos concretas, siempre que se disponga de un esquema de prompting adecuado.
- Integracion en pipelines de quimioinformatica: al ser compatible con transformers y text-generation-inference, puede desplegarse como servicio de generacion dentro de un flujo automatizado de evaluacion molecular.
- Prototipado de modelos de lenguaje quimico: el checkpoint sirve como base para fine-tuning en tareas especificas de generacion molecular o para investigacion sobre parametrizacion muP en modelos de dominio cientifico.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 162,5 millones de parametros, la inferencia en precision completa (fp32) requiere aproximadamente 0,65 GB solo para pesos, y en fp16/bf16 alrededor de 0,33 GB, sin contar activaciones ni cache KV.
- GPU recomendadas: no disponible; por el tamano del modelo, cabe en GPUs consumer como RTX 4090, RTX 3090 o incluso GPUs de gama media con suficiente VRAM.
- Cabe en GPU consumer: si, dado el tamano reducido del modelo.
- Opciones de despliegue: transformers (carga mediante load_novomolgen), text-generation-inference y endpoints compatibles de Hugging Face. No se mencionan vLLM, llama.cpp ni Ollama en la informacion disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables en la documentacion proporcionada. El modelo pertenece a la categoria de modelos de lenguaje quimico basados en transformers para generacion molecular en SELFIES, pero no se han facilitado datos de alternativas como ChemGPT, MolT5 u otros para establecer una comparativa rigurosa.

## Limitaciones y advertencias

- Escalado muP obligatorio: no debe muestrearse directamente con AutoModelForCausalLM o AutoModelForSeq2SeqLM sin aplicar el multiplicador logit_mult = 384 / d_model = 0,5; de lo contrario, la temperatura efectiva de los logits sera incorrecta.
- Carga recomendada: utilizar load_novomolgen para instalar automaticamente el hook de escalado del readout muP.
- Dominio restringido: el modelo esta especializado en generacion molecular en SELFIES; no es un modelo de proposito general y su comportamiento fuera del dominio quimico no esta documentado.
- Sesgos conocidos: no disponible.
- Riesgo de alucinacion: no disponible; en generacion molecular, las cadenas SELFIES garantizan validez sintactica, pero no necesariamente viabilidad quimica o farmacologica.
- Limitaciones de contexto o idioma: no disponible.
- Restricciones de licencia: licencia Apache 2.0, que permite uso comercial con atribucion y sin restricciones copyleft.
- Caveats para produccion: el modelo tiene 0 descargas y 0 likes en el momento de la consulta, lo que sugiere un uso muy limitado o reciente; no se dispone de validacion externa ni de benchmarks publicados.

## Enlaces

- Hugging Face: https://huggingface.co/bisectgroup/NovoMolGen_qwen3_157m_selfies_gpe_8df5ee8d
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la informacion proporcionada.
