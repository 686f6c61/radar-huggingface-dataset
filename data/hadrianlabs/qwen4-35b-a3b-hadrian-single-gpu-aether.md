# HadrianLabs/Qwen4-35B-A3B-Hadrian-Single-GPU-Aether

## Resumen
Qwen4-35B-A3B-Hadrian-Single-GPU-Aether es una cuantización del modelo Qwen/Qwen4-35B-A3B publicada por HadrianLabs, pensada para ejecutarse íntegramente en una única GPU de 16 GB, concretamente las RTX 50-series o RTX PRO Blackwell. El paquete incluye en un solo archivo el modelo, su drafter para decodificación especulativa y el codificador de imágenes, con un tamaño de 29,40 GB (27,38 GiB). Es un modelo Mixture-of-Experts de 35.000 millones de parámetros totales y aproximadamente 3.000 millones activos, con capacidades de texto e imagen.

La relevancia de esta versión radica en que permite ejecutar un MoE multimodal de 35B en hardware de consumo (una RTX 5060 Ti de 16 GB) con throughput declarado de 136 a 224 tokens por segundo y contexto de hasta 65.536 tokens en configuración estándar, o 136.192 tokens con `--kv nvfp4`. El sistema se ejecuta exclusivamente en Aether, un motor open source de HadrianLabs bifurcado de Basalt, y la licencia es Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) con encoder de vision y drafter especulativo integrados |
| Parametros totales | 35.000 millones (35B) |
| Parametros activos | 3.000 millones (3B, segun la nomenclatura A3B) |
| Longitud de contexto | 65.536 tokens (estandar); 136.192 tokens con `--kv nvfp4` |
| Tipos de cuantizacion | Cuantizacion propietaria del formato Aether (fichero de 29,40 GB); perfil de KV cache int8 y nvfp4 |
| Idiomas soportados | Ingles (en), chino (zh), frances (fr), aleman (de), japones (ja) |
| Licencia | Apache-2.0 |
| Formato de pesos | `.aether` (29,40 GB); versiones alternativas en GGUF IQ4 y Aether 4-bit en repos de HadrianLabs |

## Arquitectura y entrenamiento
El modelo base Qwen4-35B-A3B sigue una arquitectura Mixture-of-Experts, aunque la model card no detalla el numero de expertos, el ratio de enrutamiento ni la composicion exacta del conjunto de entrenamiento. HadrianLabs publica una versión cuantizada con integración de tres componentes en un mismo fichero: los pesos del modelo, un drafter (mecanismo de decodificacion especulativa) y el codificador de visión. La cuantizacion se ha calibrado para reducir el footprint a 29,40 GB manteniendo un nivel de perplexity de 7,6128 en WikiText-2 (contexto 512).

La model card no aporta informacion sobre datos de entrenamiento, tokens procesados, composicion del mix, ni sobre si hubo RLHF, DPO o tecnicas de post-entrenamiento sobre el modelo base. Lo que si se describe es la innovacion de despliegue: el motor Aether emplea decodificacion especulativa con el drafter `dflash2`, gestion de KV cache cuantizada (int8 o nvfp4) y desplazamiento parcial del prefill a CPU (`--prefill-cpu-share 0.2`) para reducir el consumo de VRAM.

## Capacidades
- Generacion de texto con soporte de `thinking mode` (etiquetas think desactivables).
- Razonamiento cientifico (69,2 % en GPQA Diamond sin thinking).
- Generacion de codigo con ejecucion estricta verificada (92,1 % pass@1 en HumanEval, 87,2 % en HumanEval+, 77,8 % en MBPP+).
- Razonamiento matematico simbólico (90,2 % de equivalencia SymPy en MATH-500).
- Seguimiento de instrucciones (IFEval: 79,7 % estricto sin thinking, 83,4 % con thinking).
- Capacidad multimodal de entrada (`image-text-to-text`): lectura de imágenes cuando se activa con `--vision dynamic`.
- JSON y tool calling (92,5 % en un conjunto de 40 casos).
- Multilingue en cinco idiomas: ingles, chino, frances, aleman y japones.
- Capacidad de contexto largo validada: recuperacion de 45 passkeys ocultas en textos de hasta 134.220 tokens.

## Casos de uso
- Asistente local de programacion: con un pass@1 del 92,1 % en HumanEval y soporte de tool calling, puede integrarse en un IDE o flujo de revision de codigo con un modelo que caben en una GPU de 16 GB, sin necesidad de servidores remotos.
- Procesamiento de documentos largos en local: su ventana de 136.192 tokens con KV cuantizada permite analizar contratos, informes o bases de codigo completas en una estacion de trabajo, manteniendo los datos en el equipo.
- Atencion al cliente multilingue: los cinco idiomas declarados y el seguimiento de instrucciones (hasta 87,4 % laxo con thinking) permiten gestionar conversaciones multi-turno en entornos de contacto controlados.
- Automatizacion de tareas con agentes y tool calling: los resultados en JSON y llamadas a herramientas (92,5 %) lo hacen viable para pipelines donde el modelo deba invocar funciones de forma estructurada.
- Razonamiento cientifico y educativo offline: con un 69,2 % en GPQA Diamond, sirve como asistente de preguntas tecnicas de nivel avanzado en entornos sin conexión (laboratorios, aulas).
- Análisis de imágenes sencillas: el codificador de visión integrado permite clasificar o describir imagenes en aplicaciones ligeras de OCR/etiquetado en local, aunque el propio autor advierte de que la vision solo se ha probado con imagenes simples.
- Evaluacion de modelos y bancos de pruebas: al ejecutarse en un motor reproducible con parámetros fijos (temperature 0, seed 42) y benchmarks publicos, es util para validar metodologias de cuantizacion sobre MoE en hardware domestico.

## Benchmarks y rendimiento
Datos declarados por el autor (model-index y model card), ejecutados con `hadrian-labs/evals` a `temperature=0` y `seed=42` sobre una RTX 5060 Ti de 16 GB con Aether v1.0.0. Cada puntuacion proviene de una sola ejecucion y no esta verificada (verified: false).

| Benchmark | Thinking off | Thinking on |
|---|---:|---:|
| GPQA Diamond (n=198) | 69,2 % (137) | no disponible |
| MATH-500 (n=500) | 90,2 % (451) | no disponible |
| MMLU-Pro (n=700, 50 por materia) | no disponible | 83,1 % (582) |
| IFEval estricto (n=541) | 79,7 % (431) | 83,4 % (451) |
| IFEval laxo (n=541) | 84,7 % (458) | 87,4 % (473) |
| HumanEval (n=164) | 92,1 % (151) | no disponible |
| HumanEval+ (n=164) | 87,2 % (143) | no disponible |
| MBPP+ (n=378) | 77,8 % (294) | no disponible |
| JSON y tool calls (n=40) | 92,5 % (37) | no disponible |
| WikiText-2 Raw (ctx=512) | Perplexity 7,6128 | no disponible |
| Conjunto combinado ciencia+codigo+matematicas (862 preguntas) | 739 aciertos (85,7 %) | no disponible |

No se han publicado comparaciones directas con otros modelos en la informacion disponible.

## Requisitos de hardware
- VRAM: 29,40 GB en disco; el perfil single-GPU esta disenado para 16 GB de memoria grafica usando KV cache int8 y comparticion de prefill en CPU.
- GPU recomendadas: RTX 5060 Ti de 16 GB (referencia usada por el autor para los benchmarks) y, en general, tarjetas RTX 50-series o RTX PRO Blackwell con al menos 16 GB.
- Sistema: PC con 32 GB de RAM, de los que al menos 18 GB deben estar libres; el prefill parcial en CPU es parte del diseno.
- Tamano de archivo: 29,40 GB (27,38 GiB) en el repo.
- Opciones de despliegue: exclusivamente Aether v1.0.2 o superior (v1.2.0 para el instalador rapido). El fichero `.aether` no se abre en llama.cpp, Ollama ni LM Studio; para esos motores existe una version GGUF IQ4 de HadrianLabs.
- Throughput declarado: 136 a 224 tokens por segundo en una RTX 5060 Ti de 16 GB, segun el texto generado.
- Parametros de servicio de referencia: `--drafter dflash2 --spec 12 --kv int8 --max-context 65536 --max-running 1 --vram-reserve-mib 256 --prefill-cpu-share 0.2`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento declarado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (base) | 35B MoE (3B activos) | no disponible en la informacion | no disponible en la informacion | no disponible en la informacion | Hugging Face |
| Qwen4-35B-A3B-Hadrian-Single-GPU-Aether | 35B MoE (3B activos) | 65.536 (136.192 con nvfp4) | 92,1 % HumanEval; 69,2 % GPQA Diamond; 83,1 % MMLU-Pro | Apache-2.0 | Hugging Face (645 descargas) |
| Qwen4-35B-A3B-Hadrian-Compact-IQ4-GGUF | 35B MoE (3B activos) | no disponible | no disponible en la informacion | no disponible en la informacion | Hugging Face (enlace en la model card) |
| Qwen4-35B-A3B-Aether (4-bit) | 35B MoE (3B activos) | no disponible | no disponible en la informacion | no disponible en la informacion | Hugging Face (enlace en la model card) |

No se dispone de datos de benchmarks comparativos con otros modelos en la informacion proporcionada.

## Limitaciones y advertencias
- Requiere hardware especifico: GPU RTX 50-series o RTX PRO Blackwell con al menos 16 GB y un PC con 32 GB de RAM (18 GB libres). No funciona en GPUs anteriores ni en entornos sin esa arquitectura.
- Dependencia del motor Aether: el formato `.aether` no es compatible con llama.cpp, Ollama ni LM Studio; ya existen canales alternativos publicados por el propio autor (GGUF IQ4 y Aether 4-bit).
- Capacidad de visión poco validada: el propio autor indica que solo se han probado imagenes de prueba sencillas con `--vision dynamic`.
- Resultados no verificados: todos los benchmarks del model-index tienen `verified: false` y provienen de una unica ejecucion con `temperature=0` y `seed=42`, lo que reduce el margen para comparaciones directas con otros modelos.
- Posible sesgo de cuantizacion: al ser una version cuantizada del modelo base, la calidad final depende del proceso de cuantizacion de HadrianLabs y puede degradarse en tareas de generacion larga o matematicas de alta precision.
- Ausencia de documentacion sobre sesgos y datos de entrenamiento: la model card no describe la composicion del dataset ni posibles sesgos conocidos.
- Riesgo de alucinacion: como cualquier LLM, puede generar contenido plausible pero incorrecto; en codigo, el pass@1 estricto de HumanEval+ (87,2 %) implica errores residuales que deben cubrirse con tests automatizados.
- Contexto largo condicionado: el modo de 136.192 tokens requiere `--kv nvfp4` y se ha validado en una prueba concreta de recuperacion de passkeys (45 de 45 en textos de hasta 134.220 tokens), no en tareas complejas de razonamiento largo.
- Consumo compartido: si la GUI del sistema usa la misma GPU, el propio autor aconseja subir `--vram-reserve-mib` a 512 para evitar fallos.
- Licencias de terceros: la licencia Apache-2.0 del modelo no cubre necesariamente las dependencias del motor Aether ni el uso del modelo base original, que deben revisarse por separado.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/HadrianLabs/Qwen4-35B-A3B-Hadrian-Single-GPU-Aether
- Motor Aether (repositorio): https://github.com/hadrian-labs/aether
- Fork Base de Aether: https://github.com/jesdga95/basalt
- Suite de evaluacion: https://github.com/hadrian-labs/evals
- Version GGUF IQ4: https://huggingface.co/HadrianLabs/Qwen4-35B-A3B-Hadrian-Compact-IQ4-GGUF
- Version Aether 4-bit: https://huggingface.co/HadrianLabs/Qwen4-35B-A3B-Aether
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Instalador Windows: https://raw.githubusercontent.com/hadrian-labs/aether/main/install.ps1
- Instalador Linux: https://raw.githubusercontent.com/hadrian-labs/aether/main/install.sh
