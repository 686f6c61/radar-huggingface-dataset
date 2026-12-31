# ggufvault/Prism-4B-Torchlight-1213-GGUF

## Resumen

Prism-4B-Torchlight-1213 es un modelo de lenguaje de 4.022 millones de parámetros (4,02B) para generación de texto, derivado de Qwen3-4B-Instruct-2507 y afinado por el usuario saurabh4269. La versión aquí documentada es una cuantización GGUF estática (formatos K-Quant) publicada por ggufvault el 13 de diciembre de 2026, pensada para ejecución local en llama.cpp, Ollama, LM Studio, Jan y Open WebUI.

La propuesta concreta del modelo es la extracción estructurada de información: su plantilla de chat incluye un system prompt embebido que instruye a devolver un único valor JSON compacto con esquema fijo, normalización de fechas a YYYY-MM-DD, identificadores como cadenas y valores nulos para campos ausentes. Los tags del repositorio refuerzan este enfoque (json, information-extraction) junto con el de conversación general.

El interés práctico reside en la combinación de una ventana de contexto de 262.144 tokens con una huella de 4B parámetros cuantizados y licencia Apache 2.0, lo que permite procesar documentos largos (facturas, formularios, contratos) en hardware de consumo sin depender de APIs externas.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3ForCausalLM (transformer causal, familia Qwen3) |
| Parametros totales | 4.022.468.096 (4,02B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 262.144 tokens (256K) |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (K-Quant estáticos); iQuants ponderados disponibles en repositorio separado |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (conversión estática mediante llama.cpp); el modelo base está en formato transformers |

## Arquitectura y entrenamiento

El modelo utiliza la arquitectura Qwen3ForCausalLM, un transformer decoder-only con atención causal, con 4,02B parámetros totales y sin mezcla de expertos. Soporta una ventana máxima de 262.144 tokens. La plantilla de chat es ChatML (33.920 caracteres, lista para `--jinja`), con tokens de parada `<|im_end|>` e `<|im_start|>`. Los valores de muestreo por defecto del `generation_config.json` son temperature=0.0, top_p=1.0 y top_k=-1, coherentes con un uso determinista de extracción estructurada.

Sobre el entrenamiento del modelo base (datos, tokens, RLHF/DPO) no hay información en la documentación proporcionada. La model card únicamente documenta el proceso de cuantización: conversión estática K-Quant con llama.cpp y calibración con el corpus GGUFVault v6 Hybrid (chat + tool + código + cadena de pensamiento), compuesto por `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`, con `--chunks 40` y `--chunk 512` (aproximadamente 20.480 tokens de calibración).

La innovación más singular del repositorio es la plantilla Jinja2 embebida: un código extenso en macros que impone un esquema JSON de salida, normaliza importes (símbolos monetarios, comas y puntos decimales), extrae porcentajes de IVA/GST y calcula importes cuando no aparecen explícitamente. No hay mención a decodificación especulativa ni a mecanismos de atención lineal.

## Capacidades

- Generación de texto y conversación multi-turno con formato ChatML.
- Extracción de información estructurada en JSON con esquema fijo: fechas normalizadas a YYYY-MM-DD, identificadores como cadenas, números sin comas ni unidades y null para valores ausentes.
- Parsing y cálculo de documentos fiscales (facturas, líneas con tipos de IVA/GST del 0% al 28% y reconciliación de importes).
- Tool calling / function calling en formato `<tool_call>` con JSON (`{"name": ..., "arguments": {...}}`), documentado en la plantilla.
- Razonamiento y matemáticas: el base Qwen3-Instruct-2507 incorpora modo de pensamiento con etiquetas think (el modelo de cuantización no documenta cambios en esa capacidad).
- Generación de código: el linaje Qwen3-4B-Instruct-2507 está orientado a código y el corpus de calibración incluye instrucciones de Python.
- Contexto largo de hasta 256K tokens para documentos extensos.
- Compatibilidad con despliegue vía endpoints y runtimes de la familia GGUF (llama.cpp, Ollama, LM Studio, vLLM).

## Casos de uso

- Extracción de datos de facturas y documentos fiscales: la plantilla embebida guía al modelo para devolver un JSON con claves en orden de esquema, normalizar fechas y calcular impuestos por línea; el contexto de 256K permite introducir lotes de facturas en una sola petición.
- Automatización de back-office contable: el muestreo determinista (temperature=0.0) reduce variabilidad entre ejecuciones, lo que encaja con pipelines de ingesta donde hay que auditar el mismo documento repetidamente.
- Atención al cliente automatizada: conversación multi-turno en ChatML con historial largo gracias a la ventana de 256K tokens, ejecutable en un servidor modesto o en un portátil.
- Pipelines de información con function calling: el formato `<tool_call>` permite que un orquestador (Open WebUI, agentes locales) invoque APIs a partir de la salida del modelo, con JSON parseable en primera instancia.
- Procesamiento local de documentos sensibles: la licencia Apache 2.0 y la ejecución con llama.cpp permiten mantener facturas o contratos dentro de la intranet sin salida a la nube.
- Resolución de problemas con razonamiento y matemáticas: el corpus de calibración incluye `openai/gsm8k` y el modelo base soporta modo de pensamiento, adecuado para cálculos de apoyo en procesos de validación.
- Asistente de código en el IDE: la estancia en 4B cuantizado a Q5_K_M o Q4_K_M hace viable ejecutarlo en una GPU de consumo o incluso por CPU, con generación de fragmentos Python y explicación de código.
- Prototipado de extracción de formularios/web: los tags del repositorio (json, information-extraction) y el contexto largo permiten pasar páginas HTML o OCR completos para obtener campos estructurados sin trocear.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (pesos únicamente): aproximadamente 4,5 GB en Q8_0, 3,5 GB en Q6_K, 3,0 GB en Q5_K_M y 2,6 GB en Q4_K_M. La caché KV es adicional: con 256K de contexto puede ser de varios GB, por lo que conviene dimensionarla según la longitud real de las peticiones (KV cache en Q8_0 o Q4 según el runtime).
- GPU recomendadas para cómodamente aprovechar el contexto largo: A100 40/80 GB y H100 80 GB para lotes grandes y ventanas máximas; RTX 4090 o L40S (24 GB o 48 GB) para uso mono-usuario.
- Cabe en GPU de consumo: sí. RTX 3090/4090/5090 (24 GB) ejecuta Q8_0 con contexto largo sobrado; tarjetas de 8-12 GB (RTX 3060 12 GB, 3080 10 GB, portátiles 4060 8 GB) funcionan bien con Q4_K_M y contextos moderados. En CPU, las cuantizaciones de 4 bits son prácticas en procesadores con 8-16 GB de RAM disponibles.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI (documentados); vLLM y servidores compatibles con endpoints también son compatibles según los tags del repositorio.
- Latencia y throughput estimados: no disponible (nada documentado en la model card).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Prism-4B-Torchlight-1213-GGUF (este) | 4,02B | 262.144 | Apache 2.0 | GGUF (Q8_0–Q4_K_M) | Hugeting Face, descargas 3.455 |
| Qwen3-4B-Instruct-2507 (modelo upstream) | ~4B | 262.144 | Apache 2.0 | transformers (safetensors) | Hugging Face |
| saurabh4269/Prism-4B-Torchlight-1213 (base del quant) | 4,02B | 262.144 | Apache 2.0 | transformers | Hugging Face |
| ggufvault/Prism-4B-Torchlight-1213-i1-GGUF | 4,02B | 262.144 | Apache 2.0 | GGUF (iQuants IQ4_NL, IQ4_XS, IQ3_M, ...) | Hugging Face |

No hay datos de benchmarks comparativos disponibles en la información proporcionada; la única diferencia verificable es el formato y el esquema de cuantización.

## Limitaciones y advertencias

- La plantilla de chat impone un system prompt y un esquema JSON de extracción de facturas; si el usuario no pasa su propio mensaje de sistema, el modelo tenderá a devolver JSON y no texto conversacional. Es imprescindible enviar un rol `system` explícito para otros usos.
- Los macros de la plantilla manipulan importes y tipos de IVA/GST (0%-28%), lo que sugiere un dominio muy acotado; fuera de ese formato de documento los cálculos pueden ser erróneos.
- Al ser una cuantización K-Quant estática, hay pérdida de precisión frente al modelo base en Q4_K_M, especialmente en tareas sensibles a la precisión numérica como la aritmética de facturas; verificar salidas en producción.
- Riesgo de alucinación en campos extraídos: el prompt pide null para valores ausentes, pero conviene validar contra el esquema y el documento original.
- Idiomas soportados no documentados en esta ficha; aunque el base Qwen3-Instruct-2507 es multilingüe, la calidad en idiomas distintos del inglés no está verificada aquí.
- Licencia Apache 2.0: uso comercial permitido sin restricciones adicionales conocidas; conservar el aviso de licencia y la atribución al modelo base y al cuantizador.
- El repo ocupa 20,2 GB por contener varias cuantizaciones; descargar solo el archivo requerido.
- El campo `library_name: transformers` aparece en los metadatos pese a que los pesos son GGUF: no cargar con `AutoModel`, usar llama.cpp o un runtime GGUF.
- El modelo base es una versión afinada de un tercero; los sesgos del dataset de fine-tuning no están documentados.

## Enlaces

- Modelo GGUF: https://huggingface.co/ggufvault/Prism-4B-Torchlight-1213-GGUF
- Modelo base del cuantizador: https://huggingface.co/saurabh4269/Prism-4B-Torchlight-1213
- Lineaje upstream: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Cuantizaciones iQuant (IQ4_NL, IQ4_XS, IQ3_M, etc.): https://huggingface.co/ggufvault/Prism-4B-Torchlight-1213-i1-GGUF
- Organización del cuantizador: https://huggingface.co/ggufvault
- Repositorio de llama.cpp: https://github.com/ggml-org/llama.cpp
