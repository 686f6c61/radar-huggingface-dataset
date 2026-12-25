# ggufvault/Nanbeige4.3-3B-Chiseled-i1-GGUF

## Resumen

Nanbeige4.3-3B-Chiseled-i1-GGUF es un repositorio de cuantizaciones GGUF del modelo WarCollarIndustries/Nanbeige4.3-3B-Chiseled, una variante ajustada del Nanbeige4.3-3B con foco en razonamiento eficiente, uso agéntico y generación de código. Lo publica el usuario ggufvault, que aplica cuantización con tablas de importancia (imatrix) para reducir el tamaño de pesos manteniendo la calidad en modelos que se ejecutan en local. La arquitectura declarada es NanbeigeForCausalLM, con 4.169.800.704 parámetros totales según los metadatos del Hub y una ventana de contexto máxima de 524.288 tokens. Los idiomas declarados son inglés y chino.

El interés de esta ficha está en que combina una ventana de contexto muy grande (512K) con un tamaño de 4,2B parámetros y cuantizaciones agresivas (IQ4_NL, IQ4_XS, IQ3_M), lo que permite desplegar un modelo de razonamiento largo en GPU de consumo y en portátiles. El repositorio incluye además los ajustes de decodificación recomendados por el autor (temperature=0,6, top_p=0,95, top_k=20) y una plantilla de chat ChatML compatible con modos de razonamiento de tipo Qwen. Su licencia es Apache-2.0, lo que facilita el uso comercial sujeto a las condiciones habituales de dicha licencia.

Es relevante ahora porque el modelo base "Chiseled" reporta mejoras medibles frente a Nanbeige4.3-3B en precisión y, sobre todo, en eficiencia de tokens (menos tokens por respuesta correcta), y esta edición i1-GGUF permite probar esas mejoras en un equipo local con llama.cpp, Ollama o LM Studio sin necesidad de infraestructura cloud.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | NanbeigeForCausalLM (transformer causal, decoder-only) |
| Parametros totales | 4.169.800.704 (4,17B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 524.288 tokens |
| Tipos de cuantizacion | IQ4_NL, IQ4_XS, IQ3_M (imatrix / i1-GGUF) |
| Idiomas soportados | Inglés (en), chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (para llama.cpp; también tags de transformers) |

Otros datos relevantes: el repositorio ocupa 8,3 GB e incluye las variantes cuantizadas; la plantilla de chat es ChatML (preparada para etiquetas think, 8.000 caracteres, compatible con `--jinja`); la cuantización protege tensores de salida y de embeddings con Q8_0 y usa el perfil `sota_protect` con el corpus de referencia `bartowski_v6`.

## Arquitectura y entrenamiento

La arquitectura es un transformer causal estándar del tipo NanbeigeForCausalLM, con 4,17B parámetros y una ventana de contexto de 524.288 tokens, lo que la sitúa en el rango de contexto extremo para su tamaño. No se dispone de información sobre el número de capas, dimensiones de atención ni detalles de la attention linear o alternativas de atención en la información proporcionada.

Sobre el entrenamiento no se publican en la información disponible el número de tokens, la composición del dataset ni si hubo RLHF o DPO. Lo que sí se describe es el proceso de cuantización: el corpus de calibración `bartowski_v6` combina `calibration_datav5.txt` de Bartowski, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`, es decir, una mezcla estratificada de conversación multi-turno, llamadas a herramientas, cadena de pensamiento orientada a matemáticas y fragmentos de código. En el modelo base Chiseled se reportan mejoras de eficiencia (menos tokens por respuesta correcta, -33,4% en tokens por respuesta correcta y +50,2% de respuestas correctas por token) frente a Nanbeige4.3-3B, lo que sugiere un ajuste orientado a reducir la verbosidad sin perder precisión.

## Capacidades

- Generación de texto y conversación multi-turno en inglés y chino.
- Razonamiento de cadena de pensamiento (etiquetas think) y razonamiento matemático, con resultados destacados en AIME (90% en el modelo base Chiseled).
- Generación de código, con resultados en HumanEval del 92,7% en el modelo base pre-cuantización.
- Llamadas a herramientas y function calling, según la plantilla ChatML y los tags del repositorio.
- Uso agéntico y razonamiento multi-paso: los benchmarks del modelo base incluyen "Multi-Turn Hard ML Repos" y "Terminal-Bench ML", donde mejora de 31,8% a 59,1% y de 88,9% a 94,4% respectivamente.
- Seguimiento de instrucciones (IFEval) con 84% de precisión en el modelo base Chiseled.
- Ventana de contexto de 524.288 tokens para documentos largos, repositorios de código o conversaciones extensas.
- No se declaran capacidades de visión ni audio.

## Casos de uso

- Asistente de código en local: el modelo puede generar y revisar código con HumanEval superior al 90% en el modelo base y se integra en flujos de llama.cpp o Ollama para autocompletado y revisión, con la ventaja de ejecutarse en una GPU de consumo.
- Agentes multi-paso sobre repositorios: la combinación de 512K de contexto y mejoras en "Multi-Turn Hard ML Repos" (59,1% frente a 31,8%) lo hace adecuado para tareas de modificación de código en varios pasos con contexto de repositorio extenso.
- Razonamiento matemático asistido: con AIME al 90% en el modelo base, puede usarse como tutor o resolutor de problemas matemáticos en modo de cadena de pensamiento, con control de la verbosidad mediante la configuración de decodificación recomendada.
- Atención al cliente y chat conversacional: la plantilla ChatML y el contexto largo permiten gestionar conversaciones multi-turno con historial extenso y documentos adjuntos en inglés y chino, en despliegues on-premise.
- Análisis de documentos largos: la ventana de 524.288 tokens permite introducir libros, informes o expedientes completos y hacer preguntas sobre ellos sin chunking agresivo, si bien la calidad en el extremo del contexto no está documentada.
- Evaluación de calidad en experimentación: como cuantización de referencia i1-GGUF con corpus de calibración documentado, es útil para comparar IQ3_M, IQ4_XS e IQ4_NL frente a K-quants estándar en tareas de código y matemáticas.
- Despliegue en portátiles y estaciones sin GPU dedicada: las variantes IQ3_M y IQ4_XS permiten ejecutar el modelo con llama.cpp o Ollama en CPU/GPU híbrida, útil para pruebas, prototipado y entornos sin nube.

## Benchmarks y rendimiento

Las cifras publicadas corresponden al modelo base pre-cuantización (FP16) frente a Nanbeige4.3-3B. No hay resultados de las cuantizaciones IQ en la información disponible.

| Benchmark | Nanbeige4.3-3B | Chiseled FP16 | Delta |
|---|---:|---:|---:|
| 5-Suite Combined (2.691 ítems) | 82,65% | 85,28% | +2,63 pp |
| HumanEval (164) | 91,5% | 92,7% | +1,2 pp |
| ARC-Challenge (319) | 94,4% | 95,9% | +1,5 pp |
| MMLU-Pro (200) | 67,0% | 70,0% | +3,0 pp |
| BBH (200) | 84,5% | 87,5% | +3,0 pp |
| IFEval (200) | 75,0% | 84,0% | +9,0 pp |
| TruthfulQA (200) | 77,0% | 76,5% | -0,5 pp |
| AIME (60) | 85,0% | 90,0% | +5,0 pp |
| GPQA Diamond 16K (198) | 71,72% | 73,23% | +1,5 pp |
| Multi-Turn Hard ML Repos (22) | 31,8% | 59,1% | +27,3 pp |
| Terminal-Bench ML (18) | 88,9% | 94,4% | +5,5 pp |

Mejoras de eficiencia del modelo base Chiseled: fallos por límite de tokens reducidos en un 51,5%; tokens de finalización medios reducidos en un 31,3%; tokens por respuesta correcta reducidos en un 33,4% (equivalente a +50,2% de respuestas correctas por token). No se han publicado en la información disponible resultados de las cuantizaciones IQ3_M, IQ4_XS e IQ4_NL, ni comparativas con modelos de terceros.

## Requisitos de hardware

- VRAM estimada en FP16: en torno a 8,3 GB de pesos para 4,17B parámetros.
- Cuantizaciones IQ4_NL / IQ4_XS: aproximadamente 2,5-3 GB de pesos, más margen para KV cache según el contexto elegido. Con 512K de contexto, el KV cache puede crecer mucho; en práctica conviene limitar el contexto o usar cuantización de KV cache.
- Cuantización IQ3_M: aproximadamente 2 GB de pesos.
- GPU recomendadas: cualquier GPU con 8 GB o más (RTX 3060 12GB, RTX 4070, RTX 4090) puede ejecutar las variantes IQ con comodidad; para el contexto máximo de 512K se recomienda A100 80GB o H100 80GB en configuraciones con KV cache en memoria.
- Cabe en GPU de consumo: sí, en RTX 3060 12GB, 4060 Ti 16GB, 4070, 4080 y 4090 para las cuantizaciones IQ; también en placas Apple Silicon con memoria unificada de 16 GB o más.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan y Open WebUI según la model card; el tag incluye `endpoints_compatible`. No está confirmado soporte en vLLM o TGI para GGUF, por lo que debe verificarse.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento reportado | Licencia | Disponibilidad |
|---|---:|---:|---|---|---|
| Nanbeige4.3-3B-Chiseled (base, este repo) | 4,17B | 524.288 | 85,28% (5-Suite) | Apache-2.0 | GGUF vía ggufvault |
| Nanbeige4.3-3B (base original) | no disponible | no disponible | 82,65% (5-Suite) | no disponible | Hugging Face |
| ggufvault/Nanbeige4.3-3B-Chiseled-GGUF (K-quants) | 4,17B | 524.288 | no disponible | Apache-2.0 | GGUF Q8_0 a Q4_K_M |
| Otros modelos 4B de código/matemáticas | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa del propio autor se limita al modelo base Nanbeige4.3-3B frente a la variante Chiseled; no hay datos de terceros (Qwen, Llama, Gemma) en la información disponible.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos en la información disponible.
- Riesgo de alucinación: como cualquier modelo de 4,2B, presenta riesgo de alucinación, especialmente en contexto muy largo y en tareas de dominio especializado; TruthfulQA muestra un ligero descenso (-0,5 puntos) en el modelo base Chiseled.
- Limitaciones de idioma: solo inglés y chino declarados; el rendimiento en castellano no está evaluado y probablemente sea inferior.
- Cuantizaciones agresivas: IQ3_M e IQ4_XS reducen la precisión respecto a FP16; no hay benchmarks publicados de las variantes IQ, por lo que conviene validar en la tarea concreta antes de producción.
- Contexto máximo: el modelo declara 524.288 tokens, pero el rendimiento en el extremo del contexto no está documentado y el KV cache puede volverse inviable en hardware de consumo.
- Licencia Apache-2.0: permite uso comercial, pero debe cumplirse con las obligaciones de atribución y aviso de la licencia; verificar también la licencia del modelo base en Hugging Face.
- Entrenamiento y datos: no se publica composición del dataset ni número de tokens, lo que dificulta evaluar riesgos de fugas o de sesgos derivados de los datos.
- Plantilla de chat: depende de ChatML con etiquetas think; usar plantillas incorrectas puede degradar la calidad de las respuestas.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/Nanbeige4.3-3B-Chiseled-i1-GGUF
- Modelo base (Chiseled): https://huggingface.co/WarCollarIndustries/Nanbeige4.3-3B-Chiseled
- Modelo original Nanbeige4.3-3B: https://huggingface.co/Nanbeige/Nanbeige4.3-3B
- Cuantizaciones K-quants estándar: https://huggingface.co/ggufvault/Nanbeige4.3-3B-Chiseled-GGUF
- Perfil ggufvault: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
