# Adrift-Kami/xusong-lyric-lora

## Resumen

Xusong lyric LoRA es un adaptador QLoRA publicado por el usuario Adrift-Kami sobre el modelo base Qwen/Qwen2.5-7B-Instruct. Su unico proposito es generar fragmentos de letras de canciones en chino con el estilo del cantautor Xu Song (许嵩). No es un modelo completo, sino un adaptador de bajo rango que se carga sobre el modelo base de 7.000 millones de parametros de Alibaba.

El proyecto nace de un experimento de ajuste fino con 107 letras de Xu Song y se distribuye como el checkpoint de la epoca 2 (ck28), no el de menor perdida. El autor documenta que la perdida de entrenamiento desciende hasta 0,426 en la epoca 8, pero la tasa de fragmentos utilizables segun evaluacion humana alcanza su maximo en la epoca 2 (2 de 5 en lectura directa, 10 de 30 en prueba por lotes), con un 33 % de acierto. A partir de la epoca 3 el modelo empieza a reproducir canciones ajenas al conjunto de entrenamiento y a perder la capacidad de seguir instrucciones.

Es relevante como caso practico de sobreajuste temprano en ajuste fino con LoRA sobre datos creativos muy reducidos: demuestra que minimizar la perdida no equivale a maximizar la calidad percibida. El adaptador se ofrece bajo licencia Apache-2.0, ocupa unos 0,1 GB y esta pensado como herramienta de ideacion para letristas, no como generador de canciones completas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (QLoRA) sobre transformer decoder-only Qwen2.5-7B-Instruct |
| Parametros totales | 7.000 millones (modelo base); adaptador LoRA con r=16, alpha=32 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del modelo base Qwen2.5-7B-Instruct) |
| Tipos de cuantizacion | base cargada en 4 bits durante el entrenamiento; el adaptador se distribuye en safetensors (pesos LoRA sin cuantizar) |
| Idiomas soportados | chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT); requiere el modelo base Qwen2.5-7B-Instruct |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen2.5-7B-Instruct, un transformer decoder-only de 7.000 millones de parametros. La configuracion LoRA usa rango 16, alpha 32, dropout 0,05 y modulos objetivo q_proj, k_proj, v_proj, o_proj, gate, up y down, es decir, atencion completa y capas MLP. El entrenamiento emplea paged_adamw_8bit con tasa de aprendizaje 2e-4, tamano de lote 1 con acumulacion de gradiente 8, bf16 y checkpointing de gradiente, con longitud maxima de 768 tokens.

El conjunto de datos son 107 letras de Xu Song limpiadas y convertidas a formato de mensajes conversacionales; no se distribuye con el repositorio. El entrenamiento se ejecuto en una RTX 4060 Ti de 8 GB con 31,8 GB de RAM y 4 epocas en aproximadamente 39 minutos. No se documenta el uso de RLHF ni DPO; es ajuste supervisado puro sobre datos creativos. La innovacion destacable es metodologica: el autor evalua cinco checkpoints con lectura humana y elige el de la epoca 2 frente al de menor perdida, documentando que las epocas tardias pierden la adherencia a instrucciones y revierten a los priors del modelo base.

## Capacidades

- Generacion de fragmentos de letra en chino con estilo Xu Song, orientada a ideacion y no a canciones completas.
- Generacion de texto conversacional heredada del modelo base Qwen2.5-7B-Instruct.
- Capacidad de seguir instrucciones basicas de formato (mensajes de chat) en el checkpoint de la epoca 2, aunque degradada respecto al base.
- No soporta tool calling ni function calling de forma fiable: el ajuste fino sobre letras no preserva esas capacidades y el autor no las valida.
- No se documentan capacidades de agente, razonamiento multi-paso, vision ni audio.
- Capacidad multilingue limitada al chino; el autor reporta mezcla de chino e ingles en checkpoints tardios, no en el distribuido.
- No dispone de modo de razonamiento explicito ni etiquetas think.

## Casos de uso

- Ideacion de letras para letristas: el modelo produce fragmentos de 300 tokens con combinaciones de imagenes y frases inesperadas que el autor describe como labor de sastre; el humano selecciona y reescribe.
- Exploracion de estilo en produccion musical: util para generar borradores de estribillos o versos con una estetica concreta antes de pasar a composicion real.
- Prototipado de letras para demos: permite obtener material rapido en chino para maquetas internas, sin pretension de publicacion.
- Investigacion sobre sobreajuste en LoRA: el repositorio y el proyecto asociado documentan la curva perdida frente a calidad percibida, util como caso de estudio en ajuste fino con datos escasos.
- Generacion de variantes controladas: con temperatura 1,05 y repetition_penalty 1,15-1,20 se obtienen varias propuestas por prompt para comparar y mezclar.
- Ejercicios de escritura creativa: sirve como disparador de ideas en talleres de composicion en chino, siempre con revision humana.
- No es adecuado para generar canciones completas, para produccion automatica sin supervision ni para uso comercial directo de los textos generados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. El autor aporta una evaluacion humana propia por checkpoint:

| Checkpoint | Epoca | Perdida de entrenamiento | Utilidad humana | Notas |
|---|---|---|---|---|
| ck14 | 1 | 2,671 | 0,5 / 5 | Frases largas y vulgares, topicos de estilo clasico |
| ck28 (distribuido) | 2 | 2,151 | 2 / 5 | El mas estable; 10 de 30 en prueba por lotes (33 %) |
| ck42 | 3 | 1,693 | 1 / 5 | Empieza a repetir canciones ajenas al conjunto |
| ck56 | 4 | 1,649 | 0,5 / 5 | Monologos de 400 caracteres sin salto de linea, infantilizacion |
| run1 8e | 8 | 0,426 | 3 / 10 | Mezcla chino-ingles, finales en "la", caracteres corruptos |

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador ocupa unos 0,1 GB; el modelo base en bf16 requiere aproximadamente 15-16 GB y en 4 bits unos 5-6 GB.
- GPU recomendadas: A100 o H100 para servicio concurrente; RTX 4090 o RTX 3090 para uso individual en bf16.
- Cabe en GPU de consumo: el autor entreno y probo en una RTX 4060 Ti de 8 GB con el base cuantizado a 4 bits; en 4 bits cabe en tarjetas de 8 GB.
- Opciones de despliegue: transformers con PEFT (metodo documentado por el autor), vLLM y TGI fusionando el adaptador o cargandolo como LoRA, llama.cpp y Ollama requiriendo conversion a GGUF del modelo fusionado.
- Latencia y throughput: el autor reporta aproximadamente 25 segundos por fragmento de 300 tokens en una RTX 4060 Ti de 8 GB; no se documentan cifras de throughput en otras GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xusong lyric LoRA (este) | 7.000 M (base) + adaptador r=16 | no disponible | Letras en chino estilo Xu Song | Apache-2.0 | Hugging Face, 0 descargas |
| Qwen2.5-7B-Instruct (base) | 7.000 M | no disponible en la informacion | Proposito general, multilingue | Apache-2.0 | Hugging Face |
| Adaptadores LoRA de estilo sobre otros modelos base | variable | variable | Estilo creativo | variable | variable |

No se dispone de datos de benchmarks comparativos con otras alternativas de generacion de letras en chino en la informacion proporcionada.

## Limitaciones y advertencias

- Deriva de nombres propios: el modelo inventa nombres fuera del conjunto de entrenamiento (por ejemplo, Xu Wenqiang o Xia Yi) al imitar el habito de nombrar personajes; el autor advierte no copiarlos junto con los fragmentos.
- Acumulacion ocasional de topicos de estilo clasico ("una lampara solitaria ilumina mi corazon") y collage de versos famosos ajenos ("chou dao duan shui", "da jiang dong qu").
- Estructura de parrafos inestable: en epocas tardias aparecen bloques de 400 caracteres sin salto de linea; el checkpoint distribuido lo presenta en menor medida.
- Solo validado en fragmentos cortos de 300 tokens; no hay evaluacion sistematica de textos largos.
- Riesgo de alucinacion y de reproducir fragmentos de letras con derechos: el autor indica que el adaptador no contiene el corpus ni reproduce letras completas, pero el riesgo existe.
- Restricciones de licencia: el adaptador es Apache-2.0, pero los datos de entrenamiento son obra de Xu Song con derechos de autor; el uso previsto es aprendizaje personal y asistencia creativa, y los resultados no deben publicarse como material original.
- El autor no garantiza la conformidad del contenido generado; el texto final debe escribirse por una persona.
- Capacidad de seguir instrucciones degradada respecto al modelo base en checkpoints posteriores; el distribuido es el mas estable pero no equivale al base.
- Sin soporte fiable de tool calling ni de tareas de agente.

## Enlaces

- Hugging Face: https://huggingface.co/Adrift-Kami/xusong-lyric-lora
- Repositorio del proyecto (scripts de entrenamiento, experimentos y notas): https://github.com/Adrift-kami/xusong-lyric-prompter
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
