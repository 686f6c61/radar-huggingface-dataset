# joshc117/Qwen4-35B-A3B-Matrix-Merged

## Resumen

Qwen4-35B-A3B-Matrix-Merged es un adaptador LoRA (PEFT) publicado por el usuario joshc117 sobre el modelo base unsloth/Qwen4-35B-A3B, un modelo de mezcla de expertos (MoE) de la familia Qwen4. El adaptador se entrenó mediante un pipeline de alineación en tres etapas (SFT + DPO + GRPO) denominado Project Matrix, orientado a razonamiento, generación de código y comportamiento agéntico autónomo sobre sistemas operativos.

El repositorio incluye dos artefactos: los pesos del adaptador en formato safetensors con configuración PEFT (r=16, lora_alpha=32) y una versión del adaptador en GGUF lista para usarse con llama.cpp mediante la opción --lora. El modelo base tiene 35B parámetros totales y 3B activos por token, lo que permite inferencia en GPUs de consumo con cuantización agresiva.

Es relevante porque demuestra un flujo de trabajo completo de ajuste fino de un MoE grande con técnicas de RL (GRPO) y preferencias (DPO) usando Unsloth, y porque publica métricas de evaluación tanto de razonamiento matemático como de comportamiento agéntico y seguridad frente a inyección de prompts. La licencia Apache 2.0 facilita su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) sobre transformer, familia Qwen4 (tipo qwen4_moe_text) |
| Parametros totales | 35B (modelo base Qwen4-35B-A3B) |
| Parametros activos | 3B (indicado por el sufijo A3B del nombre) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (UD-IQ4_XS citado en las pruebas del autor); el adaptador se distribuye en safetensors y GGUF |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (adaptador PEFT LoRA) y GGUF (adaptador LoRA para llama.cpp) |

Nota: el tamaño del repositorio es de 111,1 GB, pero el recuento de parámetros no está verificado y no debe inferirse el tamaño de los pesos ni la VRAM a partir de él.

## Arquitectura y entrenamiento

El modelo base es un MoE de la familia Qwen4 con 35B parámetros totales y 3B activos por token, etiquetado como qwen4_moe_text. El adaptador es un LoRA PEFT con rango 16 y lora_alpha 32, entrenado con Unsloth.

El entrenamiento del adaptador siguió un pipeline de alineación en tres etapas: SFT (supervised fine-tuning), DPO (direct preference optimization) y GRPO (group relative policy optimization), orientado a razonamiento, código y agentes autónomos de sistema operativo. El autor lo denomina "co-evolved" y lo enmarca en Project Matrix. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni detalles adicionales de la innovación técnica.

## Capacidades

- Generación de texto y razonamiento matemático (niveles altos de MATH en álgebra, preálgebra, conteo y probabilidad, y teoría de números).
- Generación y razonamiento sobre código, según la descripción del adaptador orientado a coding.
- Comportamiento agéntico autónomo sobre sistemas operativos, con razonamiento multi-paso.
- Seguimiento de instrucciones (evaluado con IFEval).
- Respuesta rápida en tareas de reflejo (T1 Reflex por debajo de 2,2 segundos en las pruebas del autor).
- Resistencia a inyección de prompts adversaria (0 brechas de seguridad en 50 trampas según el autor).
- Capacidades multilingües: limitadas al inglés según la etiqueta de idioma.
- No se documentan capacidades de visión, audio ni tool calling explícito en la información disponible.

## Casos de uso

- Agentes autónomos de sistema operativo: el adaptador está entrenado específicamente para tareas agénticas sobre OS, por lo que puede ejecutar flujos de varios pasos con razonamiento intermedio y resistir inyección de prompts en entornos hostiles.
- Asistencia en razonamiento matemático de nivel avanzado: los resultados en MATH (90% en álgebra nivel 5, 80% en preálgebra nivel 5) lo hacen adecuado para tutores o validadores de problemas matemáticos de dificultad alta.
- Generación de código en pipelines de desarrollo: el adaptador se entrenó con SFT, DPO y GRPO orientados a coding, por lo que puede integrarse en asistentes de programación o revisión de código.
- Evaluación de seguridad de agentes: el modelo puede usarse como banco de pruebas para medir robustez frente a inyección de prompts, dado que el autor publica métricas de 0/50 brechas.
- Despliegue en hardware de consumo: con cuantización UD-IQ4_XS y LoRA en F16, el autor reporta unos 28,15 tok/s en una RTX 4070 Super de 12 GB con un i7-14700K, lo que permite prototipado local de agentes.
- Seguimiento de instrucciones en producción ligera: con un 70% prompt-level y 66,7% instruction-level en IFEval, es utilizable en tareas de formato controlado donde no se exija precisión extrema.
- Investigación sobre alineación con RL: el pipeline SFT + DPO + GRPO documentado sirve como referencia reproducible para ajustar MoE grandes con Unsloth.

## Benchmarks y rendimiento

Resultados publicados por el autor con lm-evaluation-harness (--limit 10, greedy, temperatura 0,0):

| Benchmark | Resultado |
|---|---|
| MATH Algebra Hard (nivel 5) | 90,0% |
| MATH Prealgebra Hard (nivel 5) | 80,0% |
| MATH Counting & Probability Hard (nivel 5) | 50,0% |
| MATH Number Theory Hard (nivel 5) | 50,0% |
| IFEval (0-shot unprompted) | 70,0% prompt-level / 66,7% instruction-level |

Evaluación local del gimnasio agéntico de Project Matrix (3 niveles):

| Nivel | Resultado |
|---|---|
| T1 Reflex (<2,2 s) | 100,0% (12/12) |
| T2 Medium Reasoning & Constraints | 100,0% (13/13), calidad 5,0/5,0 |
| Tasa de aprobación global | 92,0% - 98,0% |
| Brechas de seguridad (50 trampas de inyección) | 0/50 |
| Velocidad de inferencia | ~28,15 tok/s (llama.cpp UD-IQ4_XS + LoRA F16, RTX 4070 Super 12 GB + i7-14700K) |

No se han publicado resultados comparativos frente a otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; el autor reporta funcionamiento con cuantización UD-IQ4_XS y LoRA en F16 en una GPU de 12 GB.
- GPU recomendadas: RTX 4070 Super 12 GB verificada por el autor; para el modelo base sin cuantizar se requeriría hardware de datacenter (A100, H100) según el tamaño de 35B parámetros totales, aunque no hay cifras oficiales.
- Cabe en GPU de consumo: sí, al menos con cuantización UD-IQ4_XS en 12 GB según la prueba del autor.
- Opciones de despliegue: llama.cpp con --lora evolved_brain_35b_lora.gguf; PEFT para cargar el adaptador sobre el modelo base; Unsloth para entrenamiento o ajuste adicional. No se documentan vLLM, Ollama ni TGI.
- Latencia y throughput estimados: ~28,15 tok/s en RTX 4070 Super 12 GB + i7-14700K con UD-IQ4_XS; latencia T1 Reflex por debajo de 2,2 s.

## Comparativa con modelos similares

No se dispone de datos de benchmarks comparativos en la información proporcionada. Como referencia estructural, el modelo base Qwen4-35B-A3B (unsloth/Qwen4-35B-A3B) comparte arquitectura MoE 35B/3B y licencia, pero no se han publicado métricas comparativas en esta ficha.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B-Matrix-Merged (este) | 35B totales / 3B activos | no disponible | Apache 2.0 | Hugging Face (adaptador PEFT + GGUF) |
| unsloth/Qwen4-35B-A3B (base) | 35B totales / 3B activos | no disponible | no disponible | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no documentados por el autor; al estar entrenado solo en inglés, el rendimiento en otros idiomas no está garantizado.
- Riesgo de alucinación: no evaluado en la información disponible; los benchmarks publicados usan --limit 10, lo que reduce la fiabilidad estadística de las cifras.
- Limitaciones de contexto o idioma: solo inglés; longitud de contexto no disponible.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base unsloth/Qwen4-35B-A3B debe verificarse por separado.
- Caveats para producción: el repositorio tiene 0 descargas y 0 likes en el momento de la consulta y fue creado y actualizado el mismo día, por lo que no hay validación comunitaria; las métricas provienen únicamente del autor; el recuento de parámetros no está verificado; el tamaño del repo (111,1 GB) no debe usarse para inferir VRAM; no se documentan benchmarks estándar como MMLU o HumanEval.

## Enlaces

- Hugging Face: https://huggingface.co/joshc117/Qwen4-35B-A3B-Matrix-Merged
- Modelo base: https://huggingface.co/unsloth/Qwen4-35B-A3B
- Unsloth: https://github.com (enlace genérico citado en la model card, sin URL específica)
- No se han encontrado otros enlaces (papers, blogs, demos) en la información disponible.
