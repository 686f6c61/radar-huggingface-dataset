# MultAI-Technologies/Llama-3.1-8B-Instruct-HPTQ

## Resumen
Llama-3.1-8B-Instruct-HPTQ es una version cuantizada del modelo meta-llama/Llama-3.1-8B-Instruct publicada por MultAI-Technologies. La cuantizacion se realiza con el motor propietario de la casa, MultAI NEXUS Edge, mediante la tecnica HPTQ-INT4 con GPTQ con correccion de error (EC-GPTQ). El objetivo es comprimir un modelo instructivo de 8.000 millones de parametros para ejecutarlo en GPUs de gama de consumo y en entornos de inferencia con memoria limitada, conservando un comportamiento conversacional util.

El repositorio pesa 4,7 GB en formato GGUF y el tokenizador se distribuye aparte. Los pesos originales del modelo base rondan los 4.122 millones de parametros segun los metadatos del Hub; tras la cuantizacion a INT4 el modelo reduce su huella a unos 4.918 MiB de VRAM medidos con el motor NEXUS Edge. Es relevante para desarrolladores que quieren desplegar Llama 3.1 8B en una RTX 4090, en una RTX 5090 o en nodos de borde, a cambio de una ligera perdida de calidad medida con divergencia KL.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer del modelo base Llama 3.1 8B Instruct, cuantizado con HPTQ-INT4 (EC-GPTQ) |
| Parametros totales | 4.122.344.240 (metadatos del Hub para el modelo base) |
| Parametros activos | no disponible (no es un MoE) |
| Longitud de contexto | hasta 8.192 tokens segun el quickstart del autor; no se documenta si se soporta la ventana nativa completa de 128K del base |
| Tipos de cuantizacion | INT4 HPTQ (EC-GPTQ), con KV cache k8v4; el autor tambien compara NVFP4 SmoothRot y formatos llama.cpp Q4_K_M e IQ4_XS en sus resultados |
| Idiomas soportados | no disponible en la ficha; hereda los del modelo base |
| Licencia | llama3.1 |
| Formato de pesos | GGUF, junto con tokenizer.json |

## Arquitectura y entrenamiento
El modelo es una cuantizacion jerarquica del transformer Llama 3.1 8B Instruct mediante la tecnica HPTQ-INT4 con correccion de error basada en GPTQ. No es un entrenamiento desde cero: se parte de los pesos instructivos de Meta y se apply cuantizacion de 4 bits para reducir el tamaño y el consumo de VRAM. El autor reporta un KLD medio frente a BF16 de 0,10762 en RTX 4090 y de 0,11158 en RTX 5090, lo que cuantifica la degradacion introducida por la cuantizacion.

El motor de inferencia es MultAI NEXUS Edge (libreria multai-nexus-edge), con soporte opcional de decodificacion especulativa por coincidencia de n-gramas (SpecNgram) y opciones de KV cache k8v4. En los resultados publicados por el autor, el motor NEXUS Edge obtiene una velocidad de decodificacion de entre 44 y 55 tok/s en RTX 4090 y RTX 5090, muy por debajo de los 285-305 tok/s que reporta llama.cpp en esos mismos formatos alternativos, aunque con cifras de prefill (entre 209 y 226 tok/s) que si son comparables a las de otros formatos cuantizados y muy inferiores a los 12.000-13.000 tok/s de llama.cpp.

## Capacidades
- Generacion de texto e instrucciones conversacionales multirregreso, heredadas de Llama 3.1 8B Instruct.
- Razonamiento y respuesta a preguntas con seguimiento de instrucciones.
- Generacion de codigo y matematicas basicas con soporte de contexto moderado (hasta 8.192 tokens/documento en el quickstart).
- Tool calling y function calling heredados del modelo instruido de Meta.
- Capacidades multilingues del modelo base, sin lista explicita en la ficha del autor.
- Decodificacion especulativa opcional con SpecNgram integrada en el motor.
- Perfilado energetico integrado (metricas de tok/J) en el motor NEXUS Edge.

## Casos de uso
- Asistentes conversacionales en tiempo real en equipos de borde: con 4.918 MiB de VRAM el modelo cabe holgadamente en RTX 4090 y RTX 5090 y ofrece alrededor de 52 tok/s de decodificacion, suficiente para interacciones de chat con baja latencia perceptible.
- Generacion de codigo asistida en IDE local: el modelo soporta tool calling y hereda el rendimiento de programacion de Llama 3.1 8B Instruct, por lo que puede integrarse en clientes de desarrollo para sugerencias y autocompletado sin salir del portatil.
- Despliegue en servidores con una sola GPU: el autor mide 4.918 MiB de VRAM para la variante INT4, lo que permite ejecutar el modelo junto a otros servicios en una A100 o H100 de 40-80 GB sin agotar la memoria.
- Procesamiento de documentos extensos: con 8.192 tokens de secuencia declarados, el modelo puede resumir informes, contratos o articulos tecnicos de longitud media manteniendo coherencia multi-turno.
- Automatizacion de flujos multi-paso con agentes: la combinacion de tool calling y contexto moderado permite cadenas de razonamiento con uso de herramientas en entornos controlados.
- Prototipado de motores de inferencia en investigacion: los datos de KLD, consumo energetico y throughput ponen a disposicion de investigadores un baseline reproducible para comparar tecnicas de cuantizacion INT4 frente a NVFP4 y formatos llama.cpp Q4_K_M / IQ4_XS en la misma GPU.

## Benchmarks y rendimiento
El autor publica resultados de throughput y eficiencia, no resultados de benchmarks de calidad tipo MMLU o HumanEval. Los datos disponibles son los siguientes.

| GPU | Motor / Formato | Prefill (tok/s) | Decode (tok/s) | Energia (tok/J) | VRAM (MiB) | KLD medio vs BF16 |
|---|---|---|---|---|---|---|
| RTX 4090 (24 GB) | PyTorch-2.8-BF16-SDPA | 587,02 | 43,09 | 0,2183 | 15.316,5 | n/a |
| RTX 4090 (24 GB) | NEXUS-Edge-v050-HPTQ-INT4 | 226,25 | 52,26 | 0,2559 | 4.918,5 | 0,10762 |
| RTX 4090 (24 GB) | NEXUS-Edge-v050-HPTQ-INT4-SpecNgram | 226,1 | 44,18 | 0,2393 | 4.918,5 | n/a |
| RTX 5090 (32 GB) | PyTorch-2.8-BF16-SDPA | 904,19 | 81,58 | 0,2573 | 15.316,5 | n/a |
| RTX 5090 (32 GB) | NEXUS-Edge-v050-HPTQ-INT4 | 219,63 | 54,81 | 0,222 | 4.918,5 | 0,11158 |
| RTX 5090 (32 GB) | NEXUS-Edge-v050-HPTQ-INT4-SpecNgram | 219,39 | 43,09 | 0,1847 | 4.918,5 | n/a |
| RTX 5090 (32 GB) | NEXUS-Edge-v050-SmoothRot-NVFP4 | 209,17 | 37,35 | 0,1347 | 5.518,3 | 0,65575 |
| RTX 5090 (32 GB) | NEXUS-Edge-v050-SmoothRot-NVFP4-SpecNgram | 208,97 | 33,73 | 0,1345 | 5.518,3 | n/a |
| RTX 5090 (32 GB) | llama.cpp-Q4_K_M | 12.350,43 | 284,97 | 1,6117 | n/a | n/a |
| RTX 5090 (32 GB) | llama.cpp-IQ4_XS | 13.643,86 | 305,33 | 1,9301 | n/a | n/a |

Observacion: el motor NEXUS Edge obtiene peor prefill que llama.cpp en los mismos formatos INT4 (en torno a 220 frente a 12.000-13.000 tok/s) pero mejor ratio tok/J en algunos formatos. No hay datos de benchmarks de calidad publicados. El resto de resultados MMLU, HumanEval, GSM8K, etc.) no esta disponible en la informacion suministrada.

## Requisitos de hardware
- VRAM estimada: 4.918,5 MiB con HPTQ-INT4 en NEXUS Edge; 5.518,3 MiB con NVFP4 SmoothRot. El BF16 de referencia ocupa 15.316,5 MiB.
- GPUs validadas por el autor: RTX 4090 (24 GB) y RTX 5090 (32 GB). Por huella de memoria cabria tambien en GPUs consumer de 8-12 GB si se reduce longitud de contexto o se usa una cuantizacion mas agresiva, aunque no hay datos publicados para esas configuraciones.
- Opciones de despliegue: motor propietario NEXUS Edge mediante nexus-cli; tambien se reportan resultados con llama.cpp (Q4_K_M, IQ4_XS), lo que sugiere compatibilidad con ese runtime aunque la ficha no documenta el procedimiento.
- Latencia y throughput: aproximadamente 52 tok/s de decodificacion en RTX 4090 y 55 tok/s en RTX 5090 con HPTQ-INT4; prefill en torno a 220 tok/s. Con el formato llama.cpp Q4_K_M se alcanzan 285 tok/s de decode y mas de 12.000 tok/s de prefill en RTX 5090.
- Eficiencia energetica: 0,1847-0,2559 tok/J con HPTQ-INT4, segun GPU y si se activa SpecNgram.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MultAI Llama-3.1-8B-Instruct-HPTQ | 4,12B (INT4 ~4,9 GB VRAM) | 8.192 tokens declarados | 52-55 tok/s decode, 220 tok/s prefill, KLD ~0,11 | llama3.1 | Hugging Face (0 descargas) |
| meta-llama/Llama-3.1-8B-Instruct (BF16) | 8,03B | 128K tokens | 43-82 tok/s decode, 587-904 tok/s prefill, VRAM 15,3 GB | llama3.1 | Hugging Face (oficial) |
| Llama-3.1-8B-Instruct Q4_K_M (llama.cpp) | 8,03B cuantizado | 128K tokens (segun el runtime) | 285 tok/s decode, 12.350 tok/s prefill en RTX 5090 | llama3.1 | Hugging Face / llama.cpp |
| Llama-3.1-8B-Instruct IQ4_XS (llama.cpp) | 8,03B cuantizado | 128K tokens (segun el runtime) | 305 tok/s decode, 13.644 tok/s prefill en RTX 5090 | llama3.1 | Hugging Face / llama.cpp |

La comparativa se limita a variantes del propio modelo base, ya que no hay datos de benchmarks de calidad frente a otros modelos de 8B en la informacion disponible.

## Limitaciones y advertencias
- No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) para esta cuantizacion; evaluar antes de usar en produccion.
- La cuantizacion INT4 introduce una divergencia media de 0,107-0,112 KLD respecto a BF16, que puede afectar a tareas sensibles a la precision numerica (matematicas, codigo).
- El contexto declarado en el quickstart es de 8.192 tokens, muy inferior a la ventana nativa de 128K del Llama 3.1 base; no hay documentacion de como maneja secuencias mas largas.
- El motor de inferencia (NEXUS Edge) y la tecnica de cuantizacion son propietarios; la reproducibilidad y la portabilidad a otros runtimes no estan garantizadas por el autor.
- La licencia llama3.1 impone las condiciones de uso de Meta: necesaria la aceptacion de la licencia del modelo base y el cumplimiento de la politica de uso aceptable de Llama.
- Los resultados de rendimiento dependen del motor y del formato; los numeros de throughput publicados para NEXUS Edge son considerablemente inferiores a los de llama.cpp en los mismos formatos, lo que debe tenerse en cuenta al planificar despliegues de produccion.
- Repositorio con 0 descargas y 1 like en el momento de redactar la ficha: no hay evidencia externa de comunidad ni de validacion independiente de los resultados publicados.
- No se documenta la lista de idiomas soportados; asumir la del modelo base y verificarla para casos de uso no ingleses.

## Enlaces
- Hugging Face: https://huggingface.co/MultAI-Technologies/Llama-3.1-8B-Instruct-HPTQ
- Modelo base: https://huggingface.co/meta-llama/Llama-3.1-8B-Instruct
- No se han encontrado papers, blogs, repositorios o demos adicionales en la informacion proporcionada.
