# adpretko/celerity-906m-8k-ad0p8-ild

## Resumen

Celerity 906M — 8k — ad0p8-ild es un checkpoint de un modelo de lenguaje de aproximadamente 906 millones de parametros, desarrollado por el usuario adpretko y publicado en Hugging Face. Se trata de una conversion desde el formato nativo de Cerebras CS al formato de Hugging Face, realizada con coincidencia estricta de claves del checkpoint. El modelo esta entrenado con una longitud de secuencia de 8k tokens y pertenece a la familia de experimentos denominados Celerity, asociados a la infraestructura cbcore 2.6.0.

La variante ad0p8-ild hace referencia a una configuracion con attention dropout de 0,8, un valor inusualmente alto que sugiere un experimento centrado en regularizacion del mecanismo de atencion. El checkpoint proviene de la ejecucion checkpoint_29117 y sustituye a una revision anterior del mismo tamano que se habia entrenado sobre un pool HDF5 de repeticion insuficiente; esta revision corresponde al experimento corregido sin repeticion sobre CommonPile (cp_906_msl8k_norepeat).

El modelo emplea codigo de modelado personalizado (custom Celerity Hugging Face modeling code), por lo que requiere cargarse con trust_remote_code=True. La informacion publica disponible es muy limitada: no se detallan licencia, idiomas, arquitectura exacta ni resultados de evaluacion, lo que lo situa como un artefacto de investigacion mas que como un modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Celerity, codigo de modelado personalizado); detalles internos no disponibles |
| Parametros totales | 906M (aproximadamente 906 millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 8.192 tokens (8k) |
| Tipos de cuantizacion | no disponible (pesos publicados presumiblemente en formato nativo PyTorch; no se listan GGUF ni otras variantes) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | PyTorch / safetensors con custom_code (repo de 3,6 GB); requiere trust_remote_code=True |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna mas alla de identificar el modelo como perteneciente a la familia Celerity y requerir codigo de modelado propio. Por la nomenclatura y el tamano (906M), se trata de un transformer decoder-only de escala media, con una ventana de contexto de 8k tokens. La variante ad0p8-ild incorpora attention dropout con tasa 0,8, un valor muy elevado que apunta a un experimento de regularizacion agresiva durante el entrenamiento.

El entrenamiento se realizo sobre CommonPile, un corpus abierto de datos, en una ejecucion corregida sin repeticion (cp_906_msl8k_norepeat) que reemplaza a una revision anterior entrenada sobre un pool HDF5 de tamano insuficiente y con repeticion de datos. El checkpoint publicado corresponde al paso 29117 y fue convertido desde el formato de Cerebras CS con cbcore 2.6.0, aplicando coincidencia estricta de claves para garantizar la integridad de la conversion. No se especifican el numero total de tokens vistos, la composicion exacta del dataset ni si hubo fases de RLHF o DPO.

## Capacidades

- Generacion de texto autoregresiva con ventana de contexto de 8k tokens.
- Modelado de lenguaje base: no se documenta un ajuste especifico de instrucciones, por lo que su uso previsto es como modelo de continuacion de texto o base para fine-tuning.
- Razonamiento y codigo: no hay evidencia publicada de capacidades especificas en estas areas.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles; no se declara lista de idiomas.
- Capacidades especiales (modo thinking, vision, audio): no disponibles.

## Casos de uso

- Investigacion sobre regularizacion de atencion: el valor de attention dropout de 0,8 convierte al modelo en un sujeto de estudio para analizar el efecto de una regularizacion extrema en la estabilidad del entrenamiento y la calidad de la generacion.
- Fine-tuning como modelo base de 906M: su tamano permite ajustarlo en una unica GPU de gama alta para tareas de dominio especifico (clasificacion de texto, resumen, extraccion de informacion) partiendo de un checkpoint preentrenado en CommonPile.
- Reproducibilidad de experimentos Cerebras: sirve para replicar o auditar la conversion de formato CS a Hugging Face con coincidencia estricta de claves, util en pipelines de investigacion que migran checkpoints entre infraestructuras.
- Generacion de texto de contexto medio: con 8k tokens de ventana puede procesar documentos de varias paginas para tareas de continuacion, parafrasis o generacion de borradores en entornos de prototipado.
- Evaluacion comparativa de datasets: al estar entrenado sobre CommonPile sin repeticion, es util para estudios sobre el impacto de la calidad y diversidad del corpus en modelos de menos de mil millones de parametros.
- Docencia y experimentacion en NLP: su tamano moderado y su naturaleza abierta lo hacen adecuado para laboratorios donde se ensenan tecnicas de preentrenamiento, conversion de checkpoints y evaluacion de modelos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (fp32): aproximadamente 3,6 GB solo para pesos, mas overhead de activaciones y cache KV para 8k tokens.
- VRAM estimada en fp16/bf16: alrededor de 1,8 GB para pesos, con overhead adicional por contexto.
- GPU recomendadas: tarjetas consumer con 8 GB o mas (RTX 3060 12 GB, RTX 4070, RTX 4090) son suficientes para inferencia en precision reducida; A100 o H100 no son necesarias para este tamano.
- Cabe en GPU consumer: si, en la mayoria de tarjetas con 8 GB o mas, siempre que se use precision fp16/bf16.
- Opciones de despliegue: al requerir codigo personalizado, la via natural es transformers con trust_remote_code=True; la compatibilidad con vLLM, llama.cpp, Ollama o TGI no esta documentada y dependeria de que exista soporte para la arquitectura Celerity.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Celerity 906M — 8k — ad0p8-ild | 906M | 8k | no disponible | Hugging Face, requiere trust_remote_code |
| Modelos de ~1B de la familia Llama (referencia generica) | ~1B | 2k-8k segun version | licencia comunitaria | amplia, ecosistema estandar |
| Modelos de ~1B tipo GPT-Neo / Pythia | 1B-1,4B | 2k | permisiva (MIT/Apache en varios) | amplia, sin codigo personalizado |

La comparacion cuantitativa de rendimiento no es posible porque no se han publicado resultados de benchmarks para este checkpoint. Frente a alternativas de tamano similar, la diferencia principal es operativa: Celerity exige codigo de modelado propio y no declara licencia ni idiomas, lo que reduce su interoperabilidad con herramientas estandar.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; al entrenarse sobre CommonPile, puede heredar sesgos presentes en ese corpus.
- Riesgo de alucinacion: alto en un modelo base de 906M sin ajuste de instrucciones; no debe usarse como fuente de verdad sin verificacion.
- Limitaciones de contexto o idioma: ventana de 8k tokens; no se declara cobertura idiomatica, por lo que el rendimiento fuera del ingles (idioma dominante en muchos corpus web) es incierto.
- Restricciones de licencia: la licencia no esta disponible, lo que impide confirmar si se permite uso comercial; debe contactarse con el autor antes de cualquier despliegue productivo.
- Requiere trust_remote_code=True, lo que implica ejecutar codigo del repositorio; conviene auditar el codigo antes de cargarlo en entornos sensibles.
- El attention dropout de 0,8 es un valor de experimentacion; puede afectar a la calidad y coherencia de las salidas en comparacion con configuraciones convencionales.
- Es un artefacto de investigacion con 44 descargas y sin likes; no hay evidencia de validacion externa ni de soporte comunitario.

## Enlaces

- Hugging Face: https://huggingface.co/adpretko/celerity-906m-8k-ad0p8-ild
- Repositorio de codigo Celerity: no disponible en la informacion proporcionada
- Paper o blog del autor: no disponible en la informacion proporcionada
- Demo: no disponible en la informacion proporcionada
