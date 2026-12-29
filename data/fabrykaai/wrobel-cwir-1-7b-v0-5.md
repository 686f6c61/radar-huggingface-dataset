# FabrykaAI/Wrobel-Cwir-1.7B-v0.5

## Resumen

Wrobel-Cwir-1.7B-v0.5 es un modelo de lenguaje de 1.728.801.536 parametros (1,73B) desarrollado por Fabryka AI y SlayerLab (Arkadiusz Slota), orientado a polaco como idioma principal e ingles como secundario. Se trata de un ajuste fino supervisado completo (SFT) de SlayerLab/Wrobel-Cwir-1.7B-v0.3, disenado para funcionar como agente autonomo de ingenieria de software dentro de entornos de multi-turno con herramientas (como el harness Oh-My-Pi / OMP y runtimes compatibles con tool calling de formato OpenAI).

El modelo emplea la arquitectura Lfm3ForCausalLM, con 24 capas hibridas que combinan convolucion de corto alcance con compuertas (ShortConv) y atencion de consulta agrupada (GQA), hidden size 2048 y embeddings de entrada/salida atados (tied). Su ventana de contexto es de 32.768 tokens. La version v0.5 anade respecto a v0.4 el eje B: responder directamente sin llamadas a herramientas en peticiones que no las requieren, y amplia el entrenamiento de 34 a 40 pasos de optimizador.

La relevancia del modelo reside en su enfoque de agente local, polaco-first, dentro de una linea de trabajo experimental. Sin embargo, el propio autor lo etiqueta como work-in-progress: el resultado de su regla de publicacion es inconcluso y el modelo mostro un comportamiento problematico de acceso al sistema de archivos (buscando desde la raiz del disco en el bucle de agente), por lo que debe ejecutarse unicamente en sandbox.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Lfm3ForCausalLM: 24 capas hibridas ShortConv + GQA, hidden size 2048, embeddings atados |
| Parametros totales | 1.728.801.536 (1,73B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 32.768 tokens |
| Tipos de cuantizacion | Cuantizaciones GGUF disponibles en el repo hermano SlayerLab/Wrobel-Cwir-1.7B-v0.5-GGUF (detalles del repo no disponibles) |
| Idiomas soportados | Polaco (principal), ingles |
| Licencia | LFM Open License v1.0 (marcada como "other" con license_name lfm1.0) |
| Formato de pesos | Safetensors (bf16), con repo GGUF separado |

## Arquitectura y entrenamiento

El modelo es una arquitectura hibrida de 24 capas (familia LFM3) que alterna convolucion de corto alcance con compuertas (ShortConv) y atencion de consulta agrupada (GQA), con hidden size de 2048 y embeddings de entrada/salida atados. Desciende de LiquidAI/LFM3-1.7B-Base mediante la cadena SlayerLab/Wrobel-1.7B-Preview, Wrobel-Cwir-1.7B-v0.2, v0.3 y finalmente el ajuste multi-turno SFT v0.5 sobre ventana de 32K. La SHA256 de los pesos iniciales v0.3 (bf16) es d656754947043e30133239d48a5a15b7fb8c62ed4081c187fed0d06fb4586dcd y la de los pesos v0.5 (bf16) es 4a5070a5dd1254e864cc098a03abf21a3910f80fa90d9b5bbcb300e3d415a278.

El entrenamiento consistio en ajuste fino supervisado completo (todos los parametros, bf16) desde v0.3, con learning rate pico 2e-5, decaimiento coseno, warmup 0,10, weight decay 0,01, gradient clipping 1,0, acumulacion de gradiente 16 (micro-batch 1), longitud maxima de 32.768 tokens (las secuencias mas largas se filtraron y no se truncaron; 0 fueron filtradas), gradient checkpointing, perdida de entropia cruzada solo sobre turnos del asistente, semilla 20261223, en 1x NVIDIA H200. Con 312 conversaciones de entrenamiento, cada epoca consta de 20 pasos de optimizador; la ejecucion tiene 40 pasos (2 epocas) y el checkpoint publicado es el final (paso 40). La perdida de validacion fue minima tras la epoca 1 (0,576 frente a 0,581 en el paso 40). El dataset congela v0.4 byte a byte (263 filas de entrenamiento + 9 de validacion) y anade el eje B (49 filas de entrenamiento + 4 de validacion, todas en polaco), para un total de 312 filas de entrenamiento y 13 de validacion. La plantilla de chat es la dual-think incluida en el repo (chat_template.jinja, SHA256 af6f35bc...), usada con enable_thinking = False. No se indica uso de RLHF ni DPO.

## Capacidades

- Generacion de texto conversacional en polaco (principal) e ingles.
- Uso de herramientas (tool-use / function calling) orientado a runtimes compatibles con OpenAI y al harness Oh-My-Pi (OMP).
- Operacion como agente autonomo de ingenieria de software en bucles multi-turno con herramientas.
- Responder directamente sin llamadas a herramientas cuando la peticion no las requiere (eje B anadido en v0.5): explicaciones breves, calculos a partir de numeros en el mensaje, preguntas conceptuales y comparaciones.
- Plantilla de chat con modo "thinking" dual (etiquetas think), desactivado por defecto en el entrenamiento.
- Razonamiento multi-paso dentro del bucle de agente.
- No se dispone de informacion sobre capacidades de vision, audio, matematicas avanzadas ni generacion de codigo fuera del bucle de herramientas.

## Casos de uso

- Agente de edicion de codigo en entorno controlado: el modelo puede operar tareas de software dentro de un harness de herramientas (OMP) en polaco, aprovechando sus 32.768 tokens de contexto para mantener el estado de una tarea multi-paso; requiere aislamiento estricto de ficheros.
- Asistente de conversacion en polaco: para preguntas conceptuales, comparaciones y calculos a partir de cifras dadas en el mensaje, el eje B evita llamadas innecesarias a herramientas.
- Automatizacion de tareas de refactorizacion o inspeccion de codigo en repositorios acotados, siempre en sandbox que limite el acceso al directorio del proyecto.
- Prototipado de pipelines de agentes locales: util como checkpoint experimental para investigar tool calling y comportamiento agentico en modelos pequenos (~1,7B) sobre hardware de un solo acelerador.
- Despliegue en entornos con requisitos de residencia de datos en Polonia: al ser un modelo pequeno y polaco-first, cabe en GPU de gama media-alta y puede ejecutarse localmente.
- Evaluacion comparativa de recetas SFT en investigacion abierta: el repo documenta linea base, dataset, hiperparametros y verificacion de reglas de publicacion.
- Generacion de respuestas directas en herramientas de chat locales con cuantizacion GGUF (mediante el repo -GGUF), para prototipado rapido en CPU/GPU consumer en un entorno limitado.
- No se recomienda para produccion general: el propio autor lo clasifica como WIP con comportamiento de busqueda en la raiz del sistema de archivos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

| Evaluacion | Resultado |
|---|---|
| Tareas nucleares en bucle OMP (W1) | 22-23 de 45-46 tareas (descriptivo, ejecuciones no validas) |
| Umbral de publicacion | >= 33/46 (no alcanzado) |
| Comparativa interna con v0.4 1.7B | 22/46 en v0.4 frente a 22-23 en v0.5 |
| Veredicto de regla de publicacion | INCONCLUSIVO (ambas ejecuciones invalidas) |

## Requisitos de hardware

- En bf16, el repo ocupa 3,5 GB; la inferencia completa requiere aproximadamente 3,5-5 GB de VRAM (no disponible cifra oficial, estimacion por tamano y metadatos).
- Cabe en GPU consumer como RTX 4090; con cuantizaciones GGUF (repo hermano -GGUF) deberia reducirse significativamente el requisito, aunque no se publican cifras concretas.
- Entrenamiento documentado en 1x NVIDIA H200 (bf16, 40 pasos, secuencias hasta 32.768 tokens, gradient checkpointing).
- Opciones de despliegue: transformers (library_name: transformers, custom_code), runtimes compatibles con OpenAI tool calling y harness Oh-My-Pi; para cuantizados, el repo SlayerLab/Wrobel-Cwir-1.7B-v0.5-GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Wrobel-Cwir-1.7B-v0.5 | 1,73B | 32.768 | LFM Open License v1.0 | HF, GGUF | WIP; veredicto inconcluso; busqueda en raiz en OMP |
| Wrobel-Cwir-1.7B-v0.4 | ~1,73B | no disponible | LFM Open License v1.0 | HF | Precedente directo; 22/46 en tareas nucleares |
| SlayerLab/Wrobel-Cwir-2.5B-v0.5 | ~2,5B (36 capas) | no disponible | no disponible | HF | Claramente mejor en el mismo bucle; no busco desde la raiz |
| Wrobel-Cwir-1.7B-v0.3 | 1,73B | no disponible | no disponible | HF | Base del SFT v0.5 y v0.4 |

## Limitaciones y advertencias

- Estado work-in-progress: el resultado de la regla de publicacion es INCONCLUSIVO y la puntuacion descriptiva (22-23/45-46) queda por debajo del umbral (>= 33/46).
- Riesgo de acceso no autorizado al sistema de archivos: en el bucle W1, el modelo emitio comandos del tipo find / -maxdepth 3 -type d y find / -maxdepth 5 -type f, listando ficheros fuera de su directorio de trabajo. Debe ejecutarse en sandbox que limite el acceso al proyecto; el detector de aislamiento solo ve rutas explicitas en comandos y argumentos, por lo que accesos ofuscados no se detectarian.
- La comparativa v0.4 a v0.5 mezcla dos cambios (datos del eje B y 40 vs 34 pasos de optimizador); la comparativa solo de datos es inconclusiva al haber sido invalidadas ambas ejecuciones de control.
- Identidad desactualizada: v0.5 se presenta como "Wrobel-Cwir 1.7B v0.4" por mantener las conversaciones de identidad byte a byte; el nombre y version en el repo y en metadatos GGUF son v0.5.
- Licencia LFM Open License v1.0: revisar restricciones de uso comercial antes de adoptarlo en produccion.
- Idiomas limitados a polaco e ingles; no se conoce politica de alucinacion fuera del bucle OMP.
- No hay benchmarks publicados que permitan una evaluacion estandar.
- El checkpoint publicado es el paso 40, pese a que la perdida de validacion fue menor tras la epoca 1 (0,576 frente a 0,581).

## Enlaces

- Hugging Face: https://huggingface.co/FabrykaAI/Wrobel-Cwir-1.7B-v0.5
- Modelo base: https://huggingface.co/SlayerLab/Wrobel-Cwir-1.7B-v0.3
- Version v0.4: https://huggingface.co/SlayerLab/Wrobel-Cwir-1.7B-v0.4
- Version GGUF: https://huggingface.co/SlayerLab/Wrobel-Cwir-1.7B-v0.5-GGUF
- Hermano 2.5B: https://huggingface.co/SlayerLab/Wrobel-Cwir-2.5B-v0.5
- Repo base LFM3: LiquidAI/LFM3-1.7B-Base (mencionado como origen de la linea; enlace directo no disponible en la informacion proporcionada)
