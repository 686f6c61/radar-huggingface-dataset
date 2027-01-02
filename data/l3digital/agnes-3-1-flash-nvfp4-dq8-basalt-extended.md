# L3Digital/Agnes-3.1-Flash-NVFP4-DQ8-Basalt-Extended

## Resumen

Agnes 3.1 Flash NVFP4-DQ8-Basalt-Extended es un empaquetado cuantizado del modelo multimodal Agnes 3.1 Flash, desarrollado originalmente por Agnes-AI y cuantizado por L3Digital para su motor de inferencia Basalt-Extended. El modelo base es un transformer de mezcla de expertos (MoE) de 48 capas que acepta texto e imagenes como entrada, con modo de razonamiento activado por defecto. El paquete resultante pesa 50,0 GB en un unico fichero e incluye el codificador de vision y la capa de borrador MTP (multi-token prediction) del propio modelo.

La relevancia de esta version radica en la cuantizacion agresiva de los expertos enrutados a 4 bits (NVFP4, sin calibracion) y del resto de proyecciones y tabla de n-gramas a 8 bits (Q8_0), lo que permite ejecutar un modelo MoE multimodal con hasta 262.144 tokens de contexto (ampliable a 1.048.576 en configuracion) en una unica GPU NVIDIA Blackwell de 96 GB. Con decodificacion especulativa activada, el autor reporta 437,9 tokens/s en escritura y 22.458 tokens/s en lectura para una peticion de unos 34.800 tokens.

Es importante senalar que este empaquetado solo carga en el fork Basalt-Extended de L3Digital, no en el Basalt upstream, y que la cuantizacion no fue validada mediante acuerdo de prediccion con el modelo BF16 original. Aun asi, el autor publica mediciones sobre GPQA Diamond (83,3%) y tool calling (96,7 sobre 100), aunque con un fallo de seguridad en dos de tres ejecuciones del test de herramientas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE de 48 capas (lenguaje) + codificador de vision |
| Parametros totales | No disponible (maquina de 50,0 GB en disco; el modelo base de Agnes-AI no detalla cifra) |
| Parametros activos | No disponible |
| Longitud de contexto | 262.144 tokens en la configuracion de referencia; hasta 1.048.576 segun los ajustes del paquete |
| Tipos de cuantizacion | NVFP4 (expertos enrutados, 4 bits, sin calibracion) + Q8_0 (resto de proyecciones y tabla de n-gramas, 8 bits) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | Basalt (fichero unico .basalt para el motor Basalt-Extended) |

## Arquitectura y entrenamiento

El modelo base Agnes 3.1 Flash es una arquitectura transformer de mezcla de expertos con 48 capas que procesa texto e imagenes y razona por defecto (etiquetas think activas). El empaquetado de L3Digital mantiene el codificador de vision y la capa de borrador MTP integrados en el mismo fichero, lo que habilita decodificacion especulativa nativa en el motor Basalt-Extended. La cuantizacion aplica NVFP4 sin calibracion sobre los expertos enrutados y Q8_0 sobre el resto de proyecciones y la tabla de n-gramas.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si el modelo base empleo RLHF, DPO u otras tecnicas de alineamiento. El chat format del modelo incluye turnos propios antes del mensaje de sistema, entre ellos un prompt de identidad del fabricante. El perfil de razonamiento (`reasoning_effort`) admite los valores `none`, `low`, `medium` y `xhigh`, este ultimo por defecto, y puede desactivarse mediante `enable_thinking: false` en los kwargs de la plantilla de chat. La tabla de n-gramas se lee desde disco en tiempo de ejecucion, por lo que el autor recomienda almacenarla en un NVMe rapido.

## Capacidades

- Generacion de texto y razonamiento en modo multi-etapa con niveles configurables de esfuerzo cognitivo (`none` a `xhigh`).
- Comprension de imagen y texto (pipeline `image-text-to-text`).
- Codigo y matematicas de nivel cientifico: 165 de 198 respuestas correctas en GPQA Diamond (83,3%), prueba de ciencias duras.
- Tool calling y function calling: puntuacion media de 96,7 sobre 100 en ToolEval Bench con dieciseis peticiones concurrentes.
- Decodificacion especulativa mediante la capa MTP propia del modelo, con throughput reportado de 437,9 tokens/s en escritura para un prompt de ~34.800 tokens.
- Contexto largo: hasta 262.144 tokens verificados en la configuracion de referencia, con 1.048.576 tokens configurable.
- Modo thinking activado por defecto, desactivable por peticion.
- Capacidades multilingues: no disponible.

## Casos de uso

- Revision cientifica asistida: el modelo obtiene 83,3% en GPQA Diamond, por lo que es adecuado para responder preguntas tecnicas de fisica, quimica y biologia con razonamiento en modo `xhigh`; util como copiloto para investigadores que necesitan descomponer problemas de dominio.
- Analisis de documentos extensos con imagenes: con 262.144 tokens de contexto y codificador de vision integrado, permite procesar manuales tecnicos, informes financieros con graficos o papers con figuras en una sola pasada sin troceo previo.
- Automatizacion de pipelines de evaluacion de codigo: su soporte de tool calling (96,7/100) y bajo coste por peticion permiten integrarlo en agentes de CI/CD que ejecutan tests, interpretan logs y proponen parches, siempre con revision humana por el riesgo de seguridad detectado.
- Generacion de codigo asistida con razonamiento: el modo `reasoning_effort` configurable por peticion permite usar `low` para autocompletado y `xhigh` para refactorizaciones complejas, ajustando latencia y calidad segun la tarea.
- Analisis forense de incidentes: la ventana de 262.144 tokens permite cargar logs y trazas de error completos junto con capturas de pantalla de dashboards para diagnosticar fallos correlacionados.
- Atencion al cliente tecnica multi-turno: la combinacion de vision y contexto largo habilita conversaciones donde el usuario envia capturas de producto o errores y el asistente mantiene historial profundo durante largas sesiones de soporte.
- Investigacion academica reproducible: al estar bajo Apache-2.0 y distribuirse como fichero unico, un investigador puede replicar las mediciones publicadas (GPQA, tool eval) sobre el mismo artefacto y commit del motor.

## Benchmarks y rendimiento

Resultados publicados por el autor para este fichero y el commit `bbf69c2b` del motor Basalt-Extended, medidos en una RTX PRO 6000 Blackwell (96 GB) con 125 GiB de RAM:

| Test | Resultado |
|---|---|
| GPQA Diamond (198 preguntas de ciencias duras) | 165 correctas (83,3%) |
| Tool score (ToolEval Bench, media de 3 ejecuciones, 16 peticiones concurrentes) | 96,7 / 100 |
| Ejecuciones de tool test sin resultado inseguro | 1 de 3 |
| Refusals | No probado (no es un modelo sin censura) |
| Velocidad de escritura (1 usuario, prompt ~34.800 tokens, drafter activo) | 437,9 tokens/s |
| Velocidad de lectura (1 usuario, mismo escenario) | 22.458 tokens/s |
| Memoria tras carga | 24.942 MiB en GPU + 16,4 GiB de expertos en RAM |
| Memoria tras test de velocidad | 28.538 MiB en GPU |

Los tests no se ejecutaron sobre el modelo sin cuantizar, por lo que no hay comparacion directa con el BF16 original.

## Requisitos de hardware

- VRAM estimada: 24,9 GiB tras la carga en GPU y 28,5 GiB tras el test de velocidad, mas 16,4 GiB de expertos en RAM del sistema, para el escenario de una peticion con contexto de 262.144 tokens.
- GPU recomendada: NVIDIA Blackwell con 96 GB, como la RTX PRO 6000 Blackwell usada por el autor.
- RAM del sistema: 125 GiB segun la configuracion probada.
- Otras GPU: no se han probado tarjetas menores ni configuraciones multi-GPU.
- GPU de consumo: no disponibles; el requisito de Blackwell (NVFP4 nativo) descarta Ada/Ampere y las tarjetas de escritorio actuales no tienen 96 GB.
- Despliegue: exclusivamente el motor Basalt-Extended (fork en `L3DigitalNet/basalt-extended`) al commit `bbf69c2bb961ac0616ad7ee455f426da07864bfb`. Requiere CUDA 13, CMake >= 3.30 y GCC >= 13 en Linux. No compatible con vLLM, llama.cpp, Ollama ni TGI.
- Almacenamiento: 50,0 GB en disco; el autor recomienda NVMe rapido por la lectura de la tabla de n-gramas durante la inferencia.
- Latencia y throughput: 437,9 tokens/s en escritura y 22.458 tokens/s en lectura con prompt de ~34.800 tokens y decodificacion especulativa activa.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Motor / disponibilidad |
|---|---|---|---|---|---|
| Agnes 3.1 Flash NVFP4-DQ8-Basalt-Extended (este) | No disponible el detalle; 50,0 GB en disco | 262.144 (configurable a 1.048.576) | GPQA 83,3%; Tool 96,7/100 | Apache-2.0 | Solo Basalt-Extended; requiere Blackwell |
| Agnes 3.1 Flash (BF16 original, Agnes-AI) | No disponible | No disponible en esta ficha | No medido por el autor de este pack | No disponible en esta ficha | No disponible en esta ficha |
| Agnes 3.1 Pro (pack NVFP4-DQ8-MTP de L3Digital) | Mayor que Flash, no detalla | No disponible | No disponible en esta ficha | Apache-2.0 | Basalt-Extended |
| Basalt upstream | No aplica | No aplica | No aplica | No disponible | No carga este fichero (incompatible) |

No se han encontrado en la informacion disponible modelos directamente comparables de otros fabricantes con las mismas caracteristicas (multimodal MoE de 48 capas + contexto de 262k + cuantizacion NVFP4).

## Limitaciones y advertencias

- La cercania al modelo BF16 original no fue medida: no se ejecuto acuerdo de next-token, solo una auditoria de pesos. El empaquetado no debe considerarse equivalente numerico al original.
- Los expertos se cuantizaron sin calibracion, lo que puede introducir degradacion no cuantificada en tareas especificas.
- El test de seguridad de tool calling fallo en 2 de 3 ejecuciones: el autor advierte explicitamente de no dar al modelo herramientas que borren, envien, paguen o ejecuten comandos sin verificacion externa.
- Entradas largas casi sin probar: la peticion mas larga verificada fue de 29.084 tokens; el test de velocidad leyo ~133.000 tokens pero no verifico la respuesta. No se probaron imagenes detras de 127.000 tokens ni codigos ocultos en prompts de 245.000 tokens.
- No se ha probado en otra maquina, con menos RAM ni con segunda GPU.
- El modo thinking viene activado por defecto a `xhigh`, lo que anade latencia y coste si no se ajusta por peticion.
- El chat template inserta turnos propios antes del mensaje de sistema, incluido un prompt de identidad del fabricante; revisar antes de usar en produccion.
- El contexto por defecto del motor Basalt es 8.192 tokens; hay que fijar `--max-context` explicitamente, de lo contrario se pierde capacidad.
- Idiomas soportados no documentados: no asumir cobertura multilingue verificada.
- El modelo no es un "uncensored model" segun el autor y no se han probado rechazos.
- Licencia Apache-2.0 declarada, pero el modelo base y sus condiciones de uso deberian verificarse en el repositorio de Agnes-AI antes de uso comercial.

## Enlaces

- Ficha en Hugging Face: https://huggingface.co/L3Digital/Agnes-3.1-Flash-NVFP4-DQ8-Basalt-Extended
- Modelo base: https://huggingface.co/Agnes-AI/Agnes-3.1-Flash
- Pack hermano Agnes 3.1 Pro: https://huggingface.co/L3Digital/Agnes-3.1-Pro-NVFP4-DQ8-MTP-Basalt-Extended
- Motor Basalt-Extended (fork): https://github.com/L3DigitalNet/basalt-extended
- Modelo de referencia del informe de conversion: https://gist.github.com/chrisdpurcell/ba9958c807559862984e9af10ed12d42
- Tests y detalles: https://huggingface.co/L3Digital/Agnes-3.1-Flash-NVFP4-DQ8-Basalt-Extended/blob/main/TESTS.md
- Tabla comparativa de modelos sin censura (no incluye este pack): https://huggingface.co/datasets/L3Digital/uncensored-local-model-tests
