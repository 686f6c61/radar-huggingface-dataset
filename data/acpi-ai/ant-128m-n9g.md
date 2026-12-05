# acpi-ai/ant-128m-n9g

## Resumen

ant-128m-n9g es un modelo de lenguaje causal de tipo decoder-only denso desarrollado por acpi-ai, disenado especificamente para despliegue en dispositivos de borde (edge) con presupuesto de pesos de 128 MB. El nucleo del modelo tiene 106.390.272 parametros (130.966.272 con cabeza LM desacoplada tras SFT) y se distribuye en formato compatible con Llama, lo que permite ejecutarlo en cualquier runtime que soporte dicha arquitectura, incluido CPU sin GPU.

La particularidad del sistema es la segunda mitad del nombre: "n9g" designa un nivel de memoria estadistica basado en un trie de 5-gramas (KenLM podado y cuantizado a q8) de 9,1 GB que reside en SSD y se consulta por respuesta mediante un mecanismo de fusion rescoring. El modelo base se entrena desde cero, incluido el tokenizador, sobre 32.700 millones de tokens, y soporta ingles y chino tradicional.

El modelo es relevante en el nicho de modelos pequenos para edge porque combina un nucleo transformer minimo con una capa de recuperacion estadistica externa que mejora la fluidez sin aumentar el coste de pesos en memoria. No obstante, sus capacidades cognitivas son las propias de la clase 128M: la propia model card situa MMLU en el rango 25-35 y recomienda emparejarlo con un "brain tier" para tareas de conocimiento o aritmetica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Causal LM, decoder-only denso, formato compatible con Llama |
| Parametros totales | 106.390.272 (nucleo con embeddings atados); 130.966.272 con cabeza LM desacoplada tras SFT |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 2.048 tokens |
| Tipos de cuantizacion | bfloat16 en safetensors (212,8 MB); aproximadamente 53 MB a 4 bits; el tier n9g usa cuantizacion q8 |
| Idiomas soportados | Ingles y chino tradicional (zh-TW) |
| Licencia | MIT |
| Formato de pesos | safetensors (bf16); tier estadistico en binario KenLM (`ngram_5gram.bin`) |

Otras especificaciones: hidden size 768, 16 capas, atencion GQA con 12 cabezas de consulta y 4 de clave/valor, RoPE con theta 500.000 (half-split), RMSNorm con epsilon 1e-6, FFN SwiGLU con dimension intermedia 1.536, tokenizador sentencepiece BPE de 32.000 tokens (EN + zh-TW), embeddings de entrada/salida atados. El tier de memoria n9g ocupa 9.134.143.128 bytes y se mapea en memoria desde SSD en modo solo lectura.

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only denso de 16 capas con atencion GQA y FFN SwiGLU, empaquetado en formato compatible con Llama. El entrenamiento se realizo desde cero, incluido el tokenizador sentencepiece BPE de 32.000 tokens, sobre 32.700 millones de tokens de texto web publico rastreado hasta 2025, deduplicado y con validacion doc-held-out durante todo el proceso. La model card no detalla si hubo fases de RLHF o DPO; solo menciona SFT con cabeza LM desacoplada.

La innovacion principal es el tier n9g: un trie de 5-gramas KenLM podado y cuantizado a q8 que se consulta por respuesta mediante fusion rescoring. Segun las puertas de aceptacion reportadas, la fusion reduce la tasa de respuestas basura del 39,3% al 32,1% con los mismos pesos (5 rescates, 3 regresiones, neto -2), a costa de aproximadamente 6 veces mas latencia de decodificacion. El modelo tambien incorpora un "punt-router" que separa respuestas fluidas (15-50) de basura (igual o superior a 10^6) con cuatro ordenes de magnitud de separacion, con linea de referencia en 250.

## Capacidades

- Generacion de texto conversacional corto y fluido en ingles y chino tradicional.
- Autoidentificacion como ant-128m-n9g de acpi-ai en las respuestas.
- Senalizacion de respuestas de baja calidad mediante un numero de confianza utilizable (punt-router).
- Ejecucion en cualquier entorno compatible con Llama, incluido CPU sin GPU y dispositivos con poca RAM.
- Degradacion controlada del tier n9g a un conjunto de trabajo de unos cientos de MB cuando la RAM es limitada.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, vision, audio ni modo thinking.

## Casos de uso

- Chat conversacional de borde en dispositivos con recursos limitados: el nucleo de 106M parametros y 212,8 MB en bf16 (unos 53 MB a 4 bits) permite respuestas cortas en ingles o chino tradicional en hardware sin GPU, con el tier n9g opcional para mejorar fluidez.
- Filtrado y puntuacion de respuestas en pipelines: el punt-router permite descartar generaciones de baja calidad con un umbral cuantificable, util como etapa de pre-filtro antes de un modelo mayor.
- Prototipado rapido de asistentes bilingues EN/zh-TW: la licencia MIT y el formato Llama facilitan integrar el modelo en demos y productos internos sin coste de licencia.
- Despliegue en entornos air-gapped o de bajo consumo: al funcionar en CPU y con pesos pequenos, puede ejecutarse en dispositivos empotrados o servidores modestos sin acelerador.
- Investigacion sobre modelos pequenos y memoria estadistica externa: el tier n9g reconstruible y la fusion rescoring son un banco de pruebas reproducible para estudiar la combinacion de LM neuronal con n-gramas.
- Capa de conversacion de baja latencia en sistemas hibridos: emparejado con un "brain tier" mayor para conocimiento y aritmetica, el modelo puede gestionar el turno conversacional superficial mientras el modelo grande aporta el contenido factual.

## Benchmarks y rendimiento

| Metrica | Resultado | Notas |
|---|---|---|
| Perplejidad de validacion en documentos nuevos | 114,65 | Conjunto doc-held-out de 232M tokens; el checkpoint pre-CT marcaba 4.338 (mejora de generalizacion de 37,8x) |
| Tasa de basura conversacional (mouth) | 32,1% | Suite adversarial de 28 sondas |
| Tasa de basura conversacional (system) | 28,6% | Suite adversarial de 28 sondas |
| Tasa de basura conversacional (brain 9B) | 17,9% | Suite adversarial de 28 sondas |
| Separacion del punt-router | 4 ordenes de magnitud | Fluido 15-50 frente a basura igual o superior a 10^6; linea de referencia 250 |
| Fusion frente a solo (mismos pesos) | Basura 39,3% a 32,1% | 5 rescates, 3 regresiones, neto -2; coste de aproximadamente 6x en latencia de decodificacion |
| MMLU | Aproximadamente 25-35 | Cifra indicada por el autor como techo de la clase 128M |

No se han publicado resultados de HumanEval, GSM8K ni otros benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,4 GB en bf16 para el nucleo (212,8 MB de pesos mas activaciones y overhead); aproximadamente 0,1-0,2 GB a 4 bits.
- El tier n9g requiere 9,1 GB de almacenamiento en SSD y se mapea en memoria; su conjunto de trabajo puede degradarse a unos cientos de MB en dispositivos con poca RAM.
- GPU recomendadas: no requiere GPU; funciona en CPU. Cualquier GPU consumer moderna (por ejemplo, RTX 3060 o superior) es mas que suficiente para el nucleo.
- Cabe holgadamente en cualquier GPU consumer e incluso en dispositivos empotrados con RAM limitada.
- Opciones de despliegue: transformers (libreria indicada), text-generation-inference y endpoints compatibles segun los tags; el ejemplo oficial usa `example.py` con torch, transformers y kenlm-ex. No se documenta soporte explicito de vLLM, llama.cpp u Ollama.
- Latencia y throughput: no disponibles; la model card solo indica que la fusion anade aproximadamente 6x de latencia de decodificacion frente a la decodificacion sin fusion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| ant-128m-n9g | 106,4M (130,9M con cabeza desacoplada) | 2.048 | EN, zh-TW | MIT | Tier n9g de 9,1 GB con fusion rescoring |
| SmolLM2-135M | 135M | 2.048 | EN (principalmente) | Apache 2.0 | Sin tier estadistico externo; datos no disponibles en esta ficha |
| Qwen2.5-0.5B | 494M | 32.768 | Multilingue | Apache 2.0 | Mayor capacidad y contexto, mas pesado para edge |
| TinyLlama-1.1B | 1,1B | 2.048 | EN | Apache 2.0 | Clase superior de tamano; datos no disponibles en esta ficha |

Los datos de rendimiento de los modelos comparados no se han verificado en la informacion disponible; la comparativa se limita a parametros, contexto, idiomas y licencia.

## Limitaciones y advertencias

- Aritmetica y conocimiento factual muy limitados: la propia model card situa MMLU en 25-35 y recomienda emparejar el modelo con un "brain tier" para estas tareas.
- Riesgo alto de alucinacion, sesgo y contenido objetable; las salidas deben verificarse de forma independiente, especialmente en dominios de alto riesgo (medico, legal, financiero).
- No genera historias largas y coherentes; en decodificacion greedy la linea de identidad puede actuar como atractor y provocar bucles.
- Solo soporta ingles y chino tradicional; otros idiomas no estan cubiertos.
- Contexto limitado a 2.048 tokens, insuficiente para documentos largos o conversaciones multi-turno extensas.
- La fusion con el tier n9g anade aproximadamente 6x de latencia de decodificacion y requiere 9,1 GB de SSD.
- Licencia MIT permite uso comercial, pero el usuario es responsable de implementar salvaguardas y cumplir la normativa aplicable.
- El modelo se entrena con texto web publico rastreado hasta 2025; puede reflejar sesgos y patrones de ese corpus.

## Enlaces

- Hugging Face: https://huggingface.co/acpi-ai/ant-128m-n9g
- Informe tecnico: https://huggingface.co/acpi-ai/ant-128m-n9g/blob/main/docs/ant-technical-report.pdf
- Sitio oficial: https://www.acpitechnology.com
- Contacto del autor: danton.chu, hunter.wang, oda.chang, york.lin@acpitechnology.com
