# banyohavlusu23/nanbeige4.3-3b-coder-GGUF

## Resumen

nanbeige4.3-3b-coder-GGUF es una coleccion de cuantizaciones GGUF del modelo Nanbeige/Nanbeige4.3-3B, publicada por el usuario banyohavlusu23. El modelo base lo desarrolla Nanbeige, y esta version cuantizada cubre los tamanos por debajo de Q4 y de rango medio que el repositorio oficial no distribuye (el oficial llega hasta Q4_K_M). El paquete incluye ocho ficheros entre IQ2_XS (1,36 GiB) y Q5_K_M (2,78 GiB), calibrados con iMatrix sobre datos de codigo y texto.

El modelo base tiene 4.169.800.704 parametros (aproximadamente 4,17 mil millones) y esta orientado a generacion de texto, codigo y uso como agente. La licencia es Apache 2.0, lo que permite uso comercial sin restricciones adicionales. Los idiomas declarados son ingles y chino.

La relevancia de esta publicacion es practica: al ofrecer cuantizaciones de 2 y 3 bits con calibracion especifica para codigo, permite ejecutar un modelo de ~4B en hardware de gama baja o en GPUs consumer con poca VRAM, manteniendo una ventana de contexto de 32.768 tokens segun el ejemplo de despliegue de la model card. La advertencia tecnica clave es que el modelo base es un transformer con bucles (looped transformer), lo que dispara el tamano del KV cache a 176 KiB por token en FP16 y obliga a cuantizar la cache para contextos largos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con bucles (looped transformer), segun la model card |
| Parametros totales | 4.169.800.704 (~4,17B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens en el ejemplo de despliegue de la model card |
| Tipos de cuantizacion | IQ2_XS, IQ3_XXS, IQ3_M, Q3_K_M, IQ4_XS, Q4_K_S, Q5_K_S, Q5_K_M |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo base Nanbeige4.3-3B es, segun la model card de esta cuantizacion, un transformer con bucles. Esta arquitectura reutiliza bloques de forma iterativa, lo que incrementa la profundidad efectiva sin aumentar proporcionalmente el numero de parametros, pero tambien incrementa el coste de la cache KV: la model card indica 176 KiB por token en FP16, un valor muy superior al de un transformer convencional del mismo tamano.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO en el modelo base. La unica informacion tecnica sobre el proceso de esta publicacion es que las cuantizaciones se han calibrado con iMatrix usando una mezcla de datos de codigo y texto, lo que segun el autor mejora la fidelidad en los tamanos sub-Q4 y de rango medio.

## Capacidades

- Generacion de texto conversacional en ingles y chino.
- Generacion y asistencia en codigo, segun la orientacion "coder" de esta publicacion y la calibracion con datos de codigo.
- Uso como agente: la etiqueta "agent" de la model card sugiere soporte para flujos de multiples pasos, aunque no se detalla el mecanismo ni el soporte formal de tool calling.
- Compatibilidad con endpoints (etiqueta "endpoints_compatible").
- Despliegue en llama.cpp y Ollama, con soporte de plantilla Jinja (--jinja) en el ejemplo de la model card.
- No se declaran capacidades de vision, audio ni modo de razonamiento explicito.

## Casos de uso

- Autocompletado y generacion de codigo en entornos con poca VRAM: con IQ2_XS (1,36 GiB) o IQ3_XXS (1,66 GiB) el modelo cabe en GPUs integradas o dedicadas de gama baja, lo que permite integrarlo en editores o herramientas CLI locales.
- Asistente de programacion en portatiles sin GPU dedicada: las cuantizaciones Q3 y Q4 (2,02-2,33 GiB) se ejecutan en CPU con llama.cpp manteniendo una calidad aceptable gracias a la calibracion iMatrix.
- Procesamiento de documentos largos en chino e ingles: con la ventana de 32.768 tokens y la cache KV cuantizada a q8_0 o q4_0, se pueden resumir o analizar ficheros extensos sin desbordar la VRAM.
- Pipelines de agentes ligeros: la etiqueta "agent" y el soporte de plantilla Jinja permiten integrar el modelo en flujos de multiples pasos con llama-server y una API compatible con OpenAI.
- Prototipado rapido en entornos de investigacion: al ser Apache 2.0 y ocupar menos de 3 GiB, se puede desplegar en contenedores o instancias pequenas para experimentar con prompting y evaluacion.
- Traduccion tecnica ingles-chino en documentacion de software: el modelo declara ambos idiomas y esta calibrado con texto y codigo, lo que encaja con la traduccion de comentarios, README y mensajes de error.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos): 1,36 GiB (IQ2_XS), 1,66 GiB (IQ3_XXS), 1,94 GiB (IQ3_M), 2,02 GiB (Q3_K_M), 2,21 GiB (IQ4_XS), 2,33 GiB (Q4_K_S), 2,74 GiB (Q5_K_S), 2,78 GiB (Q5_K_M).
- La cache KV es el factor dominante: 176 KiB por token en FP16. Para 32.768 tokens en FP16 supondria del orden de 5,5 GiB solo de cache; cuantizarla a q8_0 o q4_0 reduce ese consumo de forma significativa, como indica la model card.
- GPU recomendadas: cualquier GPU consumer con 4-8 GB de VRAM es suficiente para las cuantizaciones bajas con contexto moderado; para contexto completo de 32K conviene una GPU con 8-12 GB o cuantizar la cache. No se dispone de datos especificos para A100 o H100.
- Cabe en GPU consumer: si, en todas las cuantizaciones listadas, siempre que se ajuste el contexto y la cuantizacion de la cache KV.
- Opciones de despliegue: llama.cpp (llama-server con -ngl 99, -fa on, -ctk q8_0 -ctv q8_0), Ollama (ollama run hf.co/...), y cualquier runtime compatible con GGUF.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones verificadas de modelos comparables en la informacion proporcionada, por lo que la comparativa cuantitativa no esta disponible. Como referencia estructural, el modelo base compite en la categoria de ~4B parametros con licencia permisiva y soporte bilingue ingles-chino, pero no se aportan cifras para contrastar.

## Limitaciones y advertencias

- Las cuantizaciones de 2 y 3 bits (IQ2_XS, IQ3_XXS, IQ3_M) degradan la calidad de forma apreciable frente a Q4 o Q5; la calibracion iMatrix mitiga pero no elimina esa perdida.
- El modelo base es un transformer con bucles, lo que genera una cache KV muy grande (176 KiB/token en FP16); sin cuantizar la cache, el contexto largo puede agotar la VRAM rapidamente.
- Solo se declaran ingles y chino; el rendimiento en castellano no esta garantizado ni documentado.
- Riesgo de alucinacion inherente a modelos de ~4B, especialmente en tareas de razonamiento complejo o datos facticos.
- No se documentan sesgos especificos ni evaluaciones de seguridad en la informacion disponible.
- La licencia Apache 2.0 permite uso comercial, pero el autor de esta cuantizacion no ofrece garantias sobre el modelo base.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion de la comunidad sobre la calidad de estas cuantizaciones.
- No se confirma soporte formal de tool calling ni de modo de razonamiento; las etiquetas "agent" y "coding" son orientativas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/banyohavlusu23/nanbeige4.3-3b-coder-GGUF
- Modelo base: https://huggingface.co/Nanbeige/Nanbeige4.3-3B
