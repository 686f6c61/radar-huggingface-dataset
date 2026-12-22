# bisectgroup/NovoMolGen_t5gemma_300m_smiles_atomwise_be0ffb66

## Resumen

NovoMolGen_t5gemma_300m_smiles_atomwise_be0ffb66 es un checkpoint preentrenado de un modelo de lenguaje quimico de la familia NovoMolGen, desarrollado por bisectgroup y construido sobre la arquitectura T5Gemma (un transformer encoder-decoder derivado de Gemma adaptado al paradigma T5). El modelo esta especializado en generacion de moleculas representadas como cadenas SMILES, con un enfoque de tokenizacion atomwise, y resuelve la tarea de text2text-generation aplicada al diseno computacional de compuestos quimicos.

Con 302.452.736 parametros totales (aproximadamente 300M) y una dimension de modelo (`d_model`) de 1024, el checkpoint se entrena bajo maximal-update parameterization (muP) con anchura base `d_base = 384`. Esta decision de diseno implica que la escala de los logits debe corregirse con un multiplicador de lectura (`logit_mult = 384 / 1024 = 0.375`) antes de muestrear, algo critico para que la temperatura efectiva sea correcta. El modelo se distribuye con licencia Apache 2.0 y pesos en formato safetensors dentro de un repositorio de 18,1 GB.

Su relevancia actual radica en que demuestra la aplicacion de modelos de lenguaje de escala media (300M) a dominios cientificos especializados, combinando tecnicas de parametrizacion escalable (muP) con arquitecturas encoder-decoder modernas para generacion molecular, un area con creciente interes en descubrimiento de farmacos y materiales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | T5Gemma (transformer encoder-decoder) |
| Parametros totales | 302.452.736 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de dominio quimico, no multilingue general) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Dimension del modelo (d_model) | 1024 |
| Anchura base muP (d_base) | 384 |
| Multiplicador de lectura muP (logit_mult) | 0.375 (384/1024) |
| Tamano del repositorio | 18,1 GB |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura T5Gemma, una variante encoder-decoder de la familia Gemma adaptada al esquema T5, orientada a tareas de text2text-generation. Con 302M de parametros y `d_model = 1024`, el checkpoint esta especializado en generacion molecular con tokenizacion atomwise sobre representaciones SMILES. El entrenamiento se realiza bajo maximal-update parameterization (muP), una tecnica de parametrizacion que permite transferir hiperparametros optimos entre distintos anchos de modelo; en concreto, la anchura base es `d_base = 384`, lo que obliga a aplicar un multiplicador de lectura de `0.375` sobre los logits cuando `d_model != d_base`.

La model card no proporciona detalles sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF/DPO ni innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal. La unica innovacion destacada explicitamente es la parametrizacion muP y su implicacion practica: no se debe muestrear directamente con `AutoModelForCausalLM` o `AutoModelForSeq2SeqLM` sin aplicar el multiplicador de lectura, ya que los logits tendrian una temperatura efectiva incorrecta. Se recomienda cargar mediante `load_novomolgen`, que instala automaticamente el hook de escalado de lectura muP.

## Capacidades

- Generacion de moleculas en formato SMILES mediante tokenizacion atomwise.
- Tarea principal de text2text-generation aplicada a quimica computacional.
- Generacion condicionada de compuestos (preentrenado, no necesariamente ajustado para tareas especificas de propiedad).
- No se documentan capacidades de tool calling ni function calling.
- No se documentan capacidades de agentes o razonamiento multi-paso.
- No se documentan capacidades multilingues generales; el dominio es quimico.
- No se documentan capacidades de vision, audio ni modo de razonamiento explicito (etiquetas think).

## Casos de uso

- Generacion de bibliotecas de moleculas candidatas: el modelo puede muestrear cadenas SMILES validas para construir colecciones de compuestos que alimenten cribados virtuales en pipelines de descubrimiento de farmacos, aprovechando su entrenamiento especifico en representaciones moleculares atomwise.
- Diseno de compuestos condicionado a texto: al ser un modelo text2text, permite condicionar la generacion mediante prompts descriptivos (por ejemplo, familias quimicas o propiedades objetivo), util en exploracion de espacio quimico.
- Aumento de datos para modelos predictivos de propiedades: generar moleculas sinteticas para ampliar datasets de entrenamiento de modelos QSAR o de prediccion de actividad, reduciendo la dependencia de bases de datos experimentales limitadas.
- Filtrado y priorizacion en cribado virtual: usar el modelo para proponer estructuras que luego se evaluan con predictores de ADMET o docking, integrándose como generador en un bucle de diseno iterativo.
- Prototipado de pipelines de generacion molecular en investigacion: al ser un checkpoint de 300M con licencia Apache 2.0, es adecuado para experimentacion academica y validacion de metodologias muP en dominios cientificos.
- Integracion en herramientas de quimica computacional: al cargarse via `load_novomolgen` con el hook de escalado muP, puede incorporarse en cuadernos y scripts de investigacion que requieran generacion reproducible de SMILES con temperatura controlada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (fp32): aproximadamente 1,2 GB solo para pesos (302M parametros x 4 bytes), mas overhead de activaciones y KV cache; en la practica se recomienda al menos 4-6 GB de VRAM para inferencia comoda.
- En fp16/bf16: aproximadamente 0,6 GB para pesos, con overhead adicional; cabe holgadamente en GPUs consumer.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060 12GB, RTX 4070, RTX 4090) es suficiente; tambien A100, H100 o L4 para despliegue en servidor.
- Cabe en GPU consumer: si, practicamente en cualquier GPU con 4 GB o mas de VRAM en fp16.
- Opciones de despliegue: la model card solo documenta carga via `load_novomolgen` con PyTorch y `torch.device("cuda")`. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI; al ser un modelo encoder-decoder T5Gemma, la compatibilidad con esos motores no esta garantizada y requeriria verificacion.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| NovoMolGen_t5gemma_300m_smiles_atomwise | 302M | no disponible | Apache 2.0 | T5Gemma encoder-decoder, tokenizacion atomwise SMILES, muP |
| Alternativas de generacion molecular | no disponible | no disponible | no disponible | No se dispone de datos comparativos en la informacion proporcionada |

No se dispone de informacion suficiente para establecer una comparativa cuantitativa con modelos alternativos de generacion molecular (por ejemplo, modelos basados en GPT para SMILES o modelos de difusion molecular). No disponible.

## Limitaciones y advertencias

- **Escalado muP obligatorio**: no se debe muestrear directamente con `AutoModelForCausalLM` o `AutoModelForSeq2SeqLM` sin aplicar el multiplicador de lectura `logit_mult = 384 / d_model = 0.375`; de lo contrario, la temperatura efectiva de los logits sera incorrecta. Cargar siempre via `load_novomolgen`.
- **Sesgos conocidos**: no disponible en la informacion proporcionada; al ser un modelo de dominio quimico entrenado sobre un dataset no documentado, puede reflejar sesgos de la distribucion de moleculas de entrenamiento.
- **Riesgo de alucinacion**: no se documenta, pero como modelo generativo de SMILES puede producir cadenas sintacticamente invalidas o estructuras quimicamente inestables; se recomienda validacion con herramientas de quimica (por ejemplo, RDKit) antes de uso experimental.
- **Limitaciones de contexto o idioma**: la longitud de contexto no esta documentada; el modelo no es multilingue general, su dominio es quimico.
- **Restricciones de licencia**: Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion y sin garantias; es una licencia permisiva adecuada para produccion.
- **Caveats para produccion**: el checkpoint es un modelo preentrenado (no ajustado a tareas especificas); su calidad en tareas condicionadas depende de prompts y del ajuste posterior. El repositorio ocupa 18,1 GB pese a los 302M de parametros, lo que sugiere la presencia de multiples artefactos o revisiones; conviene revisar el contenido antes de descargar en entornos con almacenamiento limitado.

## Enlaces

- Hugging Face: https://huggingface.co/bisectgroup/NovoMolGen_t5gemma_300m_smiles_atomwise_be0ffb66
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion proporcionada.
