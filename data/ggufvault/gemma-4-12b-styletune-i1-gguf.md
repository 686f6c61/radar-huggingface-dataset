# ggufvault/Gemma-4-12B-StyleTune-i1-GGUF

## Resumen

Gemma-4-12B-StyleTune-i1-GGUF es la version cuantizada en formato GGUF de Gryphe/Gemma-4-12B-StyleTune, un ajuste fino de estilo orientado a conversacion, roleplay y escritura creativa derivado de google/gemma-4-12B-it. La publica el usuario ggufvault y emplea cuantizacion iMatrix (variantes IQ4_NL e IQ4_XS) generada con llama.cpp, incluyendo el proyector multimodal (mmproj) necesario para el procesamiento de imagenes. El modelo base cuenta con 12,97 mil millones de parametros y una arquitectura Gemma4UnifiedForConditionalGeneration, preparada para entrada de texto e imagen.

El repositorio resuelve el problema de ejecutar localmente un modelo multimodal de 12,97B con un nivel bajo de cuantizacion manteniendo la calidad mediante calibracion ponderada con iMatrix. Con un repositorio de 16,3 GB repartido en multiples archivos GGUF, el modelo esta pensado para entornos como Ollama, llama.cpp, LM Studio, Jan y Open WebUI, lo que facilita el despliegue sin infraestructura GPU de gran tamano. La licencia apache-2.0 y la compatibilidad con endpoints lo hacen adecuado para prototipos y experimentacion, aunque el soporte multilingue se limita al ingles segun los metadatos del Hub.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Gemma4UnifiedForConditionalGeneration (gemma4_unified), multimodal texto-imagen |
| Parametros totales | 12,97B (12.913.983.536 segun metadatos del Hub) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible en el repositorio; el reporte comparativo del modelo base evalua necesidad múltiple equilibrada a 128k |
| Tipos de cuantizacion | GGUF iMatrix: IQ4_NL e IQ4_XS (K-quants estaticos Q8_0, Q6_K, Q5_K_M, Q4_K_M en repositorio aparte) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF, con proyector multimodal mmproj incluido |
| Plantilla de chat | Gemma 4 Turn Format (Jinja2, 17.466 caracteres) |
| Calibracion | imatrix.dat con corpus bartowski_v6 (chat, herramientas, codigo, razonamiento) |
| Sampler por defecto | temperature=1.0, top_p=0.95, top_k=64 |

## Arquitectura y entrenamiento

El modelo subyacente emplea la arquitectura Gemma4UnifiedForConditionalGeneration, una variante unificada de la familia Gemma 4 que agrupa componentes de texto y vision bajo un mismo modelo condicional de generacion. El repositorio no describe en detalle la estructura interna (atencion, capas o mecanismos especiales mas alla de la denominacion unified), por lo que no se dispone de datos precisos sobre la composicion de capas, mecanismos de atencion o si incorpora decodificacion especulativa. El modelo base google/gemma-4-12B-it esta orientado a capacidades conversacionales e instructivas, con soporte multimodal (texto e imagen) y de audio segun los parametros citados en los benchmarks del autor.

El proceso de cuantizacion se realizo con llama.cpp y matrices de importancia (imatrix) ponderadas, empleando el corpus de calibracion bartowski_v6. Este corpus combina Bartowski calibration_datav5.txt, teknium/OpenHermes-2.5, openai/gsm8k e iamtarun/python_code_instructions_18k_alpaca, con una mezcla estratificada de conversacion multiturno, llamadas a funciones, matematicas en cadena de pensamiento y fragmentos de codigo. No se describe si el ajuste de estilo (StyleTune) incluyo etapas de RLHF o DPO; el nombre sugiere un ajuste fino supervisado orientado a estilo, pero el repositorio no lo detalla.

## Capacidades

- Generacion de texto y conversacion instructiva multiturno con plantilla de turnos Gemma 4.
- Comprension de imagen y texto (pipeline image-text-to-text), incluyendo tareas de documento, matematicas visuales y QA multimodal.
- Razonamiento matematico y encadenamiento de pensamiento (el autor indica etiquetas think en el modelo base).
- Generacion de codigo y resolucion de problemas programaticos.
- Llamadas a herramientas y funciones (soporte de tool calling evidenciado por el formato de plantilla de parametros y el corpus de calibracion).
- Agentes y razonamiento multipaso (evaluado en Tau2 en el modelo base).
- Ajuste de estilo para escritura creativa y roleplay.
- Procesamiento de audio segun los benchmarks del modelo base (CoVoST, FLEURS), aunque el repositorio no documenta la integracion de audio en los archivos GGUF.
- Capacidad de contexto largo evaluada en el modelo base (MCR v2 a 128k).

## Casos de uso

- Escritura creativa y roleplay local: el ajuste de estilo de StyleTune y la temperatura por defecto (1.0, top_p 0.95) se orientan a narrativa y personajes; puede ejecutarse en escritorio con llama.cpp u Ollama sin depender de un servicio en la nube.
- Asistente multimodal en escritorio: al incluir mmproj, permite describir imagenes, extraer texto de capturas o responder preguntas sobre documentos en aplicaciones como LM Studio y Jan.
- Automatizacion de atencion al cliente en ingles: la plantilla de herramientas y el soporte de llamadas a funciones facilitan integrar acciones como consulta de pedidos o reservas en flujos de agentes.
- Generacion asistida de codigo en entornos locales: la calibracion incluye codigo y el modelo base obtiene resultados competentes en LiveCodeBench v6; puede usarse en IDEs conectados a Ollama para autocompletado y explicacion de fragmentos.
- Procesamiento de documentos escaneados: las puntuaciones de OmniDocBench 1.5 del modelo base permiten extraccion y edicion de contenido de documentos, util en digitalizacion y revision.
- Prototipado de agentes con multiples herramientas: el formato de plantilla soporta parametros de funciones, por lo que se pueden definir acciones estructuradas y evaluar flujos en cadena con llama.cpp.
- Investigacion sobre cuantizacion iMatrix: el repositorio incluye imatrix.dat y calibracion detallada, lo que permite reproducir y comparar el efecto de IQ4_NL e IQ4_XS frente a K-quants estaticos.

## Benchmarks y rendimiento

Los datos siguientes corresponden al modelo base google/gemma-4-12B-it citados por el autor antes de cuantizar; no se han publicado mediciones especificas de las variantes GGUF de este repositorio.

| Benchmark | Gemma 4 12B Unified | Gemma 4 26B A4B | Gemma 3 27B (sin think) |
|---|---|---|---|
| MMLU Pro | 77,2% | 82,6% | 67,6% |
| AIME 2026 sin herramientas | 77,5% | 88,3% | 20,8% |
| LiveCodeBench v6 | 72,0% | 77,1% | 29,1% |
| Codeforces ELO | 1659 | 1718 | 110 |
| GPQA Diamond | 78,8% | 82,3% | 42,4% |
| Tau2 (media de 3) | 69,0% | 68,2% | 16,2% |
| HLE sin herramientas | 5,2% | 8,7% | no disponible |
| BigBench Extra Hard | 53,0% | 64,8% | 19,3% |
| MMMLU | 83,4% | 86,3% | 70,7% |
| MMMU Pro | 69,1% | 73,8% | 49,7% |
| OmniDocBench 1.5 (distancia de edicion, menor es mejor) | 0,164 | 0,149 | 0,365 |
| MATH-Vision | 79,7% | 82,4% | 46,0% |
| MedXPertQA MM | 48,7% | 58,1% | no disponible |
| CoVoST | 38,5* | - | - |
| FLEURS (menor es mejor) | 0,069* | - | - |
| MRCR v2 8 needle 128k | 43,4% | 44,1% | 13,5% |

*Los valores de audio del modelo 12B Unified estan marcados con asterisco en el reporte original, sin detalle adicional.

## Requisitos de hardware

- VRAM estimada: con cuantizacion IQ4_XS, aproximadamente 7 GB adicionales al proyector multimodal; con IQ4_NL, ligeramente superior. El tamano total del repositorio (16,3 GB) incluye todas las variantes, no una sola.
- GPU recomendadas: RTX 4090 (24 GB) o RTX 3090 para ejecucion comoda con contexto largo; A6000 o A100/H100 para mayor concurrencia. Una RTX 4070 Ti (12 GB) o RTX 4080 (16 GB) permite ejecutar los archivos IQ4 con contexto moderado.
- Compatibilidad con GPU de consumo: si, cabe en tarjetas de 8 a 12 GB con preservar margen para el proyector multimodal y el contexto.
- Despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI; el repositorio esta etiquetado como endpoints_compatible, y las K-quants estaticas estan en ggufvault/Gemma-4-12B-StyleTune-GGUF.
- Latencia y throughput: no disponible; no se han publicado mediciones para estas cuantizaciones concretas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Multimodal | Disponibilidad |
|---|---|---|---|---|---|
| Gemma-4-12B-StyleTune i1-GGUF (este) | 12,97B | no disponible en repo; evaluado hasta 128k | apache-2.0 | Texto + imagen (mmproj) | GGUF iMatrix (IQ4_NL, IQ4_XS) |
| Gryphe/Gemma-4-12B-StyleTune (base) | ~12,9B | no disponible | apache-2.0 | Texto + imagen | Pesos originales en HF |
| ggufvault/Gemma-4-12B-StyleTune-GGUF | ~12,9B | no disponible | apache-2.0 | Texto + imagen | K-quants estaticos (Q8_0 a Q4_K_M) |
| google/gemma-4-12B-it | ~12,9B | evaluado hasta 128k | no disponible en este repo | Texto + imagen + audio | Pesos originales en HF |

Comparado con el repositorio de K-quants estaticas del mismo autor, esta variante prioriza un equilibrio de calidad por bit mediante calibracion iMatrix, mientras que las K-quants ofrecen un comportamiento mas predecible y universal. Frente al modelo base sin cuantizar, la cuantizacion introduce cierta degradacion no medida en este repositorio.

## Limitaciones y advertencias

- Solo soporta ingles oficialmente; el uso en castellano u otros idiomas no esta garantizado y puede degradar el rendimiento.
- Riesgo de alucinacion inherente a modelos de 12,97B, especialmente en tareas HLE (5,2% en el modelo base) y preguntas abiertas sin herramientas.
- La cuantizacion IQ4_NL/IQ4_XS introduce perdida de calidad frente al modelo base; no hay mediciones publicadas de su impacto en roleplay o vision.
- Los benchmarks mostrados son del modelo base previo al ajuste StyleTune y a la cuantizacion, por lo que no representan necesariamente el rendimiento final del archivo descargado.
- El soporte de audio que aparece en los benchmarks del modelo base no esta documentado en los archivos GGUF incluidos.
- La plantilla de chat es extensa (17.466 caracteres) y requiere --jinja en llama.cpp; un uso incorrecto del formato de turnos puede degradar las respuestas.
- El repositorio se creo y actualizo el 30 de diciembre de 2026 y no registra descargas ni likes, por lo que no existe validacion de la comunidad.
- La licencia apache-2.0 aplica al repositorio declarado, pero debe verificarse la licencia del modelo base google/gemma-4-12B-it antes de uso comercial en produccion.
- El ajuste de estilo para roleplay y escritura creativa puede producir contenido creativo no apropiado para entornos productivos sin filtrado adicional.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ggufvault/Gemma-4-12B-StyleTune-i1-GGUF
- Repositorio de K-quants estaticas: https://huggingface.co/ggufvault/Gemma-4-12B-StyleTune-GGUF
- Modelo base: https://huggingface.co/Gryphe/Gemma-4-12B-StyleTune
- Modelo original de Google: https://huggingface.co/google/gemma-4-12B-it
- Perfil del cuantizador: https://huggingface.co/ggufvault
- Calibracion imatrix: https://huggingface.co/ggufvault/Gemma-4-12B-StyleTune-i1-GGUF/resolve/main/imatrix.dat
- llama.cpp: https://github.com/ggml-org/llama.cpp
