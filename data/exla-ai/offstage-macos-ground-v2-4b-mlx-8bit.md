# exla-ai/offstage-macos-ground-v2-4b-mlx-8bit

## Resumen

Offstage macOS Ground v2 es un modelo de visión-lenguaje (VLM) especializado en *visual grounding* para interfaces gráficas de macOS, es decir, localizar con precisión elementos de la pantalla (botones, controles, iconos) a partir de una captura y una instrucción en lenguaje natural. Lo desarrolla exla-ai (offstage cloud) a partir del modelo base MIT mPLUG/GUI-Owl-1.5-4B-Instruct, de arquitectura qwen3_vl, y esta versión concreta se distribuye cuantizada a 8 bits en formato MLX para Apple Silicon.

El modelo tiene 4.437.815.808 parámetros (~4,4B), un peso de 4,8 GB y está pensado como componente "System-1" de un sistema de *computer use*: recibe una instrucción y una imagen y devuelve coordenadas normalizadas en espacio 0..1000, con latencias declaradas por debajo del segundo en un Apple M5 Max. Su relevancia radica en que ofrece una precisión de localización muy alta en controles nativos de macOS con un coste de memoria reducido, lo que permite ejecutarlo junto a un planificador de mayor tamaño en equipos de 36 GB de memoria unificada.

Es un modelo monolingüe en inglés, no genera razonamiento encadenado (de hecho, el autor indica que activar *chain-of-thought* degrada la precisión) y su licencia es MIT, lo que facilita su integración comercial. Está orientado exclusivamente a grounding de GUI, no a generación de texto general ni a tareas de visión abiertas.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | qwen3_vl (transformer multimodal visión-lenguaje), torre de visión preservada en BF16 |
| Parámetros totales | 4.437.815.808 (~4,4B) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | 8 bits MLX (9.202 bits/peso); pesos base en BF16 para la torre de visión |
| Idiomas soportados | inglés (en) |
| Licencia | MIT |
| Formato de pesos | safetensors en formato MLX (librería mlx) |

## Arquitectura y entrenamiento

El modelo parte de GUI-Owl-1.5-4B-Instruct, un VLM de arquitectura qwen3_vl con torre de visión y modelo de lenguaje, y se adapta mediante LoRA sobre las 252 capas lineales, que posteriormente se fusionan (*merge*) en un checkpoint standalone de 8 bits MLX. La torre de visión se mantiene en BF16. El ajuste se realizó sobre 2.354 ejemplos de grounding estrictamente sin fuga de datos (*zero-leakage*), que incluyen 450 aumentos sintéticos de tipo *zoom-crop* Retina (40%–55%) alrededor de controles nativos de macOS 27, además de datos limpios de interfaz de escritorio en inglés sin volcados de roles ARIA.

El entrenamiento está orientado a un comportamiento "System-1": predicción directa de coordenadas sin razonamiento intermedio. El autor documenta que activar razonamiento encadenado degrada la precisión entre 13,5 y 15,9 puntos porcentuales y multiplica por cinco la latencia, por lo que se recomienda operar con temperatura 0. No se dispone de información sobre el número total de tokens de entrenamiento ni sobre el uso de RLHF o DPO.

## Capacidades

- Localización (*grounding*) de elementos de interfaz en capturas de pantalla de macOS, devolviendo coordenadas en espacio normalizado 0..1000.
- Soporte de *tool calling* mediante el esquema `computer_use` con acciones `mouse_move` y `left_click`, con salida en etiquetas XML de llamada a herramienta.
- Interpretación de instrucciones en lenguaje natural para identificar el control objetivo.
- Manejo de pantallas de alta densidad (Retina) mediante estrategias de recorte y zoom en dos pasos.
- Capacidad multimodal de entrada imagen + texto (pipeline image-text-to-text).
- No incluye modo de razonamiento (*thinking*): está diseñado para inferencia directa.
- No se documentan capacidades de audio, vídeo ni generación de código.

## Casos de uso

- Automatización de escritorio macOS: dado un objetivo como "pulsa el botón de guardar", el modelo devuelve la coordenada del control para que un agente ejecute el clic, gracias a su precisión en controles nativos de macOS 27.
- Agente de computer use en dos etapas: un planificador de mayor tamaño (por ejemplo, un modelo de 27B) decide los pasos y este modelo de 4,4B resuelve el grounding de cada paso, con un consumo combinado de unos 20 GB en un Mac de 36 GB.
- Pruebas de interfaz automatizadas: integración en pipelines de QA que simulan interacción de usuario sobre aplicaciones macOS reales, aprovechando la baja latencia (menos de un segundo en tareas nativas).
- Asistencia de accesibilidad: localización de controles para sistemas que asisten a usuarios con dificultades motrices, traduciendo instrucciones verbales en coordenadas de clic.
- RPA local y privada: ejecución en el propio equipo Apple Silicon sin enviar capturas a la nube, adecuada para entornos con requisitos de confidencialidad.
- Investigación en agentes GUI: modelo ligero para experimentar con estrategias de zoom, prompts y esquemas de herramientas sin grandes requisitos de hardware.
- Automatización de aplicaciones de terceros en macOS: el benchmark GUIrilla-Gold evalúa 150 aplicaciones reales, lo que respalda su uso fuera de las apps nativas.

## Benchmarks y rendimiento

Resultados declarados por el autor, verificados sin solapamiento con los conjuntos de evaluación, medidos en Apple M5 Max. El error L2 se expresa en espacio normalizado 0..1000 (menor es mejor).

| Benchmark | offstage-macos-ground-v2 (4,4B) | offstage-macos-cua-v2 (8,8B) | qwen3.8-27b (27,8B) | UI-Venus-2-9B |
|---|---|---|---|---|
| Offstage macOS-Ground-27 (73 controles) | 97,26% (71/73), L2 4,45, 879 ms | 91,78% (67/73), L2 9,70, 1,39 s | 100,0% (73/73), L2 11,45, 2,79 s | 100,0% (73/73), L2 11,60 |
| ScreenSpot-v2 Desktop (150) | 91,33% (137/150), L2 36,96, 692 ms | 92,00% (138/150), L2 38,93, 1,12 s | no disponible | 97,33% (146/150), L2 33,69 |
| GUIrilla-Gold (150 apps) | 83,33% (125/150), L2 44,79, 876 ms | 87,33% (131/150), L2 29,17, 1,39 s | 88,00% (132/150), L2 32,40, 2,35 s | no disponible |
| ScreenSpot-Pro macOS (80 apps 5K) | 62,50% (50/80), L2 79,38, 2,50 s | 68,75% (55/80), L2 76,91, 3,96 s | 70,00% (56/80), L2 63,33, 8,71 s | 65,00% (52/80), L2 94,92 |

## Requisitos de hardware

- VRAM/memoria unificada: aproximadamente 4,8 GB para los pesos en 8 bits MLX, más overhead de inferencia.
- Hardware objetivo: Apple Silicon con MLX; el autor reporta mediciones en Apple M5 Max y viabilidad en Macs de 36 GB junto a un planificador de 15 GB.
- GPU NVIDIA: no es el objetivo de esta distribución; no se documentan requisitos para CUDA.
- Cabe en equipos de consumo Apple Silicon de gama alta; no se especifican mínimos oficiales de memoria.
- Despliegue: `mlx-vlm>=0.8.3` con `mlx_vlm.server` exponiendo una API compatible con OpenAI. Es importante fijar `--max-num-seqs 1` y `--vision-cache-size 0` para evitar corrupción del batching continuo de qwen3_vl en la versión 0.8.3.
- Latencia: entre 692 ms y 2,50 s según el benchmark; el autor describe el modelo como "sub-second" en tareas nativas.

## Comparativa con modelos similares

| Modelo | Parámetros | Enfoque | Licencia | Grounding macOS | Disponibilidad |
|---|---|---|---|---|---|
| offstage-macos-ground-v2 | 4,4B | Grounding System-1 en MLX | MIT | 97,26% en macOS-Ground-27 | Hugging Face |
| offstage-macos-cua-v2 | 8,8B | Agente CUA completo | MIT | 91,78% en macOS-Ground-27 | Hugging Face |
| qwen3.8-27b | 27,8B | Planificador general | Apache 2.0 | 100% con L2 más alto | Hugging Face |
| UI-Venus-2-9B | 9B | Grounding GUI | no disponible (referencia sin licencia declarada) | 100% en macOS-Ground-27 | Referencia externa |

## Limitaciones y advertencias

- Modelo monolingüe en inglés; no se documenta soporte de otros idiomas.
- Diseñado exclusivamente para grounding de GUI; no es un modelo de propósito general para texto, código o visión abierta.
- Activar razonamiento encadenado reduce la precisión entre 13,5 y 15,9 puntos porcentuales y multiplica por cinco la latencia.
- Solo soporta las acciones `mouse_move` y `left_click` en el esquema de herramientas documentado.
- Riesgo de alucinación de coordenadas en interfaces no representadas en el entrenamiento, especialmente en aplicaciones de terceros (83,33% en GUIrilla-Gold) y en pantallas 5K (62,50% en ScreenSpot-Pro).
- La cuantización a 8 bits puede introducir degradación frente al modelo base, aunque el autor reporta fusión limpia.
- Requiere MLX y Apple Silicon; no está pensado para despliegue en GPU NVIDIA.
- La licencia MIT permite uso comercial, pero conviene verificar las condiciones del modelo base GUI-Owl-1.5-4B-Instruct.
- No se han publicado datos sobre sesgos; al tratarse de un modelo de grounding visual, el riesgo principal es la imprecisión, no la generación de contenido sesgado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/exla-ai/offstage-macos-ground-v2-4b-mlx-8bit
- Modelo base: https://huggingface.co/mPLUG/GUI-Owl-1.5-4B-Instruct
- Modelo hermano de agente: https://huggingface.co/exla-ai/offstage-macos-agent-9b-mlx-8bit
- Plataforma offstage cloud: https://offstage.cloud
- Documentación de computer use: https://offstage.cloud/docs/computer-use
- Inferencia: https://offstage.cloud/inference
- Benchmarks: https://offstage.cloud/benchmarks#cua
- Blog técnico: https://offstage.cloud/blog/open-weight-macos-cua-2026
