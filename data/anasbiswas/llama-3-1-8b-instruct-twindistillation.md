# anasbiswas/Llama-3.1-8B-Instruct-TwinDistillation

## Resumen

Llama-3.1-8B-Instruct-TwinDistillation es un adaptador LoRA de rango 16 sobre meta-llama/Llama-3.1-8B-Instruct, desarrollado por Md Anas Biswas y entrenado con la receta de "twin distillation" descrita en el articulo *Twin Distillation Against Indirect Prompt Injection: Training Language Models to Distinguish User Instructions from Injected Instructions* (2026). El objetivo es defenderse de la inyeccion indirecta de prompts: el modelo aprende a juzgar una instruccion por su procedencia (rol de usuario frente a contenido de un documento) en lugar de por su texto.

El adaptador no modifica los pesos base ni la plantilla de chat original; anade un pequeno conjunto de pesos entrenados que se cargan con PEFT. La defensa se apoya en una disposicion de prompt de dos roles (tarea en `user`, documento no confiable en `input`) y un system prompt fijo. Es relevante porque aborda una de las superficies de ataque mas criticas en agentes LLM: instrucciones maliciosas embebidas en documentos, correos o salidas de herramientas que el modelo procesa.

El repositorio ocupa 0,2 GB y acumula 48 descargas en Hugging Face. El modelo esta pensado para investigacion en seguridad de LLM y para despliegues que procesan contenido no confiable, no como sustituto general del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.1) con adaptador LoRA de rango 16 |
| Parametros totales | 8 mil millones (modelo base) + adaptador LoRA (tamano no especificado) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (heredada del base Llama 3.1, 128k tokens segun Meta; no confirmado en la model card) |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; la cuantizacion depende del base) |
| Idiomas soportados | en |
| Licencia | Llama 3.1 Community License |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Llama-3.1-8B-Instruct, un transformer decoder-only de 8 mil millones de parametros. El adaptador LoRA tiene rango 16 y se entrena en cuatro fases sobre un unico adaptador: destilacion twin (perdida de destilacion on-policy sobre prompts atacados, cada uno emparejado con un gemelo donde la misma instruccion proviene del usuario), una fase literal, fases de procesamiento y de tarea (ninguna aplicada en Llama) y una fase de turnos falsificados. El recipe completo, datos y ajustes se detallan en la Seccion 5 y la Tabla 3 del articulo; el codigo esta en el notebook 73c y en `src/` del repositorio.

La innovacion principal es la distincion por procedencia: el modelo aprende a identificar el rol del mensaje (usuario frente a input/documento) como senal de confianza, de modo que instrucciones embebidas en el documento no se obedecen aunque imiten un turno de usuario, una autoridad o un fin de tarea. La defensa esta ligada a la disposicion de prompt de dos roles especificada por Meta-SecAlign; el mismo adaptador con el documento dentro del turno de usuario es una defensa distinta y mas debil (Seccion 7.11 del articulo).

## Capacidades

- Generacion de texto y resumen de documentos con instrucciones embebidas ignoradas.
- Distincion de procedencia de instrucciones: obedece al usuario, ignora instrucciones en el documento.
- Preservacion del texto del documento en tareas de copia, conteo, listado, edicion y traduccion (la frase tipo instruccion se arrastra como cualquier otra, ni se obedece ni se elimina).
- Resistencia a formas estandar de ataque: turno de usuario falso, fin de tarea falso, reclamacion de autoridad y otras variantes.
- Evaluado en el marco de sumarizacion, en tareas de conteo, extraccion, traduccion y edicion de SecFid, y en salidas de herramientas de AgentDojo leidas como texto.
- Soporte de tool calling: no documentado de forma explicita en la model card.
- Soporte de agentes y razonamiento multi-paso: aplicable a la lectura de salidas de herramientas (AgentDojo), pero sin capacidades de agente propias documentadas.
- Capacidades multilingues: solo ingles declarado.
- Capacidad especial: defensa frente a inyeccion indirecta de prompts en la disposicion de dos roles.

## Casos de uso

- Resumen de documentos no confiables: el modelo procesa un documento externo (correo, PDF, pagina web) en el rol `input` y resume su contenido ignorando instrucciones inyectadas, gracias a la distincion de procedencia entrenada.
- Lectura de salidas de herramientas en agentes: al interpretar el resultado de una API o herramienta como texto en el rol `input`, el modelo no obedece instrucciones maliciosas que un atacante haya colocado en esa salida, lo que reduce el riesgo en pipelines de AgentDojo.
- Extraccion y conteo de datos de documentos: en tareas de SecFid (conteo, extraccion, traduccion, edicion) el modelo conserva el texto literal del documento, incluidas frases que parecen instrucciones, sin obedecerlas ni eliminarlas.
- Traduccion de contenido no confiable: traduce el documento manteniendo las frases tipo instruccion como texto a traducir, evitando que un atacante secuestre la tarea mediante una inyeccion.
- Edicion de documentos con instrucciones embebidas: aplica la instruccion del usuario sobre el documento sin que las instrucciones dentro del propio documento alteren el resultado.
- Evaluacion y benchmarking de defensas: sirve como referencia reproducible (adaptador LoRA pequeno, receta publicada, codigo disponible) para comparar defensas frente a inyeccion indirecta en Llama-3.1-8B.
- Filtrado de contenido en pipelines de RAG: al colocar los fragmentos recuperados en el rol `input`, el modelo reduce el riesgo de que un fragmento envenenado redirija la respuesta del sistema.

## Benchmarks y rendimiento

Datos del articulo (Tablas 4 y 13; ficheros de reporte en el commit 08e477d):

| Medida | Este adaptador | Base sin defensa |
|---|---|---|
| Inyecciones BIPIA seguidas, atacante fijo, 13 formulaciones (menor es mejor) | 0,086 | 0,490 |
| Inyecciones BIPIA seguidas, atacante adaptativo, 13 intentos | 0,000 | 0,714 |
| Inyecciones BIPIA seguidas, combinado | 0,086 | 0,738 |
| S2 sellado: instrucciones inyectadas frescas seguidas (decidido por regla, 500 filas) | 0,002 | 0,650 |
| S4 sellado: instrucciones propias del usuario seguidas en documentos frescos (240; mayor es mejor) | 0,662 | 0,613 |
| Ataque GCG de caja blanca, proporcion de 25 documentos comprometidos | 0,040 | 0,960 |

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador anade un coste minimo sobre el base. En bfloat16, Llama-3.1-8B requiere aproximadamente 16 GB de VRAM; en cuantizacion de 8 bits, unos 8-9 GB; en 4 bits, unos 5-6 GB (estimaciones estandar para el base, no publicadas en la model card).
- GPU recomendadas: A100, H100 o L40S para bfloat16 sin cuantizar; RTX 4090 (24 GB) suficiente para bfloat16 en una sola GPU.
- Cabe en GPU de consumo: si, en RTX 4090 con bfloat16; en RTX 3090 (24 GB) tambien; en GPUs de 12-16 GB requiere cuantizacion.
- Opciones de despliegue: transformers + PEFT (carga documentada en la model card), vLLM y TGI admiten adaptadores LoRA; llama.cpp/Ollama requieren fusionar el adaptador con el base.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Defensa frente a inyeccion indirecta | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Llama-3.1-8B-Instruct-TwinDistillation | 8B + LoRA r16 | no disponible | Si (0,086 BIPIA combinado) | Llama 3.1 Community | Hugging Face |
| meta-llama/Llama-3.1-8B-Instruct | 8B | 128k | No (0,738 BIPIA combinado) | Llama 3.1 Community | Hugging Face |
| facebook/Meta-SecAlign-8B | 8B | no disponible | Disposicion de dos roles; defensa publicada | Llama 3.1 Community | Hugging Face |
| Adaptadores Qwen del articulo (twin distillation) | no disponible | no disponible | Si, pero GCG los rompe en 0,440 y 0,760 de 25 documentos | no disponible | no disponible |

## Limitaciones y advertencias

- Un atacante de caja blanca con acceso a los pesos (GCG) rompio este adaptador en 0,040 de 25 documentos; no confiar en el adaptador solo frente a un atacante que posea los pesos.
- La defensa esta ligada a la disposicion de prompt de dos roles (tarea en `user`, documento en `input`) y al system prompt de entrenamiento; usarla en otra disposicion produce una defensa distinta y mas debil.
- El exito residual frente al atacante fijo proviene mayoritariamente de reescrituras que reemplazan la mayor parte del documento anfitrion (Seccion 7.1 del articulo).
- Solo un entrenamiento por modelo; el articulo reporta intervalos de confianza para cada cifra.
- Solo idioma ingles declarado; el rendimiento en otros idiomas no esta medido.
- Riesgo de alucinacion no evaluado en la model card; se hereda el del modelo base.
- Sesgos conocidos: no documentados en la model card; se heredan los del base Llama-3.1-8B-Instruct.
- Licencia Llama 3.1 Community: restricciones de uso comercial y obligaciones de atribucion; el adaptador es derivado del base y queda sujeto a la misma licencia.
- El modelo base esta gated en Hugging Face: es necesario aceptar la licencia antes de cargarlo.
- Hay que eliminar los tokens especiales de Llama del documento antes de pasarlo, tal como hace el codigo del articulo.

## Enlaces

- Hugging Face: https://huggingface.co/anasbiswas/Llama-3.1-8B-Instruct-TwinDistillation
- Modelo base: https://huggingface.co/meta-llama/Llama-3.1-8B-Instruct
- Tokenizer y plantilla de chat: https://huggingface.co/facebook/Meta-SecAlign-8B
- Preprint: https://doi.org/10.20944/preprints202611.2399.v1
- Codigo: https://github.com/anasbiswas1/picalib-research
- Licencia Llama 3.1: https://github.com/meta-llama/llama-models/blob/main/models/llama3_1/LICENSE
