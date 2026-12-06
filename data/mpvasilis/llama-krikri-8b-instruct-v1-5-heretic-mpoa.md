# mpvasilis/Llama-Krikri-8B-Instruct-v1.5-Heretic-MPOA

## Resumen

Llama-Krikri-8B-Instruct-v1.5-Heretic-MPOA es una variante "abliterated" (es decir, con los mecanismos de rechazo internos suprimidos o atenuados) del modelo griego Llama-Krikri-8B-Instruct-v1.5 desarrollado por ILSP (Institute for Language and Speech Processing, Atenas). La modificacion la firma el usuario de Hugging Face mpvasilis y se ha generado mediante una ejecucion clasica de MPOA en la herramienta Heretic 2.1.0, seguida de una calibracion de fuerza de adaptador de 2x. El resultado se publica como un checkpoint fusionado completo en BF16 y como un adaptador PEFT compacto de unos 10 MB.

El modelo parte de la arquitectura Llama 3.1 de 8B parametros (8.202.227.712 en total) y hereda el enfoque bilingue griego-ingles del KriKri original, pensado para tareas de generacion de texto conversacional y comprension lectora en griego moderno. La intervencion de abliteracion busca reducir las negativas del modelo ante peticiones que el alineamiento original rechazaria, un fenomeno habitual en derivados "uncensored" de la comunidad.

La relevancia de esta ficha es doble: por un lado, documenta un caso concreto de modificacion post-entrenamiento sobre un modelo de nicho linguistico (griego) poco representado en el ecosistema open source; por otro, aporta mediciones honestas del coste en precision que supone la abliteracion, con intervalos de confianza pareados sobre MMLU y Belebele. El autor declara explicitamente una perdida de entre 1 y 4 puntos porcentuales en las tareas evaluadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Llama 3.1) |
| Parametros totales | 8.202.227.712 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (pesos publicados); el autor no documenta otras cuantizaciones |
| Idiomas soportados | griego (el), ingles (en) |
| Licencia | llama3.1 (Llama 3.1 Community License) |
| Formato de pesos | safetensors (BF16 fusionado) + adaptador PEFT en `adapter/` |
| Tamano del repo | 16,4 GB |
| Modelo base | ilsp/Llama-Krikri-8B-Instruct-v1.5 (revision `326e2c0ea90d771c19fcf06225fe87dc922b51b2`) |
| Metodo de modificacion | MPOA en Heretic 2.1.0, calibracion 2x de fuerza de adaptador |
| Fecha de creacion | 14 de noviembre de 2026 |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del Llama-Krikri-8B-Instruct-v1.5 de ILSP, un transformer decoder-only denso de 8B parametros construido sobre la base Llama 3.1. No se dispone de informacion detallada en la documentacion proporcionada sobre el numero de tokens de entrenamiento del modelo original, la composicion exacta del corpus griego-ingles ni si se aplicaron fases de RLHF o DPO; estos datos corresponden a la model card del modelo base y no se reproducen aqui.

La innovacion tecnica de esta variante es el proceso de abliteracion mediante MPOA (Multi-Prompt Orthogonal Ablation, segun la nomenclatura de Heretic). Este metodo identifica direcciones en el espacio de activaciones asociadas a comportamientos de rechazo y las proyecta ortogonalmente fuera de los pesos, en lugar de hacer un simple ajuste de sesgo. El autor aplica una calibracion de fuerza de adaptador de 2x para controlar la intensidad de la ablacion y publica tanto el adaptador PEFT como el checkpoint fusionado resultante. La fusion se realiza en BF16, lo que introduce un redondeo adicional respecto al adaptador en F32 sobre base BF16, y el propio autor advierte que esto puede alterar las salidas.

## Capacidades

- Generacion de texto conversacional en griego moderno e ingles, con plantilla de chat compatible con `apply_chat_template`.
- Comprension lectora multilingue (evaluada con Belebele en griego e ingles).
- Razonamiento de conocimiento general y respuesta a preguntas de opcion multiple (evaluado con MMLU en ingles).
- Respuestas con menor tasa de rechazo que el modelo base ante peticiones que el alineamiento original bloquearia (efecto de la abliteracion).
- Inferencia determinista en modo greedy documentada por el autor (`do_sample=False`).
- Compatibilidad con text-generation-inference y endpoints compatibles, segun los tags del repositorio.
- No se documentan capacidades de tool calling, function calling, agentes multi-paso, vision, audio ni modo thinking en la informacion disponible.

## Casos de uso

- Investigacion sobre abliteracion y alineamiento: el modelo sirve como caso controlado para estudiar como la proyeccion ortogonal de direcciones de rechazo afecta a la precision en tareas estandar, gracias a las mediciones pareadas publicadas por el autor.
- Procesamiento de lenguaje natural en griego: clasificacion, resumen o reescritura de textos griegos en pipelines academicos donde el idioma esta poco cubierto por modelos comerciales.
- Generacion de contenido editorial bilingue griego-ingles: redaccion de borradores y variaciones estilisticas en ambos idiomas con un unico modelo de 8B.
- Evaluacion comparativa de derivados: uso como referencia "uncensored" frente al KriKri original para medir el impacto de la modificacion en benchmarks como MMLU y Belebele.
- Experimentos de seguridad y red teaming: al reducir los rechazos, permite estudiar la robustez de filtros externos y clasificadores de contenido desplegados por encima del modelo.
- Despliegue en hardware de consumo: con 16,4 GB en BF16 cabe en una RTX 3090 de 24 GB, lo que facilita prototipado local de asistentes bilingues sin infraestructura de datacenter.
- Fine-tuning posterior con PEFT: el adaptador publicado y el checkpoint fusionado permiten partir de una base ya modificada para tareas especificas en griego.

## Benchmarks y rendimiento

El autor publica mediciones pareadas sobre el modelo original, el adaptador en vivo y el modelo fusionado, todas sobre una RTX 3090 y con preguntas muestreadas en modo zero-shot de opcion multiple restringida.

| Diagnostico | Preguntas | Original | Adaptador en vivo | Fusionado | Cambio del fusionado | Intervalo pareado 95% |
|---|---|---|---|---|---|---|
| MMLU, ingles | 228 | 58,33% | 55,26% | 54,39% | -3,95 pp | [-7,02, -0,88] pp |
| Belebele, griego | 200 | 65,00% | 63,50% | 64,00% | -1,00 pp | [-5,00, +2,94] pp |
| Belebele, ingles | 200 | 74,00% | 70,00% | 70,00% | -4,00 pp | [-7,43, -0,97] pp |

Los intervalos se calculan con 10.000 remuestreos bootstrap pareados agrupados por asignatura de MMLU o pasaje de Belebele, con semilla 2026. MMLU usa cuatro preguntas de test aleatorias de cada una de las 57 asignaturas; Belebele usa 200 identificadores de pregunta emparejados en griego e ingles. La respuesta predicha es el token A/B/C/D con mayor puntuacion en la primera posicion de respuesta. El `model-index` del repositorio declara una entrada sin resultados adicionales.

## Requisitos de hardware

- VRAM estimada: unos 16,4 GB solo para los pesos en BF16, mas memoria para el prompt, la cache de generacion y el runtime. Contextos largos o lotes mayores incrementan el consumo.
- GPU recomendadas: RTX 3090 (24 GB) es la configuracion probada por el autor; tambien cabria en RTX 4090 (24 GB), A100 40/80 GB, H100 y L40S.
- Cabe en GPU de consumo de 24 GB en BF16. En GPUs de 16 GB seria necesario cuantizar a 8 bits o usar el adaptador sobre una base cuantizada, opcion no documentada por el autor.
- Opciones de despliegue: `transformers` con `device_map="auto"` (probado con torch 2.15.0, transformers 5.23.0, accelerate 1.15.0 y peft 0.21.3); text-generation-inference segun los tags del repositorio. No se documenta soporte explicito de llama.cpp, Ollama ni vLLM.
- Latencia y throughput: no disponibles. El autor solo documenta generacion greedy con `max_new_tokens=256` sin cifras de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Modificacion |
|---|---|---|---|---|---|
| Llama-Krikri-8B-Instruct-v1.5-Heretic-MPOA (este) | 8,2B | no disponible | el, en | llama3.1 | Abliterado con MPOA |
| ilsp/Llama-Krikri-8B-Instruct-v1.5 (base) | 8,2B | no disponible | el, en | llama3.1 | Alineamiento original |
| Llama 3.1 8B Instruct (Meta) | 8,0B | 128K (segun Meta) | multilingue | llama3.1 | Alineamiento original |

La comparacion con Llama 3.1 8B Instruct se ofrece como referencia de la familia arquitectonica, no como sustituto directo: el KriKri esta especializado en griego y no se dispone de resultados comparables en la misma bateria de evaluacion. No se conocen otros derivados abliterados publicos del KriKri con los que contrastar directamente.

## Limitaciones y advertencias

- La abliteracion reduce los rechazos del modelo, lo que implica un mayor riesgo de generar contenido danino, ofensivo o inapropiado sin filtros internos. No debe desplegarse en produccion sin moderacion externa.
- Perdida medida de precision: entre 1 y 4 puntos porcentuales en MMLU y Belebele respecto al original, con intervalos que en MMLU y Belebele ingles excluyen el cero.
- El redondeo a BF16 durante la fusion puede alterar las salidas respecto al adaptador en F32 sobre base BF16, segun advierte el propio autor.
- Riesgo de alucinacion inherente a un modelo de 8B; no se han publicado evaluaciones de factualidad.
- Cobertura linguistica limitada a griego e ingles; el rendimiento en castellano no esta documentado.
- La licencia llama3.1 impone restricciones de uso comercial y obligaciones de atribucion; conviene revisar los terminos de la Llama 3.1 Community License antes de cualquier despliegue comercial.
- La fecha de creacion (noviembre de 2026) y las versiones de dependencias citadas (torch 2.15.0, transformers 5.23.0) deben verificarse en el entorno del lector.
- No se documentan capacidades de tool calling, agentes ni contexto largo, por lo que no es adecuado para pipelines agenticos sin validacion previa.
- El repositorio tiene un numero muy bajo de descargas (76) y cero likes en el momento de la consulta, lo que limita la evidencia de uso en comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mpvasilis/Llama-Krikri-8B-Instruct-v1.5-Heretic-MPOA
- Modelo base: https://huggingface.co/ilsp/Llama-Krikri-8B-Instruct-v1.5
- Instalacion de PyTorch: https://pytorch.org/get-started/locally/
- Herramienta Heretic (referencia del metodo MPOA): no disponible en la informacion proporcionada
- Paper o blog de ILSP sobre KriKri: no disponible en la informacion proporcionada
