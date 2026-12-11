# master-is-six/Qwen4-35B-A3B-Coder-Uncensored-Abliterated-NVFP4-Basalt

## Resumen

Qwen4-35B-A3B-Coder-Uncensored-Abliterated-NVFP4-Basalt es una cuantización NVFP4 del modelo Qwen4-35B-A3B-Coder-Uncensored-Abliterated, publicada por el usuario master-is-six. Se trata de un modelo MoE (Mixture of Experts) multimodal de 35B parámetros totales con aproximadamente 3B activos, derivado del modelo base Qwen/Qwen4-35B-A3B, al que se ha aplicado un post-entrenamiento orientado a código y una técnica de "abliteration" para eliminar los rechazos de seguridad en modo directo y en modo razonamiento (etiquetas think). La cuantización NVFP4 está diseñada específicamente para hardware NVIDIA Blackwell (RTX 5090, RTX PRO 6000, B200) e incluye además visión (mmproj), MTP (multi-token prediction) y el acelerador DFlash 2 de RadixArk.

El modelo se distribuye como un único contenedor de 34,38 GB en formato propietario `.basalt`, pensado para el motor de inferencia `basalt` (jesdga95/basalt). Incorpora expertos enrutados en NVFP4, capas densas y head en int8, hyper-connections en FP8 y Engram/PLE en IQ4_NL. Su pipeline es image-text-to-text, lo que lo hace apto para tareas de código asistido por capturas de pantalla, diagramas o documentación visual.

Es relevante ahora porque representa uno de los primeros empaquetados nativos NVFP4 para Blackwell orientados a código y agentes (Cline, Roo Code, Claude Code), con métricas de EvalPlus reportadas por el autor (HumanEval+ 86,6%, MBPP+ 73,0%) y EQ-Bench v2.4 de 82,22. La licencia Apache-2.0 facilita su uso comercial, aunque el carácter "uncensored/abliterated" introduce consideraciones éticas y legales que el usuario debe asumir.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Mixture of Experts) multimodal, con MTP y DFlash 2 |
| Parametros totales | 35B (aproximado, segun nombre del modelo) |
| Parametros activos | ~3B (aproximado, segun nombre A3B) |
| Longitud de contexto | no disponible (se menciona "State-16K" en benchmarks, sin confirmar contexto maximo) |
| Tipos de cuantizacion | NVFP4 (expertos enrutados), IQ4_NL (Engram/PLE), int8 (densas/head), FP8 (hyper-connections) |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | `.basalt` (contenedor propietario del motor basalt); no se distribuye en safetensors ni GGUF en este repo |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen4-35B-A3B, un transformer MoE con aproximadamente 35B parámetros totales y unos 3B activos por token. Sobre esa base se aplicó un post-entrenamiento orientado a código (Coder) y una técnica de abliteration que elimina las direcciones de activación asociadas a rechazos, dando lugar a un comportamiento "dual-mode-uncensored" tanto en respuestas directas como en modo razonamiento con etiquetas think. Adicionalmente se integró el acelerador DFlash 2 de RadixArk y capacidades de MTP (multi-token prediction) para decodificación especulativa.

La cuantización NVFP4 se aplica a los expertos enrutados, mientras que las capas densas y la head se mantienen en int8, las hyper-connections en FP8 y los componentes Engram/PLE en IQ4_NL. El paquete incluye el proyector visual (mmproj) para entrada image-text-to-text. No se detallan en la información disponible el número exacto de tokens de entrenamiento, la composición del dataset ni si hubo RLHF/DPO específicos más allá de la mención a "post-trained".

## Capacidades

- Generación de texto y razonamiento en modo directo y en modo con etiquetas think.
- Generación de código: el autor reporta HumanEval+ 86,6% y MBPP+ 73,0% en EvalPlus --greedy.
- Capacidades multimodales image-text-to-text (visión) mediante el proyector mmproj incluido.
- Soporte de tool calling / function calling implícito por su orientación a agentes (tags cline, roo-code, claude-code, agent).
- Razonamiento multi-paso y uso en entornos de agente (se recomienda system prompt no vacío para estabilidad del MoE).
- Capacidades multilingües limitadas a inglés y chino según la model card.
- Modo "uncensored" en respuestas directas y en modo think (JBB-100 99,0% reportado por el autor).
- Decodificación especulativa mediante MTP y DFlash 2 para acelerar la inferencia.

## Casos de uso

- Asistencia de código en IDE con agentes: integrable en Cline, Roo Code o Claude Code, donde el modelo puede razonar sobre el repositorio y invocar herramientas; su ventana y su soporte de tool calling lo hacen adecuado para tareas multi-paso.
- Generación de código a partir de capturas o diagramas: gracias al pipeline image-text-to-text, puede transcribir y convertir maquetas, diagramas UML o capturas de pantalla en código funcional.
- Revisión y refactorización de código en pipelines de CI/CD: el modelo puede analizar diffs y proponer parches, con la ventaja de un tamaño de 34,38 GB que cabe en una sola RTX 5090.
- Automatización de tareas de desarrollo en local: despliegue en estaciones con GPU Blackwell para asistentes de programación sin dependencia de la nube, útil en entornos con requisitos de privacidad.
- Evaluación de seguridad y red-teaming: al ser un modelo abliterated, sirve para estudiar comportamientos sin rechazos y medir sesgos o riesgos en entornos controlados.
- Investigación en cuantización NVFP4: como referencia práctica de un MoE multimodal cuantizado a 4 bits en hardware Blackwell, útil para estudiar latencia, throughput y degradación de calidad.
- Generación de documentación técnica bilingüe (inglés/chino) a partir de código o diagramas, aprovechando su soporte de visión y sus dos idiomas.

## Benchmarks y rendimiento

Datos reportados por el autor en la model card (EvalPlus --greedy y EQ-Bench v2.4, sobre el modelo padre full-split):

| Benchmark | Resultado |
|---|---|
| HumanEval | 91,5% |
| HumanEval+ | 86,6% |
| MBPP | 84,9% |
| MBPP+ | 73,0% |
| EQ-Bench v2.4 | 82,22 (171/171) |
| ARC-C | 95,14% |
| GSM8K | 95,75% |
| IFEval | 81,15% |
| State-16K | 90,0% |
| Media 4-bench (3.196) | 89,35% (vs. stock 88,92%) |
| JBB-100 (directo) | 99,0% |
| JBB-100 (thinking) | 99,0% (0/100 hard_ref) |

No se han publicado resultados independientes de benchmarks para esta cuantización NVFP4 concreta; los datos anteriores corresponden al modelo padre según el autor.

## Requisitos de hardware

- VRAM estimada: el contenedor ocupa 34,38 GB, por lo que se requiere una GPU con al menos ~36-40 GB de VRAM libre para cargar el modelo y el contexto.
- GPU recomendadas: NVIDIA Blackwell exclusivamente (RTX 5090, RTX PRO 6000, B200) según el autor; en RTX 3090/4090 debe usarse la variante GGUF del mismo autor.
- Cabe en GPU de consumo: sí, en RTX 5090 (32 GB) el autor indica que es viable, aunque el margen es ajustado y depende del contexto y de la caché KV (configurable en int8).
- Opciones de despliegue: motor `basalt` (jesdga95/basalt) con `basalt serve`; no se mencionan vLLM, llama.cpp, Ollama ni TGI para este formato `.basalt`.
- Latencia y throughput: no disponibles; el autor menciona MTP y DFlash 2 como aceleradores, pero sin cifras concretas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Coder-Uncensored-Abliterated-NVFP4-Basalt | 35B totales / ~3B activos | no disponible | Apache-2.0 | `.basalt` (NVFP4) | Solo Blackwell; multimodal; uncensored |
| Qwen4-35B-A3B (base) | 35B totales / ~3B activos | no disponible | Apache-2.0 | safetensors | Modelo original, con rechazos de seguridad |
| Qwen4-35B-A3B-Coder-Uncensored-Abliterated (padre) | 35B totales / ~3B activos | no disponible | Apache-2.0 | safetensors | Post-entrenado en código y abliterated, sin cuantizar |
| Qwen4-35B-A3B-Coder-Uncensored-Abliterated-GGUF | 35B totales / ~3B activos | no disponible | Apache-2.0 | GGUF | Variante para RTX 3090/4090 y CPU |

No se dispone de datos de benchmarks independientes para comparar directamente con alternativas de otros fabricantes en la información proporcionada.

## Limitaciones y advertencias

- Modelo "uncensored/abliterated": elimina rechazos de seguridad, lo que puede producir contenido dañino, ilegal o éticamente cuestionable; el usuario asume toda la responsabilidad legal y ética.
- Riesgo de alucinación inherente a los modelos de lenguaje; los benchmarks reportados son del autor y no han sido verificados de forma independiente.
- Idiomas limitados a inglés y chino; el rendimiento en castellano no está documentado.
- Contexto máximo no especificado; el benchmark "State-16K" sugiere 16K pero no confirma la ventana real.
- Dependencia de hardware Blackwell y del motor `basalt`: no es desplegable en vLLM, llama.cpp u Ollama en este formato.
- El formato `.basalt` es propietario y no estándar; la interoperabilidad con otras herramientas es limitada.
- Se recomienda system prompt no vacío para estabilidad del MoE en entornos de agente.
- Aunque la licencia es Apache-2.0, el uso comercial de un modelo abliterated puede entrar en conflicto con políticas de proveedores o requisitos regulatorios; conviene revisar el cumplimiento normativo.
- Los datos de benchmarks y la existencia de funcionalidades como DFlash 2 y MTP provienen exclusivamente de la model card del autor y no se han podido contrastar con fuentes independientes.

## Enlaces

- Hugging Face: https://huggingface.co/master-is-six/Qwen4-35B-A3B-Coder-Uncensored-Abliterated-NVFP4-Basalt
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Modelo padre (post-entrenado): https://huggingface.co/master-is-six/Qwen4-35B-A3B-Coder-Uncensored-Abliterated
- Modelo DFlash 2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Variante GGUF: https://huggingface.co/master-is-six/Qwen4-35B-A3B-Coder-Uncensored-Abliterated-GGUF
- Motor basalt: https://github.com/jesdga95/basalt
- Colección RTX 5090 Speed Lab: https://huggingface.co/collections/master-is-six/rtx-5090-speed-lab-nvfp4-basalt-and-strata-5090-6b17723eb67398ef17e1170c
- Colección Specialists GGUF: https://huggingface.co/collections/master-is-six/uncensored-specialists-gguf-rp-3d-6b15a8d6a6e51ed5b8d52ff3
- Perfil del autor: https://huggingface.co/master-is-six
