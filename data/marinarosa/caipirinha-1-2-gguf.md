# marinarosa/caipirinha-1.2-GGUF

## Resumen

Caipirinha-1.2-GGUF es un paquete de pesos cuantizados en formato GGUF para consumo con llama.cpp, distribuido por el usuario marinarosa. No es un modelo entrenado desde cero: empaqueta el modelo base openbmb/MiniCPM5-1B (1B parametros) junto con un adaptador LoRA en F16 denominado caipirinha-1.2-distiller-lora. El objetivo declarado del proyecto es la destilacion de salidas mediante log-distillation y la generacion de salidas estructuradas (JSON estricto) orientadas a tareas de tipo tool-output.

El modelo esta especializado en producir respuestas JSON validas y con fundamento ("grounding") a partir de entradas, con una tasa de compresion declarada de 6,29x en el split locked_test. Su relevancia practica es acotada: se trata de una publicacion reciente con cero descargas y cero likes, orientada a desarrolladores que necesiten un modelo pequeno de 1B con salida JSON forzada por gramatica y ejecutable en llama.cpp.

La arquitectura heredada del base es la de MiniCPM5-1B, aunque la model card no detalla su composicion interna ni los datos de entrenamiento del adaptador. Los unicos datos de rendimiento publicados son evaluaciones propias del autor sobre dos splits (locked_test y held-out real) y no incluyen benchmarks estandar como MMLU o HumanEval.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (hereda la de openbmb/MiniCPM5-1B) |
| Parametros totales | 1B (segun nombre del base MiniCPM5-1B) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | 8192 tokens (valor de `n_ctx` usado en las pruebas) |
| Tipos de cuantizacion | Q5_K_M (modelo base, 786,87 MB) y F16 (adaptador LoRA, 44,85 MB) |
| Idiomas soportados | en (ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El paquete combina dos ficheros: minicpm5-1b-q5_k_m.gguf (786,87 MB), version cuantizada Q5_K_M de openbmb/MiniCPM5-1B fijada al commit ac83f813ba7da263c51a9f3ec37c2072597e54af, y caipirinha-1.2-distiller-lora-f16.gguf (44,85 MB), adaptador LoRA en F16 del modelo marinarosa/caipirinha-1.2. No se documenta la arquitectura interna del base, el numero de capas, la dimension oculta ni si emplea atencion estandar o alguna variante.

En cuanto al entrenamiento, las etiquetas de la model card indican lora, tool-output y log-distillation, lo que sugiere que el adaptador se entreno con destilacion de logits sobre datos orientados a salidas de herramientas. No se informa del numero de tokens de entrenamiento, la composicion del dataset, ni si se aplico RLHF, DPO o alguna tecnica de alineacion posterior. Las pruebas declaradas se realizaron con llama.cpp build b13729, `n_ctx=8192`, `max_tokens=1280`, `repeat_penalty=1.05` y restricciones de gramatica `json_schema`, lo que confirma que el modo de uso previsto depende de una gramatica JSON externa para garantizar el formato.

## Capacidades

- Generacion de texto orientada a salidas estructuradas en JSON estricto, validada en el 100,00% de los casos del split locked_test (n = 240).
- Produccion de campos de estado ("status") con una precision declarada del 97,92% en locked_test y del 65,00% en held-out real.
- Grounding estricto: verificacion de que la respuesta se apoya en el contenido de entrada, con 99,58% de aprobados en locked_test y 80,00% en held-out real.
- Compresion de contenido de entrada con una mediana de 6,29x en locked_test y 5,82x en held-out real.
- Ejecucion local con llama.cpp y adaptadores LoRA en formato GGUF.
- Restriccion del formato de salida mediante gramatica `json_schema`.
- No se documentan capacidades de vision, audio, tool calling dinamico, razonamiento multi-paso ni agentes autonomos.
- Soporte multilingue limitado al ingles segun el campo language.

## Casos de uso

- Extraccion y normalizacion de datos a JSON: el modelo emite salidas JSON estrictas y validables contra un esquema, con 97,92% de precision de estado en las pruebas del autor; es adecuado para pipelines que consumen la salida directamente sin post-procesado heuristico.
- Resumen compresivo con trazabilidad: al declarar grounding estricto en el 99,58% de locked_test y una compresion mediana de 6,29x, encaja en tareas de resumen tecnico que deben mantener el vinculo con el texto original.
- Clasificacion de estado de entradas: el campo de status permite etiquetar documentos o tickets con un modelo de 1B ejecutable en CPU o GPU de gama baja.
- Prototipado y pruebas unitarias de esquemas: gracias a la gramatica json_schema, se puede usar como generador sintetico de respuestas validas para validar consumidores en desarrollo.
- Enrutado de salidas de herramientas: su etiqueta tool-output apunta a la normalizacion de resultados devueltos por herramientas en formato estructurado, antes de reenviarlos a un sistema mayor.
- Evaluacion de degradacion fuera de distribucion: el contraste entre locked_test (n = 240) y held-out real (n = 20) lo hace util como caso de estudio de generalizacion en tareas de grounding, donde el autor reporta caida de 99,58% a 80,00% en estricto grounding.
- Inferencia en entornos con recursos muy limitados: al ocupar menos de 1 GB en Q5_K_M, puede embeberse en aplicaciones de escritorio o contenedores sin GPU dedicada.

## Benchmarks y rendimiento

Datos publicados en la model card (evaluacion propia del autor, no benchmarks estandar):

| Split | Metrica | Caipirinha-1B | Caipirinha-1.2 |
|---|---|---|---|
| locked_test (n = 240) | Strict JSON | 100,00% | 100,00% |
| locked_test (n = 240) | Status accuracy | 96,67% | 97,92% |
| locked_test (n = 240) | Strict grounding pass | 98,33% | 99,58% |
| locked_test (n = 240) | Critical-fact recall | 77,25% | 76,63% |
| locked_test (n = 240) | Median compression | 6,12x | 6,29x |
| Held-out real (n = 20) | Status accuracy | 45,00% | 65,00% |
| Held-out real (n = 20) | Strict grounding pass | 50,00% | 80,00% |
| Held-out real (n = 20) | Hallucination rate | 15,00% | 0,00% |
| Held-out real (n = 20) | Critical-fact recall | 48,24% | 51,48% |
| Held-out real (n = 20) | Median compression | 4,47x | 5,82x |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni de ninguna otra suite estandar en la informacion disponible. La muestra de held-out real es de solo 20 casos, lo que limita la significacion estadistica de esas cifras.

## Requisitos de hardware

- El fichero principal Q5_K_M pesa 786,87 MB y el adaptador LoRA F16 pesa 44,85 MB; el repositorio completo ocupa 0,8 GB, lo que da una cota inferior ajustada al peso de los ficheros, no una medicion de VRAM en ejecucion (llama.cpp anade buffers KV y overhead). No se publica una medicion directa de memoria pico.
- Con `n_ctx=8192` el buffer KV crece proporcionalmente al contexto; conviene reducir `n_ctx` si se busca minimizar memoria.
- Cabe sin dificultad en GPUs de consumo como RTX 3060, RTX 4060, RTX 4070 o RTX 4090, y en tarjetas de datacenter (A100, H100) aunque estas ultimas estan sobredimensionadas para un modelo de 1B.
- Puede ejecutarse en CPU gracias a llama.cpp, sin GPU dedicada, con latencias mayores.
- Opciones de despliegue: llama.cpp (probado con build b13729) y cualquier envoltorio compatible con GGUF; no se documenta compatibilidad con vLLM, TGI ni Ollama.
- Latencia y throughput: no disponibles; no se han publicado cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento documentado | Licencia | Distribucion |
|---|---|---|---|---|---|
| Caipirinha-1.2-GGUF | 1B | 8192 (n_ctx de prueba) | Metricas propias de grounding y JSON (ver tabla) | Apache 2.0 | Hugging Face (GGUF) |
| openbmb/MiniCPM5-1B | 1B | No disponible | No disponible en la informacion proporcionada | No disponible | Hugging Face |
| Caipirinha-1B | 1B | No disponible | Metricas del autor usadas como linea base (ver tabla) | No disponible | No disponible |

Solo se dispone de comparacion frente a versiones anteriores del mismo proyecto (Caipirinha-1B) y frente al modelo base. No se han identificado otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo maneja unicamente ingles; no se ha validado su comportamiento en castellano ni en otros idiomas.
- El 100% de Strict JSON se obtiene con restricciones de gramatica `json_schema` externas; no garantiza JSON estricto sin esa restriccion.
- La evaluacion en held-out real se basa en 20 casos, insuficiente para conclusiones robustas; el propio autor reporta caidas significativas respecto a locked_test (status accuracy de 97,92% a 65,00%).
- La tasa de alucinacion declarada (0,00% en held-out real, 15,00% en la version anterior) procede de una muestra muy pequena y no debe extrapolarse a produccion.
- Riesgo de alucinacion inherente a un modelo de 1B; la recuperacion de hechos criticos se situa en 76,63% en locked_test y 51,48% en held-out real.
- La fichas de la model card no documentan sesgos, composicion del dataset ni filtros de seguridad; no hay informacion sobre comportamiento en dominios sensibles.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias ni soporte, y el repositorio registra cero descargas y cero likes.
- El campo "Alcance del recuento de parametros sin verificar" advierte de que el tamano de 1B no ha sido verificado de forma independiente; no inferir requisitos de VRAM a partir de el.
- El proyecto depende de adaptadores LoRA sobre MiniCPM5-1B y de una build concreta de llama.cpp (b13729); versiones distintas podrian requerir ajustes.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/marinarosa/caipirinha-1.2-GGUF
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-1B (commit ac83f813ba7da263c51a9f3ec37c2072597e54af)
- Modelo adaptador origen: https://huggingface.co/marinarosa/caipirinha-1.2
- Codigo y notebooks: https://github.com/amphetamarina/caipirinha-1
