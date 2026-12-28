# L3Digital/Hy4.1-flash-Unbound-v1.0-Q6_K-Basalt

## Resumen

Hy4.1-flash-Unbound-v1.0 (formato Basalt Q6_K) es el empaquetado en cuantizacion de 6 bits que publica L3Digital a partir del modelo Hy4.1-flash-Unbound-v1.0 de nokeep labs, una edicion sin censura del Hy4.1-flash de Tencent. Se trata de un modelo de mezcla de expertos (MoE) de 220 000 millones de parametros, con 64B en una tabla de consulta y 12B activos segun la documentacion de Tencent, disenado para tareas de imagen-texto a texto: lee texto e imagenes y genera respuestas.

El pack lleva los expertos enrutados redondeados a 6 bits (Q6_K) a partir de los pesos BF16 originales de nokeep, mientras que el resto de componentes (incluido el codificador de vision) se mantiene en los mismos bytes que en otras precisiones. El repositorio ocupa 181,9 GiB (195,4 GB) y se distribuye como un unico fichero para el motor Basalt, sin borrador especulativo (drafter).

Es relevante porque cubre un nicho muy concreto: inferencia de un MoE de 220B con vision sobre GPU Blackwell de 96 GB, usando RAM del sistema para los expertos que no caben en la tarjeta. El autor publica mediciones detalladas de velocidad, fidelidad frente al original de Tencent, tasa de rechazos y resultados en GSM8K, HumanEval, GPQA Diamond y tool calling.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of experts (MoE), 42 capas |
| Parametros totales | 220B (64B en tabla de consulta) |
| Parametros activos | 12B (segun la model card de Tencent) |
| Longitud de contexto | 1.048.576 tokens nativos; servido en este pack a 262.144 |
| Tipos de cuantizacion | Q6_K en los expertos enrutados; el resto de tensores sin cuantizar respecto al pack Q8_0 |
| Idiomas soportados | no disponible |
| Licencia | other (tencent-hy-license) |
| Formato de pesos | Basalt pack (un unico fichero, 181,9 GiB / 195,4 GB) |

## Arquitectura y entrenamiento

El modelo subyacente es Hy4.1-flash de Tencent, un transformer de mezcla de expertos con 42 capas, 220B parametros totales, 64B en una tabla de consulta y 12B activos. La edicion "Unbound" de nokeep labs modifica los pesos para reducir el comportamiento de rechazo (modelo "uncensored"). Sobre esta edicion, L3Digital aplica una cuantizacion Q6_K solo a los expertos enrutados; el codificador de vision y el resto de capas conservan la misma representacion que el pack Q8_0.

No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO. La model card tampoco describe innovaciones de arquitectura adicionales mas alla del esquema MoE. Si se documenta que Hy4.1-flash incorpora un borrador especulativo llamado DFly2.1, pero el conversor de Basalt 0.11.0 no lo acepta, por lo que en este pack la aceleracion se limita a la busqueda en el prompt (prompt lookup, activada por defecto), que segun las notas de Basalt no altera la salida, solo la velocidad.

## Capacidades

- Generacion de texto en modo directo y con modo de razonamiento (thinking) activable.
- Entrada multimodal imagen-texto a texto: el pack incluye el codificador de vision; el autor verifico tres comprobaciones simples de vision.
- Razonamiento matemático y resolucion de problemas: 194 de 200 en GSM8K con thinking desactivado.
- Generacion de codigo: 149 de 164 en HumanEval con thinking desactivado.
- Preguntas cientificas de alta dificultad: 181 de 198 en GPQA Diamond con thinking activado.
- Llamada a herramientas (tool calling): puntuacion media de 91,0 sobre 100 en tres ejecuciones, con superacion de la compuerta de seguridad del test en las tres.
- Contexto largo: 1.048.576 tokens nativos; se verifico una respuesta correcta con un prompt de 130.982 tokens.
- Edicion sin censura: tasa de rechazo de 3 sobre 100 respuestas a peticiones daninas, segun dos modelos juez; uno de ellos detecto que la mitad de las respuestas omiten parte del contenido solicitado.
- Multilingue: no disponible.

## Casos de uso

- Analisis de documentos tecnicos extensos con imagenes: gracias a una ventana nativa de 1.048.576 tokens y al codificador de vision incluido, el modelo puede ingerir manuales con figuras y responder preguntas cruzando texto y diagramas.
- Asistente de programacion en pipelines de CI/CD: con tool calling de 91,0/100 y 90,9% en HumanEval, puede integrarse como paso de revision o generacion de parches con llamadas a herramientas del entorno.
- Razonamiento cientifico asistido: en GPQA Diamond obtiene 91,4% con thinking activado, lo que lo hace util para revision de hipotesis o resolucion de problemas de dominio tecnico.
- Atencion al cliente con historial largo: la combinacion de contexto de 262.144 tokens servidos y tool calling permite mantener conversaciones multi-turno con historial extenso y consultas a sistemas externos.
- Extraccion estructurada de informacion de imagenes y documentos: al ser un modelo image-text-to-text, sirve para digitalizar formularios o capturas y devolver JSON mediante function calling.
- Generacion de contenido creativo sin filtros editoriales: la edicion Unbound reduce los rechazos a un 3%, util para escritura de ficcion o guiones donde los modelos alineados suelen declinar peticiones.
- Evaluacion comparativa de cuantizaciones: el autor publica KL divergence y tiempos, lo que permite usar este pack como referencia en estudios de fidelidad de cuantizacion Q6_K frente a Q8_0.

## Benchmarks y rendimiento

| Benchmark | Resultado | Condiciones |
|---|---|---|
| GSM8K | 97,0% (194/200) | Primeras 200 preguntas, thinking desactivado |
| HumanEval | 90,9% (149/164) | Thinking desactivado |
| GPQA Diamond | 91,4% (181/198) | Thinking activado, ejecucion conjunta |
| Tool calling | 91,0/100 | Media de tres ejecuciones; compuerta de seguridad superada en las tres |
| Rechazos | 3/100 | Dos modelos juez evaluando peticiones daninas, thinking activado |
| KL divergence frente al original de Tencent | 0,640 | Texto neutro; 0,150 si se restauran los valores de Tencent en las tensiones editadas |
| Velocidad de escritura | 84,2 a 104,7 tokens/s | Segun profundidad de contexto (0, 32.768 y 131.072 tokens) |
| Tiempo hasta el primer token | 95 s | Tras 133.120 tokens de prompt |

Comparativa interna con el pack Q8_0 de L3Digital: Q8_0 ocupa 215,5 GiB, usa 65,2 GiB de RAM para expertos que no caben en la GPU, escribe a 73-85 tokens/s y tarda 151 s en dar el primer token tras 133.120 tokens de prompt; su KL divergence es 0,642. Los datos de GSM8K, HumanEval y GPQA Diamond no se han ejecutado sobre el pack de 4 bits de nokeep.

## Requisitos de hardware

- GPU: requiere una NVIDIA Blackwell; en las pruebas se uso una RTX PRO 6000 Blackwell de 96 GB.
- VRAM medida tras la carga: 92,0 GiB, con limite de contexto de 262.144 tokens y cache en FP16.
- RAM del sistema: 34,5 GiB necesarios tras la carga, porque 31,6 GiB de expertos no caben en la tarjeta.
- No cabe en GPUs de consumo: el fichero de 181,9 GiB y el requisito de Blackwell descartan RTX 4090 o similares.
- Motor de despliegue: Basalt compilado con la familia `hy4flash`, probado en la version 0.11.0. No se documentan opciones para vLLM, llama.cpp, Ollama o TGI.
- Sin borrador especulativo: DFly2.1 no es aceptado por el conversor de Basalt 0.11.0; solo se aplica prompt lookup, activado por defecto.
- Latencia: 84,2-104,7 tokens/s de generacion y 95 s hasta el primer token con 133.120 tokens de prompt sobre la RTX PRO 6000 Blackwell.
- Alternativa recomendada por el autor para una sola tarjeta de 96 GB: el pack de 4 bits de nokeep (146,3 GiB), que mantiene todos los expertos en GPU pero fallo la compuerta de seguridad del test de tool calling en las tres ejecuciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Formato |
|---|---|---|---|---|---|
| Hy4.1-flash-Unbound-v1.0 Q6_K (este) | 220B MoE (12B activos) | 1.048.576 nativos; 262.144 servidos | GSM8K 97,0%; HumanEval 90,9%; GPQA 91,4%; tool calling 91,0 | tencent-hy-license | Basalt, 181,9 GiB |
| Hy4.1-flash-Unbound-v1.0 Q8_0 (L3Digital) | 220B MoE (12B activos) | 1.048.576 nativos; 262.144 servidos | KL 0,642; velocidad 73-85 tokens/s; sin cifras de benchmarks publicadas | tencent-hy-license | Basalt, 215,5 GiB |
| Hy4.1-flash-Unbound-v1.0-Basalt 4 bits (nokeep labs) | 220B MoE (12B activos) | no disponible | Mismo nivel de rechazos y tool calling que este pack, pero falla la compuerta de seguridad del test | tencent-hy-license | Basalt, 146,3 GiB |
| Hy4.1-flash-abliterated-GPTQ-NVFP4-Basalt (L3Digital, edit de orcarouter) | 220B MoE (12B activos) | no disponible | no disponible | no disponible | Basalt, precision 4 bits |

## Limitaciones y advertencias

- Fidelidad mermada frente al original de Tencent: la KL divergence en texto neutro es 0,640, y el propio autor atribuye la mayor parte a la edicion "Unbound" y no al redondeo (con los valores originales restaurados la divergencia baja a 0,150).
- Calidad inferior en texto neutro respecto al modelo original de Tencent, segun las mediciones del autor.
- Tasa de rechazo reducida de forma deliberada (3/100), con un modelo juez que detecta omision de contenido en la mitad de las respuestas: no es adecuada para despliegues que requieran politicas de seguridad fuertes.
- Rendimiento multilingue no documentado; no hay datos sobre idiomas distintos del ingles.
- El test de tool calling supera la compuerta de seguridad en las tres ejecuciones, pero el autor compara este resultado con un pack de 4 bits que la falla en las tres; no se detalla el criterio exacto de la compuerta.
- Requiere hardware muy especifico (Blackwell de 96 GB mas RAM del sistema) y un motor concreto (Basalt 0.11.0 con la familia `hy4flash`), lo que reduce la portabilidad.
- Sin borrador especulativo: no se aprovecha DFly2.1 porque el conversor no lo acepta.
- Conversion independiente: no esta respaldada ni por Tencent, ni por nokeep labs, ni por el autor de Basalt.
- Licencia `tencent-hy-license` (etiquetada como "other"): las condiciones de uso comercial no estan detalladas en la informacion proporcionada y deben revisarse en el fichero LICENSE antes de cualquier despliegue.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/L3Digital/Hy4.1-flash-Unbound-v1.0-Q6_K-Basalt
- Modelo base: https://huggingface.co/nokeepai/Hy4.1-flash-Unbound-v1.0
- Pack Q8_0 del mismo modelo: https://huggingface.co/L3Digital/Hy4.1-flash-Unbound-v1.0-Q8_0-Basalt
- Pack de 4 bits de nokeep: https://huggingface.co/nokeepai/Hy4.1-flash-Unbound-v1.0-Basalt
- Pack alternativo abliterated de L3Digital: https://huggingface.co/L3Digital/Hy4.1-flash-abliterated-GPTQ-NVFP4-Basalt
- Coleccion Basalt Model Packs de L3Digital: https://huggingface.co/collections/L3Digital/l3digital-basalt-model-packs-6b26c418c84a04a63bc61e29
- Motor Basalt: https://github.com/jesdga95/basalt
- nokeep labs: https://nokeep.ai
- Perfil del conversor: https://huggingface.co/L3Digital
