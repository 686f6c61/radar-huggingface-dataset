# aifeifei798/Myriad-MoE-25K-Micro-Experts

## Resumen

Myriad-MoE (también llamado DualBigLittle-MoE) es una arquitectura de mezcla de expertos jerárquica desarrollada por el usuario aifeifei798. Se construye sobre el modelo denso Qwen3-0.6B y propone una aproximación poco convencional al escalado de expertos: en lugar de mantener todos los expertos en VRAM, desplaza 25.200 micro-expertos (LoRA de rango 16) a memoria de sistema fijada (pinned memory) y los transmite por PCIe bajo demanda por token. El objetivo declarado es desacoplar la interferencia multitarea (transferencia negativa entre dominios) separando un núcleo denso de "artes" congelado y un núcleo denso de "ciencias" clonado, mientras los micro-expertos aportan especialización modular.

La propuesta es relevante por su enfoque de sistemas más que por su rendimiento bruto: demuestra que el streaming asíncrono de expertos desde RAM del host puede ocultarse bajo las operaciones matriciales del modelo base, con una penalización de latencia declarada de aproximadamente 0,13 ms por slice de experto. El autor reporta paridad de velocidad entre el modo de streaming desde CPU (24,9 t/s) y el modo residente en VRAM (23,8 t/s) en una RTX 5090. El modelo se distribuye con licencia Apache-2.0 y soporta inglés y chino.

El repositorio ocupa 2,3 GB y la librería declarada es PyTorch, no transformers estándar, lo que implica que la carga requiere código propio del autor. No hay resultados de benchmarks publicados en la información disponible.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3-0.6B) con doble núcleo denso y MoE jerárquica de micro-expertos LoRA con streaming desde host |
| Parámetros totales | No disponible (el modelo base es Qwen3-0.6B; los micro-expertos son LoRA de rango 16, 25.200 en total) |
| Parámetros activos | Aproximadamente 0,9B declarados por el autor (parámetros activos por token) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible |
| Idiomas soportados | Inglés (en), chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | PyTorch (librería pytorch; no se especifica safetensors ni GGUF) |

## Arquitectura y entrenamiento

La arquitectura parte de Qwen3-0.6B como base densa. Sobre ella se añaden dos componentes. Primero, un enrutador de dos clases (Big Router) que pondera dos MLP densos en VRAM: un núcleo de artes congelado al 100% y un núcleo de ciencias clonado de forma contrastiva. Segundo, un enrutador de 20 clases (Cluster Router) que selecciona top-2 clústeres de micro-expertos; cada uno de los 28 layers contiene 20 clústeres de 45 LoRA de rango 16, sumando 25.200 expertos. Los expertos residen en RAM del host (1,54 GB en pinned memory) y se transmiten por PCIe mediante streams DMA asíncronos de CUDA, con slices de aproximadamente 96 KB por layer, computándose como GEMM de bajo rango.

El autor no detalla en la información disponible el volumen de tokens de entrenamiento ni la composición del dataset. Sí describe el mecanismo de entrenamiento de expertos individuales: un clúster de dominio único puede entrenarse en unos 20 segundos (payload de aproximadamente 3,6 MB) e insertarse en caliente en RAM del host mediante llamadas `copy_()` no bloqueantes, sin reiniciar el runtime ni reconstruir grafos CUDA. Se mencionan además utilidades de inspección y edición en vivo: `/catch` para rastrear activaciones anómalas en los 28 layers, `/cage` para aislar temporalmente clústeres y `/snipe` para modificar parámetros de una sola capa.

## Capacidades

- Generación de texto en inglés y chino.
- Separación funcional entre dominio humanístico/estilístico (núcleo de artes) y dominio técnico/científico (núcleo de ciencias).
- Especialización modular mediante micro-expertos entrenables de forma independiente por dominio.
- Edición en caliente de expertos: sustitución de clústeres en memoria sin reiniciar el proceso de inferencia.
- Herramientas de atribución e inspección de activaciones por capa (`/catch`, `/cage`, `/snipe`).
- No se documenta soporte de tool calling ni function calling en la información disponible.
- No se documenta soporte de agentes ni razonamiento multi-paso explícito.
- No se documenta capacidad de visión, audio ni modo de razonamiento extendido (etiquetas think).

## Casos de uso

- Investigación en arquitecturas MoE con expertos en RAM del host: el modelo sirve como banco de pruebas reproducible para medir el solapamiento entre transferencias PCIe y cómputo denso en GPUs de consumo.
- Despliegue en equipos con VRAM limitada: al mantener 1,54 GB de expertos en RAM del sistema, permite escalar el número de especializaciones sin aumentar el consumo de VRAM del modelo base.
- Experimentación con especialización por dominio: un equipo puede entrenar un clúster de micro-expertos para un dominio concreto (por ejemplo, sintaxis de un lenguaje de programación) en torno a 20 segundos y probarlo en caliente sobre el runtime activo.
- Depuración de comportamiento del modelo: las herramientas `/catch` y `/cage` permiten rastrear y aislar activaciones anómalas en los 28 layers, útil en tareas de interpretabilidad y auditoría de sesgos.
- Desarrollo de sistemas de inferencia educativos: el código de streaming asíncrono y enrutado jerárquico sirve como material de referencia para cursos y proyectos sobre optimización de memoria en LLM.
- Prototipado de asistentes bilingües inglés-chino en entornos de borde con GPUs de gama media, siempre que se acepte la dependencia de código PyTorch propio y la ausencia de benchmarks publicados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor únicamente reporta métricas de throughput en una RTX 5090:

| Modo de ejecución | Throughput declarado |
|---|---|
| Streaming de expertos desde RAM del host (CPU) | 24,9 tokens/s |
| Expertos residentes en VRAM de GPU | 23,8 tokens/s |
| Penalización por transferencia PCIe por slice | Aproximadamente 0,13 ms |

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el modelo base Qwen3-0.6B es pequeño y los expertos no ocupan VRAM en modo streaming, por lo que el requisito dominante es el modelo denso más los buffers de staging.
- RAM del sistema: aproximadamente 1,54 GB adicionales para los micro-expertos en pinned memory.
- GPU verificada por el autor: RTX 5090.
- Compatibilidad con GPU de consumo: probable en GPUs con PCIe 4.0/5.0 y suficiente VRAM para el modelo base, aunque no se documentan pruebas en otras tarjetas.
- Opciones de despliegue: PyTorch con código propio del autor; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 24,9 t/s en modo streaming y 23,8 t/s en modo residente, según el autor.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| Myriad-MoE-25K-Micro-Experts | ~0,9B activos sobre Qwen3-0.6B | No disponible | Apache-2.0 | MoE jerárquica con expertos LoRA en RAM del host |
| Qwen3-0.6B (base) | 0,6B | No disponible en esta ficha | Apache-2.0 | Transformer denso estándar |
| Mixtral 8x7B | 46,7B totales, ~12,9B activos | 32K | Apache-2.0 | MoE con expertos en VRAM |
| DeepSeek-MoE 16B | 16,4B totales, ~2,8B activos | 4K | Licencia propia | MoE con expertos compartidos y enrutado fino |

La comparación directa con Mixtral o DeepSeek-MoE es limitada: Myriad-MoE no publica benchmarks y su innovación es de sistemas (streaming de expertos), no de calidad de modelado. Frente a Qwen3-0.6B, añade modularidad y especialización a costa de complejidad de despliegue y dependencia de código no estándar.

## Limitaciones y advertencias

- Ausencia total de benchmarks publicados: no hay evidencia independiente de la calidad del modelo en MMLU, HumanEval, GSM8K ni tareas comparables.
- La afirmación de "igualar capacidades de baseline de 7B+" no está respaldada por datos en la información disponible.
- El repositorio tiene 0 descargas y 2 likes, lo que sugiere validación comunitaria mínima.
- Dependencia de código PyTorch propio: no es compatible con el pipeline estándar de transformers, lo que complica su integración en producción.
- El rendimiento depende críticamente del ancho de banda PCIe; en sistemas con PCIe 3.0 o sin pinned memory el solapamiento podría no ocultar la latencia de transferencia.
- Idiomas limitados a inglés y chino; no se documenta soporte de castellano.
- No se documenta el contexto máximo soportado, lo que impide planificar tareas de contexto largo.
- Riesgo de alucinación y sesgos: no evaluados ni documentados por el autor.
- Aunque la licencia es Apache-2.0, el uso comercial debería validarse contra la licencia del modelo base Qwen3-0.6B y contra las dependencias de código del autor.

## Enlaces

- Model card en Hugging Face: https://huggingface.co/aifeifei798/Myriad-MoE-25K-Micro-Experts
- README en chino: https://huggingface.co/aifeifei798/Myriad-MoE-25K/blob/main/README_zh_cn.md
- Modelo base Qwen3-0.6B: https://huggingface.co/Qwen/Qwen3-0.6B
- Propuesta de integración en transformers: https://github.com/huggingface/transformers/issues/49183
- Licencia Apache-2.0: https://opensource.org/licenses/Apache-2.0
- DOI: 10.57967/hf/10685
