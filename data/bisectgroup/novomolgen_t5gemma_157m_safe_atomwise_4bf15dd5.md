# bisectgroup/NovoMolGen_t5gemma_157m_safe_atomwise_4bf15dd5

## Resumen

NovoMolGen_t5gemma_157m_safe_atomwise_4bf15dd5 es un checkpoint de lenguaje quimico basado en la arquitectura t5gemma (encoder-decoder de tipo T5 con backbone Gemma), desarrollado por el grupo bisectgroup. Con 156.052.992 parametros, esta disenado para generacion de moleculas mediante representacion atomwise, es decir, la generacion secuencial de atomos y enlaces que forman una molecula valida.

El modelo se entrena bajo maximal-update parameterization (muP) con anchura base d_base = 384, lo que implica que la escala de los logits debe corregirse mediante un multiplicador de lectura (logit_mult = 384 / d_model = 0.5 para este checkpoint con d_model = 768). Este detalle es critico para la inferencia correcta: no debe muestrearse directamente con las clases estandar de transformers sin aplicar dicha escala.

Su relevancia radica en su uso como modelo especializado de generacion molecular con licencia Apache 2.0, lo que permite su integracion en pipelines de descubrimiento de farmacos y quimica computacional sin restricciones comerciales. El prefijo "safe_atomwise" sugiere un entrenamiento orientado a la generacion de moleculas quimicamente validas y seguras.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | t5gemma (encoder-decoder transformer, backbone Gemma) |
| Parametros totales | 156.052.992 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de dominio quimico) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura t5gemma, una variante encoder-decoder de transformers que combina el diseno T5 con el backbone de Gemma. Esta orientada a text2text-generation, en este caso aplicada a la generacion de moleculas en notacion atomwise (secuencias de atomos y enlaces). El checkpoint tiene 156.052.992 parametros y una dimension de modelo d_model = 768.

El entrenamiento se realizo bajo maximal-update parameterization (muP) con anchura base d_base = 384. En muP, la escala de los logits de salida debe multiplicarse por (d_base / d_model) para mantener una temperatura efectiva consistente entre anchuras. Para este checkpoint, logit_mult = 384 / 768 = 0.5. La model card advierte explicitamente de que no se debe muestrear con AutoModelForCausalLM o AutoModelForSeq2SeqLM sin aplicar este multiplicador, ya que los logits tendrian una temperatura efectiva incorrecta. Se recomienda cargar el modelo mediante la funcion load_novomolgen, que instala automaticamente el hook de escalado de lectura muP. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Generacion de moleculas en representacion atomwise (secuencias de atomos y enlaces).
- Generacion de texto a texto (text2text-generation) orientada al dominio quimico.
- Entrenamiento orientado a la generacion de moleculas quimicamente validas ("safe_atomwise").
- Compatibilidad con la libreria transformers y con endpoints (tag endpoints_compatible).
- Soporte de muP con correccion de escala de logits mediante hook de lectura.
- No se dispone de informacion sobre tool calling, function calling, capacidades de agentes, razonamiento multi-paso, capacidades multilingues, vision, audio ni modo de razonamiento explicito.

## Casos de uso

- Generacion de moleculas candidatas en descubrimiento de farmacos: el modelo produce secuencias atomwise que pueden convertirse a estructuras quimicas para cribado virtual, aprovechando su entrenamiento especifico en quimica y su licencia Apache 2.0 para uso comercial.
- Aumento de datos para modelos predictivos de propiedades moleculares: se pueden generar moleculas sinteticas validas para ampliar datasets de entrenamiento de modelos de QSAR o de prediccion de toxicidad.
- Optimizacion de bibliotecas quimicas: el modelo puede generar variantes estructurales de moleculas existentes para explorar el espacio quimico alrededor de un farmacoforo.
- Integracion en pipelines de quimica computacional: al cargarse via load_novomolgen con el hook muP, puede insertarse en flujos automatizados de generacion y evaluacion de moleculas.
- Investigacion en generacion molecular atomwise: sirve como linea base reproducible (checkpoint publico con licencia permisiva) para comparar metodos de generacion de moleculas.
- Prototipado de modelos de lenguaje quimico: su tamano de 156M parametros permite experimentacion en entornos con recursos moderados, siempre que se aplique la correccion muP en la inferencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (fp32): aproximadamente 0,6 GB solo para pesos (156M parametros x 4 bytes), mas overhead de activaciones y KV cache; en la practica, menos de 2 GB.
- En fp16/bf16: aproximadamente 0,3 GB para pesos, menos de 1 GB con overhead.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4070, RTX 4090) es suficiente; tambien cabe en GPU de datacenter (A100, H100) sin problema.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con al menos 2 GB de VRAM.
- Opciones de despliegue: transformers (carga via load_novomolgen con el hook muP); no se dispone de informacion sobre soporte en vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables en la informacion proporcionada.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| NovoMolGen_t5gemma_157m_safe_atomwise_4bf15dd5 | 156.052.992 | no disponible | apache-2.0 | Hugging Face |
| Alternativas | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Riesgo de muestreo incorrecto: si se usa AutoModelForCausalLM o AutoModelForSeq2SeqLM sin aplicar el multiplicador muP (logit_mult = 0.5), los logits tendran una temperatura efectiva incorrecta y la calidad de la generacion se degradara. Es obligatorio cargar via load_novomolgen.
- Sesgos conocidos: no disponibles.
- Riesgo de alucinacion: no disponible; al ser un modelo generativo de moleculas, puede producir estructuras quimicamente invalidas o no sintetizables si no se filtra la salida.
- Limitaciones de contexto o idioma: no disponibles; el modelo esta orientado al dominio quimico y no a lenguaje natural general.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion; no se identifican restricciones adicionales en la informacion disponible.
- Caveat de produccion: el repo ocupa 6,2 GB pese a que los pesos del modelo son de 156M parametros, lo que sugiere artefactos adicionales (posiblemente checkpoints o datos); verificar el contenido antes de desplegar.
- Dependencia de codigo externo: la carga requiere la funcion load_novomolgen del repositorio src.utils.runtime del autor, no incluida en el paquete transformers estandar.

## Enlaces

- Hugging Face: https://huggingface.co/bisectgroup/NovoMolGen_t5gemma_157m_safe_atomwise_4bf15dd5
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion disponible.
