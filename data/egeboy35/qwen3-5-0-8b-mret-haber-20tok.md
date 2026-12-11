# egeboy35/Qwen3.5-0.8B-mret-haber-20tok

## Resumen

Qwen3.5-0.8B-mret-haber-20tok es un ajuste fino del modelo base Qwen/Qwen3.5-0.8B realizado por el usuario egeboy35. El objetivo del experimento, denominado "Magibu tarea 04", es ensenar a un modelo de lenguaje pequeno un conjunto de 20 tokens nuevos especificos del turco, orientados al dominio de noticias. Para ello se amplia el tokenizer de Qwen con 20 fusiones BPE extraidas de los tokenizers MRET del autor y se entrenan exclusivamente las filas de embedding correspondientes a esos tokens, manteniendo el resto de los pesos congelados.

El modelo no busca mejorar la capacidad general de Qwen3.5-0.8B, sino demostrar que es posible ensenar tokens nuevos a un modelo pequeno con un coste computacional minimo (unos 42 minutos en una RTX 3070 Laptop) y sin degradar el comportamiento en otros idiomas o dominios. Los resultados publicados indican que el modelo aprende a usar los nuevos tokens en produccion (92 % de acierto en posiciones donde son aplicables) y reduce ligeramente el numero de tokens necesarios para codificar noticias en turco.

Se trata de un modelo de investigacion, no de un asistente conversacional: no se ha realizado SFT ni ajuste por instrucciones, por lo que su uso previsto es la generacion de continuaciones de texto en turco, especialmente en el dominio periodistico. Su relevancia radica en documentar una metodologia reproducible de extension de vocabulario y en aportar metricas detalladas (BPB, uso de tokens, preferencia) sobre el impacto de dicha extension.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3.5 text), con tokenizer extendido |
| Parametros totales | 752.393.024 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos publicados en safetensors, presumiblemente bf16/fp16) |
| Idiomas soportados | Turco (tr); el modelo base soporta otros idiomas, pero el ajuste solo se ha evaluado en turco |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Tamano del repositorio | 1,5 GB |
| Vocabulario | 248.320 tokens (sin cambios; 20 identidades nuevas escritas en filas no usadas, IDs 248077-248096) |
| Modelo base | Qwen/Qwen3.5-0.8B |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del transformer decoder-only de Qwen3.5-0.8B. La unica modificacion estructural es la extension del tokenizer: se anaden 20 reglas de fusion BPE al tokenizer original, y los IDs resultantes (248077-248096) se escriben en filas de embedding que Qwen dejaba sin usar. El vocabulario total no cambia, y los tokens especiales, el ingles y el codigo se segmentan igual que en el modelo original.

El entrenamiento congela todos los pesos excepto las 20 filas nuevas de embedding (compartidas entre entrada y salida). Se usaron 1.990 documentos de noticias en turco (4,4 millones de caracteres) para la seleccion de tokens y el entrenamiento, mas un corpus general de turco limpio de MRET (unos 3 millones de caracteres). Cada paso procesa 8 secuencias de 256 tokens: 6 bloques de noticias y 2 de turco general. La perdida se pondera x2 en las posiciones donde el objetivo es un token nuevo. Se empleo AdamW con learning rate 1e-3 durante 800 pasos en una RTX 3070 Laptop GPU (~42 minutos). La inicializacion de los embeddings nuevos se hizo por promedio de las piezas de Qwen correspondientes (FVT). El conjunto de evaluacion "Haber 2026" (773 noticias de noviembre de 2026, 376 de desarrollo y 397 de test) se mantuvo completamente fuera de la seleccion y del entrenamiento.

## Capacidades

- Generacion de texto en turco, especialmente continuaciones de noticias y frases periodisticas.
- Uso aprendido de 20 tokens nuevos especificos del turco (sufijos, fragmentos y lexemas como `'nın`, `ceğini`, `Türkiye`, ` terör`).
- Capacidad de reducir el numero de tokens necesarios para codificar texto turco de noticias (un 1,11 % en el conjunto de desarrollo).
- Mantiene las capacidades generales del modelo base en turco general e ingles (BPB sin cambios significativos).
- No soporta tool calling, function calling ni razonamiento multi-paso de forma nativa (no se ha entrenado para ello).
- No dispone de modo thinking, vision ni audio.
- No se ha realizado SFT ni alineacion por instrucciones; no es un modelo conversacional.

## Casos de uso

- Investigacion sobre extension de vocabulario: el modelo sirve como referencia reproducible para estudiar como un modelo pequeno aprende tokens nuevos y como afecta al BPB en distintos dominios.
- Generacion de titulares y entradillas de noticias en turco: dado un comienzo de frase periodistica, el modelo puede continuar el texto con un estilo coherente, aprovechando los tokens nuevos para codificar sufijos turcos frecuentes.
- Tokenizacion eficiente de corpus periodisticos turcos: el tokenizer extendido reduce el numero de tokens por documento, lo que puede abaratar el preprocesado y el almacenamiento de grandes colecciones de noticias.
- Experimentos de compresion de texto: util para comparar estrategias de extension de vocabulario frente a tokenizers mas grandes (32k, 64k, 128k) del mismo autor.
- Docencia y divulgacion: ejemplo practico de como inicializar embeddings nuevos (FVT), congelar el resto del modelo y evaluar el impacto con metricas como BPB y tasa de uso de tokens.
- Base para futuros ajustes en turco: al conservar intactos los pesos originales salvo las 20 filas nuevas, puede servir como punto de partida para SFT o para experimentos de dominio en noticias.
- Evaluacion de robustez de tokenizers: los ejemplos de tipo "trampa" del model card permiten estudiar si el modelo usa los tokens nuevos en contextos donde no deberia.

## Benchmarks y rendimiento

Los resultados publicados en la model card se centran en metricas propias del experimento (uso de tokens, BPB y preferencia), no en benchmarks estandar como MMLU o HumanEval.

| Metrica | Solo FVT (antes de entrenar) | v1 | v2 (este modelo) |
|---|---|---|---|
| Uso de tokens nuevos en posiciones aplicables (100 noticias, greedy) | 0/104 (0,0 %) | 167/205 (81,5 %) | 195/212 (92,0 %) |
| Uso de tokens nuevos con repetition_penalty 1,2 | No disponible | 79,3 % | 80,5 % |
| Preferencia por token nuevo (media por token, >=5 apariciones) | 2 % | 49 % | 63 % |
| BPB noticias 2026 (test), diferencia vs Qwen original | +1,35 % | -0,62 % | -1,19 % |
| BPB turco general, diferencia vs Qwen original | +0,46 % | +0,01 % | +0,01 % |
| BPB ingles, diferencia vs Qwen original | +0,00 % | +0,02 % | +0,00 % |
| Tokens nuevos escritos innecesariamente (noticias, greedy) | No disponible | 0 | 0 |
| Tokens nuevos escritos innecesariamente (noticias, repetition_penalty) | No disponible | 2 | 1 |
| Tokens nuevos escritos innecesariamente (turco general) | No disponible | 0 | 0 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16/fp16: aproximadamente 1,5 GB de pesos mas overhead de activaciones y cache KV; en la practica, menos de 4 GB para contextos moderados.
- Cabe en GPU consumer: RTX 3060, RTX 3070, RTX 4060, RTX 4090, entre otras, con amplio margen.
- GPU profesionales recomendadas para mayor throughput: A100, H100, L40S.
- Despliegue: compatible con transformers (libreria declarada), y previsiblemente con vLLM, TGI, llama.cpp y Ollama si se generan conversiones GGUF, aunque no se documentan en la model card.
- El entrenamiento documentado se realizo en una RTX 3070 Laptop GPU en unos 42 minutos para 800 pasos.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen3.5-0.8B-mret-haber-20tok (este) | 752 M | No disponible | Turco (ajuste), base multilingue | Apache 2.0 | Tokenizer extendido con 20 tokens turcos; sin SFT |
| Qwen/Qwen3.5-0.8B | ~0,8 B | No disponible | Multilingue | Apache 2.0 | Modelo base sin extension de vocabulario |
| Qwen3.8-27B-mret-32k-merged | No disponible | No disponible | Turco | No disponible | Tokenizer MRET de 32k del mismo autor, usado como fuente de tokens |
| Qwen3.8-27B-mret-64k-merged | No disponible | No disponible | Turco | No disponible | Tokenizer MRET de 64k del mismo autor |
| Qwen3.8-27B-mret-128k-merged | No disponible | No disponible | Turco | No disponible | Tokenizer MRET de 128k del mismo autor |

La comparativa con modelos de la misma categoria (modelos pequenos ajustados para turco) no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo conversacional: no se ha realizado SFT ni alineacion por instrucciones, por lo que las respuestas a prompts de chat pueden ser incoherentes o fuera de formato.
- El ajuste esta limitado al dominio de noticias en turco; el rendimiento en otros dominios o registros no se ha evaluado.
- Riesgo de alucinacion: al ser un modelo de 0,8 B sin alineacion, puede generar contenido facticamente incorrecto, especialmente en continuaciones largas.
- Sesgos: no se documenta una evaluacion de sesgos; el corpus de entrenamiento son noticias turcas, lo que puede introducir sesgos editoriales y de dominio.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se heredan las condiciones del modelo base Qwen3.5-0.8B, que deben verificarse por separado.
- El tokenizer extendido modifica el comportamiento de segmentacion solo para turco; para otros idiomas se mantiene el original, pero no se ha validado exhaustivamente en produccion multilingue.
- El modelo solo ha sido evaluado con 397 noticias de test y 626 documentos de turco general; el tamano de la evaluacion es limitado.
- No se documentan la longitud de contexto soportada ni los formatos de cuantizacion publicados; habria que generarlos a partir de los pesos safetensors.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/egeboy35/Qwen3.5-0.8B-mret-haber-20tok
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Tokenizer MRET 32k: https://huggingface.co/egeboy35/Qwen3.8-27B-mret-32k-merged
- Tokenizer MRET 64k: https://huggingface.co/egeboy35/Qwen3.8-27B-mret-64k-merged
- Tokenizer MRET 128k: https://huggingface.co/egeboy35/Qwen3.8-27B-mret-128k-merged
