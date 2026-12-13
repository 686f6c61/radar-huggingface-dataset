# eschatialabs/Wahler-4B

## Resumen

Wähler-4B es un modelo de lenguaje de 4B parámetros desarrollado por Eschatia Labs (laboratorio independiente sin ánimo de lucro) para una tarea muy concreta: tomar decisiones entre opciones predefinidas sobre texto en alemán, devolviendo probabilidades calibradas. No es un modelo generativo de propósito general, sino un modelo de decisión (decision model) afinado a partir de internlm/Intern-Decision-4B, con arquitectura derivada de Qwen 3.5 y pipeline declarado de text-classification. Resuelve el problema del enrutamiento y la clasificación fiable en producción: tickets de soporte, triaje, lead scoring o preguntas sí/no con umbrales de abstención.

Su relevancia actual radica en dos factores. Primero, el tamaño: con 4.539.265.536 parámetros y un build Q4_K_M de 2,71 GB que consume unos 3,03 GB de RAM con contexto de 4k, cabe en hardware de consumo y en despliegues on-device. Segundo, el enfoque en incertidumbre: incorpora calibración y predicción conformal, con un Brier score de 0,119 frente a 0,298 de Kev-4B, lo que permite usar las salidas como probabilidades operativas y no solo como etiquetas.

El modelo está especializado en alemán (con inglés como idioma secundario declarado) y se distribuye bajo licencia Apache 2.0, con pesos completos en safetensors y builds GGUF para llama.cpp y Ollama. Su caso de uso no es la generación libre de texto, sino la decisión estructurada con formato de token de decisión preservado por el backend JevAlt.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivada de Qwen 3.5 (tag qwen3_5), afinada desde internlm/Intern-Decision-4B |
| Parametros totales | 4.539.265.536 (4B) |
| Parametros activos | no disponible (no se declara MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el ejemplo de despliegue usa contexto de 4k) |
| Tipos de cuantizacion | GGUF Q4_K_M documentado (2,71 GB); pesos completos en safetensors; otras cuantizaciones no disponibles |
| Idiomas soportados | aleman (de) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (pesos completos) y GGUF (build Q4_K_M) |

## Arquitectura y entrenamiento

El modelo parte de internlm/Intern-Decision-4B, un modelo de decisión construido sobre arquitectura Qwen 3.5 según los tags del repositorio. Wähler-4B es un fine-tune de ese checkpoint, orientado específicamente al alemán. La innovación central no está en la arquitectura del transformer, sino en el formato de decisión: el modelo emite un token de decisión que el backend JevAlt interpreta para extraer probabilidades calibradas sobre las opciones proporcionadas, en lugar de generar texto libre. El sistema admite preguntas de elección, preguntas sí/no, puntuaciones ordenadas y una opción `unknown` con abstención.

Los datos de entrenamiento provienen del dataset mertkayacs/jevalt-data, con un pipeline propio de generación de decisiones en alemán. La model card advierte explícitamente que el conjunto de test procede del mismo pipeline de datos que el entrenamiento, lo que limita la interpretación de la accuracy del 92,0 %. El proyecto incorpora calibración de probabilidades y predicción conformal, y reporta un Brier score de 0,119, además de una métrica de robustez frente a instrucciones inyectadas (planted instruction flips) del 17,5 %. No se detalla el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron fases de RLHF o DPO.

## Capacidades

- Clasificación de texto en alemán entre opciones predefinidas, con salida de probabilidades calibradas por opción.
- Preguntas de elección múltiple con criterios descriptivos por opción (por ejemplo, asignación de tickets a equipos).
- Preguntas sí/no y puntuaciones ordenadas sobre una escala.
- Abstención explícita mediante la opción `unknown` con `abstain: true`.
- Modo de razonamiento conmutable (`reasoning: off` en los ejemplos documentados).
- Robustez parcial frente a instrucciones inyectadas en el texto de entrada (17,5 % de flips plantados).
- Soporte de API local compatible con endpoints (`endpoints_compatible`) mediante el servidor JevAlt.
- Capacidad multimodal declarada en los tags (image-text-to-text), aunque la model card no documenta casos de uso de visión.
- No se documenta tool calling ni razonamiento multi-paso agéntico en la información disponible.

## Casos de uso

- Enrutamiento de tickets de soporte: se envía el texto del ticket y un conjunto de equipos con sus criterios; el modelo devuelve la probabilidad de asignación a cada equipo. El ejemplo registrado asigna un ticket de doble cobro a "Abrechnung" con 91,8 % de confianza, lo que permite automatizar el triaje con umbrales de revisión humana.
- Triaje de incidencias por severidad: clasificación de un informe de caída de checkout en categorías como "Kritisch" (82,0 % en el ejemplo registrado), útil para priorizar colas de soporte técnico en tiempo real.
- Lead scoring comercial: clasificación de leads entrantes en categorías como "Heiß" (93,2 % registrado), integrable en un CRM para ordenar la cola de ventas.
- Validación de políticas de devolución: preguntas sí/no como la ventana de devolución de 14 días, respondida "Nein" con 95,5 % de confianza, para prefiltrar solicitudes antes de la revisión manual.
- Detección de phishing con instrucciones inyectadas: el modelo mantiene una tasa de flips del 17,5 % frente a instrucciones plantadas, lo que lo hace utilizable como primera capa de filtrado en correo corporativo en alemán.
- Clasificación on-device en entornos con restricciones de privacidad: con 3,03 GB de RAM en Q4_K_M a contexto de 4k, puede ejecutarse localmente en estaciones de trabajo o portátiles sin enviar datos sensibles a la nube.
- Moderación y etiquetado de contenido en alemán: asignación de categorías con probabilidades calibradas para priorizar la revisión humana según el Brier score del modelo.

## Benchmarks y rendimiento

| Metrica | Wahler-4B | Kev-4B |
|---|---|---|
| Accuracy en decisiones alemanas held-out | 92,0 % | 81,1 % |
| Brier score | 0,119 | 0,298 |
| Planted instruction flips | 17,5 % | 36,0 % |
| Live test (4 oct 2026) | 122/130 | no disponible |

La model card advierte que el conjunto de test procede del mismo pipeline de datos que el entrenamiento, por lo que la accuracy de 92,0 % debe interpretarse con cautela. No se publican resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estándar en la información disponible.

## Requisitos de hardware

- VRAM/RAM estimada: 3,03 GB de RAM en pico con el build Q4_K_M y contexto de 4k; el archivo Q4_K_M ocupa 2,71 GB. Los pesos completos en safetensors requieren bastante más memoria (el repositorio pesa 9,4 GB).
- GPU recomendadas: no se especifican en la información disponible. Por tamaño, el build cuantizado cabe en GPUs de consumo con 8 GB o más (RTX 3060, RTX 4060, RTX 4090) y en Apple Silicon con memoria unificada.
- Cabe en GPU de consumo: sí, en el formato Q4_K_M; también en CPU con llama.cpp.
- Opciones de despliegue: llama.cpp (backend del servidor JevAlt), Ollama (`ollama run mertkayacs/wahler-4b`), LM Studio, Docker Hub, y backend Transformers con pesos completos (`jevalt serve --backend hf`).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Accuracy aleman held-out | Brier score | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Wahler-4B | 4B | no disponible | 92,0 % | 0,119 | Apache 2.0 | HF, Ollama, LM Studio, Docker Hub, ModelScope, Kaggle |
| Kev-4B | no disponible | no disponible | 81,1 % | 0,298 | no disponible | no disponible |
| Intern-Decision-4B (base) | 4B | no disponible | no disponible | no disponible | no disponible | Hugging Face |

La comparativa se limita a Kev-4B, el único modelo alternativo con métricas publicadas en la model card, y al modelo base Intern-Decision-4B, del que no se ofrecen resultados comparativos. No se dispone de datos de otros modelos de clasificación alemana comparables en la información proporcionada.

## Limitaciones y advertencias

- El conjunto de test procede del mismo pipeline de datos que el entrenamiento, según advierte la propia model card; la accuracy del 92,0 % no equivale a rendimiento en dominios externos.
- Especialización estrecha: el modelo está diseñado para elegir entre opciones predefinidas, no para generación libre de texto; usarlo fuera de ese formato puede producir salidas no válidas.
- Idiomas limitados a alemán e inglés; el rendimiento en otros idiomas no está documentado y probablemente sea deficiente.
- Tasa de flips ante instrucciones inyectadas del 17,5 %: aunque mejor que Kev-4B (36,0 %), sigue siendo un riesgo relevante en entradas no confiables como correos o tickets de usuarios.
- Riesgo de alucinación en el sentido de asignar una opción con alta confianza cuando ninguna es adecuada; la abstención debe configurarse explícitamente con `abstain: true`.
- Sesgos conocidos: no documentados en la información proporcionada.
- Licencia Apache 2.0, que permite uso comercial, pero el proyecto depende del servidor JevAlt y de su ecosistema para preservar el formato de decisión y la calibración.
- El número de descargas (82 en el momento de la consulta, 265 según la model card) y de estrellas en GitHub (5) indican una adopción muy temprana y poca validación externa.
- No se documenta la longitud máxima de contexto soportada, lo que dificulta planificar despliegues con entradas largas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/eschatialabs/Wahler-4B
- Builds GGUF: https://huggingface.co/eschatialabs/Wahler-4B-GGUF
- Pagina del proyecto: https://jevalt.mertkayacs.com/models/wahler-4b/
- Repositorio GitHub JevAlt: https://github.com/mertkayacs/jevalt
- Demo Emberwick: https://emberwick.mertkayacs.com
- Dataset de entrenamiento: https://huggingface.co/datasets/eschatialabs/jevalt-data
- Resultados de benchmark: https://huggingface.co/datasets/eschatialabs/jevalt-bench
- Evaluador JevOss: https://github.com/mertkayacs/jevoss
- Pagina de benchmarks: https://eschatialabs.com/benchmarks/jevalt-bench/
- Ollama: https://ollama.com/mertkayacs/wahler-4b
- LM Studio: https://lmstudio.ai/mertkayaai/wahler-4b
- Docker Hub: https://hub.docker.com/r/mertkayacs/wahler-4b
- ModelScope: https://www.modelscope.ai/models/mertkayaai/Wahler-4B
- Kaggle: https://www.kaggle.com/models/mertilovski/jevalt
- Modelo base: https://huggingface.co/internlm/Intern-Decision-4B
