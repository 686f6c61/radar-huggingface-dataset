# eschatialabs/Deixis-0.8B

## Resumen

Deixis-0.8B es un modelo de visión-lenguaje de 0,85 mil millones de parámetros desarrollado por Eschatia Labs, especializado en GUI grounding: dado un captura de pantalla y una instrucción en lenguaje natural, devuelve la coordenada de clic, la caja delimitadora, un arrastre o una negativa explícita cuando el objetivo no está presente. Está afinado a partir de Hcompany/Holo-3.1-0.8B y se distribuye bajo licencia Apache-2.0 con pesos en safetensors, pensado para ejecutarse en dispositivo (edge) e incluso en navegador.

El modelo resuelve un problema concreto de la automatización de interfaces: localizar controles en pantallas reales sin depender exclusivamente del árbol de accesibilidad. Frente a su modelo base, eleva la precisión de clic del 30,6 % al 44,5 %, el IoU50 de caja del 1,3 % al 29,8 % y la tasa de rechazo de objetivos ausentes del 20,8 % al 63,3 %, manteniendo una tasa de falsos rechazos del 5,5 %. Soporta seis idiomas (inglés, turco, alemán, japonés, coreano y chino) y forma parte de un ecosistema completo que incluye el benchmark DeixisBench y la herramienta localdive.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language transformer (etiqueta qwen3_5), pipeline image-text-to-text |
| Parametros totales | 852.985.920 (~0,85B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos safetensors; distribucion via Ollama, LM Studio y Docker Hub) |
| Idiomas soportados | Ingles, turco, aleman, japones, coreano, chino (en, tr, de, ja, ko, zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (tamano del repo: 5,2 GB) |

## Arquitectura y entrenamiento

Deixis-0.8B es un ajuste fino (finetune) de Hcompany/Holo-3.1-0.8B, un modelo de visión-lenguaje de arquitectura transformer con etiqueta qwen3_5 en el Hub. El modelo recibe una captura de pantalla y una instrucción textual, y produce un objeto JSON sobre una rejilla normalizada de 0 a 1.000 que representa una de cuatro formas de respuesta: clic (`{"x": ..., "y": ...}`), caja (`{"box": [x1, y1, x2, y2]}`), arrastre (`{"start": {...}, "end": {...}}`) o negativa (`{"not_found": true}`). Para convertir a píxeles se multiplica la coordenada por el ancho o alto de la imagen dividido entre 1.000.

El entrenamiento se realizó sobre capturas de pantalla en inglés, turco y alemán exclusivamente; las mejoras observadas en japonés, coreano y chino se atribuyen a transferencia, no a datos de entrenamiento directos. El modelo base Holo-3.1-0.8B se especializa en grounding visual y el ajuste de Eschatia Labs añade la capacidad de rechazo explícito de objetivos ausentes, una innovación clave para evitar clics erróneos en agentes de automatización. No se dispone de información sobre el número de tokens de entrenamiento, la composición exacta del dataset ni si se emplearon técnicas de RLHF o DPO.

## Capacidades

- GUI grounding: localización de controles en capturas de pantalla mediante clic, caja delimitadora o arrastre.
- Rechazo de objetivos ausentes: devuelve `{"not_found": true}` cuando el elemento solicitado no aparece en la pantalla.
- Cuatro formas de respuesta en JSON sobre rejilla normalizada 0-1.000.
- Soporte multilingüe en seis idiomas: inglés, turco, alemán, japonés, coreano y chino.
- Capacidad de agente de interfaz gráfica (GUI agent) y computer-use, orientada a automatización de escritorio y navegador.
- Integración en pipelines de agentes web y de navegador (web-agent, browser-agent).
- Uso en accesibilidad, RPA y pruebas de interfaz (UI testing).
- Ejecución en dispositivo (on-device / edge) y en navegador por su tamaño reducido.
- No se documentan capacidades de generación de texto libre, razonamiento general, código o matemáticas fuera del ámbito de grounding.

## Casos de uso

- Automatización de escritorio (RPA): el modelo localiza botones y campos en capturas de pantalla y devuelve coordenadas de clic, permitiendo a un agente ejecutar flujos sobre aplicaciones sin árbol de accesibilidad fiable.
- Agentes de navegador: integrado en un agente web, identifica enlaces, pestañas y controles a partir de la captura de la página y decide dónde hacer clic o arrastrar.
- localdive y alternativas locales a Skydive: cuando el árbol de accesibilidad no expone un objetivo, Deixis-0.8B apunta o hace clic en el control nombrado por la instrucción, todo en la máquina del usuario.
- Pruebas de interfaz (UI testing): genera acciones de clic, caja o arrastre sobre capturas para validar que los controles esperados existen y están en la posición correcta.
- Accesibilidad: asiste a usuarios con dificultades motoras traduciendo instrucciones en lenguaje natural en coordenadas de interacción sobre la pantalla.
- Automatización multilingüe: al soportar seis idiomas, permite instrucciones en turco, alemán, japonés, coreano o chino sobre interfaces en esos idiomas, útil en equipos internacionales.
- Ejecución en dispositivo y entornos aislados: su tamaño de 0,85B permite desplegarlo en equipos con memoria limitada o en máquinas air-gapped, sin depender de la nube.
- Formularios y hojas de cálculo: el modelo puede señalar celdas, campos y pestañas (por ejemplo, hacer clic en "Save" o arrastrar una pestaña) en capturas de aplicaciones de oficina.

## Benchmarks y rendimiento

Resultados declarados por el autor en DeixisBench test v2 (dataset `eschatialabs/DeixisBench`, split test). No verificados de forma independiente.

| Metrica | Valor |
|---|---|
| Click accuracy (refusal prompt) | 44,5 % |
| Box IoU50 | 29,8 % |
| Drag accuracy | 31,7 % |
| Absent targets refused | 63,3 % |
| Present targets refused (false-refusal-rate, menor es mejor) | 5,5 % |

Mejoras declaradas frente al modelo base Holo-3.1-0.8B: clic de 30,6 % a 44,5 %, IoU50 de caja de 1,3 % a 29,8 %, precisión de arrastre de 9,0 % a 31,7 %, rechazo de ausentes de 20,8 % a 63,3 % y falsos rechazos de 24,9 % a 5,5 %. La precisión de clic mejora en los seis idiomas, entre 9,0 puntos (chino) y 21,2 puntos (turco).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 0,85B de parámetros en safetensors (repo de 5,2 GB) es viable en GPU de consumo, aunque el dato exacto por cuantización no se publica.
- GPU recomendadas: no se especifican modelos concretos; el autor indica que el modelo está pensado para ejecutarse en una única GPU de consumo y que la versión 0,8B está diseñada para funcionar en el navegador.
- Cabe en GPU de consumo: sí, por su tamaño reducido (0,85B); no se detallan modelos concretos como RTX 4090 o similares.
- Opciones de despliegue: transformers (librería declarada), Ollama (`mertkayacs/deixis-0.8b`), LM Studio (`mertkayaai/deixis-0.8b`), Docker Hub (`mertkayacs/deixis-0.8b`) y ModelScope (`mertkayaai/Deixis-0.8B`).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento GUI grounding | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Deixis-0.8B | 0,85B | No disponible | Clic 44,5 %, IoU50 29,8 %, arrastre 31,7 %, rechazo 63,3 % (DeixisBench test v2) | Apache-2.0 | Hugging Face, Ollama, LM Studio, Docker Hub, ModelScope |
| Deixis-4B | 4B (aprox.) | No disponible | En subconjunto compartido de DeixisBench: IoU50 46,2 %, arrastre 37,0 %, rechazo 70,6 %, falsos rechazos 4,3 % | Apache-2.0 | Hugging Face |
| Holo-3.1-0.8B (modelo base) | 0,8B (aprox.) | No disponible | Clic 30,6 %, IoU50 1,3 %, arrastre 9,0 %, rechazo 20,8 %, falsos rechazos 24,9 % | No disponible en la informacion | Hugging Face (Hcompany) |
| Qwen3-VL-4B | 4B (aprox.) | No disponible | Rechazo 73,9 %, falsos rechazos 34,2 % (subconjunto compartido) | No disponible en la informacion | No disponible en la informacion |
| UI-Venus-1.5 | No disponible | No disponible | Mayor precision de clic que Deixis segun el autor | No disponible en la informacion | No disponible en la informacion |

El autor señala que Deixis-4B supera en caja y arrastre a cualquier modelo abierto probado, incluidos modelos de hasta 32B, y que dos modelos UI-Venus-1.5 logran mayor precisión de clic. Los datos comparativos provienen del propio autor y no están verificados de forma independiente.

## Limitaciones y advertencias

- Los resultados de benchmarks son declarados por el autor y no han sido verificados de forma independiente (`verified: false` en el model-index).
- El entrenamiento se realizó solo con capturas en inglés, turco y alemán; el rendimiento en japonés, coreano y chino depende de transferencia y puede ser menos fiable.
- No se documenta la longitud de contexto ni la resolución de imagen soportada, lo que limita la planificación de despliegues con capturas de alta resolución.
- Riesgo de alucinación de coordenadas: el modelo puede devolver un punto o caja para un objetivo inexistente si no activa la negativa; la tasa de rechazo de ausentes es del 63,3 %, lo que implica que en torno a un 36,7 % de objetivos ausentes no se rechazan.
- La tasa de falsos rechazos del 5,5 % implica que algunos objetivos presentes no se localizan.
- El modelo está orientado exclusivamente a grounding visual; no es un modelo de propósito general para generación de texto, razonamiento o código.
- Licencia Apache-2.0: permite uso comercial, pero conviene revisar las condiciones del modelo base Holo-3.1-0.8B de Hcompany, cuya licencia no se detalla en la información disponible.
- El repositorio ocupa 5,2 GB, un tamaño considerable para un modelo de 0,85B, probablemente por incluir recursos adicionales; verificar el contenido antes de desplegar en entornos con almacenamiento limitado.
- No se publican datos de latencia ni throughput, por lo que el rendimiento en producción debe medirse en el hardware objetivo.

## Enlaces

- Hugging Face: https://huggingface.co/eschatialabs/Deixis-0.8B
- Dataset DeixisBench: https://huggingface.co/datasets/eschatialabs/DeixisBench
- Modelo hermano Deixis-4B: https://huggingface.co/eschatialabs/Deixis-4B
- Modelo base Holo-3.1-0.8B: https://huggingface.co/Hcompany/Holo-3.1-0.8B
- Sitio web: https://deixisai.com
- Demo: https://demo.deixisai.com
- Paper (submision ICAIIC 2027): https://deixisai.com/research
- GitHub: https://github.com/EschatiaLabs/Deixis
- localdive (repositorio): https://github.com/EschatiaLabs/localdive
- localdive (sitio): https://localdive.mertkayacs.com
- Ollama: https://ollama.com/mertkayacs/deixis-0.8b
- LM Studio: https://lmstudio.ai/mertkayaai/deixis-0.8b
- Docker Hub: https://hub.docker.com/r/mertkayacs/deixis-0.8b
- ModelScope: https://www.modelscope.ai/models/mertkayaai/Deixis-0.8B
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
