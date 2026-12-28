# divinetribe/MiMo-V2.6-9B-MLX-4bit

## Resumen

MiMo-V2.6-9B-MLX-4bit es una cuantizacion de 4 bits en formato MLX del checkpoint XiaomiMiMo/MiMo-V2.6-Distill-Qwen-9B, publicada por el usuario divinetribe para su ejecucion nativa en Apple Silicon con la libreria mlx-vlm. El modelo original lo desarrolla el equipo Xiaomi MiMo y se construye mediante ajuste supervisado (SFT) de Qwen3.5-9B sobre datos generados por MiMo que cubren programacion, tareas de agente, codigo visual y ciberseguridad. Se trata, por tanto, de un modelo multimodal de tipo image-text-to-text con 9.400 millones de parametros y licencia MIT.

La relevancia de esta publicacion concreta es practica: mantiene intacta la torre de vision y reduce el peso a aproximadamente 5,059 bits por peso en precision mixta (con capas sensibles en mayor precision), con group size 64 y un tamano de repositorio de 6,0 GB. Esto lo hace desplegable en maquinas Apple Silicon de 8 GB de memoria unificada, algo inviable en las versiones bf16 o de 8 bits del mismo autor. El resultado permite lectura de imagenes y generacion de codigo en local sin GPU dedicada ni servicios en la nube.

El modelo base declara soporte para razonamiento agentico, tool calling y lectura de imagenes dentro de un unico checkpoint de ~9B, lo que lo posiciona como alternativa ligera frente a modelos multimodales de mayor escala. No se dispone de informacion publicada sobre el numero de tokens de entrenamiento ni sobre la longitud de contexto de esta version.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (torre de vision qwen3_5_vision + decodificador de texto qwen3_5_text) |
| Parametros totales | 9,4B |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MLX 4-bit con precision mixta (5,059 bits por peso), group size 64; el autor ofrece tambien bf16 y 8-bit |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (MLX) |
| Tamano del repositorio | 6,0 GB |
| Libreria de inferencia | mlx-vlm |

## Arquitectura y entrenamiento

El checkpoint deriva de Qwen3.5-9B, un modelo de la familia Qwen3.5 con arquitectura de tipo conditional generation: una torre visual independiente (qwen3_5_vision) que codifica las imagenes de entrada y alimenta a un decodificador de texto (qwen3_5_text) de 9,4B parametros. La ficha del cuantizador no detalla el numero de capas, el tipo de atencion ni la dimension del estado oculto, por lo que esos datos se consideran no disponibles.

El entrenamiento del modelo original se realizo en dos etapas: partiendo de Qwen3.5-9B, el equipo Xiaomi MiMo aplico SFT supervisado sobre datos generados por modelos de la propia familia MiMo, cubriendo dominios de codigo, tareas agenticas generales, codigo visual y ciberseguridad. La ficha del modelo base cita el informe tecnico MiMo-V2.6 con el titulo "Scaling Reinforcement Learning Towards Self-Improvement" (Xiaomi MiMo Team, 2026), por lo que cabe esperar componentes de aprendizaje por refuerzo en la fase del modelo fuente, aunque la ficha del cuantizador no detalla su uso especifico ni los datos de DPO o RLHF empleados.

El trabajo realizado por divinetribe se limita a la cuantizacion a 4 bits en MLX, conservando la torre de vision sin cuantizar en las capas sensibles para no degradar la capabilidad visual. El autor indica que la version 4-bit paso la misma prueba de lectura de pose que las variantes bf16 y 8-bit, y que la descripcion de la figura se mantuvo fiel, por lo que la compresion no destruyo la percepcion visual.

## Capacidades

- Generacion de texto y codigo, heredada de Qwen3.5-9B.
- Comprension de imagenes: descripcion de escenas, lectura de figuras humanas y poses, identificacion de objetos con relacion espacial.
- Generacion de texto alternativo (alt-text) para imagenes de producto y de interfaz de usuario.
- Lectura de capturas de pantalla y conversion a codigo.
- Soporte de tareas agenticas y multi-step, segun la documentacion del modelo base.
- Soporte de tool calling y function calling, segun los tags del modelo.
- Capacidades de ciberseguridad por su inclusion en los datos de entrenamiento del checkpoint original.
- Razonamiento sobre entradas mixtas texto-imagen a traves del chat template de mlx-vlm.
- Modo solo texto mediante num_images=0 en la llamada de mlx-vlm.

## Casos de uso

- Control de calidad de animaciones y motores de captura de movimiento: el modelo analiza fotogramas con la figura objetivo superpuesta sobre la escena real y verifica si la pose es anatomicamente plausible, si el numero de extremidades es correcto y si hay articulaciones alineadas mal. Es util porque la ficha documenta este flujo de forma explicita con un ejemplo real.
- Generacion de texto alternativo accesible: el modelo describe imagenes de producto e interfaces de usuario en castellano o en otros idiomas, a partir de la descripcion de elementos visibles y su disposicion.
- Conversion de capturas de pantalla a codigo: para prototipos rapidos de interfaces, el modelo lee pantallas y escribe el HTML o el componente equivalente, algo que encaja con los tags code y vision.
- Asistente agentico en local para desarrolladores: con soporte de tool calling y de tareas multi-step, puede orquestar llamadas a herramientas (busqueda de ficheros, ejecucion de comandos, consultas a APIs) en un bucle de razonamiento sobre un entorno Apple Silicon sin depender de la nube.
- Revision y reparacion de codigo en CI/CD: la ficha cita 61,1 en SWE-bench Verified (avg@3), lo que indica capacidad para resolver incidencias de GitHub con pruebas ocultas; puede integrarse en un pipeline para sugerir parches y abrir pull requests.
- Analisis de capturas en ciberseguridad y auditoria: revisar capturas de alertas, paneles o informes con evidencia visual y explicar el contenido en lenguaje natural, dado el dominio de ciberseguridad presente en el entrenamiento.
- Asistencia en entornos de desarrollo para maquinas de 8 GB: mediante mlx-vlm en un Mac Air, permite depurar codigo y leer diagramas o capturas de error sin GPU dedicada.
- Analisis automatico de imagenes medicas o tecnicas sencillas, como conteo de objetos o deteccion de elementos anómalos en fotografias, aunque su uso en entornos sensibles requiere validacion humana.

## Benchmarks y rendimiento

| Benchmark | MiMo-V2.6-Distill-Qwen-9B (SFT) | Modelo base Qwen3.5-9B | Metrica |
|---|---|---|---|
| SWE-bench Verified | 61,1 | 60,0 | avg@3 |

Estos valores proceden del informe tecnico de MiMo-V2.6 y de la ficha del cuantizador. El autor subraya que las metricas adicionales del informe (MiMo Code, MiMo Visual Coding) corresponden a conjuntos de evaluacion internos del equipo autor, no a tableros externos, y que la cuantizacion a 4 bits introduce variaciones pequeñas en las puntuaciones. No hay datos publicados de este checkpoint cuantizado frente a otros modelos en MMLU, HumanEval o GSM8K en la informacion disponible.

## Requisitos de hardware

- VRAM o memoria unificada estimada: aproximadamente 6 GB de peso en cuantizacion 4 bits; con overhead de contexto y KV cache, prever entre 7 y 8 GB en maquinas de memoria unificada.
- GPU compatibles: Apple Silicon (M1, M2, M3 y M4, sus variantes Pro, Max y Ultra) mediante MLX. El autor menciona maquinas de 8 GB como objetivo minimo.
- Cabe en GPU de consumo: si, en Macs con 8 GB o mas de memoria unificada; en tarjetas NVIDIA, esta publicacion en MLX no es directamente ejecutable sin reconvertir a otro formato.
- Despliegue: mlx-vlm es la libreria de referencia. En el ecosistema MLX tambien puede servir mlx-lm para la parte de texto cuando no se usan imagenes. Para otros entornos existe la version GGUF del ecosistema (no listada en esta ficha) y las versiones bf16 y 8-bit del mismo autor en Hugging Face.
- Latencia y throughput: no disponible. El tiempo de generacion dependera del chip Apple Silicon y de la longitud del contexto; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Vision | Benchmark destacado | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| MiMo-V2.6-9B-MLX-4bit (esta ficha) | 9,4B | no disponible | si | 61,1 en SWE-bench Verified (avg@3, modelo fuente) | MIT | Hugging Face, formato MLX |
| MiMo-V2.6-9B-MLX-8bit | 9,4B | no disponible | si | no disponible | MIT | Hugging Face, formato MLX |
| MiMo-V2.6-9B-MLX-bf16 | 9,4B | no disponible | si | no disponible | MIT | Hugging Face, formato MLX |
| Qwen3.5-9B (modelo base original) | 9B | no disponible | no | 60,0 en SWE-bench Verified | no disponible en esta ficha | Hugging Face |

La comparativa con otros modelos de la misma categoria (tamano 9B y capacidades agenticas) no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion a 4 bits degrada la precision de forma leve pero real: el autor indica que la puntuacion exacta de SWE-bench puede variar respecto a 61,1.
- Solo es ejecutable en Apple Silicon con MLX; en Linux o Windows con GPU NVIDIA o AMD no se puede cargar directamente sin recuantizar.
- La longitud de contexto no esta declarada en la ficha del modelo; hay que consultar la configuracion del checkpoint o la ficha del modelo base antes de usarlo en tareas de ventana larga.
- Los idiomas soportados no estan disponibles; no hay garantia de calidad en castellano u otros idiomas fuera del ingles, y conviene evaluarlo antes de produccion.
- Riesgo de alucinacion: el propio ejemplo de vision muestra que el modelo describe la pose con una precision que puede resultar ambigua ("la alineacion exacta de articulaciones es algo ambigua"); conviene validar sus salidas en tareas criticas.
- En la prueba de pose, todas las variantes (bf16, 8-bit y 4-bit) colocaron los brazos abajo en lugar de en posicion de guardia; el autor lo atribuye al modelo, no a la cuantizacion, y es una limitacion a tener en cuenta en aplicaciones de deportes de contacto.
- Licencia MIT: permite uso comercial y modificacion, pero sin garantia expresa de idoneidad; conviene conservar los avisos de copyright y revisar las atribuciones al modelo base de Qwen.
- El modelo esta dirigido a uso en local y no se ha auditado para entornos regulados (salud, finanzas, seguridad critica); su uso en esos contextos requiere validacion humana y controles propios.
- Al ser un checkpoint cuantizado por un tercero, la trazabilidad del proceso y la reproducibilidad de sus resultados dependen de las versiones de mlx-vlm y del peso original.

## Enlaces

- Repositorio del modelo en Hugging Face: https://huggingface.co/divinetribe/MiMo-V2.6-9B-MLX-4bit
- Modelo base (Xiaomi MiMo): https://huggingface.co/XiaomiMiMo/MiMo-V2.6-Distill-Qwen-9B
- Organizacion Xiaomi MiMo: https://huggingface.co/XiaomiMiMo
- Modelo Qwen3.5-9B: https://huggingface.co/Qwen/Qwen3.5-9B
- Version bf16 del cuantizador: https://huggingface.co/divinetribe/MiMo-V2.6-9B-MLX-bf16
- Version 8-bit del cuantizador: https://huggingface.co/divinetribe/MiMo-V2.6-9B-MLX-8bit
- Perfil del autor en Hugging Face: https://huggingface.co/divinetribe
- GitHub del autor (proyecto claude-code-local): https://github.com/nicedreamzapp/claude-code-local
- Libreria mlx-vlm: https://github.com/Blaizzy/mlx-vlm
- SWE-bench: https://www.swebench.com/
