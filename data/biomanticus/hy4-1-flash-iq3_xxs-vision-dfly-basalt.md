# Biomanticus/Hy4.1-flash-IQ3_XXS-Vision-DFly-Basalt

## Resumen

Hy4.1-flash-IQ3_XXS-Vision-DFly-Basalt es una conversión cuantizada del modelo multimodal Hy4.1-flash de Tencent, publicada por Biomanticus en formato Basalt. Se genera a partir del checkpoint BF16 original y del GGUF IQ3_XXS de Xylolabs, e incorpora el proyector de visión en BF16 y el drafter DFly2.1 para decodificación especulativa. Está pensada para ejecutar el modelo en entornos con memoria limitada sin renunciar a las capacidades de imagen y texto.

El modelo subyacente es un MoE multimodal de Tencent orientado a razonamiento y tareas de conocimiento general, con soporte de etiquetas think para modos de pensamiento. La ficha se dirige a desarrolladores que necesitan evaluar el modelo para despliegue local en inglés y chino, con especial atención a la calidad de la cuantización IQ3_XXS (KL de 0.0437 frente a BF16) y a los requisitos de memoria de un archivo de 132.1 GB.

La relevancia actual reside en que permite ejecutar un modelo MoE de gran tamaño en GPUs de gama profesional (H100, RTX PRO 6000) mediante cuantización agresiva y decodificación especulativa, con pérdida medible de calidad documentada en las tablas de KL y top-1 del autor del GGUF.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (image-text-to-text) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible en la ficha del cuantizado (el modelo base soporta contextos extensos; en el GGUF se documentan 128K y 256K según cuantización) |
| Tipos de cuantizacion | IQ3_XXS (este archivo); familia IQ2_M, IQ3_S, IQ3_XXS, IQ4_XS, Q3_K_M, Q4_K_S, Q4_K_M, Q5_K_M, Q6_K, Q8_0 en el GGUF original |
| Idiomas soportados | en, zh |
| Licencia | tencent-hy-license (Tencent Hy License 1.0) |
| Formato de pesos | Basalt (.basalt); GGUF como fuente intermedia; proyector de visión en BF16 |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE multimodal de Tencent, con proyector de visión y capacidad de razonamiento mediante etiquetas think. La conversión Basalt mantiene el proyector de visión en BF16 (`mmproj-Hy4.1-flash-BF16.gguf`), convierte el módulo Engram desde BF16 e incorpora un drafter DFly2.1 para decodificación especulativa, lo que reduce la latencia en generación autoregresiva sin modificar los pesos principales.

La cuantización IQ3_XXS se aplica sobre el checkpoint BF16 según la metodología de Xylolabs. Según la tabla de precisión publicada, IQ3_XXS (100.5 GB) presenta una divergencia KL de 0.0437 en respuestas propias, 0.0730 en WikiText-2 y 0.0701 en held-out, con un top-1 del 95.6 % frente a BF16. El archivo de Basalt ocupa 132.1 GB en el repositorio, incluyendo el drafter y componentes adicionales. No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento con modo de pensamiento controlable mediante etiquetas think (desactivable con `reasoning_effort: no_think` en llama.cpp).
- Procesamiento de imagen y texto (image-text-to-text) con proyector de visión en BF16.
- Razonamiento multi-paso y tareas de conocimiento general orientadas a trabajo de conocimiento cotidiano.
- Desarrollo frontend y asistencia de código, según las mejoras destacadas del modelo base.
- Uso de ordenador (computer use) como capacidad listada en el modelo original.
- Soporte multilingüe limitado a inglés y chino.
- Compatibilidad con decodificación especulativa mediante drafter DFly2.1.
- Integración con plantillas de chat Jinja y API compatible con OpenAI a través de llama-server.

## Casos de uso

- Asistencia de código en local: el modelo puede integrarse en un servidor llama.cpp con plantilla Jinja y utilizarse como backend de un agente de codificación, aprovechando el modo de razonamiento y la decodificación especulativa para reducir latencia en sesiones largas.
- Análisis de capturas y documentación técnica: al aceptar image-text-to-text, permite describir diagramas, interfaces o capturas de error y combinar esa información con el contexto textual de una incidencia.
- Razonamiento documental en inglés y chino: adecuado para entornos bilingües donde se requiera resumir, clasificar o responder preguntas sobre documentos en esos dos idiomas.
- Automatización de tareas de conocimiento: generación de borradores, extracción estructurada y revisión de contenido en flujos internos donde no se puede enviar información a la nube.
- Prototipado de agentes con uso de ordenador: la capacidad de computer use del modelo base permite construir demostraciones de agentes que interpretan pantallas y ejecutan acciones guiadas.
- Evaluación de cuantizaciones: el paquete Basalt con drafter DFly2.1 sirve para comparar latencia y calidad frente a otras cuantizaciones del mismo modelo antes de decidir un despliegue en producción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la información disponible. La única métrica publicada corresponde a la fidelidad de la cuantización frente a BF16:

| Cuantizacion | Tamano (GB) | KL respuestas propias | KL WikiText-2 | KL held-out | Top-1 |
|---|---:|---:|---:|---:|---:|
| Q8_0 | 201.5 | 0.0048 | 0.0098 | 0.0189 | 98.6% |
| Q6_K | 165.5 | 0.0057 | 0.0114 | 0.0194 | 98.4% |
| Q5_K_M | 149.0 | 0.0066 | 0.0140 | 0.0208 | 98.3% |
| Q4_K_M | 133.5 | 0.0095 | 0.0171 | 0.0258 | 98.0% |
| IQ4_XS | 122.6 | 0.0164 | 0.0298 | 0.0340 | 97.3% |
| IQ3_S | 107.9 | 0.0268 | 0.0460 | 0.0473 | 96.7% |
| IQ3_XXS | 100.5 | 0.0437 | 0.0730 | 0.0701 | 95.6% |
| IQ2_M | 91.9 | 0.1084 | 0.1554 | 0.1379 | 93.6% |

En velocidad, el GGUF IQ3_XXS rinde 27.1 tokens/s en prompts cortos y 20.7 tokens/s en sesiones de código con contextos de 20K a 75K sobre una RTX 3090 con 64 GB de RAM.

## Requisitos de hardware

- VRAM estimada: el archivo Basalt ocupa 132.1 GB; la cuantización IQ3_XXS del GGUF mide 100.5 GB, por lo que se requiere una GPU de al menos 80-96 GB o varias GPUs para el conjunto completo con caché KV.
- GPUs recomendadas: H100 de 80 GB con IQ3_S (107.9 GB) y contexto de 128K; RTX PRO 6000 de 96 GB con IQ4_XS (122.6 GB) y 128K; H200 de 141 GB con Q6_K (165.5 GB) y 256K; B200 de 180 GB o superior con Q8_0 (201.5 GB) y 256K.
- Consumer GPU: no cabe en GPUs de consumo como la RTX 4090; la RTX 3090 solo soporta el GGUF IQ3_XXS con 64 GB de RAM del sistema y contextos moderados.
- Opciones de despliegue: Basalt v0.12.0 para el archivo .basalt; llama.cpp (b13681 o posterior) para el GGUF con `llama-server`, plantilla Jinja y proyector `mmproj-Hy4.1-flash-Q8_0.gguf` (714 MB) o BF16 (1.04 GB).
- Ajustes de rendimiento: `-np 1` eleva una petición individual de 57 a 77 tokens/s en H200 con IQ2_M; `-fitt 4096` reserva 4 GiB libres por GPU; en Intel AMX sin GPU se recomienda `--no-repack`.
- Latencia y throughput: 27.1 tokens/s en prompts cortos y 20.7 tokens/s en sesiones de código de 20K a 75K con IQ3_XXS en RTX 3090 y 64 GB de RAM.

## Comparativa con modelos similares

| Modelo | Tamano | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hy4.1-flash IQ3_XXS Basalt (este) | 132.1 GB (repo) | No disponible en ficha; 128K-256K en GGUF según cuantización | KL 0.0437, top-1 95.6% frente a BF16 | Tencent Hy License 1.0 | Hugging Face (Biomanticus) |
| Hy4.1-flash GGUF Q4_K_M (Xylolabs) | 133.5 GB | 128K en configuraciones documentadas | KL 0.0095, top-1 98.0% | Tencent Hy License 1.0 | Hugging Face (Xylolabs) |
| Hy4.1-flash GGUF IQ3_S (Xylolabs) | 107.9 GB | 128K en H100 | KL 0.0268, top-1 96.7% | Tencent Hy License 1.0 | Hugging Face (Xylolabs) |
| Modelos comparables de otros autores | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa interna muestra que Q4_K_M ofrece mejor fidelidad (KL 0.0095) con un tamaño similar al archivo Basalt, mientras que IQ3_XXS reduce peso a costa de un KL notablemente mayor; IQ3_S se sitúa en un punto intermedio de calidad y memoria.

## Limitaciones y advertencias

- La cuantización IQ3_XXS introduce degradación medible: KL de 0.0437 en respuestas propias y top-1 del 95.6 %, lo que puede afectar a tareas sensibles a precisión.
- Riesgo de alucinación inherente a modelos de lenguaje de gran tamaño, no mitigado por la cuantización.
- Idiomas limitados a inglés y chino; no se garantiza calidad en castellano ni en otros idiomas.
- Licencia Tencent Hy License 1.0 con condiciones específicas de uso comercial que deben revisarse en el archivo LICENSE y NOTICE antes de producción.
- El formato Basalt requiere el motor Basalt v0.12.0; el uso en llama.cpp exige el GGUF original con llama.cpp b13681 o posterior.
- El repositorio incluye componentes adicionales (proyector, Engram, drafter) que incrementan el tamaño respecto al GGUF solo.
- Los archivos Q5_K_M, Q4_K_M, IQ4_XS, Q3_K_M, IQ3_XXS e IQ2_M fueron reemplazados los días 25 y 26 de diciembre de 2026; conviene descargar de nuevo si se disponía de copias anteriores.
- No hay benchmarks de tareas publicados para el modelo base en la información disponible, lo que limita la comparación directa con alternativas.

## Enlaces

- Hugging Face del cuantizado: https://huggingface.co/Biomanticus/Hy4.1-flash-IQ3_XXS-Vision-DFly-Basalt
- Modelo base: https://huggingface.co/tencent/Hy4.1-flash
- GGUF de Xylolabs: https://huggingface.co/Xylolabs/Hy4.1-flash-GGUF
- Otros formatos de Xylolabs: https://huggingface.co/Xylolabs/models?search=Hy4.1-flash
- Guía de ejecución en llama.cpp: https://modelzoo.xylolabs.com/m/hy4.1-flash-gguf/
- Web oficial: https://hy.tencent.ai/research/hy4-flash
- GitHub: https://github.com/Tencent-Hunyuan/Hy4.1-flash
- ModelScope: https://modelscope.cn/models/Tencent-Hunyuan/Hy4.1-flash
- AtomGit: https://ai.gitcode.com/tencent_hunyuan/Hy4.1-flash
- README en chino: https://huggingface.co/tencent/Hy4.1-flash/blob/main/README_CN.md
- Repositorio de llama.cpp: https://github.com/ggml-org/llama.cpp
