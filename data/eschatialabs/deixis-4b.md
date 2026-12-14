# eschatialabs/Deixis-4B

## Resumen

Deixis-4B es un modelo de visión-lenguaje de 4.539 millones de parámetros desarrollado por Eschatia Labs (Mert Kaya, con Berk Demirci de la Universidad TED) que resuelve una tarea muy concreta: señalar elementos sobre una captura de pantalla. Dada una imagen de interfaz y una instrucción en inglés, turco, alemán, japonés, coreano o chino, el modelo devuelve un punto de clic, una caja delimitadora, una operación de arrastre o una negativa explícita cuando el objetivo no está presente en pantalla.

El modelo parte de la base Hcompany/Holo-3.1-4B, un VLM de la familia Qwen3.5, y se ha afinado específicamente para GUI grounding, computer use y automatización de agentes de navegador. Su relevancia actual radica en que ofrece una solución completa bajo licencia Apache-2.0 (pesos, código y receta de entrenamiento) con un tamaño que cabe en una única GPU de consumo, algo poco habitual en modelos de grounding competitivos.

Frente a su modelo base, Deixis-4B multiplica la capacidad de negativa ante objetivos ausentes (del 6,7% al 70,6%) y mejora sustancialmente el box IoU50 (del 13,7% al 46,0%) y la precisión de arrastre (del 12,7% al 37,0%). El autor declara que obtiene los mejores resultados de caja y arrastre de nueve modelos comparados, incluyendo modelos de hasta 32B.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-lenguaje transformer (base Qwen3.5, derivada de Hcompany/Holo-3.1-4B) |
| Parametros totales | 4.539.265.536 |
| Parametros activos | no disponible (no se declara como MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible en la model card (repo de 18,2 GB en safetensors; disponible en Ollama, LM Studio y Docker Hub, lo que implica cuantizaciones GGUF) |
| Idiomas soportados | en, tr, de, ja, ko, zh |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (transformers); GGUF disponible vía Ollama/LM Studio |

## Arquitectura y entrenamiento

Deixis-4B es un modelo de visión-lenguaje construido sobre Hcompany/Holo-3.1-4B, que a su vez se apoya en la arquitectura Qwen3.5. El modelo procesa una captura de pantalla junto con una instrucción textual y genera una respuesta estructurada en JSON sobre una rejilla normalizada de 0 a 1.000, donde las coordenadas se escalan a píxeles multiplicando por el ancho o alto de la imagen dividido entre 1.000. Las cuatro formas de respuesta son clic (`{"x": ..., "y": ...}`), caja (`{"box": [...]}`), arrastre (`{"start": {...}, "end": {...}}`) y negativa (`{"not_found": true}`).

El entrenamiento se realizó mediante fine-tuning supervisado sobre el modelo base con pantallas en inglés, turco y alemán exclusivamente. Las ganancias observadas en japonés, coreano y chino (de 3,5 a 10,1 puntos de precisión de clic) son por tanto transferencia desde los idiomas de entrenamiento, no entrenamiento directo. La receta de entrenamiento, el código y los pesos se publican bajo Apache-2.0, y el benchmark asociado (DeixisBench) bajo CC BY 4.0. No se detalla en la información disponible el número de tokens de entrenamiento ni la composición exacta del dataset más allá de los idiomas de las pantallas.

## Capacidades

- GUI grounding: localización de elementos de interfaz mediante clic, caja delimitadora o arrastre sobre capturas de pantalla.
- Negativa ante objetivos ausentes: devuelve `{"not_found": true}` cuando el elemento solicitado no está en pantalla, con una tasa de falsos rechazos declarada del 5,1%.
- Multilingüe en seis idiomas: inglés, turco, alemán, japonés, coreano y chino, tanto en la instrucción como en la interfaz.
- Salida estructurada en JSON sobre rejilla normalizada de 0 a 1.000, apta para parseo programático.
- Soporte de agentes de interfaz gráfica: computer use, automatización de navegador, agentes web y RPA.
- Casos de accesibilidad y testing de interfaz: localización de controles para automatización de pruebas UI.
- Modelo pequeño orientado a ejecución en dispositivo (edge) y en una sola GPU de consumo; existe una variante Deixis-0.8B pensada para ejecutarse en el navegador.
- No se declara soporte explícito de tool calling genérico ni de razonamiento multi-paso más allá del grounding; la model card no lo menciona.

## Casos de uso

- Automatización de agentes de navegador: el modelo recibe la captura de la página y la instrucción del agente y devuelve el punto de clic del siguiente control, integrándose en bucles de computer use para tareas web multi-paso.
- RPA sobre aplicaciones de escritorio: localización de botones, campos y pestañas en capturas de aplicaciones nativas para automatizar flujos repetitivos sin depender de selectores DOM ni de coordenadas fijas.
- Testing de interfaz automatizado: verificación de que los controles existen y están en la posición esperada, usando la caja delimitadora y la negativa ante elementos ausentes para detectar regresiones de UI.
- Asistencia de accesibilidad: localización de controles para usuarios con dificultades motoras o visuales, traduciendo instrucciones en lenguaje natural a coordenadas de clic sobre la pantalla.
- Automatización de hojas de cálculo y editores: arrastre de pestañas, celdas y entradas (por ejemplo, mover una pestaña sobre otra) gracias a la forma de respuesta de arrastre, que el autor declara superior a la de modelos de hasta 32B.
- Despliegue en dispositivo (edge): al caber en una GPU de consumo y existir variante de 0,8B para navegador, permite ejecutar grounding local sin enviar capturas de pantalla a un servicio externo, relevante por privacidad.
- Soporte multilingüe en producción: atención a usuarios en turco, alemán, japonés, coreano y chino sobre interfaces en esos idiomas, con ganancias de precisión de clic de hasta 10,1 puntos en coreano.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre DeixisBench test v2 (no verificados de forma independiente):

| Metrica | Valor |
|---|---|
| Click accuracy (refusal prompt) | 55,3 |
| Box IoU50 | 46,0 |
| Drag accuracy | 37,0 |
| Absent targets refused | 70,6 |
| Present targets refused (menor es mejor) | 5,1 |

El autor indica además que, en un subconjunto compartido de DeixisBench, Deixis-4B alcanza 46,2% de box IoU50 y 37,0% de precisión de arrastre, los mejores de nueve modelos, y que rechaza el 70,6% de objetivos ausentes con un 4,3% de falsos rechazos, frente a Qwen3-VL-4B que rechaza el 73,9% con un 34,2% de falsos rechazos. Dos modelos UI-Venus-1.5 logran mayor precisión de clic. Estas cifras adicionales provienen del texto de la model card y no del model-index.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; con 4.539 millones de parámetros, la inferencia en precisión completa ronda los 9 GB de pesos, y en cuantización de 8 bits o 4 bits se reduce sustancialmente, aunque el autor no publica cifras concretas.
- GPU recomendadas: no disponible en la información; el autor afirma que el modelo cabe en una sola GPU de consumo.
- GPU de consumo: sí, según el autor; la variante Deixis-0.8B está pensada para ejecutarse en el navegador.
- Opciones de despliegue: transformers (librería declarada), Ollama, LM Studio, Docker Hub y ModelScope.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Box IoU50 (subconjunto DeixisBench) | Rechazo de ausentes | Falsos rechazos | Licencia |
|---|---|---|---|---|---|---|
| Deixis-4B | 4.539 M | no disponible | 46,2% | 70,6% | 4,3% | Apache-2.0 |
| Qwen3-VL-4B | ~4B | no disponible | no disponible | 73,9% | 34,2% | no disponible |
| UI-Venus-1.5 (dos variantes) | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

Según el autor, Deixis-4B obtiene el mayor box IoU50 y precisión de arrastre de nueve modelos comparados, incluyendo modelos de hasta 32B, y supera a Qwen3-VL-4B en falsos rechazos (4,3% frente a 34,2%). Dos modelos UI-Venus-1.5 logran mayor precisión de clic. No se dispone de más datos numéricos de los competidores en la información proporcionada.

## Limitaciones y advertencias

- Los resultados de benchmarks son declarados por el autor y no están verificados de forma independiente (`verified: false` en el model-index).
- El entrenamiento solo usó pantallas en inglés, turco y alemán; las ganancias en japonés, coreano y chino son transferencia y podrían no generalizar igual en dominios nuevos.
- Tasa de falsos rechazos del 5,1%: en producción, algunos objetivos presentes podrían no localizarse, lo que requiere manejo de errores en el bucle del agente.
- Precisión de clic del 55,3%: insuficiente para automatización totalmente desatendida sin verificación posterior; conviene combinar con comprobaciones de estado.
- Riesgo de alucinación de coordenadas en interfaces no vistas o muy distintas de las de entrenamiento; la negativa mitiga parcialmente este riesgo pero no lo elimina.
- No se detalla la longitud de contexto ni el comportamiento con capturas de muy alta resolución.
- Licencia Apache-2.0 permite uso comercial, pero el benchmark asociado está bajo CC BY 4.0, con obligación de atribución.
- No se declara soporte de tool calling genérico ni de razonamiento multi-paso; el modelo está especializado en grounding y no debe asumirse como un VLM de propósito general.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/eschatialabs/Deixis-4B
- Variante pequeña: https://huggingface.co/eschatialabs/Deixis-0.8B
- Dataset de benchmark: https://huggingface.co/datasets/eschatialabs/DeixisBench
- Sitio web: https://deixisai.com
- Demo: https://demo.deixisai.com
- Paper (submission ICAIIC 2027): https://deixisai.com/research
- GitHub: https://github.com/EschatiaLabs/Deixis
- Ollama: https://ollama.com/mertkayacs/deixis-4b
- LM Studio: https://lmstudio.ai/mertkayaai/deixis-4b
- Docker Hub: https://hub.docker.com/r/mertkayacs/deixis-4b
- ModelScope: https://www.modelscope.ai/models/mertkayaai/Deixis-4B
- Modelo base: https://huggingface.co/Hcompany/Holo-3.1-4B
