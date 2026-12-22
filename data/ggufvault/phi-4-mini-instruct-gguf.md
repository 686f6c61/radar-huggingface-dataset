# ggufvault/Phi-4-mini-instruct-GGUF

## Resumen
Phi-4-mini-instruct-GGUF es la version cuantizada en formato GGUF del modelo microsoft/Phi-4-mini-instruct, publicada por el usuario ggufvault. Se trata de un modelo de lenguaje de 3,84 mil millones de parametros con arquitectura Phi3ForCausalLM y una ventana de contexto de 131.072 tokens, orientado a generacion de texto conversacional, codigo y matematicas en un entorno multilingue. La cuantizacion se ha realizado con llama.cpp mediante el metodo de K-Quants estaticos en cuatro variantes: Q8_0, Q6_K, Q5_K_M y Q4_K_M.

El interes de esta publicacion radica en que permite ejecutar localmente un modelo de casi 4.000 millones de parametros con contexto de 128K en hardware de consumo, algo inviable con los pesos originales en BF16 (que rondarian los 7,7 GB). Con la variante Q4_K_M, el archivo pesa 2,64 GB y requiere aproximadamente 3,2 GB de RAM o VRAM, lo que lo hace apto para portatiles y GPUs de gama media.

El repositorio incluye la plantilla de chat de Phi embebida en el GGUF, lista para usarse con llama.cpp, Ollama, LM Studio, Jan y Open WebUI, y sigue la licencia MIT del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Phi3ForCausalLM (transformer decoder-only) |
| Parametros totales | 3.836.021.856 (3,84B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 131.072 tokens |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (K-Quants estaticos) |
| Idiomas soportados | Multilingue; etiquetados: arabe, chino, checo, danes, neerlandes, ingles, finlandes |
| Licencia | MIT |
| Formato de pesos | GGUF (tambien disponible en transformers) |

## Arquitectura y entrenamiento
El modelo base es un transformer decoder-only de tipo Phi3ForCausalLM con 3,84B de parametros, disenado por Microsoft para ser compacto pero capaz en tareas de razonamiento, codigo y matematicas. La cuantizacion de ggufvault emplea K-Quants estaticos generados con llama.cpp, que aplican cuantizacion por bloques con escalas compartidas; las variantes Q6_K, Q5_K_M y Q4_K_M usan distribuciones de bits mixtas (por ejemplo, ~4,85 bits por peso en Q4_K_M).

El proceso de calibracion de las cuantizaciones utiliza un corpus denominado "bartowski_v6 - GGUFVault v6 Hybrid", compuesto por la mezcla de calibracion de Bartowski (calibration_datav5.txt), OpenHermes-2.5 de teknium, GSM8K de OpenAI y python_code_instructions_18k_alpaca de iamtarun. Esta mezcla busca equilibrar chat multi-turno, tool calling, razonamiento matematico encadenado y fragmentos de codigo, de modo que las cuantizaciones bajas preserven capacidad en esos dominios. No se dispone de informacion sobre el numero de tokens de entrenamiento del modelo base ni sobre el uso de RLHF o DPO.

## Capacidades
- Generacion de texto conversacional en formato chat con plantilla Phi.
- Razonamiento y resolucion de problemas matematicos, con soporte para cadenas de razonamiento.
- Generacion y comprension de codigo (el modelo base esta etiquetado con la tarea "code").
- Soporte de tool calling y function calling mediante la plantilla de chat Phi, que incluye etiquetas especificas para herramientas.
- Capacidades multilingues segun las etiquetas del repositorio: arabe, chino, checo, danes, neerlandes, ingles y finlandes, ademas de la etiqueta generica "multilingual".
- Ventana de contexto de 131.072 tokens, adecuada para documentos largos y conversaciones extensas.
- Compatibilidad con endpoints y servidores compatibles con OpenAI a traves de llama.cpp.
- No se menciona vision, audio ni modo "thinking" en la informacion disponible.

## Casos de uso
- Asistente de codigo en local: el modelo puede integrarse en editores o terminales mediante llama.cpp u Ollama para autocompletar, explicar y refactorizar codigo sin salir del equipo. Su tamano de 2,64 GB en Q4_K_M permite mantenerlo cargado en portatiles con 8 GB de RAM.
- Atencion al cliente automatizada: con 131.072 tokens de contexto puede gestionar conversaciones multi-turno con historial largo y documentos de soporte adjuntos, manteniendo coherencia en hilos extensos.
- Procesamiento de documentos largos: resumen, extraccion de datos y preguntas y respuestas sobre contratos, informes o manuales tecnicos que superen decenas de miles de tokens, aprovechando la ventana de 128K.
- Generacion de codigo en pipelines de CI/CD: gracias al soporte de tool calling y a la plantilla Phi lista para servidores compatibles con OpenAI, puede usarse como paso de revision o generacion de parches en flujos automatizados.
- Agentes conversacionales con herramientas: la plantilla de chat incluye etiquetas para tools, lo que facilita la integracion en frameworks de agentes que requieran function calling en local.
- Aplicaciones multilingues en Europa: con soporte etiquetado para checo, danes, neerlandes, finlandes y arabe, es util para prototipos de atencion en varios idiomas sin depender de APIs externas.
- Educacion y tutoria matematica: el modelo base esta orientado a razonamiento y matematicas, y la calibracion incluye GSM8K, por lo que puede emplearse en asistentes de resolucion de problemas paso a paso.
- Despliegue en entornos sin conexion: al ser un GGUF autocontenido con licencia MIT, puede distribuirse en equipos aislados o en el borde (edge) para tareas de generacion de texto.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La model card del repositorio cuantizado no incluye tablas de MMLU, HumanEval, GSM8K ni comparativas numericas con otros modelos.

## Requisitos de hardware
- VRAM/RAM estimada segun la variante: Q8_0 ~5,0 GB; Q6_K ~4,0 GB; Q5_K_M ~3,7 GB; Q4_K_M ~3,2 GB.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para Q4_K_M (por ejemplo, GTX 1650 de 4 GB, RTX 3050, RTX 4060); para Q8_0 se recomienda al menos 6 GB (RTX 2060, RTX 3060). En GPUs de datacenter como A100 o H100 el modelo cabe sobradamente, aunque no aprovecha su capacidad.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna con 4 GB o mas de VRAM, y tambien en CPU con 4-8 GB de RAM.
- Opciones de despliegue: llama.cpp (CLI y servidor OpenAI), Ollama, LM Studio, Jan y Open WebUI. La model card indica que la plantilla es compatible con la opcion --jinja de llama.cpp.
- Latencia y throughput: no se han publicado mediciones concretas en la informacion disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Phi-4-mini-instruct (GGUF, este repo) | 3,84B | 131.072 | MIT | GGUF | Cuatro variantes K-Quant; calibracion hibrida chat/tool/code/CoT |
| Phi-4-mini-instruct (original, Microsoft) | 3,84B | 131.072 | MIT | Safetensors | Pesos completos en BF16; requiere ~7,7 GB |
| Phi-4-mini-instruct i1-GGUF (ggufvault) | 3,84B | 131.072 | MIT | GGUF | Variantes iMatrix iQuants (IQ4_NL, IQ4_XS, IQ3_M); citado en la model card |
| Modelos de ~3-4B de la familia Qwen o Llama | ~3-4B | Variable | Variable | GGUF/Safetensors | No se dispone de datos comparativos en la informacion proporcionada |

La comparativa se limita a las variantes del mismo modelo base, ya que la informacion disponible no incluye datos de rendimiento frente a otras familias.

## Limitaciones y advertencias
- Sesgos conocidos: no se documentan sesgos especificos en la informacion disponible; al ser un modelo entrenado principalmente en ingles, el rendimiento en otros idiomas etiquetados puede ser desigual.
- Riesgo de alucinacion: como cualquier modelo de 3,84B, puede generar contenido plausible pero incorrecto, especialmente en tareas de razonamiento largo o con contexto muy extenso.
- Limitaciones de contexto: aunque la ventana es de 131.072 tokens, el rendimiento en contextos muy largos puede degradarse y el consumo de memoria crece con la longitud de la secuencia.
- Restricciones de licencia: la licencia MIT permite uso comercial, modificacion y redistribucion con atribucion; conviene conservar el aviso de copyright.
- Caveats de cuantizacion: las variantes Q4_K_M y Q5_K_M introducen perdida de precision frente a BF16; para tareas sensibles se recomienda Q6_K o Q8_0. La calibracion con un corpus concreto puede favorecer ciertos dominios frente a otros.
- La plantilla de chat debe respetarse exactamente (etiquetas `<|system|>`, `<|user|>`, `<|assistant|>`, `<|end|>`) para evitar degradacion en las respuestas.
- No se ha verificado el rendimiento del modelo en produccion ni existen benchmarks publicados en el repositorio.

## Enlaces
- Repositorio GGUF: https://huggingface.co/ggufvault/Phi-4-mini-instruct-GGUF
- Modelo base: https://huggingface.co/microsoft/Phi-4-mini-instruct
- Variante i1-GGUF (iQuants): https://huggingface.co/ggufvault/Phi-4-mini-instruct-i1-GGUF
- Perfil del autor: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Archivo Q4_K_M: https://huggingface.co/ggufvault/Phi-4-mini-instruct-GGUF/resolve/main/Phi-4-mini-instruct-Q4_K_M.gguf
- Archivo Q5_K_M: https://huggingface.co/ggufvault/Phi-4-mini-instruct-GGUF/resolve/main/Phi-4-mini-instruct-Q5_K_M.gguf
- Archivo Q6_K: https://huggingface.co/ggufvault/Phi-4-mini-instruct-GGUF/resolve/main/Phi-4-mini-instruct-Q6_K.gguf
- Archivo Q8_0: https://huggingface.co/ggufvault/Phi-4-mini-instruct-GGUF/resolve/main/Phi-4-mini-instruct-Q8_0.gguf
