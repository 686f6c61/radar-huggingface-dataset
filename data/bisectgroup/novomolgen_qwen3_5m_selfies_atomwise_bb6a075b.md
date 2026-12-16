# bisectgroup/NovoMolGen_qwen3_5m_selfies_atomwise_bb6a075b

## Resumen

NovoMolGen es una familia de modelos de lenguaje quimico de tipo causal (arquitectura Qwen3) entrenada por bisectgroup para generacion de moleculas. Este checkpoint concreto, `NovoMolGen_qwen3_5m_selfies_atomwise_bb6a075b`, tiene 5.649.408 parametros y esta especializado en la representacion SELFIES con tokenizacion atomwise, es decir, genera moleculas validas como secuencias de texto quimico en lugar de SMILES convencionales.

El modelo se ha entrenado bajo maximal-update parameterization (muP) con ancho base `d_base = 384`, lo que permite transferir hiperparametros entre anchos de modelo. El checkpoint tiene `d_model = 192`, por lo que requiere un multiplicador de logits de `logit_mult = 384 / 192 = 2` en la capa de salida; sin esta correccion la temperatura efectiva del muestreo es incorrecta.

Su relevancia practica es doble: por un lado, ofrece una base ligera (5,6 M de parametros) para generacion de moleculas en entornos con recursos muy limitados; por otro, sirve como punto de partida para fine-tuning en tareas de diseno molecular, filtrado por propiedades o generacion condicionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal tipo Qwen3 (text-generation) |
| Parametros totales | 5.649.408 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizacion no documentada) |
| Idiomas soportados | no disponible (dominio quimico: SELFIES) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Qwen3 en configuracion causal para generacion de texto, adaptada al dominio quimico. El vocabulario y la tokenizacion operan sobre SELFIES (Self-Referencing Embedded Strings) con tokenizacion atomwise, lo que garantiza que las secuencias generadas correspondan a moleculas quimicamente validas por construccion. El checkpoint tiene un ancho de modelo `d_model = 192` y 5,65 millones de parametros totales.

El entrenamiento se realizo bajo maximal-update parameterization (muP) con ancho base `d_base = 384`. Esto implica que la capa de readout debe escalarse con `logit_mult = 384 / d_model = 2` para este checkpoint. La model card advierte explicitamente de que no se debe muestrear directamente con `AutoModelForCausalLM` sin aplicar el multiplicador, y recomienda cargar el modelo mediante `load_novomolgen`, que instala el hook de escalado del readout automaticamente. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Generacion de moleculas en formato SELFIES con tokenizacion atomwise, produciendo secuencias quimicamente validas.
- Modelado de lenguaje causal sobre cadenas quimicas: completado y muestreo autoregresivo de moleculas.
- Fine-tuning sobre tareas quimicas especificas (diseno molecular, generacion condicionada, filtrado por propiedades) gracias a su tamano reducido y licencia permisiva.
- Compatibilidad con `text-generation-inference` y endpoints compatibles con la API de transformers.
- No se documentan capacidades de tool calling, agentes, vision, audio ni modo de razonamiento extendido.
- Capacidades multilingues: no aplica ni esta documentado; el dominio es exclusivamente quimico.

## Casos de uso

- Generacion de moleculas candidatas en cribado virtual: el modelo muestrea SELFIES validos que se convierten a SMILES y se evaluan con docking o propiedades ADMET, reduciendo el espacio de busqueda frente a metodos aleatorios.
- Fine-tuning para diseno de moleculas con propiedades objetivo: al tener solo 5,6 M de parametros, se puede reentrenar en una unica GPU consumer sobre datasets de moleculas etiquetadas con propiedades (logP, solubilidad, toxicidad).
- Aumento de datos para modelos predictivos: generar moleculas sinteticas validas para ampliar datasets de entrenamiento de clasificadores de actividad o de modelos QSAR.
- Prototipado rapido de pipelines de generacion molecular: su tamano permite iterar en notebooks y entornos de desarrollo sin infraestructura GPU dedicada.
- Generacion condicionada por prefijo: dado un fragmento SELFIES inicial (scaffold), completar la molecula con el modelo autoregresivo para explorar derivados de un esqueleto conocido.
- Educacion e investigacion en modelado de lenguaje aplicado a quimica: sirve como ejemplo reproducible de entrenamiento muP y de tokenizacion atomwise sobre SELFIES.
- Base para experimentos de escalado muP: al compartir `d_base = 384` con el resto de la familia NovoMolGen, permite comparar checkpoints de distinto ancho bajo hiperparametros transferidos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 (5,65 M de parametros ocupan ~22 MB en pesos; el resto es overhead de activaciones y contexto). Cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; tambien es viable en CPU para inferencia de baja latencia.
- Cabe en GPU consumer: si, en practicamente cualquier modelo (GTX 1050, RTX 2060, RTX 4090, etc.).
- Opciones de despliegue: transformers con `load_novomolgen` (obligatorio para el escalado muP del readout), text-generation-inference y endpoints compatibles. No se documenta soporte en llama.cpp, Ollama ni vLLM.
- Latencia y throughput estimados: no disponibles; por el tamano del modelo se espera una latencia muy baja incluso en CPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

No se dispone de datos de otros modelos de generacion molecular en la informacion proporcionada para establecer una comparativa con cifras. Como referencia cualitativa de la categoria:

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| NovoMolGen_qwen3_5m_selfies_atomwise | 5,65 M | no disponible | apache-2.0 | Hugging Face |
| Alternativas de generacion molecular | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El muestreo directo con `AutoModelForCausalLM` produce logits con temperatura efectiva incorrecta: es obligatorio aplicar `logit_mult = 384 / d_model = 2` o cargar mediante `load_novomolgen`.
- No hay informacion sobre sesgos del dataset de entrenamiento ni sobre la diversidad quimica cubierta.
- Riesgo de generar moleculas quimicamente validas pero sinteticamente inaccesibles o con propiedades indeseadas; se recomienda filtrado posterior con herramientas quimicas (RDKit, docking, ADMET).
- Longitud de contexto no documentada; no se conoce el limite maximo de tokens SELFIES por molecula.
- El modelo no esta alineado con instrucciones ni con preferencias humanas (no hay evidencia de RLHF/DPO), por lo que no debe usarse como asistente conversacional.
- Licencia Apache 2.0: permite uso comercial con atribucion y sin restricciones copyleft, pero conviene revisar las condiciones del dataset de entrenamiento (no documentadas).
- El checkpoint fue creado en diciembre de 2026 y no tiene descargas ni likes registrados; no hay evidencia de uso en produccion ni de validacion externa.

## Enlaces

- Hugging Face: https://huggingface.co/bisectgroup/NovoMolGen_qwen3_5m_selfies_atomwise_bb6a075b
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion disponible.
