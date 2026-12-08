# bahattinyunus/kam-r1-gguf

## Resumen

KAM-R1 7B (denominado "Baş Bilge" en la model card) es un modelo de generación de texto en formato GGUF publicado por el desarrollador independiente Bahattin Yunus Çetin bajo el paraguas del proyecto KAM Sovereign OS v4.0. Según la documentación del autor, se trata de un modelo derivado de DeepSeek-R1 7B orientado a razonamiento encadenado con etiquetas think, empaquetado para su uso local mediante Ollama y pensado como motor cognitivo de un agente autónomo de escritorio con herramientas Win32/PowerShell/Python.

El modelo se presenta dentro de un ecosistema más amplio de ocho repositorios (kam:apex basado en Qwen3-8B, kam:7b basado en Qwen 2.5 7B, kam:coder, variantes nano de 1.5B y un módulo Edge-MoE de 848 parámetros con BitNet b1.58). La model card mezcla la descripción del modelo con la de la plataforma que lo aloja (telemetría eBPF, JIT C++20, plugins, perfiles de persona), por lo que buena parte de las capacidades atribuidas corresponden al runtime y no al propio modelo de lenguaje.

El dato verificable de parámetros totales en safetensors es de 7.615.616.512 (aproximadamente 7,6 mil millones), lo que encaja con un transformer denso de clase 7B. La licencia es Apache 2.0 y los idiomas declarados son turco e inglés. No se han publicado en la información disponible detalles sobre la composición del dataset de entrenamiento, la longitud de contexto ni resultados de benchmarks.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado declarado de DeepSeek-R1 7B; detalles no disponibles) |
| Parámetros totales | 7.615.616.512 (≈7,6B) |
| Parámetros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | GGUF (el repo pesa 4,7 GB, compatible con cuantizaciones estándar de llama.cpp/Ollama; niveles concretos no disponibles) |
| Idiomas soportados | Turco (tr), inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repo etiquetado como gguf; no se listan safetensors en el repo, aunque el conteo de parámetros proviene de safetensors) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna más allá de la declaración de que el modelo es un derivado de DeepSeek-R1 7B, lo que en la práctica implica un transformer decoder-only denso con atención multi-cabeza estándar y un modo de razonamiento que emite etiquetas think antes de la respuesta final. No se especifican número de capas, dimensión oculta, cabezas de atención ni tipo de positional encoding.

Tampoco hay datos sobre el corpus de entrenamiento (número de tokens, composición, proporción de turco frente a inglés), sobre si hubo fases de SFT, RLHF o DPO, ni sobre técnicas de alineación adicionales. La model card menciona conceptos como "active inference", "liquid neural networks" y "free-energy principle" que parecen describir el marco conceptual del sistema KAM más que innovaciones verificables en el propio modelo de lenguaje. Cualquier afirmación sobre decodificación especulativa, atención lineal o arquitecturas híbridas debe tratarse como no confirmada.

## Capacidades

- Generación de texto conversacional en turco e inglés.
- Razonamiento encadenado con etiquetas think (estilo DeepSeek-R1), orientado a problemas de varios pasos.
- Integración declarada con un bucle de agente ReAct + CodeAct de seis pasos y más de 40 herramientas (Win32, PowerShell, Python, web, ficheros) a través del runtime KAM, no del modelo en sí.
- Soporte de tool calling / function calling: no documentado de forma explícita para el modelo; la funcionalidad de herramientas reside en la capa de agente del proyecto.
- Capacidades multimodales (visión): atribuidas al sistema KAM en la model card, no confirmadas como capacidad del modelo de lenguaje.
- Perfiles de persona (sovereign, engineer, secops, minimal): implementados como prompts de sistema en el runtime.
- Memoria episódica de largo plazo y motor BM25/TF-IDF: componentes del runtime, no del modelo.

## Casos de uso

- Razonamiento local en turco: el modelo puede emplearse para resolver problemas de lógica o matemáticas en turco con trazas de razonamiento visibles, útil en entornos donde no se quiere enviar datos a la nube.
- Asistente de escritorio air-gapped: integrado en el runtime KAM, sirve como motor de decisión para un agente que ejecuta comandos locales y manipula ficheros sin conexión externa.
- Generación de explicaciones paso a paso: gracias al modo think, es adecuado para tareas educativas donde interesa mostrar el proceso de resolución, no solo la respuesta.
- Prototipado de agentes con Ollama: al distribuirse como GGUF, se puede levantar con `ollama run hf.co/bahattinyunus/kam-r1-gguf` para experimentar con pipelines de agentes en local sin infraestructura GPU dedicada.
- Traducción y redacción bilingüe turco-inglés: para equipos que trabajan con documentación en ambos idiomas y prefieren un modelo local de 7B con licencia permisiva.
- Base para fine-tuning específico de dominio: la licencia Apache 2.0 y el tamaño de 7,6B permiten adaptar el modelo a dominios verticales (legal, sanitario, atención al cliente) con recursos moderados.
- Evaluación comparativa de modelos de razonamiento pequeños: útil como referencia en estudios sobre modelos de 7B con modo de pensamiento en entornos con restricciones de privacidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 4,5-5 GB en cuantización Q4_K_M (coherente con el tamaño del repo de 4,7 GB); en Q8 rondaría los 8 GB y en FP16 los 15 GB.
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070/4080/4090 para uso en consumer; A10G, L4, A100 o H100 para despliegue en servidor.
- Cabe en GPU de consumo: sí, en tarjetas con al menos 6-8 GB de VRAM usando cuantizaciones de 4 bits.
- Opciones de despliegue: Ollama (vía el identificador del repo), llama.cpp, y servidores compatibles con GGUF como llama-cpp-python o text-generation-webui. vLLM y TGI requerirían pesos en safetensors, no incluidos en el repo.
- Latencia y throughput: no disponibles. Como referencia orientativa para un 7B en Q4 sobre una RTX 4090, cabría esperar decenas de tokens por segundo, pero no hay medición publicada para este modelo concreto.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| KAM-R1 7B | 7,6B | No disponible | Apache 2.0 | GGUF en Hugging Face | Derivado declarado de DeepSeek-R1 7B, foco turco/inglés |
| DeepSeek-R1-Distill-Qwen-7B | 7,6B | 32K (según model card del original) | MIT | Safetensors y GGUF en Hugging Face | Modelo base original del que deriva KAM-R1; benchmarks publicados |
| Qwen2.5-7B-Instruct | 7,6B | 32K (128K con RoPE scaling) | Apache 2.0 | Safetensors y GGUF | Buen rendimiento multilingüe, sin modo think nativo |
| Mistral-7B-Instruct v0.3 | 7,2B | 32K | Apache 2.0 | Safetensors y GGUF | Alternativa consolidada con amplio ecosistema |

La comparación con el modelo original DeepSeek-R1-Distill-Qwen-7B es la más relevante: KAM-R1 se presenta como un empaquetado GGUF de ese linaje con ajustes propios no documentados, por lo que el rendimiento esperado debería ser similar al del original salvo que el autor haya aplicado fine-tuning adicional, extremo que no se especifica.

## Limitaciones y advertencias

- La model card mezcla la descripción del modelo con la de la plataforma KAM (eBPF, JIT C++20, radar EW, PQC, etc.), lo que dificulta separar capacidades reales del modelo de las del runtime. Tratar las afirmaciones sobre defensa, criptografía o sistemas tácticos como marketing del proyecto, no como funciones del modelo.
- No hay información sobre sesgos, composición del dataset ni procesos de alineación; se desconoce el comportamiento del modelo en dominios sensibles.
- Riesgo de alucinación inherente a los modelos de 7B con modo de razonamiento largo, especialmente en tareas factuales o de cálculo.
- Longitud de contexto no documentada: no se debe asumir una ventana superior a la del modelo base sin verificación empírica.
- Idiomas limitados a turco e inglés; el rendimiento en castellano no está evaluado y probablemente sea inferior.
- Aunque la licencia es Apache 2.0, el autor no documenta el linaje exacto del fine-tuning ni las obligaciones heredadas del modelo base; conviene revisar la licencia del DeepSeek-R1-Distill-Qwen-7B original antes de un uso comercial.
- Proyecto con muy poca tracción (167 descargas, 1 like) y mantenido por un único autor: riesgo de falta de soporte, actualizaciones o corrección de errores.
- No se han publicado benchmarks propios, por lo que cualquier decisión de producción debería basarse en una evaluación interna previa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/bahattinyunus/kam-r1-gguf
- Repositorio GitHub del proyecto: https://github.com/bahattinyunus/kam
- Repositorio relacionado kam:apex (Qwen3-8B): https://huggingface.co/bahattinyunus/kam-apex-8b-gguf
- Repositorio relacionado kam:7b (Qwen 2.5 7B): https://huggingface.co/bahattinyunus/kam-7b-gguf
- Repositorio relacionado kam:coder: https://huggingface.co/bahattinyunus/kam-coder-7b-gguf
- Repositorio relacionado kam:r1-nano (1.5B): https://huggingface.co/bahattinyunus/kam-r1-nano-1.5b-gguf
- Repositorio relacionado kam:coder-nano: https://huggingface.co/bahattinyunus/kam-coder-nano-1.5b-gguf
- Repositorio relacionado kam:1.5b edge: https://huggingface.co/bahattinyunus/kam-1.5b-edge-gguf
- Repositorio relacionado KAM-Edge-MoE: https://huggingface.co/bahattinyunus/kam-edge-moe-b158
- Perfil del autor en GitHub: https://github.com/bahattinyunus
