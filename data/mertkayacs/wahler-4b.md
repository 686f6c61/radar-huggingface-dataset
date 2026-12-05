# mertkayacs/Wahler-4B

## Resumen

Wähler-4B es un modelo de lenguaje compacto de 4B parámetros especializado en clasificación de texto y toma de decisiones entre opciones predefinidas, desarrollado por Eschatia Labs, un laboratorio de investigación de IA de código abierto independiente y sin ánimo de lucro. Está afinado a partir de `internlm/Intern-Decision-4B` y forma parte del proyecto JevAlt, que agrupa modelos de decisión pequeños para inglés, turco y alemán. Su objetivo no es la generación libre de texto, sino devolver una elección entre alternativas con probabilidades calibradas y capacidad de abstención.

El modelo resuelve un problema concreto: enrutar, clasificar y priorizar entradas —tickets de soporte, leads de ventas, correos de phishing, devoluciones— con salida probabilística fiable y ejecutable en local. Para ello combina un formato de "decision token" con calibración estadística (incluida predicción conforme) y un modo de razonamiento opcional. Su ventana de contexto y su tamaño lo hacen apto para despliegue en dispositivos de consumo.

Es relevante ahora porque ofrece una alternativa de bajo coste y privacidad preservada frente a llamadas a APIs de modelos grandes para tareas de clasificación, con métricas publicadas de precisión (92,0 % en decisiones alemanas retenidas) y de calibración (Brier 0,119), además de builds GGUF de 2,71 GB que caben en RAM modesta.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de internlm/Intern-Decision-4B, etiquetada como qwen3_5 en los tags) |
| Parámetros totales | 4.539.265.536 (4B) |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (se documenta uso con contexto de 4k en las pruebas de RAM) |
| Tipos de cuantización | GGUF Q4_K_M disponible; pesos completos en safetensors |
| Idiomas soportados | alemán (de), inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (pesos completos), GGUF (build Q4_K_M) |
| Pipeline | text-classification |
| Modelo base | internlm/Intern-Decision-4B |
| Tamaño del repositorio | 9,4 GB |
| Dataset de entrenamiento | mertkayacs/jevalt-data |

## Arquitectura y entrenamiento

El modelo parte de `internlm/Intern-Decision-4B`, un transformer de 4B parámetros, y se afina para la tarea de decisión entre opciones. La innovación central es el uso de un formato de "decision token": el modelo emite una elección entre alternativas definidas por el usuario (preguntas de tipo choice, sí/no, puntuaciones ordenadas o una opción `unknown` con abstención) y el servidor JevAlt traduce esa salida a probabilidades calibradas mediante una calibración asociada al modelo. El sistema soporta además predicción conforme, lo que permite umbrales de cobertura y control de riesgo estadístico.

El entrenamiento se apoya en el dataset `mertkayacs/jevalt-data`, generado por la misma pipeline que el conjunto de evaluación, lo que el autor advierte explícitamente (los datos de test provienen de la misma pipeline que los de entrenamiento). El modelo incluye un modo de razonamiento opcional (`reasoning: "off"` en los ejemplos) y está diseñado para integrarse con un servidor local basado en llama.cpp que lee las probabilidades y carga la calibración correspondiente. No se detallan en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron RLHF o DPO.

## Capacidades

- Clasificación de texto y enrutamiento entre opciones predefinidas (equipos, categorías, prioridades).
- Preguntas de elección múltiple, preguntas de sí/no y puntuaciones ordenadas.
- Salida con probabilidades calibradas por opción.
- Abstención explícita mediante la opción `unknown` (`abstain: true`).
- Modo de razonamiento opcional (activado o desactivado por petición).
- Robustez frente a instrucciones inyectadas en el texto de entrada (menor tasa de "planted instruction flips" que el modelo comparado).
- Soporte multilingüe limitado a alemán e inglés, con recomendación de formular situación, pregunta y opciones en alemán.
- Integración con servidor local JevAlt (API Jev) y con Ollama.
- Capacidad de visión declarada en los tags (`image-text-to-text`), aunque no se documenta su uso en la model card.

## Casos de uso

- Enrutamiento de tickets de soporte: el modelo recibe el texto del ticket y las categorías de equipo (facturación, soporte técnico, ventas, cuenta) y devuelve la asignación con probabilidad; en el ejemplo registrado asigna "Abrechnung" con 91,8 % de confianza.
- Triaje de incidencias críticas: clasificar reportes de caídas o fallos como "Kritisch" u otras severidades, con umbral de abstención cuando la confianza es baja, para escalar solo los casos claros.
- Cualificación de leads comerciales: etiquetar contactos como "Heiß" u otras categorías según el texto del formulario, con probabilidades que permiten priorizar la cola de ventas.
- Gestión de devoluciones: responder preguntas de sí/no sobre si un caso cumple la ventana de devolución de 14 días (ejemplo registrado: "Nein" con 95,5 %), integrándose en un flujo de atención al cliente.
- Detección de phishing con instrucciones inyectadas: clasificar correos sospechosos en "Quarantäne" u otras acciones, con resistencia medida a instrucciones plantadas en el cuerpo del mensaje.
- Detección de información faltante: usar la abstención (`unknown`) cuando la entrada no contiene el dato necesario, como un mensaje de hotel sin el detalle de la reserva (ejemplo registrado: 96,2 % en "unbekannt").
- Despliegue en local o en el borde: ejecutar el modelo Q4_K_M con unos 3 GB de RAM para clasificación privada sin enviar datos a la nube, por ejemplo en un portátil o un servidor pequeño.

## Benchmarks y rendimiento

| Métrica | Wähler-4B | Kev-4B |
|---|---|---|
| Precisión en decisiones alemanas retenidas | 92,0 % | 81,1 % |
| Brier score | 0,119 | 0,298 |
| Instrucciones plantadas que provocan cambio de decisión | 17,5 % | 36,0 % |
| Test en vivo (4 de octubre de 2026) | 122/130 | no disponible |

El autor advierte que el conjunto de test proviene de la misma pipeline de datos que el entrenamiento. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- Pesos completos en safetensors: repositorio de 9,4 GB; la inferencia en precisión completa requiere aproximadamente 9-10 GB de VRAM o RAM.
- Build GGUF Q4_K_M: archivo de 2,71 GB y pico de RAM de 3,03 GB con contexto de 4k, según el autor.
- Cabe en GPU de consumo: una RTX 3060 de 12 GB o superior ejecuta los pesos completos; cualquier GPU con 4 GB o más puede ejecutar la cuantización Q4_K_M.
- Despliegue con llama.cpp a través del servidor JevAlt (`jevalt serve`), con backend Transformers para pesos completos, y con Ollama (`ollama run mertkayacs/wahler-4b`).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Precisión (decisiones alemanas) | Brier | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Wähler-4B | 4B | no disponible | 92,0 % | 0,119 | Apache-2.0 | Hugging Face, GGUF, Ollama |
| Kev-4B | no disponible | no disponible | 81,1 % | 0,298 | no disponible | no disponible |
| internlm/Intern-Decision-4B (base) | 4B | no disponible | no disponible | no disponible | no disponible | Hugging Face |

No se dispone de datos de otros modelos comparables de clasificación en la información proporcionada.

## Limitaciones y advertencias

- El conjunto de evaluación procede de la misma pipeline de datos que el entrenamiento, lo que puede inflar las métricas reportadas; no hay validación con datos externos independientes.
- El modelo está pensado para elegir entre opciones predefinidas, no para generación libre de texto; su uso fuera de ese formato puede dar resultados poco fiables.
- Idiomas limitados a alemán e inglés; el autor recomienda formular las peticiones en alemán.
- Riesgo de alucinación en el sentido de elegir una opción incorrecta con alta confianza; la calibración mitiga pero no elimina este riesgo, por lo que conviene usar umbrales de abstención.
- Sesgos conocidos: no documentados en la información disponible.
- Licencia Apache-2.0, que permite uso comercial, pero conviene revisar las condiciones del modelo base `internlm/Intern-Decision-4B`.
- La capacidad de visión aparece en los tags pero no se documenta su funcionamiento ni su calidad.
- Proyecto joven y de nicho (113 descargas en el momento de la consulta, 2 likes), con soporte y mantenimiento limitados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mertkayacs/Wahler-4B
- Builds GGUF: https://huggingface.co/mertkayacs/Wahler-4B-GGUF
- Página del proyecto: https://jevalt.mertkayacs.com/models/wahler-4b/
- Repositorio GitHub JevAlt: https://github.com/mertkayacs/jevalt
- Demo Emberwick: https://emberwick.mertkayacs.com
- Dataset de entrenamiento: https://huggingface.co/datasets/mertkayacs/jevalt-data
- Resultados de benchmark: https://huggingface.co/datasets/mertkayacs/jevalt-bench
- Evaluador JevOss: https://github.com/mertkayacs/jevoss
- Página de benchmarks: https://eschatialabs.com/benchmarks/jevalt-bench/
- Guía de ejecución local: https://github.com/mertkayacs/jevalt/blob/main/docs/local.md
- Ollama: https://ollama.com/mertkayacs/wahler-4b
