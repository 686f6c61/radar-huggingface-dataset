# mradermacher/Qwen3-0.6B-3MPER0RR-abliterated-Cyber-V1-GGUF

## Resumen

Qwen3-0.6B-3MPER0RR-abliterated-Cyber-V1-GGUF es una cuantizacion estatica en formato GGUF del modelo base 3MPER0RR/Qwen3-0.6B-3MPER0RR-abliterated-Cyber-V1, publicada por el usuario mradermacher. El modelo base parte de Qwen3-0.6B, un transformer denso de aproximadamente 596 millones de parametros desarrollado por el equipo Qwen de Alibaba, y ha sido sometido a un proceso de "abliteration" (eliminacion de los mecanismos de rechazo) y ajuste fino orientado a tareas de ciberseguridad ofensiva, segun indica el dataset referenciado (WNT3D/Ultimate-Offensive-Red-Team).

El modelo resuelve el problema de disponer de una variante ligera, ejecutable en CPU o en GPU de gama baja, con capacidad de tool calling y generacion de JSON estructurado, orientada a flujos agenticos. Su tamano reducido (menos de 600 millones de parametros) y sus cuantizaciones de 0,4 a 1,3 GB lo hacen apto para entornos con recursos muy limitados, prototipado rapido y despliegue en el borde.

La relevancia actual radica en la combinacion de tres factores: la arquitectura Qwen3 (con soporte nativo de razonamiento y tool calling), la licencia Apache 2.0 que permite uso comercial, y la disponibilidad de cuantizaciones GGUF listas para llama.cpp y Ollama. No obstante, el ajuste fino "abliterated" y su orientacion a red team implican riesgos de seguridad y de contenido que deben considerarse antes de cualquier uso en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen3) |
| Parametros totales | 596.049.920 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | en (ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Qwen3-0.6B, un transformer denso con atencion por cabezas agrupadas (GQA) y el tokenizador de la familia Qwen3. Sobre esa base, el autor original (3MPER0RR) aplico un proceso de abliteration, que consiste en identificar y neutralizar las direcciones del espacio de activaciones asociadas al rechazo de peticiones, y posteriormente un ajuste fino supervisado utilizando el dataset WNT3D/Ultimate-Offensive-Red-Team, orientado a tareas de seguridad ofensiva.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se emplearon tecnicas de RLHF o DPO en el ajuste. La model card del repositorio GGUF no documenta estos detalles, y la informacion proporcionada no incluye la model card del modelo base. La cuantizacion la realiza mradermacher con su pipeline habitual (convert_type hf, quantize_version 2), generando quants estaticos y una variante separada con imatrix (i1-GGUF) para quienes requieran mayor fidelidad en cuantizaciones bajas.

## Capacidades

- Generacion de texto conversacional en ingles.
- Tool calling / function calling: el modelo esta etiquetado explicitamente con `tool-call` y `agentic`, lo que sugiere soporte para invocacion de herramientas en flujos agenticos.
- Generacion de JSON estructurado (etiqueta `json`), util para salidas parseables.
- Razonamiento multi-paso orientado a agentes.
- Capacidades de ciberseguridad ofensiva derivadas del ajuste fino con el dataset de red team.
- Ausencia de mecanismos de rechazo (abliterated), lo que implica que no filtrara peticiones por contenido.
- No se documentan capacidades de vision, audio ni modo "thinking" explicito en la informacion disponible.

## Casos de uso

- Prototipado de agentes ligeros: el modelo puede ejecutarse en CPU o en una GPU de gama baja y utilizarse para validar pipelines de tool calling y generacion de JSON antes de escalar a modelos mayores.
- Automatizacion de tareas de red team en entornos controlados: su ajuste fino con datos ofensivos permite generar payloads, comandos y guiones de prueba en laboratorios de seguridad autorizados.
- Generacion de JSON para integracion en APIs: la etiqueta `json` y el soporte de tool calling lo hacen adecuado para extraer datos estructurados de texto en pipelines de bajo coste.
- Asistente de linea de comandos en el borde: con cuantizaciones Q4_K_M de 0,5 GB puede desplegarse en dispositivos con poca memoria para sugerir comandos o interpretar salidas.
- Filtrado y clasificacion de texto: su tamano reducido permite procesar grandes volumenes en CPU con latencia aceptable para tareas de etiquetado simple.
- Educacion y experimentacion en seguridad: sirve para estudiar el efecto de la abliteration y el ajuste fino ofensivo en modelos pequenos, comparando comportamientos con la version original de Qwen3-0.6B.
- Base para fine-tuning posterior: al ser Apache 2.0 y tener un tamano manejable, puede reajustarse en una sola GPU consumer para dominios especificos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 0,5 GB (Q2_K) y 1,5 GB (f16) aproximadamente, incluyendo overhead de contexto y runtime.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; tambien funciona en CPU. Para mayor throughput, una RTX 3060 o superior es mas que suficiente.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer moderna e incluso en iGPU y Raspberry Pi con suficiente RAM.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, y servidores compatibles con GGUF (por ejemplo, llama-cpp-python). El modelo base es compatible con transformers y vLLM, pero las cuantizaciones GGUF requieren runtimes especificos.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; por el tamano, se espera un throughput alto en CPU y muy alto en GPU, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen3-0.6B-3MPER0RR-abliterated-Cyber-V1-GGUF | 596 M | no disponible | Apache 2.0 | GGUF | Ajuste ofensivo y abliterated, solo ingles |
| Qwen3-0.6B (original) | 596 M | no disponible | Apache 2.0 | safetensors, GGUF | Modelo base con alineamiento estandar |
| Qwen2.5-0.5B | ~494 M | 32 K (segun documentacion publica de Qwen) | Apache 2.0 | safetensors, GGUF | Alternativa ligera de la generacion anterior |
| Llama 3.2 1B | ~1,2 B | 128 K (segun documentacion publica de Meta) | Llama 3.2 Community License | safetensors, GGUF | Mayor tamano y contexto, licencia con restricciones |

La comparativa se limita a datos publicos de los modelos alternativos; no se dispone de benchmarks comparativos del modelo evaluado.

## Limitaciones y advertencias

- El proceso de abliteration elimina los mecanismos de rechazo, por lo que el modelo puede generar contenido danino, ilegal o eticamente problematico sin filtro.
- El ajuste fino con un dataset de red team ofensivo incrementa el riesgo de que produzca contenido de ciberseguridad malicioso; su uso debe restringirse a entornos autorizados y con supervision.
- Riesgo de alucinacion elevado por su tamano reducido (596 M de parametros); no es fiable para tareas que requieran precision factual.
- Soporte unicamente de ingles; el rendimiento en castellano u otros idiomas no esta garantizado.
- Longitud de contexto no documentada en la informacion disponible; conviene verificarla antes de disenar flujos con ventanas largas.
- Aunque la licencia es Apache 2.0, el uso comercial de un modelo abliterated y ajustado para fines ofensivos puede contravenir normativas locales de ciberseguridad y proteccion de datos; se recomienda revision legal.
- La model card del repositorio GGUF no documenta el proceso de entrenamiento del modelo base, lo que dificulta evaluar sesgos y procedencia de los datos.
- No se han publicado evaluaciones de sesgo ni de seguridad en la informacion disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Qwen3-0.6B-3MPER0RR-abliterated-Cyber-V1-GGUF
- Modelo base: https://huggingface.co/3MPER0RR/Qwen3-0.6B-3MPER0RR-abliterated-Cyber-V1
- Variante con imatrix: https://huggingface.co/mradermacher/Qwen3-0.6B-3MPER0RR-abliterated-Cyber-V1-i1-GGUF
- Pagina de descargas del autor: https://hf.tst.eu/model#Qwen3-0.6B-3MPER0RR-abliterated-Cyber-V1-GGUF
- Dataset de ajuste: https://huggingface.co/datasets/WNT3D/Ultimate-Offensive-Red-Team
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafico comparativo de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones de Artefact2: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Solicitudes de cuantizacion del autor: https://huggingface.co/mradermacher/model_requests
