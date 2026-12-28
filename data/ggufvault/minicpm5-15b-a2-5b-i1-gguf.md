# ggufvault/MiniCPM5-15B-A2.5B-i1-GGUF

## Resumen

MiniCPM5-15B-A2.5B-i1-GGUF es una redistribución cuantizada en formato GGUF del modelo openbmb/MiniCPM5-15B-A2.5B, una arquitectura de mezcla de expertos (MoE) de la familia MiniCPM5 desarrollada por OpenBMB. El repositorio lo mantiene el usuario ggufvault y ofrece cuantizaciones IQ4_NL e IQ4_XS generadas con llama.cpp mediante una matriz de importancia (imatrix), pensadas para despliegue local en Ollama, llama.cpp, LM Studio, Jan y Open WebUI.

El modelo original cuenta con 15.002.556.640 parámetros totales y, según la nomenclatura del identificador, 2.500 millones de parámetros activos por token, lo que reduce de forma sustancial el coste por token frente a un modelo denso de 15B. Admite una ventana de contexto máxima de 524.288 tokens y emplea una plantilla de chat ChatML compatible con modo de razonamiento y con llamadas a herramientas mediante etiquetas XML de función.

Su relevancia actual radica en la combinación de ventana de 512K, soporte de tool calling y un tamaño total de 17,2 GB en el repositorio cuantizado, lo que permite ejecutar un modelo de clase 15B en equipos con VRAM limitada o incluso en GPUs de consumo, un caso de uso alineado con las etiquetas on-device y edge-ai del propio repositorio. Los idiomas declarados son inglés y chino, y la licencia es Apache 2.0.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MiniCPM5MoEForCausalLM (minicpm5_moe), mezcla de expertos |
| Parámetros totales | 15.002.556.640 (15,00B) |
| Parámetros activos | 2,5B (según la nomenclatura A2.5B del identificador) |
| Longitud de contexto | 524.288 tokens (512K) |
| Tipos de cuantización | IQ4_NL e IQ4_XS (cuantización con matriz de importancia, imatrix) |
| Idiomas soportados | Inglés (en) y chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (con tokenizer.chat_template Jinja2 embebida) |
| Plantilla de chat | ChatML (Qwen / thinking-ready), 5.859 caracteres, compatible con --jinja |
| Tokens de parada / EOS | `<|im_end|>`, `<|im_start|>` |
| Muestreo por defecto | temperature=1.0, top_p=0.95 (generation_config.json de origen) |
| Calibración imatrix | imatrix.dat incluido; corpus bartowski_v6 (40 chunks, chunk 512) |
| Tamaño del repositorio | 17,2 GB |
| Librería declarada | transformers |
| Descargas / likes | 1.982 descargas, 0 likes |
| Fecha de creación / actualización | 2026-12-14 / 2026-12-28 |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura transformer de mezcla de expertos (MoE) denominada MiniCPM5MoEForCausalLM, con 15,00B de parámetros totales y 2,5B activos por token. Esta configuración permite mantener la calidad de un modelo de 15B mientras el cómputo por token se aproxima al de un modelo de 2,5B. La ventana de contexto declarada alcanza los 524.288 tokens. La plantilla de chat embebida en el GGUF incluye lógica para tool calling con definiciones XML dentro de etiquetas tools y llamadas a función mediante etiquetas function, así como gestión de conversaciones multi-paso con respuestas de herramienta encapsuladas entre etiquetas tool_response.

Los datos de entrenamiento declarados en las etiquetas del repositorio son conjuntos de OpenBMB: Ultra-FineWeb, UltraX-Preview, Ultra-FineWeb-L3, UltraData-Math, UltraData-Code y UltraData-SFT-2605. La información disponible no detalla el número total de tokens de preentrenamiento, la composición exacta del dataset ni si se aplicaron etapas de RLHF o DPO. La cuantización se ha realizado con ponderación por matriz de importancia (imatrix) y bloqueo de tensores críticos («sota_protect»), calibrada sobre el corpus bartowski_v6, que mezcla Bartowski calibration_datav5.txt, teknium/OpenHermes-2.5, openai/gsm8k e iamtarun/python_code_instructions_18k_alpaca, con 40 chunks de 512 tokens (unos 20.480 tokens de calibración) para cubrir chat multiturno, tool calling, razonamiento matemático CoT y código.

## Capacidades

- Generación de texto conversacional en inglés y chino.
- Razonamiento de cadena de pensamiento (la plantilla se describe como thinking-ready, con etiquetas think en el formato de chat Qwen).
- Llamadas a herramientas y funciones (tool calling / function calling) mediante definiciones XML en etiquetas tools y llamadas en etiquetas function.
- Múltiples pasos de herramienta encadenados: la plantilla Jinja detecta mensajes tool_response para gestionar flujos multi-paso.
- Contexto largo de hasta 524.288 tokens, etiquetado como long-context en el repositorio.
- Capacidad de ejecución en dispositivo (on-device / edge-ai) gracias a las cuantizaciones IQ4_NL e IQ4_XS.
- Integración con runtimes locales de inferencia: llama.cpp, Ollama, LM Studio, Jan y Open WebUI.
- Compatibilidad con el campo endpoints_compatible del Hub para usar la Inference API.

## Casos de uso

- Atención al cliente automatizada: la ventana de 524.288 tokens permite mantener hilos de conversación largos con historial completo, y la plantilla ChatML con tokens de rol separados facilita la alternancia usuario/asistente en inglés y chino.
- Agentes con herramientas en local: el formato de definición de herramientas en etiquetas tools y las llamadas en etiquetas function permiten construir agentes que invocan APIs internas sin servicio en la nube, gestionando respuestas tool_response en flujos de varios pasos.
- Asistente de desarrollo en el portátil: con cuantizaciones IQ4_NL o IQ4_XS, el modelo puede cargarse en LM Studio o Ollama para autocompletado de código, explicación de fragmentos y generación de pruebas, calibrado además con instrucciones de Python y código en la imatrix.
- Resumen y análisis de documentos extensos: la ventana de 512K permite procesar manuales, contratos o registros de código en una sola pasada, reduciendo la necesidad de fragmentar y recomponer contexto.
- Razonamiento matemático asistido: el corpus de calibración incluye gsm8k, por lo que el modelo está orientado a problemas aritméticos encadenados con razonamiento explícito; utíl como tutor de ejercicios en el terminal o en entornos de formación.
- Copiloto embebido en aplicaciones de escritorio: la licencia Apache 2.0 permite redistribuir el GGUF dentro de productos propios, y el tamaño de 17,2 GB en el repositorio hace viable un instalador para máquinas con 16 GB de RAM o VRAM o más.
- Procesamiento de corpus bilingüe anglo-chino: tareas de traducción, normalización o clasificación de contenido entre inglés y chino sin depender de un servicio externo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El repositorio cuantizado no incluye tablas de evaluación (MMLU, HumanEval, GSM8K u otras) ni comparaciones numéricas con modelos de referencia; solo se describe la calibración de la imatrix y la composición del corpus empleado.

## Requisitos de hardware

- VRAM estimada: el repositorio completo ocupa 17,2 GB, por lo que las cuantizaciones de 4 bits rondan los 8-10 GB por peso de archivo y el modelo activa 2,5B parámetros por token; la VRAM efectiva depende del tamaño de la cuantización concreta, del contexto solicitado y del backend (llama.cpp soporta offload parcial a CPU).
- Cabe en GPU de consumo: tarjetas con 12-16 GB (RTX 3060 12 GB, RTX 4070 Ti, RTX 4080) para cuantizaciones IQ4 con contexto moderado; con 24 GB (RTX 4090) es posible alojar la cuantización completa con caché KV razonable. Para contexto cercano a 512K se requiere desplazamiento parcial a CPU, cuantización de caché KV o hardware con más memoria.
- GPU de centro de datos: A100 40/80 GB, H100 y L40S, donde la cuantización puede quedar íntegra en memoria junto a contexto largo.
- Opciones de despliegue: llama.cpp (backend de construcción de estos GGUF), Ollama, LM Studio, Jan, Open WebUI; el --jinja de llama.cpp es necesario para usar la plantilla embebida y el tool calling.
- Latencia y throughput estimados: no disponibles en la información proporcionada; con 2,5B parámetros activos se espera una tasa de generación superior a la de un modelo denso de 15B en el mismo hardware, pero no hay cifras publicadas en este repositorio.

## Comparativa con modelos similares

| Modelo | Parámetros | Activos | Contexto | Licencia | Cuantizaciones disponibles |
|---|---|---|---|---|---|
| MiniCPM5-15B-A2.5B-i1-GGUF (este repo) | 15,00B | 2,5B | 524.288 tokens | Apache 2.0 | IQ4_NL, IQ4_XS (imatrix) |
| MiniCPM5-15B-A2.5B (openbmb, pesos originales) | 15,00B | 2,5B | 524.288 tokens | Apache 2.0 | Pesos sin cuantizar |
| ggufvault/MiniCPM5-15B-A2.5B-GGUF (K-Quants) | 15,00B | 2,5B | 524.288 tokens | Apache 2.0 | Q8_0, Q6_K, Q5_K_M, Q4_K_M |

No se dispone en la información proporcionada de comparaciones con otros modelos MoE de tamaño equivalente (por ejemplo, alternativas de familias Qwen o Mixtral) ni cifras de rendimiento que permitan una comparación cuantitativa fiable. El repositorio hermano con K-Quants estáticos se referencia explícitamente como alternativa para quienes prefieran cuantizaciones estándar a las IQ con imatrix.

## Limitaciones y advertencias

- Sesgos: no se ha documentado en la información disponible un análisis de sesgos del modelo; al entrenarse sobre corpus web en inglés y chino, es esperable la presencia de sesgos culturales y lingüísticos propios de esos datos.
- Alucinación: no hay una sección dedicada a la tasa de alucinación; como modelo generativo sin mecanismo de verificación documentado, las salidas factuales y las llamadas a herramientas deben validarse antes de ejecutar acciones.
- Idiomas: el modelo solo declara inglés y chino; el rendimiento en español y otras lenguas no está garantizado ni evaluado en el repositorio.
- Contexto: aunque se admite 512K, la memoria necesaria crece con la longitud de contexto; el uso de contextos muy largos en GPU de consumo exige cuantización de caché KV o descompresión a CPU, con posible impacto en calidad y latencia.
- Cuantización: las variantes IQ4_NL e IQ4_XS son de 4 bits con pérdida; para tareas sensibles a precisión conviene preferir las K-Quants superiores del repositorio hermano o los pesos originales.
- Licencia: Apache 2.0 permite uso comercial y redistribución con atribución y avisos; el usuario debe conservar los textos de licencia del modelo base y del cuantizador.
- Tool calling: requiere una plantilla de chat que produzca las etiquetas XML de función; si un runtime no soporta --jinja o no usa la plantilla embebida, las llamadas a herramientas fallarán en silencio.
- Repositorio comunitario: los archivos GGUF no proceden del autor original del modelo, sino de ggufvault; conviene verificar checksums antes de desplegar en producción.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/MiniCPM5-15B-A2.5B-i1-GGUF
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B
- Repositorio con K-Quants estáticos: https://huggingface.co/ggufvault/MiniCPM5-15B-A2.5B-GGUF
- Matriz de importancia de calibración: https://huggingface.co/ggufvault/MiniCPM5-15B-A2.5B-i1-GGUF/resolve/main/imatrix.dat
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
