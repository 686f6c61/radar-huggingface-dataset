# isolatedstudios/KLM-1.6-V6

## Resumen

KLM-1.6-V6 es un modelo de lenguaje de tipo Mixture-of-Experts (MoE) desarrollado por xisolatedev (isolatedstudios) como fine-tune y ampliación de MinimaLabs/KLM-1.6-Chat. Cuenta con 255,48 millones de parámetros totales y 99 millones activos, con una arquitectura de 4 expertos de ancho completo y enrutado sigmoideo mediante MLP (denominado Path A). Su rasgo diferencial es que el autor proporciona un motor de inferencia propio escrito en C11 puro, con soporte para CPU y CUDA, que integra memoria persistente con SQLite FTS5, ejecución de JavaScript mediante QuickJS, búsqueda web con Exa y servidor MCP (Context7).

El modelo está orientado a entornos de edge computing y despliegue local con recursos muy limitados: el propio autor cita un peso de 167 MB en cuantización Q4 y una velocidad de 127,1 tokens por segundo sobre CPU. La ventana de contexto alcanza los 65.536 tokens mediante escalado YaRN con factor 32 sobre una longitud original de 2.048 tokens, acompañada de una caché KV cuantizada en Q8_0.

Su relevancia actual reside en la combinación de un MoE muy pequeño con contexto largo y capacidades de agente (tool calling, búsqueda web, ejecución de comandos y consultas a bases de datos) ejecutables en hardware doméstico sin GPU. No obstante, el modelo muestra debilidades notables en los benchmarks declarados para razonamiento puro y matemáticas, lo que lo sitúa como una herramienta experimental orientada a agentes con herramientas externas más que como un asistente generalista.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE (Mixture-of-Experts), 4 expertos de ancho completo, enrutado sigmoideo MLP (Path A), transformer con RoPE escalado mediante YaRN |
| Parámetros totales | 255.481.516 |
| Parámetros activos | 99 millones (según la model card) |
| Longitud de contexto | 65.536 tokens (YaRN factor 32, longitud original 2.048) |
| Tipos de cuantización | Q4 (167,0 MB citados), Q8_0 para caché KV; formato GGUF disponible |
| Idiomas soportados | Inglés (en) |
| Licencia | CC-BY-SA-4.0 (con obligaciones de atribución a MinimaLabs/KLM-1.6-Chat, Apache-2.0) |
| Formato de pesos | GGUF, safetensors (segun metadatos del Hub) |

## Arquitectura y entrenamiento

KLM-1.6-V6 emplea una arquitectura MoE con cuatro expertos de ancho completo y un enrutador basado en MLP con activación sigmoidea (denominado Path A en la documentation del autor). El contexto nativo se amplía de 32K a 65.536 tokens usando escalado YaRN con factor 32.0 y una longitud original de 2.048 tokens. La caché KV se cuantiza en Q8_0 con un grupo simétrico de 32 elementos y operaciones fusionadas AVX2+F16C, lo que según el autor introducide un delta de perplejidad de -0,037% respecto a F16 y permite un pico de RSS de 330,55 MB con el contexto completamente lleno.

El entrenamiento y post-entrenamiento se apoyan en un conjunto extenso de datasets publicados, entre los que figuran CodeIO-PyEdu-Reasoning, OpenCodeReasoning y su versión 2, Llama-Nemotron-Post-Training-Dataset, SWE-Zero-openhands-trajectories, When2Call, opc-sft-stage2, linux-command-dataset, NL2SH-ALFA, terminal-command-execution-sft, Toucan-1.5M, xlam-function-calling-60k, xlam-irrelevance-7.5k, GroundInstruct, WikiProfile, smol-smoltalk, OpenFrontier-10K, hermes_reasoning_tool_use y un dataset de razonamiento con herramientas de AmanPriyanshu. El autor no detalla el volumen total de tokens de entrenamiento, la composición exacta por tarea ni si se aplicó RLHF o DPO. Sí se menciona la existencia de un modo de razonamiento con etiquetas think propias del formato de algunos de los datasets de tool reasoning empleados.

## Capacidades

- Generación de texto conversacional en inglés con ventana de 65.536 tokens.
- Uso de herramientas (tool calling / function calling), con ejemplos de entrenamiento procedentes de xlam y When2Call.
- Ejecución de agentes multi-paso con razonamiento encadenado y etiquetas think.
- Búsqueda web integrada mediante Exa y servidor MCP para la documentación de Context7.
- Ejecución de código JavaScript mediante QuickJS embebido en el motor C11.
- Memoria persistente basada en SQLite FTS5 para recuperación de información a lo largo de sesiones.
- Ejecución y generación de comandos de shell para Linux (datasets linux-command-dataset, NL2SH-ALFA, terminal-command-execution-sft).
- Razonamiento de código y soporte para resolución de tareas de ingeniería de software (datasets SWE-Zero, OpenCodeReasoning).
- Capacidades de QA con contexto fundamentado (Grounded QA).

## Casos de uso

- Asistente local sin GPU para desarrollo personal: el modelo cabe en 167 MB en Q4 y se ejecuta sobre CPU a 127 tokens/s según el autor, por lo que se puede desplegar en portátiles o Raspberry Pi para tareas de chat y consulta documental sin depender de la nube.
- Agente de consulta documental con memoria SQLite FTS5: aprovechando la integración nativa del motor con FTS5, se pueden indexar manuales, notas o documentación técnica y responder preguntas con recuperación léxica, útil en sistemas de knowledge base offline.
- Automatización de tareas de shell en Linux: el entrenamiento específico con datasets de comandos y NL2SH permite generar comandos de consola o scripts cortos a partir de instrucciones en inglés, apto para prototipos de asistentes de administración de sistemas.
- Agente con búsqueda web para respuestas abiertas: en las pruebas de WikiProfile el autor reporta un salto de 16% a 78% de precisión al habilitar web_search, lo que sugiere su uso como capa de consulta aumentada para preguntas factuales en despliegues con salida controlada a internet.
- Enrutado y selección de herramientas en pipelines de agentes: los datasets When2Call y xlam-irrelevance permiten al modelo decidir cuándo invocar una herramienta y cuándo no, integrándose como router en flujos de agentes más grandes.
- Ejecución de código JavaScript en entornos aislados: la combinación de QuickJS y ventana de 64K hace viable construir calculadoras seguras o intérpretes de lógica de negocio en el borde sin abrir un runtime completo.
- Demostraciones en navegador con WebGPU: el repositorio incluye un playground en Hugging Face Spaces, adecuado para probar el modelo en entornos educativos o de demostración.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados de forma independiente):

| Benchmark | Métrica | Valor |
|---|---|---|
| WikiProfile Held-Out (N=50) | Accuracy (+web_search) | 78,0 |
| WikiProfile Held-Out (N=50) | Accuracy (sin búsqueda) | 16,0 |
| Grounded QA / GroundInstruct (N=50) | Accuracy (+web_search) | 26,0 |
| Grounded QA / GroundInstruct (N=50) | Accuracy (sin búsqueda) | 4,0 |
| CodeIO-PyEdu-Reasoning Held-Out (N=50) | Accuracy (greedy, Path A por defecto) | 14,0 |
| CodeIO-PyEdu-Reasoning Held-Out (N=50) | Accuracy (greedy, --force-expert 0) | 20,0 |
| IFEval (N=150) | Prompt Strict (temp=0.7) | 38,7 |
| IFEval (N=150) | Prompt Loose (temp=0.7) | 42,7 |
| GSM8K (N=200) | Accuracy sin herramientas (temp=0.7) | 5,5 |
| GSM8K (N=200) | Accuracy con herramientas (temp=0.7) | 5,0 |
| MMLU (0-shot, N=200) | Accuracy | 22,5 |
| NL2SH-ALFA Held-Out (N=100) | Accuracy (temp=0.7) | 4,0 |
| Python / JS / C++ Executable Coding Slice (N=30) | Pass@1 (temp=0.7) | 10,0 |

## Requisitos de hardware

- VRAM estimada: no disponible para GPU de forma explícita. El tamaño en cuantización Q4 citado por el autor es de 167,0 MB; la caché KV en Q8_0 con contexto completo alcanza un pico de RSS de 330,55 MB en CPU.
- GPU recomendadas: el motor soporta CPU y CUDA, pero el autor no publica cifras de throughput en GPU concretas (A100, H100, RTX 4090, etc.).
- Caben en GPU de consumo: sí, por tamaño de pesos cualquier GPU con más de 1 GB de VRAM debería acomodarlo, aunque no hay datos verificados de latencia.
- Opciones de despliegue: motor propio en C11 (repositorio GitHub V6), formato GGUF; el playground web funciona con WebGPU. No consta soporte oficial en vLLM, llama.cpp, Ollama ni TGI, aunque el formato GGUF sugiere compatibilidad potencial con llama.cpp no verificada.
- Latencia y throughput estimados: 127,1 tokens/s sobre CPU según el autor; no hay mediciones en GPU publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| KLM-1.6-V6 | 255M totales / 99M activos (MoE) | 65.536 | CC-BY-SA-4.0 | Motor propio en C11, memoria SQLite FTS5, tool use, datos de benchmarks escasos |
| MinimaLabs/KLM-1.6-Chat (modelo base) | no disponible | no disponible | Apache-2.0 | Base sobre la que se construye KLM-1.6-V6; el autor no publica comparativa de rendimiento |
| KLM-1.6-V3 / V4 / V5 | no disponible | no disponible | no disponible | Versiones anteriores de la misma familia según la model card |

No se dispone de comparativas con modelos de tamaño equivalente de otros autores en la información proporcionada.

## Limitaciones y advertencias

- Rendimiento bajo en tareas de razonamiento puro: MMLU 22,5, GSM8K 5,5 sin herramientas y Pass@1 de 10 en código ejecutable indican que el modelo no es fiable para matemáticas ni programación generalista.
- Alta dependencia de herramientas: la precisión en WikiProfile cae de 78 a 16 y en Grounded QA de 26 a 4 al deshabilitar la búsqueda web, lo que limita su utilidad como modelo aislado.
- Sesgo de tamaño: con 99M parámetros activos, el modelo tiene una capacidad paramétrica intrínseca muy reducida, lo que aumenta el riesgo de alucinación en preguntas factuales sin contexto externo.
- Solo inglés: la model card restringe el idioma a inglés, sin cobertura multilingüe declarada.
- Licencia ShareAlike: cualquier redistribución, cuantización o fine-tune debe atribuir simultáneamente a MinimaLabs/KLM-1.6-Chat y a xisolatedev/isolatedstudios, declarar base_model en YAML y distribuirse bajo licencia compatible ShareAlike, lo que condiciona su uso comercial.
- Benchmarks no verificados: todos los resultados del model-index llevan verified: false y las muestras son pequeñas (N entre 30 y 200), por lo que la estabilidad estadística es baja.
- Engine propio no estándar: la inferencia depende de un runtime en C11 mantenido por el autor, sin integración oficial en ecosistemas como vLLM, llama.cpp o TGI.
- Condiciones de contexto: aunque la ventana es de 65.536 tokens, esta se logra con YaRN factor 32 sobre 2.048 originales, lo que puede degradar la calidad en posiciones muy aleatorias sin evaluación específica publicada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/isolatedstudios/KLM-1.6-V6
- Modelo base: https://huggingface.co/MinimaLabs/KLM-1.6-Chat
- Repositorio del motor (rama V6): https://github.com/xisolatedev/KLM-1.6/tree/V6
- Playground WebGPU: https://huggingface.co/spaces/isolatedstudios/KLM-1.6-WebGPU
- Colección KLM-1.6: https://huggingface.co/collections/isolatedstudios/klm-16
- Versión anterior V5: https://huggingface.co/isolatedstudios/KLM-1.6-V5
- Versión anterior V4: https://huggingface.co/isolatedstudios/KLM-1.6-V4
- Versión anterior V3: https://huggingface.co/isolatedstudios/KLM-1.6-V3
