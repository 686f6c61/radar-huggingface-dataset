# BeardedMonster/gemma-3-385m-translate-best

## Resumen

`gemma-3-385m-translate-best` es un modelo de traducción especializado en la dirección inglés a lenguas africanas, desarrollado por BeardedMonster (Aletheia AI) a partir de `google/gemma-3-270m-it`. Se trata de un fine-tune con ajuste adicional mediante GRPO (Group Relative Policy Optimization) con recompensas de estimación de calidad sin referencia, orientado a cubrir más de 120 lenguas africanas de bajos recursos que los modelos generalistas suelen tratar de forma deficiente. El modelo tiene 385 millones de parámetros reales (crece desde los 270M del base al ampliarse el vocabulario con etiquetas de lengua de un solo token) y se distribuye con la librería Transformers en formato safetensors.

La relevancia del modelo reside en su enfoque: en lugar de un traductor multilingüe genérico, emplea 125 etiquetas de lengua de token único (`<yor>`, `<hau>`, `<ibo>`...) que fuerzan la dirección de traducción y permiten cubrir lenguas como yoruba, hausa, igbo, pidgin nigeriano, suajili, zulú, amhárico, bambara, wolof o fulfulde con un modelo de menos de 400M de parámetros. Su tamaño reducido permite desplegarlo en hardware modesto, incluyendo GPU de consumo, lo que facilita su uso en contextos con recursos limitados.

El modelo solo traduce de inglés a lenguas africanas; no existe dirección inversa. Con decodificación greedy alcanza un chrF++ macro de 31,66 en FLORES+ devtest (54 lenguas), 37,17 en NTREX-128 (24 lenguas) y 40,78 en MAFAND-MT (15 lenguas). La licencia es de uso comercial libre con atribución obligatoria y sujeta además a los términos de uso de Gemma 3.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Gemma3ForCausalLM), derivado de google/gemma-3-270m-it |
| Parametros totales | 385.144.448 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No especificada en la model card; el ejemplo de vLLM usa max_model_len=4096 |
| Tipos de cuantizacion | No disponible (pesos publicados en safetensors; admite cuantizacion estandar via llama.cpp/vLLM no documentada por el autor) |
| Idiomas soportados | Inglés como origen; 125 etiquetas de lengua africana como destino (yoruba, hausa, igbo, pidgin, suajili, amhárico, zulú, xhosa, afrikáans, bambara, wolof, fulfulde, etc.) |
| Licencia | Other: uso comercial libre con atribución obligatoria ("Translation models by Aletheia AI") y sujeta a los Gemma Terms of Use y Prohibited Use Policy |
| Formato de pesos | safetensors (repo de 1,6 GB) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de la familia Gemma 3, inicializado desde `google/gemma-3-270m-it`. El autor amplió el vocabulario con 125 etiquetas de lengua de un solo token y realizó un fine-tune supervisado sobre datos inglés-a-X, seguido de un entrenamiento con GRPO usando recompensas de estimación de calidad que no requieren referencia. Este esquema de RL sin referencia es la innovación principal: permite optimizar la calidad de traducción en lenguas de bajos recursos donde no hay referencias paralelas fiables para todas las combinaciones. El prompt de entrenamiento sigue un formato estricto de un solo turno de usuario: "Translate the text to {nombre de lengua}:  {texto}", con dos espacios tras los dos puntos, y la respuesta comienza con la etiqueta de lengua, un espacio, la traducción y el token de fin de turno.

No se detalla en la información disponible el número de tokens de entrenamiento ni la composición exacta del dataset. El autor indica que 58 de las 125 etiquetas de lengua cuentan con puntuaciones basadas en referencia para este modelo concreto, y que existe una variante científica del mismo modelo (`gemma-3-385m-science-translate-best`).

## Capacidades

- Traducción unidireccional inglés a lenguas africanas, con 125 etiquetas de lengua de token único que determinan el idioma de destino.
- Cobertura de más de 120 lenguas africanas, incluyendo muchas de bajos recursos (fon, ewe, twi, luganda, kirundi, sesotho, setswana, sepedi, chichewa, tiv, umbundu, kimbundu, etc.).
- Generación de texto corto y párrafos breves; el autor recomienda segmentar textos largos en frases.
- Decodificación greedy recomendada (temperature=0) con parada en `<end_of_turn>` (id 106).
- Compatibilidad con vLLM y Transformers, incluyendo inferencia por lotes de una misma frase a varios idiomas destino.
- No soporta tool calling, function calling, agentes, visión, audio ni modo de razonamiento explícito; es un traductor especializado, no un modelo de propósito general.
- No soporta traducción de lenguas africanas a inglés ni entre lenguas africanas.

## Casos de uso

- Traducción de documentación y materiales educativos al inglés a lenguas africanas de bajos recursos: el modelo cubre idiomas como fon, ewe o tiv que rara vez aparecen en traductores comerciales, con la ventaja de un despliegue ligero en infraestructura propia.
- Localización de interfaces y contenidos de producto: al ser un modelo de 385M, puede ejecutarse en una GPU de consumo y traducir cadenas cortas de UI en lotes a decenas de idiomas con una sola instancia de vLLM.
- Atención al cliente en mercados africanos: traducción de respuestas de soporte del inglés a suajili, hausa, yoruba, zulú o amhárico, segmentando las respuestas en frases para respetar la recomendación del autor.
- Traducción de noticias y comunicados: con chrF++ de 37,17 en NTREX-128, es adecuado para borradores que un revisor humano nativo pule después, especialmente en lenguas con puntuación de referencia disponible.
- Investigación en PLN de bajos recursos: sirve como línea base reproducible para estudiar el efecto de GRPO con recompensas sin referencia en traducción de lenguas africanas, dado que el autor documenta el formato de entrenamiento y publica una variante científica.
- Generación de subtítulos y transcripciones multilingües: traducción de subtítulos en inglés a lenguas africanas en pipelines por lotes, aprovechando la parada en `<end_of_turn>` y el bajo coste computacional por frase.
- Preservación lingüística y ONG: organizaciones con presupuesto limitado pueden desplegar el modelo en una única GPU consumer para traducir materiales de salud o agricultura a lenguas locales, con atribución a Aletheia AI según la licencia.

## Benchmarks y rendimiento

| Benchmark | Lenguas evaluadas | chrF++ macro (greedy) | AfriCOMET |
|---|---|---|---|
| FLORES+ devtest | 54 | 31,66 | 0,627 (sobre 40) |
| NTREX-128 | 24 | 37,17 | No disponible |
| MAFAND-MT | 15 | 40,78 | No disponible |

El autor menciona además que, en vLLM, `frequency_penalty=0.1` elevó el chrF++ medio de 34,55 a 34,84 sobre 93 celdas de lengua-benchmark. No se han publicado comparaciones directas con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada: en bfloat16, aproximadamente 0,8 GB para los pesos (385M × 2 bytes) más overhead de activaciones y caché KV; en la práctica cabe holgadamente en 2-3 GB de VRAM.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; RTX 3060, RTX 4060, RTX 4090, A100 o H100 funcionan sin problema. Es viable incluso en CPU para volúmenes bajos.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU consumer moderna e incluso en iGPU con suficiente memoria compartida.
- Opciones de despliegue: Transformers (ejemplo oficial), vLLM (ejemplo oficial con `prompt_token_ids` y `stop_token_ids=[106]`); llama.cpp u Ollama no están documentados por el autor pero serían viables tras conversión a GGUF.
- Latencia y throughput: no disponibles de forma oficial; por el tamaño del modelo se espera un throughput alto en vLLM con lotes grandes, pero no se publican cifras concretas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gemma-3-385m-translate-best | 385M | No especificado (ejemplo con 4096) | Traducción EN→125 lenguas africanas, GRPO sin referencia | Comercial con atribución + Gemma Terms | Hugging Face |
| google/gemma-3-270m-it (base) | 270M | No especificado | Modelo generalista instruido | Gemma Terms of Use | Hugging Face |
| NLLB-200 (Meta) | 600M-54B (varias tallas) | 512 tokens | Traducción multilingüe 200 lenguas, bidireccional | CC-BY-NC 4.0 (no comercial) | Hugging Face |
| M2M-100 (Meta) | 418M-12B | 1024 tokens | Traducción multilingüe 100 lenguas | MIT | Hugging Face |

Frente a NLLB-200, la ventaja principal es la licencia comercial y la especialización en lenguas africanas con etiquetas explícitas; NLLB cubre más lenguas y es bidireccional, pero su licencia no permite uso comercial. Frente a M2M-100, el modelo de BeardedMonster ofrece un formato de prompt controlado y entrenamiento con RL sin referencia, aunque M2M-100 tiene licencia MIT y mayor contexto documentado.

## Limitaciones y advertencias

- Solo traduce de inglés a lenguas africanas; no hay dirección inversa ni traducción entre lenguas africanas.
- El prompt debe seguir el formato exacto de entrenamiento: nombre de la lengua (no código ISO), dos espacios tras los dos puntos y plantilla de chat de Gemma 3 con `<bos>`.
- El autor recomienda segmentar textos largos en frases; el modelo no está diseñado para párrafos extensos ni documentos completos.
- Riesgo de repetición en generación: el autor sugiere `frequency_penalty=0.1` en vLLM como mitigación opcional.
- Solo 58 de las 125 etiquetas de lengua tienen puntuaciones basadas en referencia; la calidad en el resto de lenguas no está cuantificada públicamente.
- Riesgo de alucinación y de traducciones inexactas en lenguas con pocos datos, especialmente las de menor representación en los benchmarks.
- La licencia exige atribución explícita ("Translation models by Aletheia AI") y el cumplimiento de los Gemma Terms of Use y Prohibited Use Policy; conviene revisar ambas antes de un despliegue comercial.
- No dispone de tool calling, agentes, visión ni modo de razonamiento; no debe usarse como modelo generalista.
- No se documentan sesgos específicos ni evaluación de sesgo en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/BeardedMonster/gemma-3-385m-translate-best
- Variante científica: https://huggingface.co/BeardedMonster/gemma-3-385m-science-translate-best
- Modelo base: https://huggingface.co/google/gemma-3-270m-it
- Gemma Terms of Use: https://ai.google.dev/gemma/terms
- Gemma Prohibited Use Policy: https://ai.google.dev/gemma/prohibited_use_policy
