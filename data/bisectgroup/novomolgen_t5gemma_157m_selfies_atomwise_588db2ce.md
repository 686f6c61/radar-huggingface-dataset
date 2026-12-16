# bisectgroup/NovoMolGen_t5gemma_157m_selfies_atomwise_588db2ce

## Resumen

NovoMolGen es una familia de modelos de lenguaje quimico preentrenados por bisectgroup, orientados a la generacion de moleculas. Este checkpoint concreto (`NovoMolGen_t5gemma_157m_selfies_atomwise_588db2ce`) emplea la arquitectura t5gemma (una adaptacion encoder-decoder de Gemma) con aproximadamente 163 millones de parametros y representacion SELFIES atomwise, un formato de cadenas moleculares que garantiza validez quimica por construccion.

El modelo se entrena bajo parametrizacion muP (maximal-update parameterization) con anchura base `d_base = 384`, lo que exige aplicar un multiplicador de lectura (`logit_mult = 384 / d_model = 0.5` para este checkpoint con `d_model = 768`) durante la inferencia. El autor advierte explicitamente de que no debe muestrearse directamente con las clases estandar de `transformers` sin ese ajuste, ya que la temperatura efectiva de los logits seria incorrecta; la carga debe hacerse mediante el helper `load_novomolgen`, que instala el hook de escalado automaticamente.

Es relevante porque propone un modelo especializado y ligero (163M parametros, licencia Apache 2.0) para generacion molecular valida, un nicho donde los LLM generalistas fallan sistematicamente al producir moleculas quimicamente invalidas. El repo ocupa 6,5 GB en el Hub y se distribuye en formato safetensors compatible con la libreria `transformers`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | t5gemma (encoder-decoder tipo T5 sobre Gemma) |
| Parametros totales | 163.201.536 (metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | no disponible (modelo de dominio quimico, no de lenguaje natural) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura t5gemma, una variante encoder-decoder derivada de Gemma que combina un encoder y un decoder con atencion estandar. Con 163M de parametros y `d_model = 768`, es un modelo compacto pensado para tareas de generacion secuencial sobre representaciones moleculares SELFIES en modo "atomwise", es decir, tokenizando la molecula a nivel de atomo.

El entrenamiento se realiza bajo parametrizacion muP con anchura base `d_base = 384`. En muP, los logits deben escalarse como `logits = raw_logits * (384.0 / d_model)`; para este checkpoint el factor es 0,5. Esta es una innovacion tecnica relevante porque permite transferir hiperparametros de entrenamiento entre anchuras de modelo, pero introduce un requisito operativo critico: la inferencia debe hacerse a traves de `load_novomolgen` para que el hook de escalado se aplique correctamente. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Generacion de moleculas en formato SELFIES atomwise, con validez quimica garantizada por la representacion.
- Modelado de lenguaje secuencial sobre cadenas moleculares (text2text-generation).
- Generacion condicionada por prefijo o prompt (no se documentan modos de condicionamiento especificos como propiedades objetivo).
- Compatible con el pipeline `text2text-generation` de `transformers` y con `endpoints_compatible`.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingues.
- No se documentan modos especiales como thinking mode, vision o audio.

## Casos de uso

- Generacion de librerias de moleculas candidatas para cribado virtual: el modelo produce cadenas SELFIES validas que pueden convertirse a SMILES y evaluarse con docking o modelos de propiedad, reduciendo el descarte por invalidez quimica.
- Aumento de datos en quimioinformatica: generar moleculas sinteticas validas para ampliar datasets de entrenamiento de modelos de prediccion de propiedades, aprovechando la garantia de validez de SELFIES.
- Exploracion de espacio quimico en descubrimiento de farmacos: muestrear moleculas alrededor de un prompt molecular para explorar analogos estructurales de un compuesto lead.
- Generacion condicionada por prefijo en pipelines de diseno molecular: usar la naturaleza encoder-decoder para tareas de transformacion molecula-a-molecula (por ejemplo, completar o modificar fragmentos).
- Prototipado rapido en entornos con recursos limitados: con 163M de parametros, el modelo cabe en GPU de consumo y permite iterar sobre prompts y temperaturas sin infraestructura de gran escala.
- Integracion en servicios de generacion molecular via API: el tag `endpoints_compatible` permite desplegarlo detras de endpoints de inferencia gestionados, siempre que se respete el escalado muP.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 163M de parametros en fp32 el peso ocupa aproximadamente 0,65 GB, en fp16/bf16 unos 0,33 GB, mas overhead de activaciones y KV cache.
- GPU recomendadas: no disponibles; por tamano, cabe en cualquier GPU consumer moderna (RTX 3060, RTX 4090) y en GPUs de datacenter (A100, H100) sin problema.
- Cabe en GPU consumer: si, con amplio margen.
- Opciones de despliegue: `transformers` con el helper `load_novomolgen` del repositorio del autor; no se documentan recetas para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de modelos comparables documentados en la informacion proporcionada. Como referencia estructural, el checkpoint comparte arquitectura con la familia t5gemma (encoder-decoder derivada de Gemma) y con otros modelos de generacion molecular basados en transformers, pero no hay cifras publicadas para establecer una comparativa cuantitativa.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| NovoMolGen t5gemma 157M (este) | 163.201.536 | no disponible | apache-2.0 | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Requisito critico de inferencia: no muestrear con `AutoModelForCausalLM` o `AutoModelForSeq2SeqLM` directamente; sin el multiplicador muP (`logit_mult = 0.5` para `d_model = 768`) la temperatura efectiva de los logits es incorrecta y la calidad de las muestras se degrada.
- Sesgos conocidos: no documentados; al ser un modelo de dominio quimico entrenado sobre un dataset no descrito, puede reflejar sesgos de la distribucion de moleculas de entrenamiento (sobre-representacion de ciertas clases quimicas).
- Riesgo de alucinacion: aunque SELFIES garantiza validez sintactica, no garantiza que las moleculas generadas sean sintetizables, estables ni utiles; se requiere validacion posterior con herramientas de quimioinformatica.
- Limitaciones de contexto o idioma: no se documenta longitud de contexto ni soporte de lenguaje natural; el modelo no es un asistente conversacional.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se recomienda revisar las condiciones de los datos de entrenamiento (no documentadas) y la atribucion correspondiente.
- Caveat de produccion: el repo ocupa 6,5 GB pese a los 163M de parametros, lo que sugiere pesos duplicados o checkpoints adicionales; conviene verificar el contenido antes de desplegar.
- El checkpoint tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia comunitaria de uso en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/bisectgroup/NovoMolGen_t5gemma_157m_selfies_atomwise_588db2ce
- Repositorio del autor (helper `load_novomolgen`): referenciado en la model card como `src.utils.runtime`, sin URL publica en la informacion disponible.
- Paper, blog, demo o repositorio adicional: no disponible.
