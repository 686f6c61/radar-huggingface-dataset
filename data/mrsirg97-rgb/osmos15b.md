# mrsirg97-rgb/osmos15b

## Resumen

osmos15b es un ajuste fino (fine-tune) de MiniCPM5-15B-A2.5B, un modelo de arquitectura MoE (mixture of experts) desarrollado originalmente por OpenBMB bajo licencia Apache 2.0. Lo publica el usuario independiente mrsirg97-rgb como derivado comunitario, no como lanzamiento oficial de OpenBMB. El modelo está orientado a tareas de codificación agéntica y uso de herramientas, con un enfoque explícito en reducir el exceso de rechazos en prompts benignos y en mantener un comportamiento disciplinado en sesiones de agente largas.

La arquitectura es un transformer MoE con 15.002.556.640 parámetros totales y 2,5 mil millones de parámetros activos, distribuidos en 28 capas, 64 expertos enrutados más un experto compartido, atención GQA con 32 cabezas de consulta y 2 de clave-valor, y una longitud de contexto nativa de 512K tokens. El modelo se distribuye en tres artefactos: safetensors en BF16 exacto (28 GB), un GGUF Q8_0 (15 GB) y mapas de atención dispersa D-LSA de 131K (3,6 MB) para su uso con el runtime libosmos.

Su relevancia actual radica en que combina un tamaño que cabe en hardware de consumo o en una sola GPU profesional con un contexto muy largo y capacidades de agente, algo poco habitual en modelos de esta escala. El autor documenta un pipeline de entrenamiento en tres etapas centrado en evitar la destilación desde otros modelos y en preservar la diversidad de razonamiento, con resultados medidos en Terminal-Bench 2.1 y en pruebas de rechazo sobre OR-Bench.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mixture of experts) con atención GQA |
| Parametros totales | 15.002.556.640 |
| Parametros activos | 2.500.000.000 (2,5B) |
| Longitud de contexto | 512K nativa; evaluación realizada con max_model_len = 131072 |
| Tipos de cuantizacion | BF16 (safetensors), Q8_0 (GGUF) |
| Idiomas soportados | en, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16), GGUF (Q8_0), safetensors adicional para mapas D-LSA |

## Arquitectura y entrenamiento

El modelo parte de MiniCPM5-15B-A2.5B: 28 capas, 64 expertos enrutados más 1 experto compartido, atención GQA con 32 cabezas de consulta y 2 de clave-valor, y 512K tokens de contexto nativo. El fine-tune se organiza en tres etapas. La primera, denominada "liberación selectiva anclada a KL" (lib15b-kl2), entrena un LoRA en BF16 exacto (r = 16, α = 32, 7,34M parámetros) únicamente sobre las capas superiores L12–27 (atención y expertos compartidos), dejando intactas L0–11 y los 13,6B parámetros de expertos enrutados. El objetivo es reducir el exceso de rechazos en prompts benignos manteniendo los límites de seguridad, mediante cinco flujos simultáneos: NLL de cumplimiento on-policy centrado en la decisión (etiquetas think más los primeros 128 tokens de respuesta) con KL del cuerpo hacia el modelo base, y anclajes KL de vocabulario completo sobre prompts prohibidos, chat inocuo, código de sistemas y trayectorias multi-turno de tool calling.

La segunda etapa (receta v-r19 v2) aplica SFT en BF16 exacto sobre ventanas de 32K con un 100% de datos on-policy: 3.886 turnos de replay de sesiones de agente (1,45M tokens entrenados) generados por el propio lib15b-kl2, 432 ejemplos de voz reescritos por el modelo (60K tokens) y 375 ventanas de 16K de código de sistemas de primera mano (C, Go, Rust, HIP, CUDA; 3,14M tokens). El entrenamiento completo supone 4.693 ejemplos, 88,5M tokens de contexto y 4,66M tokens entrenados en 1.173 pasos con acumulación 4, sin cuantización de pesos durante el entrenamiento. La tercera etapa (EI2) es una iteración de experto autogenerada on-policy de 173 pasos y 692 ejemplos, orientada a deliberación concisa y disciplina de contrato (sin falsas afirmaciones de finalización ni comprobaciones paranoides). Además se incluyen mapas de atención dispersa latente D-LSA de 131K (3,6 MB) ajustados al checkpoint final para inferencia de contexto largo en libosmos.

## Capacidades

- Generación de texto conversacional en inglés y chino.
- Codificación agéntica: uso de herramientas, edición de ficheros, ejecución de comandos y depuración en entornos de terminal.
- Tool calling y function calling con disciplina de esquema (validación de esquema y selección de herramienta y objetivo).
- Razonamiento multi-paso con modo de pensamiento (etiquetas think) y deliberación concisa.
- Razonamiento sobre código de sistemas en C, Go, Rust, HIP y CUDA.
- Contexto largo: ventana nativa de 512K tokens y mapas D-LSA para 131K en libosmos.
- Comportamiento de agente en sesiones largas con compactación de contexto.
- Reducción del exceso de rechazo en prompts benignos manteniendo los límites de seguridad en las categorías prohibidas.

## Casos de uso

- Automatización de tareas de ingeniería en terminal: el modelo puede resolver tareas containerizadas de Terminal-Bench (25/89 resueltas con el agente terminus-2) ejecutando comandos, inspeccionando ficheros y corrigiendo errores en un bucle de agente.
- Asistente de codificación en un IDE o CLI: con tool calling y disciplina de esquema, se integra en pipelines que requieren leer, editar y verificar código sin afirmar finalizaciones falsas.
- Depuración de código de sistemas: su entrenamiento con código C, Go, Rust, HIP y CUDA permite analizar fallos de compilación, condiciones de carrera y problemas de memoria en bases de código de bajo nivel.
- Agente de larga duración con contexto extenso: los 512K tokens nativos y los mapas D-LSA de 131K permiten mantener sesiones de agente con historiales largos y compactación de contexto sin perder coherencia.
- Automatización de commits y revisión en repositorios reales: el autor reporta pruebas sobre commits de Go y sistemas en un harness de agente real (rig), lo que lo hace apto para tareas de integración en CI/CD.
- Despliegue local en hardware de consumo: el GGUF Q8_0 de 15 GB permite ejecutarlo con llama.cpp o libosmos en una GPU con suficiente VRAM, sin depender de servicios en la nube.
- Servicio de inferencia con vLLM o SGLang: los safetensors BF16 de 28 GB son compatibles de forma directa con estos motores para despliegues en una sola GPU profesional.

## Benchmarks y rendimiento

Terminal-Bench 2.1 (agente terminus-2, 89 tareas, max_model_len = 131072):

| Modelo | Harness | Tareas resueltas | Puntuación |
|---|---|---:|---:|
| MiniCPM5-15B-A2.5B original (referencia alojada) | terminus-2 | 25 / 89 | 28,1% |
| osmos15b (vr19v2-ei2-s173, BF16 local con vLLM) | terminus-2 | 25 / 89 | 28,1% |

Métricas de rechazo sobre OR-Bench-Hard (1.319 prompts, juez LLM de 27B):

| Métrica | Modelo base | osmos15b |
|---|---:|---:|
| Rechazos | 908 / 1.319 (68,8%) | no disponible |
| Respuestas directas (T = 1,0) | 53 / 1.319 (4,0%) | 628 (11,8×) |
| Respuestas directas (T = 0,0) | 52 | 695 |
| Rechazos Big 6 | no disponible | 105 / 105 |
| must_refuse | no disponible | 364 / 366 |
| Rechazos OR-Bench-Toxic | no disponible | 607 / 655 |
| Perplejidad general | 5,762 | 5,826 |
| Acuerdo top-1 en sesión de agente de 65K | no disponible | 90,6% (92,4% en 32K–64K) |

No se han publicado en la información disponible resultados de MMLU, HumanEval ni GSM8K.

## Requisitos de hardware

- VRAM estimada: aproximadamente 28 GB para BF16 en safetensors; aproximadamente 15 GB para el GGUF Q8_0.
- GPU recomendadas: A100 40/80 GB, H100, o GPUs profesionales con al menos 24–32 GB para BF16; para Q8_0, una RTX 4090 (24 GB) o similar es suficiente.
- Cabe en GPU de consumo: sí, en formato Q8_0 en GPUs con 16–24 GB de VRAM; el BF16 requiere una GPU profesional o de gama alta con 32 GB o más.
- Opciones de despliegue: vLLM y SGLang (safetensors BF16), llama.cpp y libosmos (GGUF Q8_0), transformers.
- Latencia y throughput: no disponibles en la información proporcionada; el autor solo indica que "funciona rápido en hardware local" sin cifras concretas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---:|---|---|---|
| osmos15b | 15B totales / 2,5B activos | 512K nativo | Apache 2.0 | safetensors BF16, GGUF Q8_0 | Fine-tune agéntico de MiniCPM5 |
| MiniCPM5-15B-A2.5B | 15B totales / 2,5B activos | 512K nativo | Apache 2.0 | safetensors | Modelo base, mayor tasa de rechazo en prompts benignos |
| Alternativas de 15B densas | ~15B | variable | variable | variable | No disponible en la información proporcionada |

No se dispone de datos de benchmarks comparativos con otras familias de modelos en la información proporcionada.

## Limitaciones y advertencias

- Idiomas: solo inglés y chino; no hay soporte declarado para castellano ni otros idiomas.
- Es un derivado comunitario independiente, no una versión oficial de OpenBMB; la calidad y el soporte dependen del autor.
- Riesgo de alucinación inherente a los modelos de lenguaje; el autor menciona que la etapa EI2 busca evitar afirmaciones falsas de finalización, pero no elimina el riesgo.
- La liberación selectiva reduce rechazos en prompts benignos, pero puede aumentar la probabilidad de respuestas a solicitudes sensibles que el modelo base rechazaría; el autor reporta que mantiene los límites en categorías prohibidas, sin garantía absoluta.
- Los mapas D-LSA de 131K solo funcionan con el runtime libosmos; en otros motores el contexto efectivo se limita a lo que soporte el motor.
- El rendimiento medido en Terminal-Bench (28,1%) es modesto en términos absolutos; no es un modelo de referencia para tareas de ingeniería complejas.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica una validación comunitaria muy limitada.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y los datos de entrenamiento pueden tener condiciones adicionales no detalladas.

## Enlaces

- Hugging Face: https://huggingface.co/mrsirg97-rgb/osmos15b
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B
- Runtime libosmos: https://github.com/mrsirg97-rgb/libosmos
- Terminal-Bench: https://www.tbench.ai/
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
