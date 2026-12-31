# MaLA-LM/FineOPUS-African-LoRA-AfriqueQwen-4B

## Resumen

FineOPUS African LoRA (AfriqueQwen-4B) es un conjunto de adaptadores LoRA desarrollado por MaLA-LM (McGill Language and AI Lab) sobre el modelo base McGill-NLP/AfriqueQwen-4B, un modelo de 4.000 millones de parámetros orientado a lenguas africanas. Su propósito es la traducción automática bidireccional entre inglés y 20 lenguas africanas: hausa, yoruba, igbo, suajili, amárico, zulú, xhosa, kinyarruanda, somalí, tigriña, wolof, bambara, fon, ewé, lingala, twi, shona, luganda, setsuana y chichewa.

El proyecto publica tres adaptadores independientes según el corpus de entrenamiento (`stage6`, `mala` y `nllb`), cada uno entrenado con 50.000 pares de frases por idioma y en ambos sentidos durante una época, con rango 32, alpha 64 y todas las capas lineales. El repositorio ocupa 0,8 GB, lo que permite un despliegue ligero mediante PEFT sobre el modelo base en lugar de distribuir pesos completos.

Su relevancia radica en que las lenguas africanas de bajos recursos suelen quedar fuera de los modelos multilingües generalistas; estos adaptadores ofrecen una mejora medible en chrF++ sobre FLORES-200 (hasta 6,1 puntos en dirección africano-a-inglés con el adaptador `stage6`) con un coste de ajuste muy reducido y licencia MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT, rango 32, alpha 64, todas las capas lineales) sobre transformer decoder-only Qwen de 4B |
| Parametros totales | No disponible (el adaptador ocupa 0,8 GB; el modelo base es de 4B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible en la ficha; el ejemplo usa `bfloat16` con `device_map="auto"` |
| Idiomas soportados | Inglés y 20 lenguas africanas: hausa, yoruba, igbo, suajili, amárico, zulú, xhosa, kinyarruanda, somalí, tigriña, wolof, bambara, fon, ewé, lingala, twi, shona, luganda, setsuana, chichewa |
| Licencia | MIT |
| Formato de pesos | Safetensors (adaptadores LoRA PEFT) |

## Arquitectura y entrenamiento

El modelo se distribuye como adaptadores LoRA (biblioteca `peft`) que se cargan sobre el modelo base McGill-NLP/AfriqueQwen-4B, un transformer decoder-only de 4.000 millones de parámetros derivado de la familia Qwen y especializado en lenguas africanas por el grupo McGill-NLP. Se publican tres adaptadores, uno por corpus: `stage6` (FineOPUS Filtered Stage 6), `mala` (MaLA bilingual translation corpus) y `nllb` (filas NLLB de FineOPUS-Original).

Cada adaptador se entrenó con 50.000 pares de frases por idioma, en ambas direcciones (inglés a lengua africana y viceversa), durante una época, con rango 32, alpha 64 y todas las capas lineales. El entrenamiento se realizó sin ejemplos en el prompt, por lo que el formato de instrucción debe ser el empleado en el ejemplo de uso: indicar el par de idiomas y el texto, con el sufijo del idioma destino tras los dos puntos. No se documentan detalles sobre el número total de tokens de entrenamiento, la composición exacta del dataset ni el uso de RLHF o DPO.

## Capacidades

- Traducción automática bidireccional entre inglés y 20 lenguas africanas.
- Formato de prompt de traducción sin ejemplos: «Translate from English to Swahili. Output only the translation» seguido de la frase y el sufijo del idioma destino.
- Inferencia determinista disponible con `do_sample=False` y `max_new_tokens=256`.
- Funciona como adaptador LoRA sobre el modelo base, sin necesitar pesos completos.
- Capacidades de generación general del modelo base AfriqueQwen-4B (razonamiento, código, etc.): no documentadas en la ficha del adaptador.
- Tool calling, modo de razonamiento y capacidades de agente: no documentadas.

## Casos de uso

- Traducción automática de contenidos para lenguas africanas de bajos recursos: usar el adaptador `stage6` o `mala` con el prompt sin ejemplos para traducir textos generales entre inglés y los 20 idiomas cubiertos, con calidad medida en FLORES-200.
- Localización de documentación técnica o interfaces de usuario: el adaptador puede integrarse en un pipeline que envíe fragmentos de texto al modelo base cargado con el adaptador y aplique control de calidad sobre la salida en chrF++ o mediante revisión humana.
- Traducción inversa (lengua africana a inglés) en la que `stage6` obtiene las mayores mejoras (chrF++ medio de 39,8 frente a 33,7 del modelo base): útil para hacer accesibles contenidos escritos originalmente en suajili, hausa, yoruba u otros idiomas.
- Investigación en traducción automática de bajos recursos: los tres adaptadores comparables (`stage6`, `mala`, `nllb`) permiten aislar el efecto del corpus de entrenamiento (FineOPUS filtrado, MaLA o NLLB) sobre el rendimiento.
- Despliegue con recursos limitados: al ser LuaRA sobre un modelo de 4B, se puede cargar el adaptador correspondiente en una GPU única y cambiar de adaptador según el dominio o idioma sin recargar el modelo base.
- Evaluación y benchmarking: usar el adaptador como línea base para comparar nuevos conjuntos de datos de lenguas africanas contra los chrF++ de FLORES-200 publicados.

## Benchmarks y rendimiento

chrF++ en FLORES-200 devtest, media sobre 20 lenguas (inglés a africano / africano a inglés):

| Modelo | chrF++ |
|---|---|
| Modelo base, sin entrenamiento | 27,9 / 33,7 |
| Stage 6 | 29,2 / 39,8 |
| MaLA | 26,8 / 38,4 |
| NLLB | 26,0 / 37,0 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con el modelo base de 4B en `bfloat16` se necesita aproximadamente el peso del modelo base más la memoria de activaciones, y el adaptador añade 0,8 GB de pesos.
- GPU recomendadas: no disponibles en la información proporcionada.
- Compatibilidad con GPU de consumo: no se indica; un modelo de 4B en `bfloat16` o cuantizado cabe en GPUs de consumo, pero no hay datos confirmados en la ficha.
- Opciones de despliegue: carga mediante `peft.PeftModel` y `transformers` con `torch_dtype="bfloat16"` y `device_map="auto"`, según el ejemplo de la ficha.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros base | Contexto | chrF++ (EN&gt;AF / AF&gt;EN) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| FineOPUS African LoRA (Stage 6) | 4B (base AfriqueQwen-4B) | No disponible | 29,2 / 39,8 | MIT | Adaptador LoRA en Hugging Face |
| AfriqueQwen-4B (base, sin ajuste) | 4B | No disponible | 27,9 / 33,7 | No disponible | Hugging Face |
| FineOPUS African LoRA (MaLA) | 4B | No disponible | 26,8 / 38,4 | MIT | Adaptador LoRA en Hugging Face |
| FineOPUS African LoRA (NLLB) | 4B | No disponible | 26,0 / 37,0 | MIT | Adaptador LoRA en Hugging Face |

No se dispone de datos de otros modelos de traducción para lenguas africanas en la información proporcionada.

## Limitaciones y advertencias

- Calidad de datos: en las muestras de entrenamiento, aproximadamente el 32% de los objetivos en hausa de Stage 6 están mayoritariamente en caracteres cirílicos, y un objetivo en xhosa de Stage 6 se repite 23.456 veces en 50.000 pares. Esto puede degradar la calidad de la traducción en esos idiomas.
- Rendimiento no uniforme: la mejora media en chrF++ es moderada y varía por idioma; `stage6` empeora ligeramente en inglés-a-africano respecto a otros adaptadores en algunos casos (29,2 frente a 27,9 del base, pero inferior a otros adaptadores en la dirección inversa según la tabla).
- Diseñado para el formato de prompt sin ejemplos: no se han validado otros formatos de instrucción.
- Licencia MIT sin restricciones de uso comercial, pero el modelo base McGill-NLP/AfriqueQwen-4B tiene su propia licencia, que debe verificarse antes de producción.
- No se documentan sesgos, riesgos de alucinación, longitud de contexto ni cobertura fuera de las 21 lenguas indicadas.
- El adaptador fue entrenado solo con 50.000 pares por idioma y una época, lo que limita la cobertura de dominios especializados.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/MaLA-LM/FineOPUS-African-LoRA-AfriqueQwen-4B
- Modelo base: https://huggingface.co/McGill-NLP/AfriqueQwen-4B
- Código y configuración: https://github.com/MaLA-LM/FineOPUS/tree/add-african-language-eval/african_eval
- Dataset FineOPUS Filtered Stage 6: https://huggingface.co/datasets/MaLA-LM/FineOPUS-Filtered-Stage6
- Dataset FineOPUS Original: https://huggingface.co/datasets/MaLA-LM/FineOPUS-Original
- Corpus bilingüe de traducción MaLA: https://huggingface.co/datasets/MaLA-LM/mala-bilingual-translation-corpus
