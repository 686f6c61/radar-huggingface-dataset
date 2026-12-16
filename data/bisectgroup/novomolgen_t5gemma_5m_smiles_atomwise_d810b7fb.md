# bisectgroup/NovoMolGen_t5gemma_5m_smiles_atomwise_d810b7fb

## Resumen

NovoMolGen es una familia de modelos de lenguaje quimico de tipo t5gemma (arquitectura encoder-decoder basada en Gemma adaptada a seq2seq) desarrollada por bisectgroup para generacion de moleculas en representacion SMILES. Este checkpoint concreto, `NovoMolGen_t5gemma_5m_smiles_atomwise_d810b7fb`, es un modelo preentrenado de aproximadamente 4,86 millones de parametros y ancho interno `d_model = 160`, disenado para tareas de generacion molecular tokenizada a nivel de atomo (atomwise).

El modelo se entrena bajo maximal-update parameterization (muP) con ancho base `d_base = 384`. Esta decision de diseno permite transferir hiperparametros de aprendizaje entre distintos anchos de la familia, pero impone una restriccion critica en inferencia: es obligatorio aplicar el multiplicador de lectura `logit_mult = 384 / d_model = 2,4` sobre los logits. Si se carga directamente con `AutoModelForSeq2SeqLM` sin esa escala, la temperatura efectiva del muestreo es incorrecta.

Es relevante para investigadores en descubrimiento de farmacos y quimica computacional porque ofrece un checkpoint pequeno (repo de 0,3 GB) y ligero, adecuado para experimentacion rapida, fine-tuning y despliegue en entornos con recursos limitados, bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | t5gemma (encoder-decoder transformer, derivada de Gemma) |
| Parametros totales | 4.855.040 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (salida en SMILES, no lenguaje natural) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura t5gemma, una variante encoder-decoder de la familia Gemma orientada a text2text-generation, aplicada aqui a secuencias SMILES tokenizadas a nivel de atomo. El checkpoint tiene `d_model = 160` y 4.855.040 parametros totales.

El entrenamiento se realiza bajo maximal-update parameterization (muP) con ancho base `d_base = 384`, de modo que los logits deben escalarse por `384 / d_model` (2,4 para este checkpoint) en el muestreo. La model card indica que debe cargarse mediante `load_novomolgen`, que instala automaticamente el hook de escalado de lectura muP. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se aplico RLHF o DPO.

## Capacidades

- Generacion de moleculas en formato SMILES con tokenizacion atomwise.
- Modelado de lenguaje quimico en tareas text2text (seq2seq).
- Punto de partida para fine-tuning en tareas de diseno molecular y generacion condicionada.
- Compatible con la libreria `transformers` y con endpoints compatibles segun los tags del Hub.
- No se documentan capacidades de tool calling, agentes, vision, audio ni modo de razonamiento en la informacion disponible.

## Casos de uso

- Generacion de moleculas candidatas en drug discovery: el modelo puede muestrear SMILES de moleculas nuevas como punto de partida para cribados virtuales, al ser un checkpoint ligero adecuado para iteracion rapida.
- Fine-tuning en quimica computacional: con 4,86 millones de parametros, es viable reentrenarlo en una unica GPU consumer sobre datasets SMILES especificos de un proyecto.
- Aumento de datos para modelos predictivos: generar moleculas sinteticas en SMILES para ampliar datasets de entrenamiento de modelos de propiedades quimicas.
- Experimentos de investigacion en muP: sirve para validar tecnicas de escalado de hiperparametros entre anchos (`d_model = 160` frente a `d_base = 384`) en modelos de lenguaje quimico.
- Prototipado en entornos con recursos limitados: su tamano (repo de 0,3 GB) permite ejecutar inferencia en CPU o GPUs modestas para pruebas de concepto.
- Generacion condicionada mediante fine-tuning: adaptar el checkpoint a tareas como generacion de analogos o moleculas con restricciones estructurales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; con 4,86 millones de parametros en precision completa (fp32) el peso ocupa aproximadamente 20 MB, y en fp16/bf16 unos 10 MB. No se dispone de cifras oficiales de VRAM.
- GPU recomendadas: cualquier GPU consumer moderna (por ejemplo, RTX 3060 o superiores) es mas que suficiente; tambien es viable en CPU.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer actual y en CPU.
- Opciones de despliegue: `transformers` con `load_novomolgen` (requerido por el escalado muP); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la informacion proporcionada. Como referencia de categoria, existen modelos de lenguaje quimico para generacion SMILES de distinto tamano, pero no se han aportado cifras que permitan una comparativa rigurosa.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| NovoMolGen t5gemma 5m (este) | 4.855.040 | no disponible | Apache 2.0 | Hugging Face |
| Alternativas de generacion SMILES | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Requiere aplicar el multiplicador de lectura muP (`logit_mult = 2,4`) al muestrear; cargar directamente con `AutoModelForSeq2SeqLM` produce una temperatura efectiva incorrecta.
- No hay informacion sobre sesgos, dataset de entrenamiento ni evaluacion de validez quimica de las moleculas generadas.
- Riesgo de alucinacion: al ser un modelo generativo de SMILES, puede producir cadenas sintacticamente invalidas o moleculas quimicamente inestables; se requiere validacion con herramientas de quimica (por ejemplo, RDKit) antes de cualquier uso real.
- No se documentan idiomas ni capacidades fuera del dominio quimico SMILES.
- Licencia Apache 2.0: permite uso comercial, pero no se detallan restricciones adicionales del autor.
- Checkpoint con 0 descargas y 0 likes en el momento de la consulta; no hay evidencia publica de uso en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/bisectgroup/NovoMolGen_t5gemma_5m_smiles_atomwise_d810b7fb
- No se han encontrado otros enlaces (papers, blogs, repos o demos) en la informacion disponible.
