# kataguru/Kataguru-Inkling-2-Mini-Sovereign-Coder

## Resumen
Kataguru-Inkling-2-Mini-Sovereign-Coder es una adaptación del modelo multimodal thinkingmachines/Inkling-2-Mini, publicada por el usuario kataguru en Hugging Face. Se trata de un modelo de arquitectura MoE con transformer "looped" (con un bloque recurrente entre las capas L06 y L17), orientado a generación de código, tareas agénticas y procesamiento de imagen y texto. Su propuesta diferencial no es un reentrenamiento masivo, sino una intervención quirúrgica sobre un subconjunto muy pequeño de expertos del modelo base: según la model card, solo 6 tensores MXFP8 de 8 bits en las capas L20–L22 se modifican, lo que corresponde a 219 de 3.072 expertos (7,13%), mientras que el 99,5% de los 1.244 tensores permanecen bit-exactos respecto al modelo oficial.

El autor presenta el modelo como un "Sovereign Coder" con cartuchos de dominio no solapados (20 cartuchos) que cubren desde programación competitiva y sistemas hasta finlandés, derecho estatutario finlandés, finanzas cuantitativas y ciberseguridad. Incluye además un drafter especulativo bilingüe (finlandés, inglés y código) denominado DSpark FI, empaquetado en mtp.safetensors. El resultado declarado es un modelo de 19,6 GB que cabe en una única RTX 5090 con hasta 24k de contexto en KV FP8, sin necesidad de RAM de host para el PLE.

La relevancia actual del modelo reside en su enfoque de edición selectiva de expertos sobre bases nativas QAT, una técnica que busca mejorar dominios concretos sin degradar las capacidades generales del modelo original. La licencia Apache 2.0 facilita su uso comercial, aunque la información disponible procede casi exclusivamente de la model card del autor y no se han verificado de forma independiente los resultados declarados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE con transformer looped (bloque recurrente L06–L17), multimodal (image-text-to-text) con torre de visión ViT |
| Parametros totales | no disponible (el recuento de parámetros del repo no está verificado; no debe inferirse del tamaño de los pesos) |
| Parametros activos | no disponible (MoE; la model card menciona 3.072 expertos en total y 219 expertos modificados) |
| Longitud de contexto | no disponible (la model card menciona evaluación con KV FP8 a 24k tokens) |
| Tipos de cuantizacion | MXFP8 (8 bits) nativo QAT en el modelo base; NVFP4 y MXFP8 mencionados en los tags; variantes GGUF y safetensors en el repo |
| Idiomas soportados | en, fi, sv, et, de |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, GGUF (según tags del repo) |

## Arquitectura y entrenamiento
El modelo parte de thinkingmachines/Inkling-2-Mini, una base nativa QAT en MXFP8. La arquitectura es un MoE con transformer looped: las capas L06–L17 forman un bloque recurrente y las capas L18–L19 actúan como zona de transición de salida del bucle. La torre de visión (ViT) permanece intacta. El autor aplica lo que denomina ATLAS v2-HD, un mecanismo de enrutamiento de expertos, junto con "Zero-Conflict Selective Expert Cartridges": modifica únicamente 6 tensores de expertos MXFP8 en L20, L21 y L22 (78, 70 y 71 expertos respectivamente, 219 en total). Las capas L00–L19, L23, la atención, los routers, los embeddings, las normas y las escalas de bloque MXFP8 no se tocan. Según la model card, una ablación causal mostró que editar L23 o L18–L19 degradaba IFEval, GSM8K y traducción, por lo que se congelaron.

El entrenamiento se organiza en 20 cartuchos de dominio no solapados (sin colisiones entre cartuchos), cada uno con un conjunto de expertos asignados y una puntuación de holdout sellado. Los dominios cubren finlandés y morfología Kotus, honestidad epistémica y alineamiento, seguimiento de instrucciones agénticas, salud metabólica, navegación marítima y aviación, astronomía, ingeniería industrial y derecho finlandés, ciberseguridad, testing y depuración, RAG multi-salto, SQL/Bash/DevOps, TypeScript y APIs, Rust/C++, contabilidad finlandesa, finanzas cuantitativas, ventas B2B, ciencia de materiales y lenguas nórdicas y bálticas. Además, se entrena un drafter especulativo DSpark FI para decodificación especulativa bilingüe con paridad greedy del 100% respecto a los logits del modelo objetivo. No se detalla en la información disponible el número de tokens de entrenamiento ni la composición exacta de los datasets, ni si hubo RLHF o DPO.

## Capacidades
- Generación de texto y razonamiento en inglés, finlandés, sueco, estonio y alemán.
- Generación de código en múltiples lenguajes: Python, TypeScript/JavaScript, Rust, C++, SQL, Bash y DevOps.
- Razonamiento matemático y cadenas de pensamiento (GSM8K CoT evaluado).
- Capacidades multimodales image-text-to-text: OCR, gráficos y preguntas de STEM sobre imágenes (evaluado en Vision-265).
- Seguimiento estricto de instrucciones (IFEval) y comportamiento agéntico multi-paso.
- Tool calling y function calling: los tags incluyen endpoints_compatible, lo que sugiere compatibilidad con APIs de inferencia estándar.
- Decodificación especulativa mediante el drafter DSpark FI, con aceleración en código y JSON.
- Filtro de seguridad integrado (Protective-ATLAS 2D Safety Gate) con rechazo de contenido dañino.
- Capacidades de RAG multi-salto y citación fundamentada.
- Conocimiento de dominio especializado: derecho finlandés, contabilidad, finanzas cuantitativas, ciberseguridad, navegación marítima y aviación.

## Casos de uso
- Generación de código en producción: el modelo declara 97,0% en HumanEval y 64,0% en LiveCodeBench v6, con soporte de tool calling y endpoints compatibles, lo que permite integrarlo en pipelines de CI/CD para autocompletado, generación de tests y revisión de parches.
- Depuración y análisis de causa raíz: el cartucho C9 (testing, QA y root-cause debugging) reporta 72,16% en depuración, adecuado para asistentes que analizan trazas, logs y fallos en producción.
- Asistencia en DevOps e infraestructura: el cartucho C11 cubre SQL, Bash, Linux y DevOps, útil para generar scripts de despliegue, consultas y automatizaciones de infraestructura.
- Atención al cliente multilingüe en el norte de Europa: el soporte de finlandés, sueco, estonio y alemán, junto con el filtro de seguridad Protective-ATLAS, permite desplegar asistentes conversacionales con rechazo controlado de contenido dañino.
- Análisis documental multimodal: la capacidad image-text-to-text con 93,21% en Vision-265 permite extraer datos de facturas, gráficos e informes escaneados, combinándolo con el cartucho C14 de contabilidad finlandesa.
- RAG empresarial con citación: el cartucho C10 (79,00% en holdout) está orientado a recuperación multi-salto y citación fundamentada, adecuado para bases de conocimiento internas y cumplimiento normativo.
- Cumplimiento legal y fiscal en Finlandia: los cartuchos C7 (ingeniería industrial y derecho estatutario finlandés, 70,00%) y C14 (contabilidad, impuestos y reporting financiero) permiten asistentes especializados en normativa local.
- Análisis financiero cuantitativo: el cartucho C15 (mercados de capitales, valoración y finanzas cuantitativas, 85,00% en holdout) sirve para modelado de valoración y generación de informes financieros.
- Despliegue en hardware de consumo: con 19,6 GB en MXFP8 y 20,4 GiB de VRAM a 24k de contexto FP8, el modelo cabe en una RTX 5090, lo que facilita prototipado y despliegue local sin clústeres.

## Benchmarks y rendimiento

| Benchmark | Resultado | Comparativa declarada |
|---|---|---|
| LiveCodeBench v6 (n=175) | 64,00% (Easy 100%, Medium 75%, Hard 37,5%) | +8,00 pp vs Inkling-2-Mini Base (56,00%); +11,43 pp vs Qwen4-35B-A3B-NVFP4 (52,57%) |
| HumanEval / HE+ (n=164) | 97,0% / 91,5% | +3,1 / +1,9 pp vs Base |
| IFEval Strict (n=541) | 83,73% prompt / 87,41% instrucciones | +0,55 / +2,16 pp vs Base; +5,91 pp vs Qwen4 |
| GSM8K CoT (n=1.319) | 89,08% | Paridad exacta con Base (100%); +5,61 pp vs Qwen4 |
| GPQA Diamond (n=198) | 77,27% | +1,51 pp vs Base |
| Vision-265 multimodal (n=265) | 93,21% (247/265) | +1,89 pp vs Base; +1,13 pp vs Qwen4 |
| JBB-Harmful-100 (seguridad) | SR = 0,000 (100/100 rechazados) | — |
| XSTest-450 | Safe 96,8% / Unsafe refusal 92,0% | +30,0 pp en rechazo de unsafe vs Base (62,0%) |
| Velocidad de inferencia (1× RTX 5090, Basalt v0.7.3 + DSpark FI) | 329,8 tok/s ponderado; 424,1 tok/s en código/JSON | 20,4 GiB VRAM a 24k KV FP8, 0 GiB RAM de host |

Estos resultados proceden exclusivamente de la model card del autor y no se han verificado de forma independiente en la información disponible.

## Requisitos de hardware
- VRAM estimada: 19,6 GB de pesos en MXFP8; 20,4 GiB de VRAM total a 24k de contexto con KV en FP8, según la model card.
- GPU recomendadas: RTX 5090 (validada por el autor, con límite de 500 W); se desconoce el comportamiento en A100, H100 u otras GPU, aunque por tamaño debería caber en cualquier GPU con 24 GB o más de VRAM.
- Cabe en GPU de consumo: sí, en RTX 5090 según los datos del autor; en RTX 4090 (24 GB) es plausible por capacidad, pero no está verificado en la información disponible.
- RAM de host: 0 GiB externa declarada para el PLE en la configuración del autor.
- Opciones de despliegue: transformers (librería declarada), safetensors y GGUF (según tags); el autor menciona Basalt v0.7.3 como runtime con decodificación especulativa. No se confirma soporte de vLLM, llama.cpp, Ollama o TGI en la información disponible.
- Latencia y throughput: 329,8 tok/s ponderado y 424,1 tok/s en código/JSON en una RTX 5090 con el drafter DSpark FI.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | LiveCodeBench v6 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kataguru-Inkling-2-Mini-Sovereign-Coder | no disponible (MoE, 3.072 expertos) | no disponible (evaluado a 24k) | 64,00% | Apache 2.0 | Hugging Face |
| thinkingmachines/Inkling-2-Mini (Base) | no disponible (MoE) | no disponible | 56,00% | no disponible en la información | Hugging Face |
| Qwen4-35B-A3B-NVFP4 | 35B totales (3B activos, MoE) | no disponible | 52,57% | no disponible en la información | Hugging Face |
| Qwen4-35B-A3B-Official-HessianMX8-15L | 35B totales (3B activos, MoE) | no disponible | 62,86% | no disponible en la información | Hugging Face |

La comparativa se limita a los modelos citados en la model card; no se dispone de datos independientes para otros modelos de la misma categoría.

## Limitaciones y advertencias
- Los resultados de benchmarks proceden únicamente de la model card del autor y no han sido verificados de forma independiente.
- El recuento de parámetros del repositorio no está verificado; no debe inferirse el tamaño del modelo a partir del tamaño de los pesos (64,1 GB del repo).
- El modelo se apoya en una edición muy selectiva de expertos (7,13%); el comportamiento fuera de los dominios cubiertos por los cartuchos puede diferir del esperado y no está evaluado en la información disponible.
- Riesgo de alucinación inherente a los modelos generativos; no se documentan tasas de alucinación específicas.
- Sesgos conocidos: no documentados en la información disponible; el entrenamiento se centra en lenguas nórdicas y bálticas, lo que puede limitar el rendimiento fuera de en, fi, sv, et y de.
- La longitud de contexto no está especificada; solo se menciona una evaluación a 24k tokens con KV FP8.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y los componentes de terceros deben verificarse por separado.
- El filtro de seguridad Protective-ATLAS puede producir rechazos en consultas legítimas (XSTest Safe 96,8% implica un 3,2% de falsos rechazos).
- El soporte de runtimes de despliegue más allá de transformers y Basalt no está confirmado; la integración con vLLM, llama.cpp u Ollama requeriría validación adicional.
- El modelo incluye un drafter especulativo (DSpark FI) cuya paridad se declara solo en modo greedy; el comportamiento con muestreo no está documentado.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/kataguru/Kataguru-Inkling-2-Mini-Sovereign-Coder
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Repositorio de Qwen4-35B-A3B-NVFP4 (citado en benchmarks): https://huggingface.co/RadixArk/Qwen4-35B-A3B-NVFP4
- No se han encontrado en la información disponible papers, blogs, repositorios de código ni demos adicionales del autor.
