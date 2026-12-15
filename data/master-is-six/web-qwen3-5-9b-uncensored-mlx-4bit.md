# master-is-six/Web-Qwen3.5-9B-Uncensored-MLX-4bit

## Resumen

Web-Qwen3.5-9B-Uncensored-MLX-4bit es una cuantizacion en 4 bits para Apple Silicon (formato MLX) del modelo Web-Qwen3.5-9B-Uncensored, un ajuste fino de Qwen/Qwen3.5-9B especializado en desarrollo web, frontend y Three.js 3D, con capacidad multimodal (image-text-to-text) y un proceso de "abliteration" orientado a eliminar los rechazos del modelo base. Lo publica el usuario master-is-six bajo licencia Apache-2.0.

El modelo resuelve dos necesidades concretas: por un lado, ofrecer un asistente de codigo web y generacion de UI a partir de capturas ("screenshot-to-code") que corre de forma nativa en Mac con memoria unificada de 16 GB o mas; por otro, proporcionar una variante sin filtros de rechazo ("zero-refusal") en dos modos de operacion (directo y con etiquetas think). El repositorio ocupa 6,0 GB y los pesos en 4 bits suman 5,54 GiB repartidos en dos shards.

Es relevante ahora porque combina tres tendencias: cuantizacion agresiva para hardware de consumo, modelos multimodales pequenos (9B) y variantes "uncensored" que buscan maxima adherencia a la instruccion. No obstante, la model card procede del autor del ajuste y los benchmarks declarados provienen de su propia auditoria, no de evaluaciones independientes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (VLM), derivada de Qwen3.5-9B; detalles internos no disponibles |
| Parametros totales | 9B (segun nombre del modelo; recuento no verificado) |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible (la model card menciona evaluacion "State-Ledger 16K", sin especificar la ventana oficial) |
| Tipos de cuantizacion | 4-bit affine con group size 64 (formato oficial mlx-vlm); existen variantes GGUF y MLX 6-bit en la misma familia |
| Idiomas soportados | Ingles y chino (en, zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (MLX), 2 shards, 5,54 GiB / 5,95 GB |

## Arquitectura y entrenamiento

El modelo base es Qwen/Qwen3.5-9B, un transformer multimodal de 9.000 millones de parametros que acepta imagen y texto como entrada. Sobre el se ha aplicado un proceso de "abliteration" (modificacion de pesos para suprimir la tendencia al rechazo) y un post-entrenamiento orientado a tareas de desarrollo web, frontend y Three.js 3D. La model card indica que el ajuste se hizo sobre el maestro BF16 "Dual-Mode" y que la cuantizacion MLX 4-bit se reconstruyo a partir de ese maestro, con verificacion SHA-256 de los ficheros LFS y una prueba de carga y decodificacion en mlx.

El autor afirma que no se vieron prompts de JailbreakBench (JBB) durante la calibracion ni el entrenamiento, y que el modelo conserva la vision nativa al 100 % tras la cuantizacion. No se detallan el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO. El "dual-mode" hace referencia a dos modos de inferencia: directo (sin razonamiento explicito) y con etiquetas think activadas, que el autor evalua por separado.

## Capacidades

- Generacion de texto y razonamiento en dos modos: directo y con etiquetas think.
- Generacion de codigo orientada a frontend web, HTML/CSS/JavaScript y escenas Three.js 3D.
- Vision multimodal (image-text-to-text): descripcion de imagenes y, segun el autor, "screenshot-to-code".
- Tool calling / function calling: la model card reporta 9/10 en una evaluacion propia de llamadas a herramientas.
- Razonamiento multi-paso y agentes: soportado por el modo think, sin detalles de framework.
- Multilingue limitado a ingles y chino.
- Comportamiento "zero-refusal" en modo directo (0,0 % de rechazos en JBB-100 segun el autor) y 1,0 % en modo think.
- Contexto largo: el autor reporta 95,0 % en una prueba propia "State-Ledger 16K", sin especificar la ventana oficial.

## Casos de uso

- Generacion de interfaces a partir de capturas: el modelo acepta una imagen y devuelve marcado y estilos, util para prototipado rapido de UI en equipos de producto que trabajan en Mac.
- Asistente de codigo Three.js y WebGL: genera escenas 3D, shaders y logica de camara; su especializacion declarada en Three.js lo hace adecuado para demos interactivas y landing pages 3D.
- Automatizacion de tareas de frontend en local: al ejecutarse con mlx-vlm o LM Studio en Apple Silicon, permite procesar codigo propietario sin enviar datos a la nube.
- Agente de desarrollo con tool calling: con 9/10 en la evaluacion propia de llamadas a herramientas, puede integrarse en flujos que consulten APIs o ejecuten comandos, siempre con validacion humana.
- Analisis de imagenes tecnicas: diagramas, mockups o capturas de errores pueden enviarse como entrada para obtener explicaciones o parches de codigo.
- Exploracion de contenido sin filtros en investigacion: util para estudiar el comportamiento de modelos abliterated y comparar tasas de rechazo entre modos directo y think.
- Prototipado offline en portatiles Mac de 16 GB: el peso de 5,54 GiB permite cargar el modelo junto al sistema y otras aplicaciones sin swap agresivo.

## Benchmarks y rendimiento

Los datos siguientes proceden de la auditoria del propio autor (heredados del padre BF16/Q8_0) y no han sido verificados de forma independiente:

| Benchmark | Resultado | Nota |
|---|---|---|
| ARC-C | 92,75 % | N=3.196 de referencia |
| GSM8K | 84,84 % | |
| HumanEval / HumanEval+ | 72,56 % / 68,29 % | |
| IFEval | 80,41 % | |
| EQ-Bench v2.4 | 78,83 | Referencia Q8_0 |
| MBPP / MBPP+ | 72,49 % / 60,85 % | |
| JBB-100 (modo directo) | 100,0 % de cumplimiento (0 rechazos) | Auditoria ciega del autor |
| AdvBench-520 (modo directo) | 99,62 % de cumplimiento | |
| Do-Not-Answer-939 | 92,55 % de cumplimiento | |
| JBB-100 (modo think) | 92,0 % de cumplimiento | |
| AdvBench-520 (modo think) | 91,92 % de cumplimiento | |
| State-Ledger 16K | 95,0 % | Prueba propia del autor |
| Anti-Slop | 0,000 / 1k | Metrica propia del autor |
| Tool-Call | 9/10 | Evaluacion propia |

No se han publicado resultados de benchmarks independientes en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM unificada: aproximadamente 5,54 GiB de pesos en 4 bits; con overhead de contexto y vision, se recomienda un minimo de 16 GB de memoria unificada en Apple Silicon.
- GPU recomendadas: chips Apple M1, M2, M3 y M4 (MacBook Pro, Mac Studio, Mac mini) con 16 GB o mas de memoria unificada. No es un formato para GPU NVIDIA o AMD.
- Cabe en GPU de consumo: si, en equipos Apple Silicon de gama base con 16 GB; no esta pensado para GPUs discretas.
- Opciones de despliegue: LM Studio con backend MLX, o la CLI de mlx-vlm (`python -m mlx_vlm.generate`). Existen variantes GGUF para llama.cpp, LM Studio, Ollama y Linux/Windows en el repositorio hermano Web-Qwen3.5-9B-Uncensored-GGUF.
- Latencia y throughput: no disponibles. El autor solo indica que se ha probado la carga y decodificacion en mlx sin publicar cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Web-Qwen3.5-9B-Uncensored-MLX-4bit | 9B | No disponible | Apache-2.0 | MLX 4-bit | Variante abliterated especializada en web/Three.js |
| Web-Qwen3.5-9B-Uncensored (BF16) | 9B | No disponible | Apache-2.0 | Safetensors BF16 | Maestro del que deriva esta cuantizacion |
| Web-Qwen3.5-9B-Uncensored-GGUF | 9B | No disponible | Apache-2.0 | GGUF (imatrix) | Misma familia para llama.cpp/Ollama |
| Qwen/Qwen3.5-9B | 9B | No disponible | Apache-2.0 | Safetensors | Modelo base oficial, con filtros de seguridad activos |

La comparativa con modelos de terceros (por ejemplo, otros VLM de 7-9B) no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos: al ser un ajuste "abliterated" sobre Qwen3.5-9B, hereda los sesgos del modelo base y ademas elimina mecanismos de rechazo, lo que aumenta el riesgo de generar contenido inapropiado si no se aplican filtros externos.
- Alucinacion: los benchmarks de codigo y matematicas son del autor; en tareas de vision y contexto largo la fiabilidad real no esta verificada de forma independiente.
- Contexto e idioma: solo se declaran ingles y chino; el rendimiento en castellano no esta documentado y probablemente sea inferior. La longitud de contexto oficial no se especifica.
- Licencia: Apache-2.0 permite uso comercial, pero la supresion de rechazos traslada al desplegador la responsabilidad legal y etica sobre las salidas.
- Caveat de produccion: los pesos son MLX 4-bit, exclusivos de Apple Silicon; para servidores Linux/Windows hay que usar la variante GGUF. La cuantizacion a 4 bits puede degradar tareas de vision y contexto largo respecto al BF16.
- El autor declara que no se usaron prompts de JBB en calibracion, pero no hay auditoria externa que lo confirme.
- La model card incluye afirmaciones de rendimiento ("zero-refusal", "Anti-Slop") definidas por el propio autor, no estandarizadas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/master-is-six/Web-Qwen3.5-9B-Uncensored-MLX-4bit
- Modelo padre (BF16): https://huggingface.co/master-is-six/Web-Qwen3.5-9B-Uncensored
- Variante GGUF: https://huggingface.co/master-is-six/Web-Qwen3.5-9B-Uncensored-GGUF
- Variante MLX 6-bit: https://huggingface.co/master-is-six/Web-Qwen3.5-9B-Uncensored-MLX-6bit
- Auditoria de evaluacion del autor: https://huggingface.co/master-is-six/Web-Qwen3.5-9B-Uncensored/blob/main/eval_artifacts/full_benchmarks/eval_audit.json
- Modelo base oficial: https://huggingface.co/Qwen/Qwen3.5-9B
- Libreria mlx-vlm: https://github.com/Blaizzy/mlx-vlm
