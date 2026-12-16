# bisectgroup/NovoMolGen_qwen3_157m_selfies_atomwise_22ac0a74

## Resumen

NovoMolGen_qwen3_157m_selfies_atomwise_22ac0a74 es un checkpoint de un modelo de lenguaje quimico de tipo decoder-only basado en la arquitectura Qwen3, desarrollado por el grupo bisectgroup. Con aproximadamente 161,8 millones de parametros, esta especializado en generacion de moleculas representadas en formato SELFIES, una notacion quimica robusta que garantiza la validez sintactica de las moleculas generadas.

El modelo se ha entrenado bajo parametrizacion de actualizacion maxima (muP, maximal-update parameterization) con una anchura base de 384, lo que impone una regla critica de uso: la lectura de logits debe escalarse por el factor `logit_mult = 384 / d_model`. Para este checkpoint, con `d_model = 768`, el multiplicador es 0,5. No aplicar este escalado produce una temperatura efectiva incorrecta y degrada la calidad de las muestras.

Su relevancia radica en que ofrece un modelo compacto y de licencia Apache 2.0 para generacion molecular en entornos de investigacion quimica y descubrimiento de farmacos, con la particularidad de que requiere cargarse mediante la utilidad `load_novomolgen` del proyecto para instalar automaticamente el hook de escalado muP.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen3) |
| Parametros totales | 161.814.528 (aproximadamente 162 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan variantes GGUF o cuantizadas) |
| Idiomas soportados | no disponible (modelo especializado en notacion SELFIES, no en lenguaje natural) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Anchura del modelo (d_model) | 768 |
| Multiplicador muP de lectura | 384 / 768 = 0,5 |
| Tamano del repositorio | 5,8 GB |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Qwen3, un transformer decoder-only con atencion causal estandar. El checkpoint ha sido entrenado bajo parametrizacion muP (maximal-update parameterization), una tecnica de escalado de hiperparametros que permite transferir hiperparametros optimos entre anchuras de modelo. En este caso la anchura base de referencia es `d_base = 384`, y el modelo tiene `d_model = 768`, por lo que la capa de lectura (readout) debe multiplicarse por 0,5.

La especializacion quimica se refleja en el entrenamiento sobre representaciones SELFIES (Self-Referencing Embedded Strings), un formato de codificacion molecular que garantiza que cualquier secuencia generada sea una molecula quimicamente valida. El sufijo "atomwise" del identificador sugiere un enfoque de generacion a nivel de atomo. No se dispone de informacion detallada sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

La innovacion tecnica mas destacable es la integracion de muP en el pipeline de carga: el autor proporciona la funcion `load_novomolgen` que instala automaticamente un hook de escalado de logits, evitando el error frecuente de muestrear directamente con `AutoModelForCausalLM` sin aplicar el multiplicador.

## Capacidades

- Generacion de moleculas en formato SELFIES, con validez sintactica garantizada por la notacion.
- Generacion de texto autoregresiva condicionada por prefijos, propia de un modelo causal.
- Especializacion quimica orientada a descubrimiento molecular y diseno de compuestos.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documenta capacidad multilingue en lenguaje natural; el dominio es la notacion SELFIES.
- No se documentan capacidades de vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Generacion de bibliotecas moleculares virtuales: el modelo puede muestrear secuencias SELFIES validas para construir librerias de compuestos destinadas a cribado virtual en pipelines de descubrimiento de farmacos, aprovechando que la notacion SELFIES evita moleculas invalidas.
- Diseno de moleculas condicionado por prefijo: en optimizacion de leads, se puede fijar un fragmento o esqueleto molecular como prefijo SELFIES y dejar que el modelo complete el resto, generando analogos estructurales de un compuesto de interes.
- Aumento de datos para modelos predictivos de propiedades: las moleculas generadas pueden alimentar modelos de QSAR o de prediccion de toxicidad, ampliando el espacio quimico cubierto en entrenamiento.
- Exploracion de espacio quimico en investigacion academica: por su tamano compacto (162 M de parametros) y licencia Apache 2.0, es adecuado para experimentos reproducibles en entornos academicos con recursos limitados.
- Generacion en entornos con restricciones de recursos: el modelo cabe en una GPU consumer y puede ejecutarse en portatiles o estaciones de trabajo con una sola GPU, lo que facilita prototipado rapido.
- Base para fine-tuning especifico de dominio: al ser un checkpoint preentrenado, puede ajustarse con datos de una familia quimica concreta (por ejemplo, inhibidores de una diana terapeutica) para tareas de generacion especializada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (fp32): aproximadamente 0,65 GB solo para pesos (161,8 M x 4 bytes), mas overhead de activaciones y KV cache; en la practica, menos de 2 GB.
- En fp16/bf16: aproximadamente 0,32 GB para pesos; inferencia viable en cualquier GPU con 2 GB o mas.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090, etc.) es mas que suficiente; tambien funciona en CPU para prototipado.
- Cabe holgadamente en GPU consumer, incluidas GPUs de gama de entrada.
- Opciones de despliegue: la model card indica carga mediante `load_novomolgen` del proyecto NovoMolGen; los tags incluyen `text-generation-inference` y `endpoints_compatible`, lo que sugiere compatibilidad con TGI. No se documentan variantes GGUF para llama.cpp ni Ollama.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Dominio | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NovoMolGen_qwen3_157m_selfies_atomwise | 161,8 M | no disponible | Generacion molecular SELFIES | Apache 2.0 | Hugging Face (bisectgroup) |
| Modelos quimicos comparables | no disponible | no disponible | Generacion molecular | no disponible | no disponible |

No se dispone de informacion sobre modelos comparables en la documentacion proporcionada.

## Limitaciones y advertencias

- Riesgo critico de uso incorrecto: muestrear directamente con `AutoModelForCausalLM` sin aplicar el multiplicador muP (`logit_mult = 0.5` para este checkpoint) produce logits con temperatura efectiva incorrecta. Es obligatorio cargar mediante `load_novomolgen`.
- El modelo esta especializado en notacion SELFIES; no es un modelo de proposito general y no debe esperarse calidad en lenguaje natural.
- No se documentan datos sobre sesgos, composicion del dataset de entrenamiento ni evaluacion de toxicidad o sesgo quimico.
- Riesgo de alucinacion en el sentido de generar moleculas sintacticamente validas pero quimicamente inestables o no sintetizables; la validez SELFIES no garantiza viabilidad quimica.
- No se documenta la longitud de contexto, lo que limita el diseno de estrategias de generacion con prefijos largos.
- Licencia Apache 2.0: permite uso comercial con atribucion y sin restricciones copyleft, pero el usuario debe verificar el cumplimiento de las condiciones de la licencia.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validacion comunitaria; conviene evaluar su calidad empiricamente antes de usarlo en produccion.
- El tamano del repositorio (5,8 GB) es desproporcionado respecto a los pesos del modelo (menos de 1 GB en fp32), lo que sugiere la inclusion de artefactos adicionales no documentados.

## Enlaces

- Hugging Face: https://huggingface.co/bisectgroup/NovoMolGen_qwen3_157m_selfies_atomwise_22ac0a74
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la informacion disponible.
