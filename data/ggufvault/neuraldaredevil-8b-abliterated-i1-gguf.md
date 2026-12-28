# ggufvault/NeuralDaredevil-8B-abliterated-i1-GGUF

## Resumen

NeuralDaredevil-8B-abliterated-i1-GGUF es la version cuantizada en formato GGUF del modelo mlabonne/NeuralDaredevil-8B-abliterated, un modelo de lenguaje de 8.030 millones de parametros basado en la arquitectura LlamaForCausalLM. La ficha corresponde al repositorio ggufvault/NeuralDaredevil-8B-abliterated-i1-GGUF, publicado por ggufvault el 14 de diciembre de 2026 y actualizado el 28 de diciembre de 2026, con cuantizaciones generadas mediante llama.cpp.

El modelo es una variante "abliterated" (sin rechazo) del linaje mlabonne/Daredevil-8B-abliterated, pensada para generacion de texto conversacional sin las capas de rechazo de seguridad tipicas de los modelos alineados. El repositorio ofrece dos cuantizaciones non-lineares IQ de 4 bits (IQ4_NL e IQ4_XS) elaboradas con calibracion imatrix, orientadas a despliegue local en equipos con aproximadamente 6 GB de RAM o VRAM.

Su relevancia practica radica en que permite ejecutar un modelo de 8B con contexto de 8.192 tokens en hardware de consumo (portatiles, GPUs de gama media, Mac con Apple Silicon) mediante Ollama, llama.cpp, LM Studio, Jan o Open WebUI, a cambio de asumir las implicaciones de seguridad y las obligaciones de la licencia llama3.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LlamaForCausalLM (transformer decoder-only) |
| Parametros totales | 8.030.261.248 (8,03B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8.192 tokens |
| Tipos de cuantizacion | IQ4_NL (~4,50 bpw, 5,10 GB) e IQ4_XS (~4,25 bpw, 4,89 GB), ambas con calibracion imatrix y proteccion de tensores de salida/embedding en Q8_0 |
| Idiomas soportados | no disponible |
| Licencia | llama3 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

La arquitectura es un transformer decoder-only LlamaForCausalLM con 8,03B de parametros, sin mezcla de expertos, y una ventana de contexto maxima de 8.192 tokens. El template de chat es el de Llama 3, copiado del modelo base mlabonne/NeuralDaredevil-8B-abliterated, con 389 caracteres y compatible con `--jinja`. Los tokens de parada/EOS son `<|eot_id|>` y `<|eom_id|>`. Los valores de muestreo por defecto en `generation_config.json` son temperatura 0,6 y top_p 0,9.

El modelo base fue entrenado sobre el dataset mlabonne/orpo-dpo-mix-40k (etiquetado como `dpo` en el repositorio), que combina datos de optimizacion de preferencias. La variante "abliterated" se obtiene mediante intervencion en los componentes de rechazo del modelo, de modo que el modelo no aplica negativas sistematicas a peticiones restrictivas. El proceso concreto de abliteracion y el volumen total de tokens de entrenamiento no estan disponibles en la informacion proporcionada.

La cuantizacion la realiza ggufvault con llama.cpp usando calibracion imatrix sobre el corpus `bartowski_v6` (GGUFVault v6 Hybrid, que mezcla chat, tool, codigo y chain-of-thought), compuesto por `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`. La calibracion emplea `--chunks 40` y `--chunk 512`, es decir, unos 20.480 tokens de calibracion, con perfil de proteccion de tensores `sota_protect` y referencia `bartowski_v6`.

## Capacidades

- Generacion de texto conversacional multi-turno con template Llama 3.
- Razonamiento y matematicas: el modelo base declara 71,8 de accuracy en GSM8k (5-shot).
- Generacion de codigo: el calibrado incluye instrucciones de codigo en Python y el linaje del modelo incorpora datos de codigo; no hay benchmark de codigo especifico publicado para este modelo.
- Tool calling / function calling: el repositorio etiqueta la calibracion con datos de herramientas y sugiere compatibilidad con flujos de function calling, aunque no se documenta una plantilla de llamadas especifica.
- Capacidades de agente y razonamiento multi-paso: el corpus de calibracion incluye chain-of-thought, pero no hay evaluacion publicada de tareas de agente.
- Modo "abliterated": el modelo no bloquea peticiones sensibles mediante rechazo sistematico.
- Capacidades multilingues: no disponibles; el modelo se presenta como conversacional en ingles por la composicion de sus datos.
- Sin capacidades de vision ni audio.

## Casos de uso

- Asistente local en portatil: el modelo puede ejecutarse con IQ4_XS (4,89 GB) en un portatil con 8 GB de RAM usando Ollama o llama.cpp, con hasta 8.192 tokens de contexto, lo que permite conversaciones largas sin conexion.
- Generacion de codigo asistida en IDE: con IQ4_NL (5,10 GB) y contexto de 8K se pueden completar tareas de autocompletado y explicacion de fragmentos de Python, aunque para produccion conviene validar las salidas con tests.
- Resolucion de problemas matematicos paso a paso: el base obtiene 71,8 en GSM8k y el calibrado incluye datos de gsm8k, lo que lo hace adecuado para explicaciones razonadas de ejercicios de nivel escolar en estudios o prototipos educativos.
- Chat conversacional sin filtros para investigacion de seguridad: el modo abliterated permite estudiar comportamiento de modelos sin rechazo sistematico, por ejemplo para evaluar la eficacia de alineamiento o construir datasets de evaluacion.
- Prototipado de agentes y function calling en local: con llama.cpp y `--jinja` activado se puede exponer el modelo a un servidor compatible con OpenAI para pruebas de pipelines de herramientas sin coste de API.
- Generacion de texto en entornos sin internet o con privacidad estricta: el despliegue GGUF local con LM Studio o Open WebUI evita enviar datos a proveedores externos, relevante en prototipos que manejan informacion sensible.

## Benchmarks y rendimiento

Los datos siguientes corresponden al modelo base upstream mlabonne/NeuralDaredevil-8B-abliterated, tal como se recogen en el README del repositorio cuantizado:

| Benchmark | Resultado |
|---|---:|
| AI2 Reasoning Challenge (25-shot, accuracy normalizada) | 69,28 |
| HellaSwag (10-shot, accuracy normalizada) | 85,05 |
| MMLU (5-shot, accuracy) | 69,1 |
| TruthfulQA (0-shot, mc2) | 60 |
| Winogrande (5-shot, accuracy) | 78,69 |
| GSM8k (5-shot, accuracy) | 71,8 |

No se han publicado benchmarks especificos de las cuantizaciones IQ4_NL e IQ4_XS de este repositorio, ni comparativas medidas contra Q4_K_M u otros formatos.

## Requisitos de hardware

- VRAM/RAM minima estimada para inferencia completa en GPU: ~6,0 GB con IQ4_XS (4,89 GB de pesos) y ~6,2 GB con IQ4_NL (5,10 GB de pesos), segun el propio README. A esos valores hay que anadir el espacio para la KV cache con contextos largos.
- GPUs recomendadas: RTX 3060 12 GB, RTX 3070/4060 Ti 8 GB, RTX 4090, A100 o H100. Cualquier GPU con 8 GB o mas de VRAM puede alojar el modelo completo a 4 bits.
- Caben en GPUs consumer de gama media (RTX 3060 12 GB, RTX 4060 Ti 8 GB) y en Apple Silicon con 16 GB unificados. Con 8 GB de RAM total conviene usar IQ4_XS y contextos cortos.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI y cualquier runtime compatible con GGUF.
- Latencia y throughput: no disponibles; el README no publica mediciones de tokens por segundo.
- Descarga recomendada por el autor: IQ4_XS (4,89 GB), mejor equilibrio entre memoria y calidad dentro del repositorio.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Cuantizacion objectivo | Notas |
|---|---:|---:|---|---|---|
| ggufvault/NeuralDaredevil-8B-abliterated-i1-GGUF (este) | 8,03B | 8.192 | llama3 | IQ4_NL, IQ4_XS | Calibracion imatrix v6 hibrida |
| ggufvault/NeuralDaredevil-8B-abliterated-GGUF | 8,03B | 8.192 | llama3 | Q8_0, Q6_K, Q5_K_M, Q4_K_M (estaticos) | Mismo modelo con k-quants clasicos, disponible en el mismo autor |
| mlabonne/NeuralDaredevil-8B-abliterated | 8,03B | 8.192 | llama3 | No cuantizado (safetensors) | Modelo base del que derivan las cuantizaciones |
| mlabonne/Daredevil-8B-abliterated | 8,03B | no disponible | llama3 | no disponible | Lineage anterior del modelo |

Las alternativas de otros autores no estan documentadas en la informacion proporcionada, por lo que no se incluyen comparaciones con modelos como Llama 3.1 8B Instruct o Mistral 7B; no disponible.

## Limitaciones y advertencias

- Sesgos y contenido: al ser una version "abliterated", el modelo no aplica rechazo sistematico a peticiones sensibles; puede generar contenido inapropiado, peligroso o de baja calidad en esos dominios y no debe exponerse como asistente publico sin controles adicionales.
- Alucinacion: como todo modelo de 8B, es propenso a inventar datos, citas y codigo incorrecto; los resultados deben verificarse en producción.
- Contexto limitado a 8.192 tokens, suficiente para conversacion y fragmentos de codigo pero insuficiente para documentos largos o tareas de agente con historial extenso.
- Idioma: no hay informacion de idiomas soportados; la composicion de los datos y el template Llama 3 sugieren un rendimiento optimo en ingles y degradado en otros idiomas, incluido el castellano.
- La cuantizacion a 4 bits introduce perdida de calidad frente al modelo en safetensors; no hay benchmarks publicados que cuantifiquen esa degradacion.
- Licencia llama3: se deben cumplir la Llama 3 Community License y la politica de uso aceptable; existen restricciones si la audiencia mensual supera los 700 millones de usuarios y obligaciones de atribucion. Conviene revisar el texto completo antes de uso comercial.
- No hay garantias ni evaluaciones de tool calling o agentes; cualquier uso en produccion debe ir acompanado de tests propios.
- Los datos de benchmarks son del modelo base upstream, no de las cuantizaciones concretas de este repositorio.

## Enlaces

- Repositorio GGUF (este modelo): https://huggingface.co/ggufvault/NeuralDaredevil-8B-abliterated-i1-GGUF
- Repositorio con cuantizaciones estaticas Q8_0/Q6_K/Q5_K_M/Q4_K_M: https://huggingface.co/ggufvault/NeuralDaredevil-8B-abliterated-GGUF
- Modelo base cuantizado: https://huggingface.co/mlabonne/NeuralDaredevil-8B-abliterated
- Linaje anterior: https://huggingface.co/mlabonne/Daredevil-8B-abliterated
- Dataset de entrenamiento: https://huggingface.co/datasets/mlabonne/orpo-dpo-mix-40k
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Ficheros GGUF concretos: https://huggingface.co/ggufvault/NeuralDaredevil-8B-abliterated-i1-GGUF/blob/main/NeuralDaredevil-8B-abliterated.i1-IQ4_NL.gguf y https://huggingface.co/ggufvault/NeuralDaredevil-8B-abliterated-i1-GGUF/blob/main/NeuralDaredevil-8B-abliterated.i1-IQ4_XS.gguf
