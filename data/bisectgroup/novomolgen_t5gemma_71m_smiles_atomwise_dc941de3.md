# bisectgroup/NovoMolGen_t5gemma_71m_smiles_atomwise_dc941de3

## Resumen

NovoMolGen es un modelo de lenguaje quimico preentrenado basado en la arquitectura T5Gemma (encoder-decoder transformer derivado de Gemma 2) y especializado en la generacion de moleculas representadas como cadenas SMILES. Lo desarrolla el grupo bisectgroup y se publica bajo licencia Apache 2.0. El checkpoint concreto, `NovoMolGen_t5gemma_71m_smiles_atomwise_dc941de3`, corresponde a la variante de 71 millones de parametros entrenada con tokenizacion atomwise de SMILES.

El modelo resuelve el problema de la generacion de moleculas validas y quimicamente plausibles mediante modelado de lenguaje autoregresivo sobre secuencias SMILES, una tarea central en diseno de farmacos, cribado virtual y quimica computacional generativa. Su relevancia actual radica en que aplica parametrizacion muP (maximal update parameterization) con un factor de escala de logits dependiente del ancho (`logit_mult = 384 / d_model`), lo que permite transferir hiperparametros entre tamanos de modelo sin reajuste.

El checkpoint pesa 75.920.384 parametros, ocupa 3,6 GB en el repositorio del Hub y esta orientado a text2text-generation con la libreria transformers. No se dispone de datos sobre longitud de contexto, idiomas soportados ni cuantizaciones publicadas en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | T5Gemma (encoder-decoder transformer, familia Gemma 2) |
| Parametros totales | 75.920.384 (~71 M segun nombre del checkpoint) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (dominio: SMILES quimicos) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |
| Dimension del modelo (d_model) | 512 |
| Ancho base muP (d_base) | 384 |
| Factor de escala de logits (logit_mult) | 0,75 (384/512) |
| Tamano del repositorio | 3,6 GB |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura T5Gemma, un transformer encoder-decoder que adapta los bloques de Gemma 2 a un esquema seq2seq. El checkpoint esta configurado con `d_model = 512` y fue entrenado bajo parametrizacion muP con ancho base `d_base = 384`. Esta eleccion tecnica implica que los logits en bruto deben multiplicarse por `384 / d_model` (en este caso 0,75) antes de aplicar softmax o muestreo; de lo contrario, la temperatura efectiva de generacion sera incorrecta. La model card insiste en cargar el modelo mediante `load_novomolgen`, que instala automaticamente el hook de escalado de lectura muP.

La tokenizacion es atomwise sobre SMILES, es decir, los atomos y simbolos quimicos se tratan como unidades discretas del vocabulario en lugar de fragmentos subword genericos. No se proporciona informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO. Tampoco se documentan innovaciones adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de moleculas en formato SMILES mediante text2text-generation.
- Modelado de lenguaje quimico especializado en el dominio molecular (tokenizacion atomwise).
- Generacion condicionada por prompt (seq2seq encoder-decoder), apta para tareas de continuacion o transformacion de secuencias SMILES.
- Compatibilidad con la libreria transformers y con endpoints compatibles segun los tags del Hub.
- Soporte de escalado muP para transferencia de hiperparametros entre anchos de modelo.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, vision, audio ni modo thinking.
- Capacidades multilingues: no disponibles (el dominio es quimico, no linguistica natural).

## Casos de uso

- Generacion de moleculas candidatas en cribado virtual: el modelo produce cadenas SMILES validas a partir de un prompt, que despues se filtran por reglas quimicas (valencia, aromaticidad) y se evaluan con docking o modelos de propiedad.
- Diseno de analogos estructurales: dado un SMILES de referencia, el modelo seq2seq puede generar variantes cercanas para explorar el espacio quimico alrededor de un farmaco lider.
- Aumento de datos para modelos predictivos de propiedades: generar moleculas sinteticas para ampliar datasets de entrenamiento de modelos QSAR cuando los datos experimentales son escasos.
- Optimizacion guiada por prompt en pipelines generativos: integrar el modelo en un bucle donde un oraculo de propiedades puntua las moleculas generadas y realimenta el prompt, aprovechando la naturaleza seq2seq.
- Experimentos de investigacion en modelado de lenguaje quimico: servir como checkpoint base de 71 M para estudiar tokenizacion atomwise frente a tokenizacion BPE en SMILES.
- Prototipado rapido en entornos con recursos limitados: al ser un modelo de ~71 M de parametros, es viable ejecutarlo en GPU consumer para validar pipelines antes de escalar a modelos mayores.
- Generacion de librerias combinatorias: producir lotes de moleculas con un patron estructural fijo modificando el prompt de entrada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 150-200 MB para los pesos (75,9 M de parametros), mas overhead de activaciones y KV cache; en la practica cabe holgadamente en cualquier GPU con 2 GB o mas.
- El repositorio ocupa 3,6 GB, lo que sugiere que puede incluir checkpoints adicionales u otros artefactos; el checkpoint individual en safetensors es mucho menor.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) es suficiente; tambien A100/H100 para despliegues por lotes a gran escala.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con al menos 2 GB de VRAM, e incluso en CPU para inferencia de baja latencia.
- Opciones de despliegue: transformers (carga nativa), endpoints compatibles con el Hub; no se documenta soporte explicito de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Dominio | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NovoMolGen_t5gemma_71m (este) | 75,9 M | no disponible | SMILES / quimica | Apache 2.0 | Hugging Face |
| Modelos SMILES tipo ChemGPT / MolGPT | no disponible en esta ficha | no disponible | SMILES / quimica | variable | Hugging Face / papers |
| T5Gemma base (sin especializar) | ~270 M (variante base) | no disponible | texto general | Gemma terms | Hugging Face |

No se dispone de datos comparativos de rendimiento entre estos modelos en la informacion proporcionada; la comparativa se limita a parametros, dominio y licencia.

## Limitaciones y advertencias

- Riesgo de generar SMILES quimicamente invalidos: el modelo no garantiza validez sintactica ni quimica; es necesario validar con RDKit u otra herramienta antes de cualquier uso downstream.
- Escalado muP obligatorio: cargar el modelo con `AutoModelForCausalLM` o `AutoModelForSeq2SeqLM` sin aplicar `logit_mult = 0.75` produce logits con temperatura efectiva incorrecta. Usar siempre `load_novomolgen`.
- Sesgos del dataset de entrenamiento: no se documenta la composicion del corpus, por lo que el modelo puede sobre-representar ciertas familias quimicas y mostrar sesgo hacia espacios quimicos concretos.
- Alucinacion: como modelo generativo, puede producir moleculas plausibles en apariencia pero sin relevancia farmacologica o sintetica.
- Sin datos de contexto, idiomas ni cuantizaciones publicadas: no es posible planificar despliegues con requisitos estrictos de longitud de secuencia o multilingue sin validacion empirica.
- Licencia Apache 2.0: permite uso comercial con atribucion, pero conviene revisar los terminos de la arquitectura T5Gemma subyacente (derivada de Gemma 2) por posibles restricciones adicionales de la familia Gemma.
- Modelo de investigacion con 0 descargas y 0 likes en el Hub: no hay evidencia de validacion comunitaria ni de mantenimiento continuado.
- No apto para uso clinico ni para decisiones terapeuticas sin validacion experimental posterior.

## Enlaces

- Hugging Face: https://huggingface.co/bisectgroup/NovoMolGen_t5gemma_71m_smiles_atomwise_dc941de3
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion disponible.
