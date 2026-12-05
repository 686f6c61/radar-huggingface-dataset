# DevHunterAI/RubiCoder-10K

## Resumen

RubiCoder-10K, tambien denominado PyMicro-Expert (PME), es un sistema hibrido para asistencia en Python desarrollado por DevHunterAI. No es un modelo de lenguaje convencional: combina un sistema experto simbolico (analisis AST, 18 reglas regex anti-patron, 245 plantillas de codigo y un emparejador ponderado por IDF) con un nucleo neural minimo de tipo GRU que cuenta con solo 9.981 parametros. El objetivo declarado es ofrecer asistencia Python especifica con un consumo de recursos aproximadamente 1000 veces menor que un enfoque clasico basado en modelos grandes.

El modelo esta pensado para un publico turco-hablante (turco como idioma principal, con soporte funcional en ingles) y resuelve tareas acotadas: seleccion de plantillas de codigo, deteccion de errores comunes y refactorizacion basica. Su relevancia radica en la filosofia de diseno: en lugar de intentar predecir reglas deterministas de Python con un modelo probabilistico, delega esas decisiones en una capa simbolica y reserva el componente neural unicamente para desambiguar entre candidatos.

Con una licencia MIT y un tamano de repositorio practicamente nulo (0.0 GB), es un caso de estudio de arquitecturas hibridas simbolico-neuronales para dominios restringidos, mas que una alternativa a los asistentes de codigo generativos de gran escala.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida: sistema experto simbolico (router regex + AST + plantillas) + nucleo neural GRU de 2 capas |
| Parametros totales | 9.981 (solo el nucleo neural; la capa simbolica tiene 0 parametros) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (depende de la entrada procesada por el router y el AST) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Turco (principal) e ingles |
| Licencia | MIT |
| Formato de pesos | safetensors (model.safetensors) + config.json |

Desglose de parametros del nucleo neural:

| Capa | Parametros |
|---|---|
| Embedding (256→16) | 4.096 |
| GRU capa 1 (16→13) | 1.209 |
| GRU capa 2 (13→13) | 1.092 |
| Linear (13→256) | 3.584 |
| Total | 9.981 |

## Arquitectura y entrenamiento

La arquitectura se organiza en tres etapas. Un router basado en reglas (regex y AST, sin parametros) clasifica la entrada en tres rutas: analisis sintactico, analisis semantico y estilo. La capa simbolica realiza analisis AST (deteccion de riesgo de NameError, argumentos mutables por defecto, recursion infinita, bucles `while True` sin `break`, imports no utilizados), aplica 18 reglas regex anti-patron y dispone de 245 plantillas de codigo con un emparejador ponderado por IDF que incluye truncado de sufijos turcos y una tabla de alias TR/EN. El nucleo neural GRU (embedding de 256 a 16, dos capas GRU de 16→13 y 13→13, y una capa lineal de 13→256) solo interviene en peticiones ambiguas, donde selecciona una plantilla del top-8 de candidatos generado por la capa simbolica. Finalmente, un validador ejecuta `compile()` sobre el codigo generado para comprobar su sintaxis.

No se dispone de informacion sobre el volumen de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO. La model card menciona un script `train.py` para reentrenar el nucleo neural, pero no detalla el procedimiento ni los datos empleados. El propio autor reconoce que el nucleo neural por si solo alcanza aproximadamente un 50 % de top-1 con un vocabulario hash de 256 cubos y 245 clases, motivo por el cual la decision final es hibrida: la capa simbolica actua como primaria y la neural como desempate.

## Capacidades

- Seleccion de plantillas de codigo Python a partir de peticiones en lenguaje natural (turco o ingles), entre un catalogo de 245 plantillas.
- Deteccion de errores y anti-patrones mediante analisis AST y 18 reglas regex.
- Depuracion de fragmentos de codigo pegados por el usuario (modo `hata ayikla`).
- Sugerencia de refactorizacion sobre codigo existente (modo `iyilestir`).
- Resumen o explicacion de codigo (modo `acikla`).
- Validacion sintactica del codigo generado mediante `compile()`.
- Etiquetado transparente de cada decision como simbolica o neural.
- No soporta tool calling ni function calling.
- No dispone de modo de razonamiento multi-paso ni capacidades de agente.
- No tiene vision ni audio.

## Casos de uso

- Asistencia interactiva en REPL para desarrolladores turcos: el CLI `rubicoder.py` permite consultas como "json dosyasi oku" o "iki listenin kesisimini bul" y devuelve plantillas de codigo listas para usar, con la ventaja de que las peticiones se entienden en turco coloquial.
- Deteccion de errores en revision de codigo: al pegar un fragmento, el analisis AST identifica riesgos como argumentos mutables por defecto o bucles infinitos sin salida, util como primera pasada en pipelines de linting ligeros.
- Refactorizacion guiada en entornos educativos: el modo de mejora sugiere reescrituras sobre codigo del alumno, y el etiquetado simbolico/neural permite explicar por que se propone cada cambio.
- Generacion de esqueletos de codigo en docencia: las 245 plantillas cubren patrones comunes (lectura de JSON, interseccion de listas, ejecucion paralela con thread pool), lo que permite a estudiantes partir de estructuras correctas.
- Despliegue en entornos con recursos minimos: con menos de 10.000 parametros y una capa simbolica sin pesos, el sistema puede ejecutarse en CPU, contenedores pequenos o dispositivos embebidos donde un LLM no es viable.
- Explicacion de codigo para documentacion interna: el modo de resumen genera descripciones breves de fragmentos, aprovechable en herramientas de documentacion automatizada de baja criticidad.
- Filtro previo en pipelines de CI: la validacion con `compile()` y las reglas anti-patron pueden integrarse como comprobacion rapida antes de invocar herramientas mas costosas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica aportada por el autor es que el nucleo neural aislado alcanza aproximadamente un 50 % de top-1 sobre el vocabulario hash de 256 cubos y las 245 clases, sin especificar el conjunto de evaluacion ni la metodologia.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 MB para los pesos del nucleo neural (9.981 parametros en safetensors); el consumo real lo determina el interprete de Python y las dependencias.
- GPU recomendadas: ninguna en particular; el modelo puede ejecutarse en CPU sin problema.
- Cabe en cualquier GPU de consumo e incluso en entornos sin GPU.
- Opciones de despliegue: ejecucion directa con PyTorch (`rubicoder.py`, `demo.py`) o carga del nucleo neural via `TinyCore.from_pretrained`. No se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI, y probablemente no sean aplicables dado el diseno hibrido con logica simbolica en Python.
- Latencia y throughput: no disponibles; al tratarse de un modelo de 10K parametros y reglas deterministas, la latencia estara dominada por el analisis AST y la ejecucion de Python, no por el computo neural.

## Comparativa con modelos similares

No disponible. RubiCoder-10K no tiene equivalentes directos en el ecosistema de modelos de codigo: los asistentes generativos convencionales (CodeLlama, StarCoder, Qwen-Coder, DeepSeek-Coder) operan en el rango de miles de millones de parametros y generan codigo libre, mientras que este sistema selecciona entre plantillas fijas con una capa simbolica determinista. La comparacion mas cercana seria con linters y herramientas de analisis estatico (Ruff, Pylint, Bandit) en su faceta de deteccion de anti-patrones, o con sistemas expertos de plantillas, no con modelos de lenguaje.

## Limitaciones y advertencias

- No genera codigo libre: selecciona entre 245 plantillas y, ante peticiones fuera de catalogo, devuelve la plantilla mas cercana o una respuesta de incertidumbre con alternativas.
- El nucleo neural aislado ronda el 50 % de top-1, por lo que la calidad depende criticamente de la capa simbolica.
- Los nombres de archivo y los mensajes del sistema estan en turco; las consultas se entienden en TR y EN, pero la salida no es totalmente bilingue.
- Idioma principal turco: el soporte de ingles es funcional pero secundario, y no hay soporte declarado para castellano.
- Riesgo de alucinacion estructural bajo en la capa simbolica (reglas deterministas), pero el nucleo neural puede seleccionar plantillas poco adecuadas en peticiones ambiguas.
- No apto para tareas de razonamiento general, matematicas, vision ni agentes.
- La licencia MIT permite uso comercial, pero el autor no ofrece garantias sobre la correccion del codigo generado; el validador solo comprueba sintaxis con `compile()`, no semantica.
- Proyecto con 0 descargas y 0 likes en el momento de la consulta, sin evidencia de uso en produccion ni validacion externa.
- La fecha de creacion indicada (2026-12-05) es posterior a la redaccion de esta ficha y debe tratarse con cautela.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/DevHunterAI/RubiCoder-10K
- No se han encontrado en la busqueda web papers, blogs, repositorios adicionales ni demos asociados al modelo.
