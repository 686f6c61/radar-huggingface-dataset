# aryadevkota/Caliper

## Resumen

Caliper es un modelo de lenguaje conversacional especializado en costura, construccion de prendas, seleccion de tejidos y calibracion de maquinas de coser. Lo desarrolla Arya Devkota como un ajuste fino (fine-tuning) supervisado del modelo base Qwen2.5-7B-Instruct, empleando QLoRA de 4 bits y publicando los pesos finales en cuantizacion GGUF Q5_K_M. El modelo resuelve un problema muy concreto: asistir a costureras y aficionados en decisiones que normalmente requieren experiencia, como elegir una aguja adecuada, ajustar la tension superior o diagnosticar defectos de puntada.

La relevancia de Caliper no esta en su tamano ni en sus capacidades generales, sino en la especializacion vertical. Con solo 124 conversaciones de entrenamiento en formato ChatML, el autor ha adaptado un modelo generalista de 7.600 millones de parametros a un dominio tecnico muy delimitado, manteniendo la licencia Apache 2.0 heredada del modelo base. Esto permite desplegarlo en infraestructura modesta y usarlo como backend de una aplicacion web (Caliper Sewing Companion) con inferencia en Hugging Face ZeroGPU.

El modelo esta pensado exclusivamente para ingles y para conversaciones multi-turno sobre costura. No es un asistente general: la model card indica que el modelo redirige activamente las consultas fuera de dominio hacia temas textiles. Su utilidad practica depende de combinarlo con herramientas deterministas de calculo (geometria de patrones, metraje) y de verificar siempre las recomendaciones sobre retales de prueba.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal, arquitectura qwen2 (fine-tune de Qwen2.5-7B-Instruct) |
| Parametros totales | 7.615.616.512 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (los ejemplos de uso emplean n_ctx=2048) |
| Tipos de cuantizacion | GGUF Q5_K_M (5,07 GiB); entrenamiento con QLoRA de 4 bits |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (caliper-q5_k_m.gguf); repo de 6,4 GB |

## Arquitectura y entrenamiento

Caliper se basa en la arquitectura qwen2 de Qwen2.5-7B-Instruct, un transformer causal denso de 7.615.616.512 parametros. El ajuste se realizo con QLoRA de 4 bits sobre el modelo base y posteriormente se fusionaron los adaptadores y se cuantizo el resultado a GGUF Q5_K_M. No se documentan innovaciones arquitectonicas propias: el modelo hereda el mecanismo de atencion y el tokenizador de Qwen2.5.

El conjunto de entrenamiento es compacto y muy curado: 124 conversaciones en formato ChatML, de las cuales 9 son dialogos multi-turno disenados para probar la coherencia contextual ante cambios de estilo de prenda, sustituciones de tejido y respuestas breves. Los datos estan anclados en un catalogo local de 180 tejidos (muestreado de forma round-robin entre tejido de calada, punto, pelo, recubierto, red y encaje) y en especificaciones de 50 maquinas de coser. El dataset se genera con el script build_caliper_dataset.py del repositorio del autor. No se menciona en la informacion disponible el uso de RLHF, DPO ni datos de preferencia.

## Capacidades

- Generacion de texto conversacional multi-turno en ingles sobre costura y confeccion.
- Planificacion de prendas con siluetas fuera de plantillas fijas: faldas de sirena, faldas cruzadas, vestidos al bies, raglan y capas superpuestas.
- Seleccion de tejidos: distincion entre tejido de calada y de punto, direccion del hilo, elasticidad y emparejamiento con pie prensatelas.
- Recomendacion de agujas y galgas segun tejido y maquina.
- Sugerencia de ajustes iniciales de tension superior, longitud y anchura de puntada para 50 modelos de maquina de coser.
- Diagnostico de defectos de puntada: anidamiento de hilos (bird-nesting), fruncido, puntadas saltadas y riesgo de flexion o rotura de aguja.
- Formulacion de preguntas aclaratorias cuando faltan datos de la maquina o del tejido.
- Redireccion de consultas fuera de dominio hacia el ambito textil.
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento explicito.

## Casos de uso

- Asistente de atencion al cliente en una tienda de costura: el modelo gestiona conversaciones multi-turno en ingles sobre eleccion de tejidos y agujas, manteniendo el contexto entre turnos gracias a las 9 conversaciones multi-turno con las que fue entrenado.
- Backend conversacional de una aplicacion web de costura: ya se usa como motor de lenguaje del espacio Gradio ZeroGPU aryadevkota/caliperapi, combinado con verificacion determinista de geometria, calculo de metraje y guardrails anti-prompt-injection.
- Diagnostico guiado de defectos de puntada: el usuario describe el sintoma (fruncido, puntadas saltadas) y el modelo propone causas y ajustes iniciales de tension y longitud de puntada.
- Puesta a punto inicial de una maquina de coser: dado un modelo de maquina entre los 50 documentados, el modelo sugiere valores de partida de tension, longitud y anchura de puntada que el usuario valida en un retal.
- Planificacion de prendas personalizadas: asesoria sobre construccion de faldas al bies, raglan o capas, adaptando la recomendacion al tejido elegido.
- Formacion de principiantes: el modelo adopta un tono paciente y cercano (segun el system prompt recomendado) y hace preguntas aclaratorias cuando la consulta es incompleta.
- Prototipado rapido de un chatbot vertical: al ser un GGUF Q5_K_M de 5,07 GiB, se puede desplegar con llama-cpp-python o transformers en una GPU consumer para validar un producto de nicho antes de invertir en un modelo mayor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo GGUF Q5_K_M ocupa 5,07 GiB; en la practica se necesita algo mas para el contexto y el overhead del runtime (del orden de 6-7 GB con contexto moderado).
- GPU recomendadas: cualquier GPU con 8 GB o mas de VRAM para el GGUF cuantizado; para FP16/BF16 del modelo completo se requeriria aproximadamente el doble de memoria (unos 15 GB), por lo que una RTX 4090 (24 GB), A100 o H100 son suficientes.
- Cabe en GPU consumer: si, en tarjetas de 8 GB o mas (por ejemplo RTX 3060 Ti, RTX 4060, RTX 3070) usando el GGUF Q5_K_M.
- Opciones de despliegue: transformers con el paquete gguf instalado, llama-cpp-python con chat_format="chatml", y por extension cualquier runtime compatible con GGUF (llama.cpp, Ollama). El autor lo sirve en Hugging Face ZeroGPU mediante Gradio.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. Los ejemplos de la model card usan max_new_tokens=512, temperature=0.25 y top_p=0.9.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Caliper | 7.615.616.512 | no disponible | Costura y confeccion (fine-tune QLoRA) | Apache 2.0 | GGUF Q5_K_M en Hugging Face |
| Qwen2.5-7B-Instruct | 7.615.616.512 (mismo base) | no disponible en la informacion | Asistente general | Apache 2.0 | Pesos completos en Hugging Face |
| Modelos generalistas de 7B (familia Llama, Mistral) | ~7-8B | no disponible en la informacion | Proposito general | Varía segun modelo | Multiples formatos |

La comparacion relevante es contra el propio modelo base: Caliper no supera a Qwen2.5-7B-Instruct en capacidades generales, sino que lo especializa en un dominio concreto a costa de perder utilidad fuera de el. Frente a otros modelos de 7B generalistas, la ventaja de Caliper es la consistencia de tono y la orientacion al dominio textil; la desventaja es su unico idioma y su alcance limitado.

## Limitaciones y advertencias

- El conjunto de ajuste es muy pequeno (124 ejemplos), por lo que tejidos de nicho, terminologia regional de sastreria o maquinas antiguas poco comunes dependen en mayor medida del conocimiento del modelo base.
- Los valores de tension, longitud y anchura de puntada varian segun el desgaste de cada maquina, la marca de hilo, la entretela y el numero de capas; hay que probar siempre en un retal antes de coser la prenda final.
- La cuantizacion Q5_K_M introduce una variacion de calidad menor respecto a los pesos FP16/BF16.
- El modelo solo soporta ingles; no se ha entrenado para castellano ni otros idiomas.
- Riesgo de alucinacion en calculos exactos de geometria de patrones o metraje: la model card recomienda usar herramientas deterministas para esos calculos en lugar de dejar que el modelo los estime.
- El modelo esta entrenado para redirigir consultas fuera de dominio; no es adecuado como asistente general, de programacion ni para consejo medico o legal.
- No debe usarse para certificacion de equipos industriales ni para operar maquinaria con riesgos electricos o mecanicos sin supervision.
- Licencia Apache 2.0: permite uso comercial, pero conviene conservar los avisos de atribucion correspondientes al modelo base Qwen2.5-7B-Instruct.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/aryadevkota/Caliper
- Repositorio GitHub: https://github.com/aryadevkota/caliper
- Demo / Inference API Space: https://huggingface.co/spaces/aryadevkota/caliperapi
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
