# keyvan-ai/Mankei-Reflex

## Resumen

Mankei Reflex es un modelo de decisión no autorregresivo desarrollado por keyvan-ai, presentado como el primer modelo alemán de su clase. A diferencia de los LLM generativos, no produce texto: recibe un estado y un conjunto de preguntas tipadas y devuelve valores tipados con probabilidades calibradas en un único forward pass, sin generar tokens. Está pensado para routing, guardrails, clasificación, scoring y bucles de decisión en tiempo real, compitiendo con la categoría de los llamados "System One models" (tipo TypeSafe Jev).

El modelo se construye sobre los pesos base de keyvan-ai/Mankei-1B-Chat y keyvan-ai/Mankei-326M-Embedder, y su primitiva de salida se organiza en tres tipos: Choice (2-255 opciones), Scale (valor esperado sobre escala ordenada) y Yes/No (probabilidad). La latencia declarada es de aproximadamente 15 ms por decisión y 17 ms para cinco preguntas en su servidor de inferencia, con despliegue on-premise en GPU (bf16) o CPU.

Su relevancia actual reside en el nicho de decisiones estructuradas y auditables para entornos con requisitos de soberanía de datos (RGPD, EU AI Act), donde un LLM generativo añade latencia, coste por token y riesgo de alucinación innecesarios. La licencia es una licencia de evaluación propia con acceso restringido por solicitud, lo que limita su uso comercial directo sin acuerdo con el autor.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | No autorregresiva (modelo de decisión, "System One"); no se detalla la topología interna en la información disponible |
| Parámetros totales | No disponible (el repo ocupa 0,7 GB; el modelo base es de 1B) |
| Parámetros activos | No aplica (no se declara MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | bf16 para GPU; ejecución en CPU sin cuantización especificada |
| Idiomas soportados | Alemán (principal), inglés; bloques de dominio en francés bajo petición |
| Licencia | Mankei Reflex Evaluation License (acceso restringido por solicitud) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

Mankei Reflex es un modelo de decisión no autorregresivo: en lugar de decodificar una secuencia de tokens, procesa el estado de entrada junto con un esquema de preguntas tipadas y emite directamente los valores de salida con sus probabilidades. Las primitivas soportadas son Choice (entre 2 y 255 opciones, con o sin descripciones), Scale (escala ordenada con valor esperado) y Yes/No (probabilidad). Esta formulación elimina el parseo de prompts y la prosa de razonamiento, y con ello el riesgo de texto alucinado en la salida.

El modelo se apoya en los pesos de keyvan-ai/Mankei-1B-Chat y keyvan-ai/Mankei-326M-Embedder. La calibración está integrada en cada bloque, con un ECE de 0,031 sin ajuste post-hoc según la model card. La extensibilidad se realiza mediante "bloques de dominio" entrenados con el Mankei Schema Factory, que permiten añadir nuevos esquemas de decisión sin reentrenar el núcleo. No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se emplearon RLHF o DPO.

## Capacidades

- Clasificación de intención y escenario con salida tipada y probabilidades calibradas.
- Preguntas de elección sobre conjuntos de opciones no vistos (leave-one-schema-out), con cobertura del 67,5 % a un error máximo del 1 %.
- Routing y enrutamiento de documentos (por ejemplo, facturas) hacia destinos predefinidos.
- Guardrails y filtrado de seguridad en pipelines de agentes.
- Observabilidad de agentes: evaluación de estados intermedios en bucles multi-paso.
- Bucles de decisión en tiempo real para robótica, drones y conducción autónoma.
- Automatización de navegador y RPA con decisiones estructuradas por paso.
- Detección de intrusiones y scoring de seguridad.
- Soporte multilingüe alemán-inglés, con bloques de dominio en francés bajo petición.
- Interfaz HTTP (`/v1/reflex` y `/v1/systemone`) y paquete Python `mankei_decide`.

## Casos de uso

- Routing de intenciones en atención al cliente: el modelo clasifica la consulta entrante en una de hasta 255 opciones tipadas en un solo forward pass (~15 ms), lo que permite derivar al departamento correcto sin coste por token ni latencia de generación.
- Enrutamiento de facturas en document AI: con la primitiva Choice se asigna cada documento a un destino contable con probabilidad calibrada, lo que facilita umbrales de confianza y revisión humana solo en los casos de baja certeza.
- Guardrails en pipelines de agentes: cada acción propuesta por un LLM se evalúa con preguntas Yes/No y Scale antes de ejecutarse, añadiendo una capa de verificación determinista y de baja latencia.
- Observabilidad de agentes: el modelo puntúa estados intermedios de un agente multi-paso (¿ha completado el objetivo?, ¿está bloqueado?) con salidas estructuradas aptas para telemetría y alertas.
- Bucles de decisión en robótica y drones: la demo Reflex Pilot muestra la evaluación de cada obstáculo en un solo pase (~15 ms) con una regla en código que decide ascender, esquivar o aterrizar, adecuado por la latencia de milisegundos.
- Automatización de navegador y RPA: Reflex Browser decide en cada paso de un portal de servicios qué elemento seleccionar o qué formulario rellenar, con decisiones tipadas y auditables.
- Detección de intrusiones: clasificación de eventos de seguridad en categorías predefinidas con probabilidades calibradas, desplegable on-premise para no exportar datos sensibles.
- Despliegue soberano en empresas europeas: ejecución en hardware propio (GPU bf16 o CPU) sin salida de datos de la red, alineado con requisitos de RGPD y EU AI Act.

## Benchmarks y rendimiento

Datos declarados por el autor (no verificados de forma independiente):

| Tarea | Dataset | Métrica | Valor |
|---|---|---|---|
| Clasificación de intención, 60 clases, una llamada | MASSIVE (de-DE), test | Accuracy | 78,8 |
| Clasificación de intención, 60 clases, una llamada | MASSIVE (de-DE), test | ECE | 0,088 |
| Clasificación de escenario, 18 clases, una llamada | MASSIVE (de-DE), test | Accuracy | 86,6 |
| Leave-one-schema-out, preguntas de elección sobre opciones no vistas (ocho familias de dominio) | Mankei Schema Factory, esquemas reservados | Accuracy | 95,1 |
| Leave-one-schema-out, preguntas de elección sobre opciones no vistas | Mankei Schema Factory, esquemas reservados | Cobertura a ≤ 1 % de error | 67,5 |

Latencia declarada por el autor: ~15 ms por decisión y ~17 ms para cinco preguntas en su servidor de inferencia (GPU de centro de datos compartida); ~40 ms para cuatro estados × tres preguntas en un lote y ~240 ms para 100 preguntas en una llamada sobre GPU de estación de trabajo.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el repo ocupa 0,7 GB y el modelo base es de 1B, por lo que en bf16 cabría en GPUs de consumo con 8 GB o más.
- GPU recomendadas: GPU de centro de datos para el rendimiento declarado de ~15 ms por decisión; GPU de estación de trabajo para lotes mayores (~240 ms para 100 preguntas).
- Ejecución en CPU: soportada según la model card, sin cifras de latencia publicadas.
- Cabe en GPU de consumo: previsiblemente sí por tamaño, aunque no se confirma en la información disponible.
- Opciones de despliegue: servidor de inferencia propio con API HTTP (`/v1/reflex`, `/v1/systemone`) y paquete Python `mankei_decide`; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: ~15 ms por decisión, ~17 ms para cinco preguntas, ~40 ms para 4×3 en lote y ~240 ms para 100 preguntas en una llamada.

## Comparativa con modelos similares

| Modelo | Clase | Idiomas | Salida | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mankei Reflex | Modelo de decisión no autorregresivo | Alemán, inglés | Tipada con probabilidades calibradas | Evaluation License (acceso por solicitud) | Hugging Face con gate |
| TypeSafe Jev | Modelo de decisión tipado (referencia citada por el autor) | No disponible | Tipada | No disponible | No disponible |
| LLM generativos de ~1B (familia Mankei-1B-Chat) | Autorregresivo | Multilingüe | Texto libre | No disponible en esta ficha | Hugging Face |

La comparación cuantitativa con Jev u otras alternativas no está disponible en la información proporcionada; el autor posiciona Reflex como la primera alternativa alemana de esta clase.

## Limitaciones y advertencias

- Modelo de decisión, no generativo: no produce texto libre ni razonamiento en prosa; no sustituye a un LLM para tareas abiertas.
- Cobertura limitada en escenarios fuera de distribución: 67,5 % de cobertura a ≤ 1 % de error en esquemas no vistos, lo que implica que una parte relevante de las consultas quedará sin respuesta fiable.
- Calibración declarada por el autor y no verificada de forma independiente (campo `verified: false` en el model-index).
- Idiomas limitados a alemán e inglés; el francés solo mediante bloques de dominio bajo petición.
- Licencia de evaluación con acceso restringido por solicitud (organización y alcance de evaluación declarados); el uso comercial requiere acuerdo con el autor.
- Riesgo de sesgo y alucinación no evaluado en la información disponible; al ser clasificación, el riesgo se traslada a falsos positivos y negativos en las decisiones.
- Longitud de contexto no publicada, lo que dificulta planificar entradas largas.
- Dependencia del esquema: los nuevos dominios requieren bloques entrenados con el Mankei Schema Factory.

## Enlaces

- Hugging Face: https://huggingface.co/keyvan-ai/Mankei-Reflex
- Demo Reflex Pilot: https://mankei.ai/reflex/
- Demo Reflex Browser: https://mankei.ai/reflex/browser/
- Sitio del autor: https://mankei.ai
- Ejemplos de cliente (GitHub): https://github.com/Keyvanhardani/reflex-examples
- Familia de modelos Mankei: https://huggingface.co/keyvan-ai
- Modelo base chat: https://huggingface.co/keyvan-ai/Mankei-1B-Chat
- Modelo base embedder: https://huggingface.co/keyvan-ai/Mankei-326M-Embedder
