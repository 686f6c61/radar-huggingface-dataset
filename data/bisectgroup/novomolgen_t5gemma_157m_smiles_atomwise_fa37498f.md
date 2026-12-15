# bisectgroup/NovoMolGen_t5gemma_157m_smiles_atomwise_fa37498f

## Resumen

NovoMolGen_t5gemma_157m_smiles_atomwise_fa37498f es un checkpoint preentrenado de un modelo de lenguaje quimico denominado NovoMolGen, desarrollado por bisectgroup. Se trata de un modelo de generacion texto-a-texto basado en la arquitectura T5Gemma (una variante encoder-decoder derivada de Gemma) con 156.052.992 parametros totales, especializado en la representacion y generacion de moleculas en notacion SMILES con tokenizacion atomwise.

El modelo resuelve el problema de la generacion de moleculas validas y quimicamente plausibles mediante modelos de lenguaje, un area de interes creciente en drug discovery y diseno de materiales. Su relevancia tecnica principal radica en que ha sido entrenado bajo parametrizacion muP (maximal-update parameterization) con anchura base d_base = 384, lo que exige aplicar un multiplicador de lectura (logit_mult = 384 / d_model = 0.5 para este checkpoint con d_model = 768) para muestrear correctamente. Se publica bajo licencia Apache 2.0 y en formato safetensors compatible con la libreria transformers.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | T5Gemma (encoder-decoder transformer) |
| Parametros totales | 156.052.992 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |
| Anchura del modelo (d_model) | 768 |
| Anchura base muP (d_base) | 384 |
| Multiplicador de lectura muP | 384 / 768 = 0.5 |
| Tamano del repositorio | 6.2 GB |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura T5Gemma, una variante encoder-decoder de la familia Gemma adaptada al framework T5, orientada a tareas de generacion texto-a-texto (text2text-generation). Con 156 millones de parametros y una anchura de modelo d_model = 768, se trata de un modelo compacto disenado para tareas especificas de quimica computacional.

El entrenamiento se ha realizado bajo parametrizacion muP (maximal-update parameterization) con anchura base d_base = 384. Esta eleccion permite transferir hiperparametros de forma estable entre anchuras de modelo, pero impone una condicion critica en inferencia: las logits en bruto deben escalarse por el factor 384 / d_model. Para este checkpoint, dicho factor es 0.5, de modo que muestrear directamente con AutoModelForCausalLM o AutoModelForSeq2SeqLM sin aplicar el multiplicador produce una temperatura efectiva incorrecta. El autor indica que debe cargarse mediante la funcion load_novomolgen, que instala automaticamente el hook de escalado de lectura muP. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Generacion de moleculas en notacion SMILES con tokenizacion atomwise (es decir, tokenizacion a nivel de atomo dentro de la cadena SMILES).
- Modelado de lenguaje quimico: prediccion y completado de secuencias SMILES.
- Generacion texto-a-texto (text2text-generation) mediante arquitectura encoder-decoder.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles (los idiomas no estan declarados en los metadatos).
- Capacidades especiales adicionales (modo thinking, vision, audio): no disponibles.

## Casos de uso

- Generacion de moleculas candidatas en drug discovery: el modelo puede muestrear cadenas SMILES validas a partir de un prompt o prefijo, sirviendo como generador de candidatos en pipelines de cribado virtual previo a la evaluacion con docking molecular o modelos de propiedad.
- Completado y reparacion de SMILES: dado un fragmento o una cadena SMILES parcial, el modelo encoder-decoder puede completar la estructura, util para tareas de decoracion molecular o generacion de analogos.
- Filtrado generativo en quimica combinatoria: integrado en un bucle de generacion masiva de moleculas para explorar el espacio quimico con un coste computacional bajo gracias a sus 156 millones de parametros.
- Experimentacion academica en modelos de lenguaje quimico: como checkpoint de referencia para comparar tokenizacion atomwise frente a tokenizacion BPE sobre SMILES, o para estudiar el efecto de muP en modelos de dominio cientifico.
- Prototipado rapido en entornos con recursos limitados: al ser un modelo de 157M de parametros, puede ejecutarse en GPU de consumo para pruebas de concepto de generacion molecular antes de escalar a modelos mayores.
- Generacion condicionada de moleculas en pipelines de investigacion: combinado con un modulo externo de scoring (por ejemplo, predictores de propiedades ADMET) para realizar generacion guiada iterativa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. Como referencia orientativa basada en el tamano (156M de parametros), en precision fp32 los pesos ocupan aproximadamente 0,62 GB, y en fp16/bf16 aproximadamente 0,31 GB, a lo que habria que sumar el coste de activaciones y del tokenizador.
- GPU recomendadas: no disponibles en la informacion proporcionada. Por tamano, el modelo es compatible con GPU de consumo.
- Cabe en GPU de consumo: si, por el numero de parametros (156M) es previsible que quepa en GPU de consumo, aunque el autor no lo confirma.
- Opciones de despliegue: la model card indica carga mediante la funcion load_novomolgen del paquete del autor (src.utils.runtime) sobre transformers. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de especificaciones detalladas de modelos comparables en la informacion proporcionada, por lo que la comparativa cuantitativa no esta disponible. Como referencia estructural, el modelo se posiciona como un T5Gemma encoder-decoder de 157M especializado en SMILES, categoria en la que existen otros modelos de lenguaje quimico de tamano similar, pero no se aportan datos que permitan compararlos de forma rigurosa.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| NovoMolGen_t5gemma_157m_smiles_atomwise | 156.052.992 | no disponible | apache-2.0 | Hugging Face (bisectgroup) |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Requisito critico de muP: no se debe muestrear directamente con AutoModelForCausalLM o AutoModelForSeq2SeqLM sin aplicar el multiplicador de lectura logit_mult = 384 / d_model (0.5 en este checkpoint). Hacerlo produce una temperatura efectiva incorrecta. Es obligatorio cargar mediante load_novomolgen.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: no disponible; en generacion molecular, el riesgo se traduce en SMILES quimicamente invalidos o estructuras no plausibles, pero no se aportan datos al respecto.
- Limitaciones de contexto o idioma: la longitud de contexto y los idiomas soportados no estan declarados.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribucion y sin garantias; no se indican restricciones adicionales.
- Caveats para produccion: el modelo depende de codigo externo del autor (src.utils.runtime) no incluido en el repositorio de Hugging Face de forma estandar, lo que anade una dependencia de despliegue. El repositorio ocupa 6.2 GB, muy superior al tamano de los pesos, lo que sugiere artefactos adicionales no documentados.

## Enlaces

- Hugging Face: https://huggingface.co/bisectgroup/NovoMolGen_t5gemma_157m_smiles_atomwise_fa37498f
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la informacion proporcionada.
