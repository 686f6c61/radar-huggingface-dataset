# ggufvault/DeepSeek-R1-Distill-Qwen-14B-i1-GGUF

## Resumen

`ggufvault/DeepSeek-R1-Distill-Qwen-14B-i1-GGUF` es un repositorio de cuantizaciones GGUF del modelo `deepseek-ai/DeepSeek-R1-Distill-Qwen-14B`, un modelo de 14,77 mil millones de parámetros desarrollado por DeepSeek y destilado sobre la base de Qwen2. La cuantización la realiza la organización ggufvault (tercero independiente, no DeepSeek) y se distribuye en formatos IQ4_NL e IQ4_XS, generados con llama.cpp y calibrados con un corpus imatrix propio (bartowski_v6).

El modelo resuelve el problema de ejecutar un modelo de razonamiento de tamaño medio en hardware local: al tratarse de un destilado de DeepSeek-R1 sobre Qwen2, conserva buena parte de las capacidades de cadena de pensamiento y matemáticas del modelo original, pero con un tamaño que cabe en GPUs de consumo. Es relevante ahora porque permite desplegar razonamiento paso a paso, resolución de problemas matemáticos y generación de código en entornos locales (llama.cpp, Ollama, LM Studio, Open WebUI) sin depender de APIs externas.

La arquitectura es `Qwen2ForCausalLM` (transformer denso, no MoE), con un contexto máximo de 131.072 tokens, plantilla de chat ChatML compatible con formato de razonamiento (etiquetas think) y licencia MIT. El repo pesa 18,2 GB y registra 1657 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen2ForCausalLM (transformer denso) |
| Parametros totales | 14.770.033.664 (14,77B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 131.072 tokens (128K) |
| Tipos de cuantizacion | IQ4_NL, IQ4_XS (cuantizacion no lineal compacta con proteccion Q8_0 en tensores de salida/embedding); tambien existe un repo separado con Q8_0, Q6_K, Q5_K_M, Q4_K_M |
| Idiomas soportados | no disponible (base Qwen2; la model card no lista idiomas) |
| Licencia | MIT |
| Formato de pesos | GGUF (llama.cpp), compatible con Ollama, LM Studio, Jan y Open WebUI |

## Arquitectura y entrenamiento

El modelo base `DeepSeek-R1-Distill-Qwen-14B` es un transformer denso de la familia Qwen2 (`Qwen2ForCausalLM`) con 14,77B de parámetros y ventana de contexto nativa de 131.072 tokens. Se obtuvo destilando el modelo DeepSeek-R1 (MoE de 671B totales y 37B activos) sobre la arquitectura Qwen2, lo que traslada parte de las capacidades de razonamiento (cadena de pensamiento, matemáticas, código) a un peso mucho menor. La model card del repositorio cuantizado no detalla el volumen de tokens de entrenamiento ni la composicion exacta del dataset de destilado.

La parte específica de este repo es la cuantización: ggufvault genera ficheros GGUF con cuantizaciones IQ no lineales protegidas (los tensores críticos de salida y embedding se mantienen en Q8_0) mediante llama.cpp. La calibración usa el corpus `bartowski_v6`, descrito como un mix híbrido de chat, herramientas, código y chain-of-thought, compuesto por `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`. El perfil de cuantización es `sota_protect` con corpus de referencia `bartowski_v6`. La plantilla de chat es ChatML copiada del modelo base (2.090 caracteres, compatible con `--jinja`), y los valores de muestreo por defecto son `temperature=0.6` y `top_p=0.95`.

## Capacidades

- Generación de texto conversacional en formato multi-turno con plantilla ChatML.
- Razonamiento paso a paso (cadena de pensamiento) heredado de DeepSeek-R1; la plantilla es compatible con las etiquetas think.
- Resolución de problemas matemáticos (el modelo base reporta resultados en AIME 2024, MATH-500 y CNMO 2024).
- Generación y comprensión de código (LiveCodeBench, Codeforces, SWE Verified en el modelo base).
- Soporte de tool calling / function calling: el corpus de calibración incluye herramientas y la model card menciona compatibilidad con function/tool calling, aunque no se aporta documentación específica del formato.
- Razonamiento multi-paso y uso como agente: capacidad derivada del modelo base, sin pruebas específicas en la información disponible.
- Contexto largo de hasta 131.072 tokens.
- Compatibilidad con los principales runtimes locales (llama.cpp, Ollama, LM Studio, Jan, Open WebUI).

## Casos de uso

- Asistente matemático local: se puede desplegar en Ollama o llama.cpp y usar para resolver problemas de álgebra, cálculo y probabilidad paso a paso, aprovechando el razonamiento heredado de DeepSeek-R1 y el contexto de 128K para incluir enunciados largos o varios problemas en una misma sesión.
- Generación de código en entornos con restricciones de red: el modelo puede generar fragmentos de código y documentación en una estación de trabajo aislada, sin enviar datos a APIs externas, gracias a que los ficheros GGUF se ejecutan íntegramente en local.
- Análisis de documentos extensos: con 131.072 tokens de contexto se pueden procesar informes, contratos o transcripciones largas para resumen o preguntas de seguimiento, partiendo los documentos en bloques suficientemente grandes para mantener el contexto.
- Chat de soporte interno: el formato ChatML y la compatibilidad con Open WebUI permiten montar un asistente conversacional interno para consultas técnicas del equipo, sin coste de API.
- Prototipado y evaluación de pipelines de agentes: la compatibilidad con tool calling permite probar flujos de agente en local (con llamadas a herramientas) antes de llevarlos a producción con modelos más grandes.
- Educación y formación técnica: como tutor interactivo con modo de razonamiento para explicar conceptos de matemáticas y programación, aprovechando la ventana de contexto para mantener el hilo de una asignatura.
- Análisis de log y depuración: alimentar el modelo con logs y trazas de error y pedir diagnóstico razonado, gracias al soporte de contexto largo y al entrenamiento con instrucciones de código.
- Implantación en infraestructura propia: usar el perfil IQ4_NL o IQ4_XS para desplegar en una GPU de consumo (por determinar según cuantización) y servir peticiones internas durante un desarrollo o estudio.

## Benchmarks y rendimiento

El repositorio no incluye resultados de benchmarks medidos sobre los GGUF cuantizados. La model card copia las cifras del modelo base (pre-cuantización), de dos tablas distintas; se muestran a continuación solo las filas disponibles:

**Tabla 1 (comparativa de DeepSeek-R1 frente a otros modelos de frontera, modelo base sin cuantizar):**

| Categoría | Benchmark | DeepSeek R1 |
|---|---|---|
| Inglés | MMLU (Pass@1) | 90,8 |
| Inglés | MMLU-Redux (EM) | 92,9 |
| Inglés | MMLU-Pro (EM) | 84,0 |
| Inglés | DROP (3-shot F1) | 92,2 |
| Inglés | IF-Eval (Prompt Strict) | 83,3 |
| Inglés | GPQA-Diamond (Pass@1) | 71,5 |
| Inglés | SimpleQA (Correct) | 30,1 |
| Inglés | FRAMES (Acc.) | 82,5 |
| Inglés | AlpacaEval2.0 (LC-winrate) | 87,6 |
| Inglés | ArenaHard (GPT-4-1106) | 92,3 |
| Código | LiveCodeBench (Pass@1-COT) | 65,9 |
| Código | Codeforces (Percentile) | 96,3 |
| Código | SWE Verified (Resolved) | 49,2 |
| Código | Aider-Polyglot (Acc.) | 53,3 |
| Matemáticas | AIME 2024 (Pass@1) | 79,8 |
| Matemáticas | MATH-500 (Pass@1) | 97,3 |
| Matemáticas | CNMO 2024 (Pass@1) | 78,8 |
| Chino | CLUEWSC (EM) | 92,8 |
| Chino | C-Eval (EM) | 91,8 |
| Chino | C-SimpleQA (Correct) | 63,7 |

Nota: estas cifras corresponden a DeepSeek-R1 (MoE de 671B/37B), no al modelo destilado de 14,77B, por lo que no son representativas del rendimiento del modelo cuantizado de esta ficha.

**Tabla 2 (modelos destilados, incompleta en la información disponible):**

La información proporcionada solo incluye la cabecera de esta tabla (`Model | AIME 2024 pass@1 | AIME 2024 cons@64 | MATH-500 pass@1 | GPQA Diamond pass@1 | LiveCodeBench pass@1 | CodeForces rating`) y una fila parcial (`GPT-4o-0513`), sin valores completos para `DeepSeek-R1-Distill-Qwen-14B`. No se han publicado resultados de benchmarks medidos sobre los GGUF cuantizados en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible un dato explícito en la información proporcionada. Como referencia orientativa basada en el número de parámetros (14,77B) y una cuantización de cerca de 4,5-5 bits (IQ4_NL/IQ4_XS): aproximadamente 8-10 GB para los pesos en GPU, más el KV cache para el contexto. El tamaño total del repo es de 18,2 GB, pero hasta donde se sabe el repo contiene los ficheros IQ4_NL e IQ4_XS; no se detalla el desglose de tamaños en la información disponible.
- GPU recomendadas: no se indican en la información disponible. Para un modelo de 14,77B en cuantización ~4-5 bits encajan GPUs con 16-24 GB (por ejemplo RTX 4090, RTX 3090 o A5000), pero esta es una inferencia no confirmada por la fuente.
- Cabe en GPU de consumo: previsiblemente sí, en tarjetas con 16 GB o más según cuantización y longitud de contexto; no se aporta confirmación en la información disponible.
- Opciones de despliegue: llama.cpp (runtime de referencia usado para la cuantización), Ollama, LM Studio, Jan y Open WebUI. Soporte de `--jinja` para la plantilla de chat.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| DeepSeek-R1-Distill-Qwen-14B (este repo, i1-GGUF) | 14,77B | 131.072 | MIT | Cuantizaciones IQ4_NL e IQ4_XS, imatrix `bartowski_v6`, runtime llama.cpp |
| ggufvault/DeepSeek-R1-Distill-Qwen-14B-GGUF (repo hermano) | 14,77B | 131.072 | MIT | Cuantizaciones K-Quants estaticas: Q8_0, Q6_K, Q5_K_M, Q4_K_M |
| deepseek-ai/DeepSeek-R1-Distill-Qwen-14B (base) | 14,77B | 131.072 | MIT | Pesos originales en formato transformers/Hugging Face |
| DeepSeek-R1 (MoE de frontera) | 671B totales / 37B activos | no disponible | MIT | Modelo teacher; cifras de benchmarks en la model card |
| GPT-4o-0513 | no disponible | no disponible | propietaria | Aparece citado en las tablas de benchmarks de la model card |

No se dispone en la información proporcionada de comparativas con otros modelos de 14B (por ejemplo de Qwen o Llama) para los GGUF cuantizados.

## Limitaciones y advertencias

- No es una cuantización oficial de DeepSeek: la producción es de ggufvault, tercero independiente, y las cuantizaciones IQ4 pueden degradar ligeramente las capacidades de razonamiento respecto al modelo en precisión completa o 8 bits.
- Los benchmarks mostrados en la model card corresponden a DeepSeek-R1 (MoE de 671B), no al modelo destilado de 14,77B; no deberían usarse para estimar el rendimiento real de esta cuantización.
- Riesgo de alucinación: inherente a los modelos destilados y a las cuantizaciones de 4 bits; conviene verificar salidas en usos críticos.
- Sesgos conocidos: no disponibles en la información proporcionada; como modelo basado en Qwen2 es probable que herede sesgos del corpus original (texto mayoritariamente inglés y chino), pero no está documentado.
- Idiomas soportados: no se indican de forma explícita; el modelo base está orientado a inglés y chino, y el rendimiento en castellano no está evaluado en la información disponible.
- Licencia MIT: permisiva para uso comercial, pero al ser un modelo cuantizado por tercero conviene agregar el aviso de atribución correspondiente y comprobar la licencia del modelo base (también MIT).
- Advertencia de contexto: aunque la ventana nominal es de 131.072 tokens, los destilados Qwen2 de esta familia suelen degradar el rendimiento con contextos muy largos; no se aportan pruebas de longitud efectiva en la información disponible.
- Tamaño del repo (18,2 GB) con varios ficheros de cuantización: hay que descargar solo el fichero deseado, no el repo completo, para no consumir disco innecesariamente.

## Enlaces

- Hugging Face (este repo): https://huggingface.co/ggufvault/DeepSeek-R1-Distill-Qwen-14B-i1-GGUF
- Organización ggufvault: https://huggingface.co/ggufvault
- Repo hermano con K-Quants: https://huggingface.co/ggufvault/DeepSeek-R1-Distill-Qwen-14B-GGUF
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-R1-Distill-Qwen-14B
- llama.cpp: https://github.com/ggml-org/llama.cpp
- DeepSeek (logo/badge de la model card): https://github.com/deepseek-ai/DeepSeek-V2/blob/main/figures/logo.svg
- Recursos de marca de ggufvault: https://huggingface.co/datasets/ggufvault/brand-assets/resolve/main/ggufvault_logo.png
