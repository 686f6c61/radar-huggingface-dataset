# claaat/Qwen3.5-2B-GGUF

## Resumen

`claaat/Qwen3.5-2B-GGUF` es una recopilación de cuantizaciones GGUF del modelo base Qwen3.5-2B (Qwen), preparada por el usuario claaat para su uso con llama.cpp, Ollama y LM Studio. El modelo original tiene 1.881.825.088 parámetros (aproximadamente 1,88 mil millones) y está orientado a generación de texto conversacional.

La relevancia de esta ficha no reside en el modelo base, sino en el método de cuantización empleado: el autor ha utilizado una matriz de importancia (imatrix) y ha redistribuido los bits de forma no uniforme para asignar más precisión a las capas o tensores más sensibles. Según los datos de la model card, el archivo Q4_K_M de este repositorio presenta una divergencia KL de 0,0150 respecto al original, frente a 0,0330 de la mezcla estándar de llama.cpp del mismo tamaño, y una tasa de coincidencia de siguiente token del 93,5 %.

El repositorio ocupa 7,4 GB e incluye archivos cuantizados entre 1,11 GB (Q3_K_M) y 2,01 GB (Q8_0). La licencia es Apache-2.0, heredada del modelo original. No es una publicación oficial de Qwen.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Qwen3.5-2B; los metadatos del Hub no detallan la arquitectura) |
| Parametros totales | 1.881.825.088 (aproximadamente 1,88 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q3_K_M, Q4_K_M, Q5_K_M, Q6_K, Q8_0 (GGUF con imatrix para tamaños inferiores a Q8_0) |
| Idiomas soportados | no disponible (los textos de prueba de la cuantización cubren 7 idiomas, pero no se enumeran) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (safetensors del modelo original no incluidos en este repositorio) |

Tamaños de archivo declarados:

| Archivo | Tamano | Distancia al original (KL) | Mismo siguiente token |
|---|---|---|---|
| Qwen3.5-2B-Q3_K_M.gguf | 1,11 GB | 0,0341 | 89,6 % |
| Qwen3.5-2B-Q4_K_M.gguf | 1,29 GB | 0,0150 | 93,5 % |
| Qwen3.5-2B-Q5_K_M.gguf | 1,42 GB | 0,0095 | 94,7 % |
| Qwen3.5-2B-Q6_K.gguf | 1,56 GB | 0,0054 | 95,8 % |
| Qwen3.5-2B-Q8_0.gguf | 2,01 GB | 0,0013 | 97,7 % |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura, los datos de entrenamiento, el número de tokens ni si el modelo base empleó RLHF o DPO. Lo único documentado es que el modelo base Qwen/Qwen3.5-2B tiene 1.881.825.088 parámetros, pipeline de generación de texto y etiqueta `conversational`.

En cuanto a la innovación técnica de esta recopilación, el autor indica haber usado llama.cpp (build b13865) con una matriz de importancia para todos los tamaños inferiores a Q8_0. Para los tamaños de la tabla anterior, midió el daño de cada matriz y asignó más bits a los tensores sensibles. Las cuantizaciones se compararon frente al original con una prueba de 20.440 tokens (artículos de Wikipedia, preguntas y respuestas en 7 idiomas, instrucciones en inglés y tareas de Python), sin usar texto de prueba para construir los archivos. El resultado declarado: Q4_K_M con una distancia KL de 0,0150 frente a 0,0330 de la mezcla estándar de llama.cpp; Q3_K_M con 0,0341 frente a 0,1471. El autor afirma que su Q4_K_M tiene una distancia un 55 % menor que la mezcla habitual del mismo tamaño.

Se compara también con los archivos de `unsloth/Qwen3.5-2B-GGUF`, cuyos valores declarados son peores en todos los tamaños medidos (por ejemplo, Q4_K_M con 0,0317 de distancia y 90,8 % de coincidencia de siguiente token, y UD-Q4_K_XL con 0,0211 y 92,4 %). La comparación se presenta solo con los datos de la model card; no se ha verificado de forma independiente.

## Capacidades

- Generación de texto conversacional (etiqueta `conversational` en el Hub).
- Compatibilidad con endpoints del Hub (`endpoints_compatible`).
- Ejecución local mediante llama.cpp, Ollama y LM Studio, según las instrucciones del autor.
- Uso como modelo de texto únicamente: no incluye archivos para imagen ni audio.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, modo thinking, visión ni audio en la información disponible.
- No se detalla el soporte multilingüe del modelo base; solo se menciona que el conjunto de prueba de las cuantizaciones incluía 7 idiomas.

## Casos de uso

- Ejecución local en portátiles y equipos de sobremesa: con Q4_K_M (1,29 GB) el modelo cabe en GPU de consumo con poca VRAM y en CPU mediante llama.cpp u Ollama, con una fidelidad al original del 93,5 % en coincidencia de siguiente token, lo que lo hace adecuado para prototipos y pruebas sin conexión.
- Asistentes conversacionales ligeros embebidos en aplicaciones de escritorio: al integrarse con LM Studio o Ollama, permite mantener conversaciones de texto en local sin depender de APIs externas, con la licencia Apache-2.0 para uso comercial.
- Generación de texto en entornos restringidos o air-gapped: los GGUF se pueden distribuir y ejecutar sin acceso a red, útil en organizaciones con requisitos de confidencialidad.
- Evaluación de cuantizaciones para pipelines de IA: la tabla de distancia KL y coincidencia de siguiente token permite elegir el compromiso tamaño/fidelidad (Q3_K_M para recursos mínimos, Q8_0 para máxima fidelidad) antes de integrar un modelo en producción.
- Tareas de instrucciones y código sencillo en local: el autor menciona haber probado con instrucciones en inglés y tareas de Python; es adecuado para generación de fragmentos de código o respuestas a preguntas cortas, siempre que se validen los resultados.
- Flujos de servidor de inferencia con llama.cpp: el binario `llama-cli` permite levantar un endpoint compatible con la API de chat para servir generaciones de texto a baja escala, por ejemplo en un backend de pruebas internas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Las únicas métricas presentes son de fidelidad de cuantización (distancia KL y coincidencia de siguiente token), ya recogidas en las tablas anteriores. No hay datos de MMLU, HumanEval, GSM8K ni de otras pruebas de capacidad.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente el tamaño del archivo más una sobrecarga de contexto y KV cache. Para Q4_K_M (1,29 GB) se estiman en torno a 1,5-2,5 GB de VRAM con contextos moderados; para Q8_0 (2,01 GB), en torno a 2,5-3,5 GB. Son estimaciones no confirmadas por el autor.
- GPU recomendadas: no hay recomendaciones oficiales. Por tamaño, funciona en tarjetas de consumo como RTX 3060 (6 GB), RTX 4060 (8 GB), RTX 4070 (12 GB) o superiores, y en GPU de datacenter como A100 o H100 solo como modelo pequeño.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU con 4 GB o más de VRAM, usando Q3_K_M o Q4_K_M. También puede ejecutarse en CPU con llama.cpp u Ollama.
- Opciones de despliegue: llama.cpp (build posterior al 12 de noviembre de 2026, obligatorio por las matrices combinadas del modelo), Ollama (`ollama run hf.co/claaat/Qwen3.5-2B-GGUF:Q4_K_M`), LM Studio, y `llama-cli -hf claaat/Qwen3.5-2B-GGUF:Q4_K_M`. No se mencionan vLLM, TGI ni otros servidores.
- Latencia y throughput: no medidas. El autor indica explícitamente que no midió la velocidad.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| claaat/Qwen3.5-2B-GGUF (Q4_K_M) | ~1,88 B | no disponible | Apache-2.0 | GGUF | Distancia KL 0,0150; 93,5 % de coincidencia de siguiente token |
| unsloth/Qwen3.5-2B-GGUF (Q4_K_M) | ~1,88 B | no disponible | Apache-2.0 | GGUF | Distancia KL 0,0317; 90,8 % de coincidencia, según medición del autor de esta ficha |
| Mezcla estándar de llama.cpp (Q4_K_M) | ~1,88 B | no disponible | Apache-2.0 | GGUF | Distancia KL 0,0330, según el autor |
| Qwen/Qwen3.5-2B (original) | 1.881.825.088 | no disponible | Apache-2.0 | safetensors (no confirmado) | Modelo de referencia frente al que se miden las distancias |

La comparativa se limita al mismo modelo base con distintos empaquetados GGUF. No se dispone de datos de benchmarks frente a modelos de otras familias para comparar rendimiento real.

## Limitaciones y advertencias

- La métrica de distancia KL mide similitud con el original, no la calidad de las respuestas; un valor bajo no garantiza un buen comportamiento en tareas concretas.
- El autor no midió velocidad ni probó textos largos; no hay datos de rendimiento ni de degradación con contextos extensos.
- Solo texto: no hay archivos para imagen ni audio en este repositorio.
- Posible contaminación: el autor advierte de que el modelo puede haber aprendido de sus textos públicos de prueba. Esto afecta a todos los archivos por igual.
- Requiere una versión de llama.cpp posterior al 12 de noviembre de 2026; las versiones anteriores no pueden leer las matrices combinadas de este modelo.
- No es una publicación oficial de los autores del modelo original: el crédito corresponde a Qwen/Qwen3.5-2B. Conviene descargar el repositorio oficial si se necesita soporte.
- Licencia Apache-2.0: permite uso comercial, pero se debe conservar la licencia y los avisos correspondientes. No se detallan restricciones adicionales en la información disponible.
- Sesgos y riesgo de alucinación: no se documenta información sobre sesgos del modelo base ni sobre tasas de alucinación. Al ser un modelo de 1,88 mil millones de parámetros, es esperable una fiabilidad limitada en razonamiento complejo y tareas de código largas; no hay datos disponibles para cuantificarlo.
- Soporte de idiomas no documentado; el autor solo indica que su prueba cubría 7 idiomas sin enumerarlos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/claaat/Qwen3.5-2B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Comparativa de cuantizaciones de unsloth: https://huggingface.co/unsloth/Qwen3.5-2B-GGUF
- Paper, blog, demo o repositorio adicionales: no disponibles en la información proporcionada.
