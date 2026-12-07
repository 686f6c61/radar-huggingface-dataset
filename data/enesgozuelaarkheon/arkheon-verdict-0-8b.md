# enesgozuelaArkheon/Arkheon-Verdict-0.8B

## Resumen

Arkheon-Verdict-0.8B es un modelo especializado de clasificación y enrutamiento de decisiones (agent routing) desarrollado por el usuario enesgozuelaArkheon. Se trata de un fine-tune LoRA de rango 16 sobre Qwen/Qwen3.5-0.8B, a su vez derivado de chaoliangUNSW/Jev-Style-0.8B-Decision-v3. Su propósito no es la generación de texto libre, sino resolver una tarea concreta: dado un estado de operaciones técnicas y una pregunta con opciones, decidir la opción correcta mediante una única pasada forward no causal, sin generar tokens.

La innovación principal es arquitectónica: en lugar de generar JSON token a token bajo máscara causal, el modelo ejecuta una pasada no causal sobre sus 6 capas de atención completa (manteniendo recurrentes las 18 capas Gated DeltaNet) y lee directamente la diferencia de logits entre " yes" y " no" en la ranura de cada opción. Según la model card, esto le permite alcanzar un 98,8-99,1% de precisión en enrutamiento bilingüe ciego (inglés/turco) frente al 92,1% de un router generativo Qwen3.5-9B doce veces mayor, con una latencia de 39 ms y cero tokens generados.

El modelo está pensado para taxonomías de operaciones técnicas de 11 clases en inglés y turco, con un tamaño de tan solo 752 millones de parámetros (630 MB en cuantización Q6_K) y licencia Apache-2.0. Es relevante porque demuestra que para tareas de decisión acotadas, un modelo pequeño con el sesgo inductivo correcto (no causal, lectura de ranuras) supera a modelos generativos mucho mayores en precisión, latencia y coste.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer híbrido Qwen3.5: 6 capas de atención completa + 18 capas Gated DeltaNet (recurrentes), con adaptador LoRA de rango 16 |
| Parámetros totales | 752.393.024 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Q6_K (GGUF), BF16, F16; el adaptador se entrena y fusiona en BF16 |
| Idiomas soportados | inglés (en), turco (tr) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Qwen3.5 de 0,8B, un transformer híbrido que combina 6 capas de atención completa con 18 capas Gated DeltaNet de naturaleza recurrente. Sobre esta base se aplica un adaptador LoRA de rango 16 (alpha 32), que representa el 1,36% de los pesos, entrenado con 4 épocas, learning rate 2e-4, batch efectivo 32 y semilla 42. El entrenamiento cabe en una GPU de 12 GB en aproximadamente 3 horas. La conversión a GGUF fuerza `--no-mtp` para evitar un bloque MTP fantasma que emite NaN.

La clave técnica es el modo de inferencia no causal: se ejecuta una única pasada forward sobre las 6 capas de atención completa, mientras las 18 capas Gated DeltaNet permanecen recurrentes, y se lee la diferencia `logit(" yes") - logit(" no")` en la ranura `" ->"` de cada opción. El autor documenta que la misma máscara causal sobre los mismos pesos entrenados degrada el rendimiento de forma significativa (+11 / −2, p = 0,0225). El entrenamiento emplea BCE suavizada con acotación de logits (`max|s| = 6.05`) para lograr cero cambios de decisión en Q6_K frente a F16, y destilación MSE para preservar tareas secundarias. Las ablaciones muestran que cuadruplicar el rango LoRA (r=16 a r=64) no aportó ninguna mejora (+0,00 pp); las ganancias provinieron de exponer una línea de estado ausente (`Engine: paused`) y de auditar etiquetas duras mediante Dataset Cartography ciega, que redujo los errores de validación un 81% (de 26 a 5 de 845).

## Capacidades

- Clasificación y enrutamiento de decisiones sobre una taxonomía de 11 clases de operaciones técnicas, en inglés y turco.
- Lectura de ranuras de decisión mediante logits " yes"/" no" en una sola pasada forward, sin generación de tokens.
- Modo bilingüe nativo sin traducción intermedia (turco crudo puntuado directamente en BF16).
- Razonamiento de estado: incorpora líneas de estado contextuales (por ejemplo `Engine: paused`) para condicionar la decisión.
- Soporte de dos modos de contexto: `keywords` y `reference`, con distinta latencia y precisión.
- No es un modelo conversacional ni de chat; no debe ejecutarse en Ollama estándar.
- Soporte de tool calling / function calling: no disponible como tal (el modelo es un router, no un agente generativo).
- Capacidades de agente multi-paso: no disponible de forma nativa; está pensado como componente de enrutamiento dentro de un sistema mayor.
- Capacidades especiales: inferencia no causal, cuantización sin cambios de decisión (zero-flip) y preservación de tareas secundarias mediante destilación.

## Casos de uso

- Enrutamiento de tickets de soporte: dado el texto de una incidencia y una lista de equipos (facturación, técnico, ventas), el modelo devuelve el equipo correcto en una sola pasada. Su ventana de decisión y su taxonomía de 11 clases encajan con la clasificación de colas de atención al cliente.
- Triaje de incidencias técnicas en producción: integrado en un pipeline que recibe el estado del sistema (por ejemplo `Engine: paused`) y decide la acción o el equipo responsable con latencia de decenas de milisegundos.
- Enrutamiento de agentes en sistemas multi-agente: el modelo actúa como router de bajo coste que selecciona qué agente o herramienta debe atender una petición, sustituyendo a un LLM generativo mayor y reduciendo el coste por decisión.
- Moderación y clasificación de contenido bilingüe EN/TR: su soporte nativo de turco sin traducción intermedia permite clasificar contenido en ambos idiomas con el mismo checkpoint.
- Clasificación de intenciones en asistentes de voz o chatbots: al no generar tokens, la latencia de 39-65 ms permite decisiones en tiempo real dentro de un bucle conversacional.
- Despliegue en edge o en GPU de consumo: con 630 MB en Q6_K cabe en GPUs de 12 GB (RTX 4080 Laptop) y en entornos con presupuesto de VRAM reducido, habilitando enrutamiento local sin llamadas a la nube.
- Entrenamiento de routers propios: los scripts incluidos permiten entrenar una taxonomía personalizada en 3 horas sobre una GPU de 12 GB, reutilizando la receta del autor.

## Benchmarks y rendimiento

Resultados medidos de forma independiente en una RTX 4080 Laptop (12 GB VRAM), sin embeddings ni meta-aprendices. `Stratified-330` es una porción equilibrada de 30 ejemplos por clase; `Blind-2917` es el conjunto de test bilingüe deduplicado (cosine < 0,95) con doble anotación (99,62% de acuerdo interanotador).

| Modelo (Stratified-330) | Tamaño | Precisión landing | Contraste (34) | `help` (30) | TR crudo (165) | Latencia p50 / p95 |
|---|---:|---:|---:|---:|---:|---:|
| Qwen3.5-9B Q4_K_M (zero-shot GBNF JSON) | 6,17 GB | 92,12% | 70,6% | 63,3% | 88,48% | 617 / 696 ms (caliente); 825 / 1.015 ms (frío) |
| Jev-Style-0.8B-v3 upstream (zero-shot) | 530 MB | 82,73% | 67,6% | 36,7% | 81,21% | no disponible |
| Arkheon-Verdict-0.8B (Q6_K, `keywords`) | 630 MB | 98,79% | — | — | — | 39,1 / 45,8 ms |
| Arkheon-Verdict-0.8B (Q6_K, `reference`) | 630 MB | 99,09% | 97,1% | 96,7% | 97,58% | 64,8 / 75,3 ms |

Resultados adicionales:

| Métrica | Arkheon-Verdict-0.8B | Referencia |
|---|---:|---:|
| Blind-2917 landing (BF16 standalone) | 98,66% | 81,49% (upstream) |
| NLL (Blind-2917) | 0,0831 | 0,8449 (upstream) |
| ECE (Blind-2917) | 1,64% | 19,02% (upstream) |
| TR+EN nativo sin traducción | 98,35% | — |
| TR crudo, `keywords` | 98,49% | — |

Pruebas de significación: McNemar pareado frente a Qwen3.5-9B da +23 / −0 (lectura EN, p = 2,38 × 10⁻⁷) y +27 / −3 (TR crudo + EN, p = 8,43 × 10⁻⁶). Frente al upstream, +511 / −10 (p = 1,11 × 10⁻¹³⁶). La máscara causal sobre los mismos pesos degrada el resultado (+11 / −2, p = 0,0225).

## Requisitos de hardware

- VRAM estimada: 630 MB en Q6_K; aproximadamente 1,5 GB en BF16 (752M parámetros a 2 bytes por peso).
- GPU recomendadas: RTX 4080 Laptop (12 GB) es el entorno de referencia declarado; cualquier GPU con al menos 2-4 GB de VRAM libre puede ejecutar la inferencia.
- Cabe en GPU de consumo: sí, en RTX 3060 (12 GB), RTX 4060/4070/4080, RTX 4090 y similares.
- Opciones de despliegue: `scripts/jev_runtime.py` (runtime propio con `score_choice`), llama.cpp con `attention_type = NON_CAUSAL`, transformers ≥ 5.17.0 con `Qwen3_5ForCausalLM`. No es compatible con Ollama estándar ni con vLLM/TGI sin adaptación del modo no causal.
- Latencia: 39,1 ms p50 / 45,8 ms p95 en modo `keywords`; 64,8 ms p50 / 75,3 ms p95 en modo `reference` (Q6_K, RTX 4080 Laptop).
- Throughput: no disponible de forma explícita; la latencia sub-100 ms por decisión implica decenas de decisiones por segundo en hardware de referencia.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Precisión (Stratified-330) | Licencia | Disponibilidad |
|---|---:|---|---:|---|---|
| Arkheon-Verdict-0.8B | 752M | no disponible | 99,09% | Apache-2.0 | Hugging Face |
| Qwen3.5-9B (router generativo zero-shot) | ~9B | no disponible | 92,12% | no disponible en la información | Hugging Face |
| Jev-Style-0.8B-Decision-v3 (upstream) | ~0,8B | no disponible | 82,73% | no disponible en la información | Hugging Face |

El modelo se posiciona como alternativa especializada de bajo coste frente a routers generativos de mayor tamaño: obtiene mayor precisión con 12 veces menos parámetros y una latencia 9,5-21 veces menor. Frente a su upstream directo, mejora la precisión en 16 puntos porcentuales y reduce el NLL y el ECE en más de un orden de magnitud.

## Limitaciones y advertencias

- Modelo especializado: solo cubre una taxonomía de 11 clases bilingüe (EN/TR) de operaciones técnicas; para decisiones zero-shot generales el autor recomienda usar el upstream Jev-Style-0.8B-Decision-v3.
- No es un modelo conversacional ni de chat: no debe ejecutarse en Ollama estándar; requiere runtime con máscara no causal.
- Idiomas limitados a inglés y turco; no se declara soporte de castellano ni de otros idiomas.
- Riesgo de alucinación: al ser un clasificador de decisiones, el riesgo se manifiesta como clasificación errónea en dominios fuera de la taxonomía entrenada; el autor reporta una caída de 6,7 pp (98,33% a 91,67%) en decisiones generales fuera de dominio.
- Sesgos conocidos: no se documentan sesgos específicos en la información disponible; el conjunto de test está deduplicado y doblemente anotado, pero no se detalla la composición demográfica.
- Licencia Apache-2.0 permite uso comercial, pero el modelo base y el upstream pueden tener condiciones adicionales que deben verificarse antes de producción.
- La cuantización Q6_K se declara sin cambios de decisión frente a F16, pero el rendimiento en cuantizaciones más agresivas (Q4, Q5) no está documentado.
- La longitud de contexto no está especificada; el modelo está diseñado para estados y preguntas cortas, no para documentos largos.
- El checkpoint tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación independiente de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/enesgozuelaArkheon/Arkheon-Verdict-0.8B
- Modelo base Qwen3.5-0.8B: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Upstream Jev-Style-0.8B-Decision-v3: https://huggingface.co/chaoliangUNSW/Jev-Style-0.8B-Decision-v3
- Whitepaper (referenciado en la model card): ./WHITEPAPER.md
- Scripts de entrenamiento e inferencia (referenciados en la model card): ./scripts/
- Runtime de inferencia: scripts/jev_runtime.py
- Ejemplo de inferencia: scripts/inference_example.py
