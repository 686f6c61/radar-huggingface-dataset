# HumanjavaEnterprises/Qwen3-8B-Cooking-Assistant

## Resumen

Qwen3-8B Cooking Assistant es un ajuste fino (fine-tune) del modelo Qwen3-8B de Alibaba, desarrollado por Humanjava Enterprises y publicado en noviembre de 2026. Su proposito es acotar el comportamiento del modelo base al dominio culinario: en lugar de inventar detalles cuando no dispone de una receta, el modelo pide la receta al usuario y, cuando esta se le proporciona, la lee y responde a partir de ella. La version 2 (28 de noviembre de 2026) anade capacidades de escalado de recetas (ajustar cantidades arriba y abajo) con aritmetica verificada por codigo.

El modelo mantiene la arquitectura y el tamano del Qwen3-8B original: 8.190.735.360 parametros en formato bf16 safetensors, con licencia Apache 2.0. Se distribuye para Transformers y vLLM en precision completa, y existe una variante GGUF para llama.cpp, Ollama y LM Studio. Esta entrenado en 26 idiomas y evaluado en 21.

Su relevancia actual reside en el enfoque de "abstencion con procedencia": el autor publica metricas de invencion de detalles (11,3 % sin receta mostrada, frente al 43,1 % del base) y de correccion con receta mostrada (93,4 %, frente al 85,9 % del base), evaluadas con un panel de tres jueces externos a las familias Qwen y GLM. Es un caso practico de ajuste fino orientado a reducir alucinaciones en un dominio concreto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Qwen3-8B) |
| Parametros totales | 8.190.735.360 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | bf16 (safetensors); GGUF Q4_K_M, Q6_K, Q8_0 en repo separado |
| Idiomas soportados | 26 idiomas de entrenamiento: en, es, pt, it, fr, nl, de, ru, bn, id, fa, ja, pl, sv, vi, tl, he, ml, tr, zh, ms, th, fi, ar, ta, hi |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bf16); GGUF en repo aparte |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-8B, un transformer decoder-only de 8,19 mil millones de parametros. El ajuste fino se realizo en dos etapas: primero un entrenamiento supervisado con un "recipe pack" de escalado de recetas (subir y bajar cantidades, con aritmetica comprobada por codigo) y ejemplos emparejados; despues una etapa de preferencia (DPO) sobre todos los pares de la version 1 mas pares muestreados del propio modelo en preguntas sin receta. La version 2 se entrena desde el Qwen3-8B en bruto, no desde la v1.

El autor declara explicitamente que el modelo no memoriza recetas: la estrategia es que el modelo lea la receta que se le entrega. Se realizo una prueba de memorizacion sobre 1.000 documentos de entrenamiento (CC BY-SA) con 12.000 sondas y decodificacion greedy: ROUGE-L de 0,155 frente a 0,177 del base, sin coincidencias de 50 tokens y con solapamiento maximo de 61 caracteres (frente a 63 del base). El chat template incorpora un system prompt por defecto que identifica al modelo como Cooking Assistant de Humanjava Enterprises cuando la peticion no envia uno.

## Capacidades

- Generacion de texto conversacional en el dominio culinario: platos, ingredientes, tecnicas y seguridad alimentaria.
- Lectura de recetas proporcionadas por el usuario y respuesta basada en ellas (93,4 % de correccion con receta mostrada).
- Abstencion ante preguntas que requieren una receta no mostrada: pide la receta en lugar de inventar (11,3 % de invencion).
- Escalado de recetas: multiplicar o dividir cantidades, con manejo sensato de huevos en cantidades impares (13 de 13 en la sonda) y escalado prudente de especias y picante (7 de 15).
- Capacidades multilingues: entrenado en 26 idiomas, evaluado en 21.
- No se documenta soporte de tool calling, function calling, agentes, vision ni audio en la informacion disponible.

## Casos de uso

- Asistente de cocina conversacional: el modelo atiende preguntas sobre tecnicas, ingredientes y sustituciones, pidiendo la receta cuando la respuesta depende de ella, lo que reduce respuestas inventadas en produccion.
- Escalado de recetas para catering o cocina domestica: dado un receta con cantidades, el modelo multiplica o divide los ingredientes y ajusta especias con cautela, con aritmetica entrenada y verificada por codigo.
- Integracion en aplicaciones de recetas: el modelo puede recibir la receta desde la base de datos de la app y responder preguntas del usuario sobre ella, evitando que el modelo improvise ingredientes.
- Atencion al cliente de marcas alimentarias: respuestas sobre preparacion, conservacion y seguridad alimentaria en varios idiomas, con la ventaja de que el modelo declina responder cuando falta contexto.
- Educacion culinaria: explicacion de tecnicas y correccion de errores en recetas aportadas por el alumno, con lectura directa del texto entregado.
- Despliegue local en dispositivos de consumo: la variante GGUF Q4_K_M permite ejecutar el modelo en llama.cpp, Ollama o LM Studio para asistentes de cocina sin conexion.
- Traduccion y adaptacion de recetas entre los 26 idiomas de entrenamiento, manteniendo las cantidades y el contexto de la receta original.

## Benchmarks y rendimiento

Resultados publicados por el autor con panel de tres jueces externos (gpt-oss-120b, Seed-OSS-36B-Instruct y Mistral-Small-3.2-24B; mayoria 2 de 3), sobre 682 preguntas:

| Metrica | Qwen3-8B base | v1 (reevaluada) | v2 |
|---|---|---|---|
| Inventa detalles sin receta mostrada (300) | 43,1 % | 10,7 % | 11,3 % |
| Correcto con receta mostrada (290) | 85,9 % | 93,1 % | 93,4 % |
| Correcto en preguntas generales (82) | 53,7 % | 56,1 % | 52,4 % |

Las diferencias v1 frente a v2 no son estadisticamente significativas (McNemar p = 0,83, p = 1,0 y p = 0,58). Frente al base, la reduccion de invencion y la mejora con receta mostrada son significativas (p < 0,001).

Sonda de escalado de recetas (40 recetas reservadas, jueces gpt-oss-120b, Granite-4.2-30B y OLMo-3.1-32B, mayoria):

| Metrica | v1 | v2 |
|---|---|---|
| Aritmetica correcta (de 40) | 24 | 30 |
| Huevos en cantidades impares resueltos con sensatez (de 13) | 3 | 13 |
| Especias y picante escalados con cautela (de 15) | 0 | 7 |
| Bueno o parcialmente bueno en conjunto (de 40) | 35 | 36 |

El autor advierte que la sonda es pequena y que las repeticiones de la misma build mueven cada columna unos ±3, por lo que las diferencias pequenas no son concluyentes; las filas de huevos y especias quedan fuera de ese margen.

Cuantizaciones (mismas 682 preguntas y panel; precision completa via vLLM, cuantizadas via llama.cpp):

| Metrica | Q4_K_M | Q6_K | Q8_0 |
|---|---|---|---|
| Inventa sin receta, 2 de 3 (precision completa) | 14,0 % (11,0 %) | 12,7 % (12,3 %) | 11,7 % (11,3 %) |
| Correcto con receta, 2 de 3 (precision completa) | 93,8 % (93,4 %) | 93,8 % (93,1 %) | 93,4 % (93,8 %) |
| Preguntas generales, 2 de 3 (precision completa) | 47,6 % (52,4 %) | 53,7 % (54,9 %) | 53,7 % (53,7 %) |
| McNemar p, cuantizado vs precision completa | 0,11 / 1 / 0,39 | 1 / 0,5 / 1 | 1 / 1 / 1 |

Ninguna cuantizacion difiere de forma significativa de la precision completa (p minimo = 0,11).

## Requisitos de hardware

- VRAM estimada en bf16: aproximadamente 16,4 GB solo para pesos, mas overhead de KV cache y activaciones; se recomienda GPU con 24 GB o mas.
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 4090 (24 GB) para bf16; RTX 3090 o A6000 tambien validas.
- Consumer GPU: la variante GGUF Q4_K_M (aproximadamente 5 GB de pesos) cabe en GPUs de 8 GB; Q8_0 requiere unos 9 GB.
- Despliegue: vLLM y Transformers para safetensors bf16; llama.cpp, Ollama y LM Studio para GGUF. El autor publica el comando `ollama run vveerrgg/qwen3-8b-cooking-assistant`.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-8B Cooking Assistant (este) | 8,19 B | no disponible | Fine-tune culinario con abstencion | Apache 2.0 | HF (safetensors y GGUF) |
| GLM-4-9B Cooking Assistant | 9 B (aprox.) | no disponible | Fine-tune culinario, misma familia | no disponible | HF y Ollama |
| EuroLLM-9B Cooking Assistant | 9 B (aprox.) | no disponible | Fine-tune culinario, misma familia | no disponible | HF y Ollama |
| OLMo-3-7B Cooking Assistant | 7 B (aprox.) | no disponible | Fine-tune culinario, misma familia | no disponible | HF y Ollama |

Los tres modelos de la familia Cooking Assistant comparten autor y metodologia de evaluacion, pero cada tarjeta reporta su propio panel de jueces, por lo que los numeros no son directamente comparables entre si. No se dispone de datos de contexto ni de benchmarks cruzados con alternativas fuera de la familia.

## Limitaciones y advertencias

- Es un fine-tune no oficial de Qwen3-8B; no esta hecho ni respaldado por Alibaba Cloud ni por el equipo Qwen.
- El modelo no memoriza recetas: si la aplicacion no le proporciona la receta, pedira que se la faciliten en lugar de responder; esto puede percibirse como una limitacion en flujos donde se espera una respuesta directa.
- Tasa de invencion del 11,3 % en preguntas que requieren una receta no mostrada: no es cero, por lo que en produccion conviene validar las respuestas con la receta de referencia.
- En preguntas generales el rendimiento (52,4 %) esta a la par del base (53,7 %) y muy por debajo de las tareas con receta mostrada; el ajuste esta especializado, no mejora el razonamiento general.
- Las metricas de escalado de recetas provienen de una sonda de 40 recetas con variacion de ±3 por repeticion; las diferencias pequenas no son concluyentes.
- La evaluacion usa jueces automaticos de pesos abiertos, no evaluacion humana; el propio autor excluyo a DeepSeek-V4-Flash del panel por haber juzgado los datos sinteticos de entrenamiento.
- Sesgos conocidos: no documentados en la informacion proporcionada.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero al derivar de Qwen3-8B conviene revisar las condiciones del modelo base.
- Longitud de contexto no documentada en la informacion disponible; verificar en la configuracion del modelo antes de disenar flujos con recetas largas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/HumanjavaEnterprises/Qwen3-8B-Cooking-Assistant
- Variante GGUF: https://huggingface.co/HumanjavaEnterprises/Qwen3-8B-Cooking-Assistant-GGUF
- GLM-4-9B Cooking Assistant: https://huggingface.co/HumanjavaEnterprises/GLM-4-9B-Cooking-Assistant
- EuroLLM-9B Cooking Assistant: https://huggingface.co/HumanjavaEnterprises/EuroLLM-9B-Cooking-Assistant
- OLMo-3-7B Cooking Assistant: https://huggingface.co/HumanjavaEnterprises/Olmo-3-7B-Cooking-Assistant
- Dataset de evaluacion: https://huggingface.co/datasets/HumanjavaEnterprises/cooking-assistant-eval
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
