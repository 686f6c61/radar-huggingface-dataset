# bisectgroup/NovoMolGen_t5gemma_157m_smiles_atomwise_a5e0a209

## Resumen

NovoMolGen es una familia de modelos de lenguaje quimico preentrenados por bisectgroup para la generacion de moleculas representadas como cadenas SMILES. Este checkpoint concreto, `NovoMolGen_t5gemma_157m_smiles_atomwise_a5e0a209`, utiliza la arquitectura T5Gemma (un encoder-decoder derivado de Gemma 2 adaptado a la familia T5) con aproximadamente 156 millones de parametros y se distribuye bajo licencia Apache 2.0.

El modelo esta entrenado bajo maximal-update parameterization (muP) con una anchura base de `d_base = 384`, lo que implica que la lectura de logits debe escalarse por `384 / d_model` (en este caso `0.5`, ya que `d_model = 768`) para mantener una temperatura efectiva correcta. Esta peculiaridad tecnica es critica: cargar el modelo con `AutoModelForSeq2SeqLM` sin aplicar el multiplicador de muP produce muestras con temperatura incorrecta.

Su relevancia radica en que aplica tecnicas modernas de escalado de hiperparametros (muP) y arquitecturas encoder-decoder recientes (T5Gemma) al dominio de la generacion molecular, un area donde la mayoria de los modelos siguen siendo decoders puros tipo GPT entrenados desde cero. El sufijo `atomwise` sugiere un esquema de tokenizacion o modelado a nivel de atomo, aunque la model card no detalla la composicion exacta del dataset.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | T5Gemma (encoder-decoder transformer) |
| Parametros totales | 156.052.992 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors, cuantizacion no documentada) |
| Idiomas soportados | no disponible (dominio quimico, salida en notacion SMILES) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura T5Gemma, una adaptacion encoder-decoder de la familia Gemma 2 desarrollada por Google que combina el preentrenamiento de Gemma con el paradigma text-to-text de T5. La tarea declarada es `text2text-generation` aplicada a generacion molecular: dado un prompt textual, el modelo produce una cadena SMILES que representa una molecula.

El entrenamiento se realizo bajo maximal-update parameterization (muP) con anchura base `d_base = 384`. En muP, los hiperparametros optimos (learning rate, inicializacion, escalado de logits) se transfieren entre anchuras de modelo, lo que permite escalar la arquitectura sin reajustar manualmente. Para este checkpoint con `d_model = 768`, el multiplicador de lectura es `logit_mult = 384 / 768 = 0.5`. La model card no proporciona detalles sobre el numero de tokens de entrenamiento, la composicion del dataset molecular ni si se aplicaron tecnicas de RLHF o DPO.

El sufijo `atomwise` en el nombre del checkpoint indica un esquema de modelado o tokenizacion a nivel de atomo, pero la model card no especifica la implementacion concreta. El identificador `a5e0a209` parece ser un hash de configuracion o experimento.

## Capacidades

- Generacion de moleculas en notacion SMILES a partir de prompts textuales (text2text).
- Modelado de lenguaje quimico en el dominio de moleculas pequenas (segun la etiqueta `molecular-generation`).
- Compatibilidad con la libreria `transformers` y con `endpoints_compatible` del Hub.
- Soporte de carga mediante la utilidad `load_novomolgen`, que instala automaticamente el hook de escalado de lectura muP.
- No se documentan capacidades de tool calling, agentes, vision, audio ni modo de razonamiento extendido.
- Capacidades multilingues: no disponible (el dominio es notacion SMILES, no lenguaje natural).

## Casos de uso

- Generacion de moleculas candidatas en descubrimiento de farmacos: el modelo puede producir cadenas SMILES validas a partir de prompts que describan propiedades deseadas, sirviendo como generador inicial en pipelines de virtual screening. Su tamano de 156M parametros permite ejecutarlo en GPU consumer.
- Aumento de datos para modelos predictivos de propiedades (ADMET): generar moleculas sinteticas en SMILES para ampliar datasets de entrenamiento de clasificadores de toxicidad, solubilidad o permeabilidad.
- Exploracion de espacio quimico en quimica combinatoria: muestrear moleculas con el escalado muP correcto para controlar la temperatura efectiva y explorar diversidad estructural.
- Integracion en pipelines de generacion condicionada: al ser encoder-decoder, puede adaptarse a tareas de traduccion texto-a-SMILES o SMILES-a-SMILES (optimizacion de moleculas) mediante fine-tuning.
- Prototipado academico de modelos quimicos: su licencia Apache 2.0 y su carga via `transformers` lo hacen adecuado para investigacion reproducible en generacion molecular.
- Fine-tuning para dominios quimicos especificos: el checkpoint preentrenado puede ajustarse a familias de compuestos concretas (p. ej., inhibidores de quinasa) con datasets pequenos, aprovechando la transferencia de hiperparametros de muP.
- Generacion de librerias virtuales para docking molecular: producir conjuntos de SMILES que luego se filtran con software de docking o simulacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (fp32): aproximadamente 0,6 GB para los pesos (156M x 4 bytes), mas overhead de activaciones; en bf16/fp16, aproximadamente 0,3 GB.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM es suficiente; se puede ejecutar en RTX 3060, RTX 4090, A100, H100 o incluso en CPU para inferencia por lotes pequenos.
- Cabe en GPU consumer: si, practicamente en cualquier GPU moderna (incluso integradas con suficiente memoria).
- Opciones de despliegue: `transformers` con `load_novomolgen` (recomendado, instala el hook muP); vLLM, llama.cpp u Ollama no estan documentados para este checkpoint y la arquitectura encoder-decoder con escalado muP puede requerir adaptaciones.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Arquitectura | Licencia | Notas |
|---|---|---|---|---|---|
| NovoMolGen_t5gemma_157m (este) | 156M | no disponible | T5Gemma encoder-decoder | Apache 2.0 | Requiere escalado muP en la lectura |
| ChemGPT (nvidia/ChemGPT-1.2B) | ~1.2B | no disponible | GPT decoder | MIT | Generacion SMILES, decoder puro |
| MolT5 (base) | ~220M | 512 tokens | T5 encoder-decoder | Apache 2.0 | Traduccion texto-molecula |
| GT4SD / MoLeR | variable | no disponible | Graph-based | MIT/Apache | Generacion basada en grafos, no SMILES |

La comparativa se basa en modelos conocidos del dominio; no se dispone de datos de rendimiento comparativo en la informacion proporcionada.

## Limitaciones y advertencias

- Riesgo critico de uso incorrecto: cargar el modelo con `AutoModelForSeq2SeqLM` sin aplicar el multiplicador muP (`logit_mult = 0.5` para `d_model = 768`) produce muestras con temperatura efectiva incorrecta. Es obligatorio usar `load_novomolgen`.
- La model card no documenta el dataset de entrenamiento, por lo que se desconocen sesgos hacia clases de moleculas concretas (p. ej., sobre-representacion de farmacos aprobados o de compuestos organicos pequenos).
- Riesgo de generar SMILES invalidos o moleculas quimicamente inestables; se recomienda validacion con RDKit u otras herramientas antes de cualquier uso downstream.
- Licencia Apache 2.0 permite uso comercial, pero el modelo no incluye garantias de validez quimica ni de seguridad de las moleculas generadas.
- Contexto maximo no documentado: no se puede garantizar el comportamiento con prompts largos.
- El modelo no es multilingue en el sentido de lenguaje natural; esta especializado en notacion SMILES.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia publica de validacion por la comunidad.
- El checkpoint fue creado en diciembre de 2026 segun los metadatos del Hub; se recomienda verificar la vigencia de la utilidad `load_novomolgen` y de las dependencias del repositorio `src.utils.runtime`.

## Enlaces

- Hugging Face: https://huggingface.co/bisectgroup/NovoMolGen_t5gemma_157m_smiles_atomwise_a5e0a209
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion disponible.
