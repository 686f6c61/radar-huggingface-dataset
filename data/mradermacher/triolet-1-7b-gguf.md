# mradermacher/Triolet-1.7B-GGUF

## Resumen

Triolet-1.7B es un modelo de lenguaje de 1.728.801.600 parámetros (aproximadamente 1,7B) desarrollado por LISNlab y distribuido en formato GGUF por el cuantizador mradermacher. Se trata de un modelo entrenado con cuantización ternaria (1,58 bits) mediante quantization-aware training, destilación y transformadas de Hadamard, lo que lo orienta a inferencia en dispositivo, edge computing y ejecución en navegador mediante WebAssembly y WebGPU. Su arquitectura se etiqueta como "lfm3" y "liquid", lo que sugiere una base de Liquid Foundation Model, con soporte de razonamiento explícito.

El modelo está especializado en razonamiento, código y matemáticas, con foco declarado en los idiomas francés e inglés. Su relevancia actual radica en que demuestra que un modelo de 1,7B con pesos ternarios puede caber en menos de 1 GB en disco (0,6-0,7 GB en GGUF) y ejecutarse offline en entornos con recursos muy limitados, una línea de trabajo en auge para asistentes locales y aplicaciones web sin servidor.

Esta ficha describe la versión GGUF cuantizada por mradermacher, que ofrece dos variantes de empaquetado ternario (TQ1_0 y TQ2_0) sobre el modelo base LISNlab/Triolet-1.7B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de tipo Liquid Foundation Model (tag "lfm3", "liquid"); detalles internos no disponibles |
| Parametros totales | 1.728.801.600 (aproximadamente 1,7B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | TQ1_0 (0,6 GB), TQ2_0 (0,7 GB); cuantizacion ternaria 1,58-bit |
| Idiomas soportados | fr, en |
| Licencia | lfm1.0 (etiquetada como "other" en el Hub) |
| Formato de pesos | GGUF (repo de 1,1 GB); modelo base en safetensors vía transformers |

## Arquitectura y entrenamiento

El modelo se etiqueta como "lfm3" y "liquid", lo que apunta a una arquitectura Liquid Foundation Model, aunque la model card no detalla el diseño interno (número de capas, atención, etc.). La innovación principal declarada es el entrenamiento con pesos ternarios (1,58 bits) mediante quantization-aware training, complementado con destilación y transformadas de Hadamard para reducir el error de cuantización. El resultado son pesos que ocupan aproximadamente 0,6-0,7 GB en GGUF, aptos para ejecución en dispositivo, edge y navegador (WASM/WebGPU).

El entrenamiento combina un conjunto amplio de datasets de razonamiento, código, matemáticas e instrucciones: OpenScienceReasoning-2, OpenCodeInstruct, OpenMathInstruct-2, Magicoder (Evol-Instruct-110K y OSS-Instruct-75K), NuminaMath-CoT, Hendrycks MATH, TACO, CodeContests, SynLogic, Nemotron-RL (instruction following y ReasoningGym), smoltalk y smoltalk2, orca-math-word-problems-200k, IF_multi_constraints_upto5, tulu-3-sft-personas, french_instruct, PleIAs/SYNTH, Luth-2 (SFT y RL), billsum, eur-lex-sum y ropes, entre otros. Se observan etapas de SFT y RL (datasets de post-entrenamiento con RL), aunque no se especifican hiperparámetros, número de tokens ni método exacto de alineación.

## Capacidades

- Generación de texto y razonamiento explícito (etiquetas think mencionadas en los tags de razonamiento).
- Generación y comprensión de código, con entrenamiento en datasets de programación (Magicoder, TACO, CodeContests).
- Resolución de problemas matemáticos, con entrenamiento en NuminaMath-CoT, Hendrycks MATH y orca-math.
- Seguimiento de instrucciones multi-restricción (IF_multi_constraints_upto5, tulu-3-sft-personas).
- Capacidades multilingües limitadas a francés e inglés.
- Ejecución offline en dispositivo, edge, navegador (WASM/WebGPU) y mediante MLX, gracias a los pesos ternarios de bajo bit.
- Soporte conversacional (tag "conversational").
- Tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de visión o audio: no disponibles.
- Soporte de agentes y multi-step reasoning: no confirmado explícitamente; el entrenamiento en ReasoningGym y razonamiento sugiere cierta capacidad, pero no se documenta.

## Casos de uso

- Asistente local offline en portátiles modestos: el modelo cabe en menos de 1 GB en GGUF (TQ1_0 o TQ2_0) y puede ejecutarse con llama.cpp sin GPU dedicada, ofreciendo respuestas de razonamiento y código sin conexión.
- Inferencia en navegador vía WebAssembly/WebGPU: los tags "in-browser", "wasm" y "webgpu" indican que el modelo está pensado para demos web sin backend, útil para asistentes embebidos en páginas o herramientas educativas.
- Aplicaciones edge en dispositivos con poca memoria: al ocupar 0,6-0,7 GB, es adecuado para Raspberry Pi, móviles o dispositivos IoT con presupuesto de RAM reducido.
- Generación de código asistida en entornos aislados: su entrenamiento en Magicoder, TACO y CodeContests permite autocompletar y explicar código en estaciones de trabajo sin acceso a la nube.
- Tutoría de matemáticas en francés o inglés: el entrenamiento en NuminaMath-CoT y Hendrycks MATH lo hace apto para resolver y explicar problemas paso a paso en esos dos idiomas.
- Prototipado rápido de pipelines de razonamiento: su tamaño reducido permite iterar en local con transformers o llama.cpp antes de escalar a modelos mayores.
- Resumen de documentos legales o administrativos en francés: los datasets billsum y eur-lex-sum sugieren cierta especialización en resumen de textos legales, aunque no se documenta rendimiento específico.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,6-0,7 GB en GGUF ternario (TQ1_0/TQ2_0); el modelo base en safetensors requeriría más memoria (no especificada, pero del orden de 3-4 GB en fp16 para 1,7B parámetros).
- GPU recomendadas: no se especifican; por tamaño, cualquier GPU consumer moderna (RTX 3060 o superior) es sobrada. También es viable en CPU.
- Cabe en GPU consumer: sí, en cualquier GPU con al menos 1-2 GB de VRAM; incluso en iGPU y CPU.
- Opciones de despliegue: llama.cpp (formato GGUF), Ollama, transformers (modelo base), MLX (tag "mlx"), y entornos WASM/WebGPU para navegador. vLLM y TGI no se mencionan.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Triolet-1.7B (este) | 1,7B | no disponible | Ternaria 1,58-bit (TQ1_0/TQ2_0) | lfm1.0 | GGUF en HF |
| BitNet b1.58 (referencia) | ~1,3B-3,9B | no disponible | Ternaria 1,58-bit | MIT (según variante) | Repos de investigación |
| Llama 3.2 1B | 1,24B | 128K | fp16, GGUF Q4/Q8 | Llama 3.2 Community | HF, Ollama |
| Qwen2.5 1.5B | 1,54B | 32K | fp16, GGUF | Apache 2.0 | HF, Ollama |

Nota: los datos de BitNet b1.58, Llama 3.2 1B y Qwen2.5 1.5B provienen de conocimiento general y no de la información proporcionada; se incluyen como referencia orientativa. No hay benchmarks publicados de Triolet-1.7B para comparar rendimiento.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; el entrenamiento con datasets diversos (smoltalk, tulu-3, Nemotron) puede heredar sesgos de esas fuentes.
- Riesgo de alucinación: presente como en cualquier modelo de 1,7B; el tamaño reducido limita la fiabilidad en tareas de conocimiento factual.
- Limitaciones de contexto e idioma: solo francés e inglés; la longitud de contexto no está documentada, lo que dificulta planificar usos con ventanas largas.
- Restricciones de licencia: licencia lfm1.0 (etiquetada como "other"); es necesario revisar el archivo LICENSE del repositorio base antes de uso comercial.
- Caveats para producción: el empaquetado ternario TQ1_0/TQ2_0 puede degradar la calidad frente a cuantizaciones de mayor precisión; no hay benchmarks que cuantifiquen esa pérdida. El modelo es una cuantización de terceros (mradermacher), no la versión oficial de LISNlab.
- No se documenta soporte de tool calling ni de agentes, lo que limita su uso en pipelines que requieran function calling.
- Al ser un modelo de 1,7B, su capacidad de razonamiento multi-paso y de código complejo es limitada en comparación con modelos de mayor tamaño.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Triolet-1.7B-GGUF
- Modelo base: https://huggingface.co/LISNlab/Triolet-1.7B
- Página de descargas del cuantizador: https://hf.tst.eu/model#Triolet-1.7B-GGUF
- Solicitudes de cuantización: https://huggingface.co/mradermacher/model_requests
- Guía de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Gráfica comparativa de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
