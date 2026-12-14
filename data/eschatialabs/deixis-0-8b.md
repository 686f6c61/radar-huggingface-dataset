# eschatialabs/Deixis-0.8B

## Resumen
Deixis-0.8B es un modelo de visión-lenguaje de pequeno tamano (852.985.920 parametros) desarrollado por Eschatia Labs (Mert Kaya, con Berk Demirci de TED University) que se especializa en apuntar sobre elementos de una pantalla. Dada una captura de pantalla y una instruccion en ingles, turco, aleman, japones, coreano o chino, el modelo devuelve un punto de click, una caja delimitadora, una operacion de arrastre o un objeto JSON de rechazo cuando el objetivo no esta presente. Es un fine-tune del modelo base Hcompany/Holo-3.1-0.8B.

El modelo resuelve el problema del GUI grounding (localizacion de elementos de interfaz) para agentes de computer use, automatizacion de escritorio, RPA y testing de UI. Su relevancia actual reside en que ofrece una alternativa abierta y ligera (licencia Apache-2.0) que cabe en una GPU de consumo e incluso esta pensada para ejecutarse en el navegador, en un momento en que los agentes de navegador y escritorio demandan componentes de grounding fiables y de bajo coste.

La arquitectura subyacente es un vision-language transformer de la familia Qwen3.5 (tag qwen3_5 en el Hub), heredada del base Holo-3.1-0.8B, con entrenamiento adicional en tres idiomas de pantallas (ingles, turco y aleman) y transferencia a otros tres (japones, coreano y chino). Las respuestas se expresan siempre como un unico objeto JSON sobre una rejilla de 0 a 1.000 sobre la captura.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language transformer (familia qwen3_5, base Hcompany/Holo-3.1-0.8B) |
| Parametros totales | 852.985.920 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (repo con safetensors; distribucion tambien via Ollama, LM Studio y Docker Hub) |
| Idiomas soportados | en, tr, de, ja, ko, zh |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (libreria transformers); variantes para Ollama y LM Studio |

## Arquitectura y entrenamiento
Deixis-0.8B es un fine-tune del modelo base Hcompany/Holo-3.1-0.8B, un vision-language modelo de la familia Qwen3.5 (segun el tag qwen3_5). El modelo procesa una captura de pantalla junto con una instruccion en lenguaje natural y genera un unico objeto JSON que codifica la respuesta sobre una rejilla normalizada de 0 a 1.000; para obtener pixeles se multiplica x por ancho/1000 e y por alto/1000. Las cuatro formas de respuesta son click (`{"x": ..., "y": ...}`), caja (`{"box": [x1, y1, x2, y2]}`), arrastre (`{"start": {...}, "end": {...}}`) y rechazo (`{"not_found": true}`).

El entrenamiento se realizo sobre capturas de pantalla en ingles, turco y aleman exclusivamente; las mejoras observadas en japones, coreano y chino son por tanto transferencia, no entrenamiento directo. La model card no detalla el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO. El autor publica el benchmark DeixisBench (CC BY 4.0) y la receta de entrenamiento como parte de una solucion abierta completa (pesos, codigo y receta bajo Apache-2.0).

## Capacidades
- GUI grounding: localizacion de elementos en capturas de pantalla mediante click, caja delimitadora o arrastre, con coordenadas normalizadas en rejilla 0-1.000.
- Rechazo de objetivos ausentes: devuelve `{"not_found": true}` cuando el elemento solicitado no esta en la pantalla, con una tasa de falsos rechazos declarada del 5,5%.
- Multilingue: instrucciones en ingles, turco, aleman, japones, coreano y chino.
- Vision-lenguaje: comprension conjunta de imagen (captura) y texto (instruccion).
- Salida estructurada: cada respuesta es un unico objeto JSON, lo que facilita su integracion en pipelines de agentes.
- Orientado a computer use y agentes de navegador/escritorio, con tags especificos para gui-agent, web-agent, browser-agent, rpa, ui-testing y accessibility.
- Modelo pequeno pensado para on-device y edge, con version destinada a ejecutarse en el navegador.
- No se mencionan en la informacion disponible capacidades de tool calling generico, razonamiento multi-paso autonomo, audio ni modo thinking.

## Casos de uso
- Automatizacion de escritorio (RPA): el modelo recibe la captura de la aplicacion y la instruccion del flujo de trabajo y devuelve el punto de click o la caja del control a pulsar, permitiendo orquestar acciones sobre aplicaciones legacy sin API.
- Agentes de navegador: integrado en un bucle de agente web, localiza botones, enlaces y campos de formulario a partir de la captura de la pagina, devolviendo coordenadas que el agente convierte a eventos de raton.
- Testing de interfaz de usuario: dado un caso de prueba descrito en lenguaje natural ("pulsa Guardar en la hoja de calculo"), el modelo localiza el elemento y permite verificar su presencia y posicion de forma automatizada.
- Accesibilidad: asiste a usuarios con dificultades motoras traduciendo instrucciones verbales o de texto en coordenadas de click sobre la pantalla, con rechazo explicito cuando el objetivo no existe.
- Despliegue en edge y on-device: al tener menos de 1.000 millones de parametros, puede ejecutarse en un dispositivo de usuario o en una maquina aislada con memoria ajustada, sin depender de la nube.
- Ejecucion en navegador: la variante de 0.8B esta pensada para correr en el navegador, habilitando asistentes de UI locales con baja latencia y sin envio de capturas a servidores externos.
- Automatizacion multilingue: equipos con interfaces en turco, aleman, japones, coreano o chino pueden emitir instrucciones en su idioma y obtener el grounding correspondiente.

## Benchmarks y rendimiento
Resultados declarados por el autor en DeixisBench test v2 (no verificados de forma independiente):

| Metrica | Valor |
|---|---|
| Click accuracy (refusal prompt) | 44,5% |
| Box IoU50 | 29,8% |
| Drag accuracy | 31,7% |
| Absent targets refused | 63,3% |
| Present targets refused (menor es mejor) | 5,5% |

Mejoras declaradas frente a su modelo base Holo-3.1-0.8B:

| Metrica | Base | Deixis-0.8B |
|---|---|---|
| Click accuracy | 30,6% | 44,5% |
| Box IoU50 | 1,3% | 29,8% |
| Drag accuracy | 9,0% | 31,7% |
| Absent targets refused | 20,8% | 63,3% |
| Present targets refused | 24,9% | 5,5% |

La model card indica que la precision de click mejora en los seis idiomas, entre 9,0 puntos (chino) y 21,2 puntos (turco). No se han publicado en la informacion disponible resultados de benchmarks generales como MMLU, HumanEval o GSM8K.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible de forma explicita; con 852.985.920 parametros, en precision completa (fp16) el peso ocupa aproximadamente 1,7 GB, y en cuantizaciones de 8 o 4 bits se reduce por debajo de 1 GB, aunque el consumo real depende del codificador visual y del contexto de imagen.
- GPU recomendadas: no especificadas por el autor; por tamano es apto para GPU de consumo. El modelo esta disenado para on-device y navegador.
- Cabe en GPU de consumo: si, dado su tamano inferior a 1.000 millones de parametros; no se detallan modelos concretos.
- Opciones de despliegue: transformers (libreria indicada), Ollama, LM Studio y Docker Hub (imagenes publicadas por el autor); tambien ModelScope.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares
La model card menciona comparaciones con modelos externos en DeixisBench, pero los datos numericos detallados corresponden a Deixis-4B, no a Deixis-0.8B. Para el 0.8B solo se dispone de los resultados propios frente a su base.

| Modelo | Parametros | Contexto | Grounding (DeixisBench) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Deixis-0.8B | 852.985.920 | no disponible | Click 44,5%; Box IoU50 29,8%; Drag 31,7% | Apache-2.0 | Hugging Face, Ollama, LM Studio, Docker Hub, ModelScope |
| Holo-3.1-0.8B (base) | ~0,8B | no disponible | Click 30,6%; Box IoU50 1,3%; Drag 9,0% | no disponible en la informacion | Hugging Face (Hcompany) |
| Deixis-4B (mismo autor) | ~4B | no disponible | Box IoU50 46,2%; Drag 37,0%; rechazo 70,6% con 4,3% falsos rechazos | Apache-2.0 | Hugging Face |
| Qwen3-VL-4B | ~4B | no disponible | Rechazo 73,9% con 34,2% falsos rechazos | no disponible en la informacion | Hugging Face |

La model card senala que dos modelos UI-Venus-1.5 superan a Deixis en precision de click, pero no se aportan sus cifras concretas para el 0.8B.

## Limitaciones y advertencias
- El entrenamiento en pantallas se realizo solo en ingles, turco y aleman; el rendimiento en japones, coreano y chino depende de transferencia y puede ser menos robusto.
- La precision de click del 44,5% y el Box IoU50 del 29,8% implican una tasa de fallo considerable; no es adecuado para automatizacion critica sin validacion o supervision humana.
- Riesgo de alucinacion de coordenadas: el modelo puede devolver un punto o caja aunque el elemento no exista; el mecanismo de rechazo mitiga esto parcialmente (63,3% de rechazos correctos), pero no lo elimina.
- Tasa de falsos rechazos del 5,5%: en algunos casos rechaza objetivos que si estan presentes, lo que puede romper flujos automatizados.
- La longitud de contexto y los detalles de cuantizacion no estan disponibles; conviene validar el comportamiento con capturas de alta resolucion.
- Licencia Apache-2.0 permite uso comercial, pero el benchmark DeixisBench se distribuye bajo CC BY 4.0, con obligacion de atribucion.
- Los resultados de benchmarks son declarados por el autor y no han sido verificados de forma independiente.
- No se documentan sesgos conocidos ni evaluaciones de robustez fuera de DeixisBench.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/eschatialabs/Deixis-0.8B
- Modelo base: https://huggingface.co/Hcompany/Holo-3.1-0.8B
- Modelo hermano Deixis-4B: https://huggingface.co/eschatialabs/Deixis-4B
- Dataset DeixisBench: https://huggingface.co/datasets/eschatialabs/DeixisBench
- Sitio web: https://deixisai.com
- Demo: https://demo.deixisai.com
- Paper (submission ICAIIC 2027): https://deixisai.com/research
- GitHub: https://github.com/EschatiaLabs/Deixis
- Ollama: https://ollama.com/mertkayacs/deixis-0.8b
- LM Studio: https://lmstudio.ai/mertkayaai/deixis-0.8b
- Docker Hub: https://hub.docker.com/r/mertkayacs/deixis-0.8b
- ModelScope: https://www.modelscope.ai/models/mertkayaai/Deixis-0.8B
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
