# bisectgroup/NovoMolGen_t5gemma_5m_smiles_atomwise_87e0cf25

## Resumen

NovoMolGen_t5gemma_5m_smiles_atomwise_87e0cf25 es un checkpoint preentrenado de la familia NovoMolGen, un modelo de lenguaje quimico basado en la arquitectura T5Gemma (encoder-decoder transformer derivada de Gemma 2) y orientado a la generacion de moleculas en representacion SMILES. Lo publica el usuario bisectgroup en Hugging Face bajo licencia Apache 2.0 y con apenas 4.855.040 parametros totales, lo que lo situa en la categoria de modelos ultraligeros (aproximadamente 5 millones de parametros, de ahi el sufijo "5m" del identificador).

El modelo resuelve la tarea text2text-generation aplicada a quimica computacional: a partir de una representacion textual (por ejemplo, una descripcion o una molecula de partida) genera cadenas SMILES tokenizadas de forma atomwise. Su interes tecnico principal no es solo el tamano reducido, sino que se entrena bajo maximal-update parameterization (muP) con ancho base d_base = 384, lo que permite transferir hiperparametros entre anchos de modelo. El checkpoint concreto tiene d_model = 160, por lo que requiere aplicar un multiplicador de readout logit_mult = 384/160 = 2.4 para que la temperatura efectiva de muestreo sea correcta.

Es relevante ahora porque representa un ejemplo de modelo de dominio cientifico muy pequeno, desplegable en CPU o GPU de consumo, con un contrato de carga especifico (load_novomolgen) que instala automaticamente el hook de escalado muP. El repositorio ocupa 0.3 GB, lo que incluye pesos en safetensors y artefactos auxiliares.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | T5Gemma (transformer encoder-decoder, derivada de Gemma 2) |
| Parametros totales | 4.855.040 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizacion no documentada) |
| Idiomas soportados | no disponible (el dominio es SMILES, no lenguaje natural) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |
| Libreria | transformers |
| Dimension del modelo (d_model) | 160 |
| Multiplicador muP de readout | 2.4 (384 / 160) |
| Tamano del repositorio | 0.3 GB |
| Pipeline | no disponible |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura T5Gemma, una variante encoder-decoder de la familia Gemma 2 que combina un encoder y un decoder transformer con atencion estandar. El checkpoint pertenece a la familia NovoMolGen y esta especializado en generacion molecular en formato SMILES con tokenizacion atomwise (es decir, los atomos y enlaces se tratan como unidades de tokenizacion especificas del dominio quimico). El identificador incluye el sufijo "smiles_atomwise", que indica el regimen de tokenizacion empleado, y el sufijo "87e0cf25", que corresponde a un hash de identificacion del experimento.

El detalle tecnico mas relevante es el entrenamiento bajo maximal-update parameterization (muP) con ancho base d_base = 384. Bajo muP, la escala de los logits de salida debe ajustarse proporcionalmente al ancho del modelo mediante logits = raw_logits * (384.0 / d_model). Para este checkpoint, con d_model = 160, el factor es 2.4. La model card advierte explicitamente de que no se debe muestrear directamente con AutoModelForCausalLM o AutoModelForSeq2SeqLM sin aplicar ese multiplicador, porque la temperatura efectiva de muestreo seria incorrecta; la carga debe hacerse mediante load_novomolgen, que instala el hook de escalado muP de forma automatica. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Generacion de texto en dominio quimico: produce cadenas SMILES a partir de entradas textuales (tarea text2text-generation).
- Generacion molecular atomwise: tokenizacion orientada a atomos y enlaces, adecuada para construir moleculas validas en representacion SMILES.
- Modelado de lenguaje quimico preentrenado: checkpoint base de la familia NovoMolGen, pensable para fine-tuning posterior en tareas de diseno molecular.
- Compatibilidad con la libreria transformers y con endpoints compatibles (tag endpoints_compatible).
- Carga con escalado muP automatico mediante load_novomolgen.
- No hay evidencia en la informacion disponible de soporte de tool calling, function calling, razonamiento multi-paso, agentes, vision, audio ni modo de pensamiento.

## Casos de uso

- Generacion de moleculas candidatas en cribado virtual: el modelo puede producir cadenas SMILES a partir de prompts textuales, lo que permite generar bibliotecas de candidatos para filtrado posterior con descriptores quimicos o docking. Su tamano de 4.85M parametros facilita generar miles de muestras en CPU.
- Fine-tuning para diseno de moleculas guiado por propiedades: al ser un checkpoint preentrenado pequeno, es adecuado como punto de partida para ajuste supervisado con pares (descripcion, SMILES) o con objetivos de propiedad, reduciendo el coste computacional frente a modelos de cientos de millones de parametros.
- Prototipado academico de modelos quimicos muP: el checkpoint sirve para validar pipelines de entrenamiento bajo maximal-update parameterization con d_base = 384 y distintos anchos (aqui d_model = 160), verificando la transferencia de hiperparametros.
- Generacion de datos sinteticos para aumento de datasets quimicos: puede muestrear SMILES para ampliar corpus de entrenamiento de otros modelos o para analisis de cobertura quimica, siempre que se aplique el multiplicador muP de readout.
- Integracion en pipelines de quimioinformatica con transformers: al cargarse con load_novomolgen y exponerse como modelo de transformers, se puede insertar en flujos existentes de generacion y validacion de moleculas (por ejemplo, con RDKit para comprobar validez de SMILES).
- Experimentacion en entornos sin GPU: con 4.85M parametros y pesos en safetensors de 0.3 GB de repositorio, la inferencia es viable en CPU, lo que permite docencia, pruebas de concepto y evaluacion de tokenizacion atomwise sin infraestructura de aceleradores.
- Evaluacion de calibracion y temperatura bajo muP: el checkpoint es un caso de estudio para medir el efecto del factor logit_mult = 2.4 en la diversidad y validez de las moleculas generadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 4.855.040 parametros en precision completa (fp32) los pesos ocupan aproximadamente 19.4 MB, y en fp16/bf16 unos 9.7 MB, por lo que la huella de memoria es muy reducida.
- GPU recomendadas: cualquier GPU moderna es suficiente; no se requieren A100 ni H100. Una RTX 4090, RTX 3090 o incluso GPUs de gama baja son mas que suficientes.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU de consumo actual y tambien en CPU.
- Opciones de despliegue: la model card indica carga mediante load_novomolgen (utilidad del repositorio src.utils.runtime) sobre transformers; no se documentan despliegues con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NovoMolGen_t5gemma_5m_smiles_atomwise_87e0cf25 | 4.855.040 | no disponible | Generacion molecular SMILES (T5Gemma, muP) | apache-2.0 | Hugging Face (bisectgroup) |
| Otros checkpoints NovoMolGen de la misma familia | no disponible | no disponible | Generacion molecular SMILES | apache-2.0 (segun este checkpoint) | no disponible |
| Modelos quimicos de lenguaje de gran tamano (p. ej. familia ChemGPT o MolT5) | no disponible en esta busqueda | no disponible | Lenguaje quimico / traduccion texto-SMILES | no disponible | no disponible |

La comparativa cuantitativa con alternativas concretas no esta disponible en la informacion proporcionada; solo se confirma la existencia de la familia NovoMolGen y su naturaleza de checkpoint preentrenado con arquitectura T5Gemma y entrenamiento muP.

## Limitaciones y advertencias

- Riesgo de muestreo incorrecto si se carga con AutoModelForCausalLM o AutoModelForSeq2SeqLM sin aplicar el multiplicador muP logit_mult = 2.4: la temperatura efectiva sera erronea y la calidad de las moleculas generadas puede degradarse. Es obligatorio usar load_novomolgen.
- No se documentan sesgos conocidos, pero al ser un modelo de dominio quimico entrenado sobre un dataset no especificado, puede reflejar los sesgos de cobertura quimica de dicho corpus.
- Riesgo de alucinacion: como modelo generativo de SMILES, puede producir cadenas sintacticamente plausibles pero quimicamente invalidas o inestables; se recomienda validacion con RDKit u otra herramienta de quimioinformatica antes de cualquier uso downstream.
- Limitaciones de contexto e idioma: la longitud de contexto no esta disponible y el modelo no esta orientado a lenguaje natural; los tags de idioma no estan disponibles.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribucion y sin garantias; no obstante, el checkpoint se distribuye como preentrenado y sin documentacion de procedencia de datos, lo que puede afectar a evaluaciones de cumplimiento en entornos regulados.
- Caveat de produccion: el repositorio ocupa 0.3 GB pese a los 4.85M parametros, lo que sugiere artefactos adicionales no descritos; conviene revisar el contenido antes de empaquetar para despliegue.
- La fecha de creacion y actualizacion indicada (diciembre de 2026) y el bajo numero de descargas y likes (0) sugieren un checkpoint reciente y poco validado por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/bisectgroup/NovoMolGen_t5gemma_5m_smiles_atomwise_87e0cf25
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la informacion proporcionada.
