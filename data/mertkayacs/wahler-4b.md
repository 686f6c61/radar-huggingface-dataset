# mertkayacs/Wahler-4B

## Resumen

Wähler-4B es un modelo de lenguaje de 4.000 millones de parámetros desarrollado por Eschatia Labs (Mert Kaya, `mertkayacs`) dentro del proyecto JevAlt, orientado específicamente a tareas de decisión y clasificación de texto en alemán e inglés. Se construye como un fine-tune de `internlm/Intern-Decision-4B` y está diseñado para recibir una situación y un conjunto de opciones predefinidas, devolviendo una etiqueta con probabilidades calibradas y, opcionalmente, abstención.

El modelo destaca por integrar calibración (puntuación Brier de 0,119 frente a 0,298 de Kev-4B) y predicción conforme, además de un mecanismo de "decision-token" que preserva el formato de decisión y la calibración en los backends de Transformers y llama.cpp. Reporta un 92,0 % de precisión en alemán sobre un conjunto de decisiones retenidas, frente al 81,1 % de Kev-4B.

Es relevante porque cubre un nicho poco atendido: modelos pequeños, ejecutables en local (3,03 GB de RAM en cuantización Q4_K_M con contexto de 4k), pensados para enrutamiento, triaje y clasificación con incertidumbre cuantificada, en lugar de generación libre de texto. La licencia Apache-2.0 y la disponibilidad en Ollama, LM Studio, Docker Hub, ModelScope y Kaggle facilitan su despliegue en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (fine-tune de internlm/Intern-Decision-4B; tag `qwen3_5`) |
| Parametros totales | 4B |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (el ejemplo de referencia usa 4k) |
| Tipos de cuantizacion | GGUF Q4_K_M (2,71 GB); pesos completos en safetensors |
| Idiomas soportados | alemán (de), inglés (en) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (repo principal), GGUF (build separado) |

## Arquitectura y entrenamiento

Wähler-4B parte de `internlm/Intern-Decision-4B`, un modelo de decisión de 4B parámetros, y se ajusta mediante fine-tuning (`base_model_relation: finetune`) sobre el dataset `mertkayacs/jevalt-data`. La arquitectura es de tipo transformer; las etiquetas del repositorio mencionan `qwen3_5`, lo que sugiere una base derivada de la familia Qwen 3.5, aunque la model card no detalla la configuración interna de capas, cabezas de atención ni mecanismos de atención.

El entrenamiento se centra en el formato de "decision-token": el modelo recibe un estado (situación textual), una pregunta con tipo (`choice`, sí/no, puntuaciones ordenadas) y criterios, y emite una etiqueta con probabilidad. El proyecto incorpora calibración de probabilidades y predicción conforme, de modo que las salidas no son solo etiquetas sino distribuciones calibradas que permiten abstención (`abstain: true`). No se detalla en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si se empleó RLHF o DPO. La model card indica que el conjunto de test procede del mismo pipeline de datos que el de entrenamiento, un caveat relevante para interpretar la precisión reportada.

## Capacidades

- Clasificación de texto y decisión entre opciones predefinidas, con probabilidades calibradas.
- Preguntas de tipo `choice`, sí/no y puntuaciones ordenadas.
- Opción de abstención (`abstain: true`) con etiqueta `unknown` para casos fuera de dominio.
- Modo de razonamiento configurable (`reasoning: off` en los ejemplos).
- Enrutamiento y triaje de tickets (facturación, soporte técnico, ventas, cuenta).
- Detección de instrucciones inyectadas (planted instruction flips) y resistencia a phishing.
- Capacidades multilingües limitadas a alemán e inglés.
- Integración con API local tipo Jev (`/v1/systemone`) y backend de Transformers que preserva el formato de decision-token.
- Soporte de tool calling y agentes: no disponible en la información proporcionada.
- Visión, audio o generación libre de texto extensa: no disponible (el pipeline es `text-classification`).

## Casos de uso

- **Triaje de tickets de soporte**: el modelo recibe el texto del ticket y un conjunto de equipos con criterios, y devuelve la etiqueta con probabilidad (ejemplo registrado: "Abrechnung" con 91,8 % para un cargo duplicado). Es adecuado porque la salida calibrada permite umbralizar y escalar a revisión humana cuando la confianza es baja.
- **Enrutamiento de leads comerciales**: clasificación de leads en categorías como "Heiß" (93,2 % en el ejemplo registrado) para priorizar el contacto. La abstención evita asignar leads ambiguos.
- **Detección de phishing e inyecciones de prompt**: el modelo reduce los "planted instruction flips" al 17,5 % frente al 36,0 % de Kev-4B, lo que lo hace útil como filtro previo en pipelines de correo o entrada de agentes.
- **Decisión de políticas de devolución**: preguntas sí/no con probabilidad (ejemplo registrado: ventana de 14 días, "Nein" con 95,5 %), integrable en sistemas de atención al cliente para aplicar reglas con margen de confianza.
- **Clasificación de severidad de incidentes**: categorías como "Kritisch" (82,0 % en el ejemplo de caída de checkout) para disparar alertas o escalados automáticos en operaciones.
- **Enrutamiento en agentes locales**: el modelo actúa como "router" que decide qué herramienta o subagente debe atender una petición, ejecutándose en dispositivo con ~3 GB de RAM en Q4_K_M.
- **Cuantificación de incertidumbre en producción**: gracias a la calibración y a la predicción conforme, puede alimentar sistemas que necesitan probabilidades fiables (Brier 0,119) para decidir cuándo derivar a un humano.

## Benchmarks y rendimiento

| Metrica | Wähler-4B | Kev-4B |
|---|---|---|
| Precisión en alemán (held-out) | 92,0 % | 81,1 % |
| Brier score | 0,119 | 0,298 |
| Planted instruction flips | 17,5 % | 36,0 % |
| Live test (4 oct 2026) | 122/130 | no disponible |

La model card advierte que el conjunto de test procede del mismo pipeline de datos que el de entrenamiento, por lo que la precisión de 92,0 % debe interpretarse con cautela. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- **VRAM/RAM estimada**: Q4_K_M ocupa 2,71 GB en disco y requiere 3,03 GB de RAM en pico con contexto de 4k. Los pesos completos en safetensors (repo de 9,4 GB) requieren más memoria, no cuantificada en la información disponible.
- **GPU recomendadas**: no disponible. Por tamaño, cabría en GPUs consumer con 8 GB o más de VRAM en cuantización Q4, aunque no se especifican modelos concretos.
- **Consumer GPU**: sí, en cuantización GGUF Q4_K_M; el modelo está etiquetado como `local-llm` y `on-device`.
- **Opciones de despliegue**: llama.cpp (backend del servidor JevAlt), Ollama (`ollama run mertkayacs/wahler-4b`), LM Studio, Docker Hub, Transformers con backend `jevalt[hf]`, ModelScope y Kaggle.
- **Latencia y throughput**: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precisión alemán | Brier | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Wähler-4B | 4B | no disponible | 92,0 % | 0,119 | Apache-2.0 | HF, Ollama, LM Studio, Docker, ModelScope, Kaggle |
| Kev-4B | no disponible | no disponible | 81,1 % | 0,298 | no disponible | no disponible |
| Intern-Decision-4B (base) | 4B | no disponible | no disponible | no disponible | no disponible | HF |

Kev-4B es el comparador directo citado en la model card (mismo proyecto JevAlt, probablemente para inglés/turco según el título del proyecto). No se dispone de datos de otros modelos de clasificación alemanes comparables en la información proporcionada.

## Limitaciones y advertencias

- **Sesgo de evaluación**: el conjunto de test procede del mismo pipeline de datos que el entrenamiento, lo que puede inflar la precisión reportada (92,0 %).
- **Riesgo de alucinación**: al ser un modelo de decisión con opciones cerradas, el riesgo se manifiesta como etiquetas incorrectas con alta confianza; la calibración y la abstención mitigan pero no eliminan este riesgo.
- **Idiomas**: solo alemán e inglés; el rendimiento en otros idiomas no está documentado. La model card recomienda escribir la situación, pregunta y opciones en alemán.
- **Contexto**: no se especifica la longitud máxima de contexto; el ejemplo de referencia usa 4k tokens.
- **Licencia**: Apache-2.0 permite uso comercial, pero el modelo base `internlm/Intern-Decision-4B` puede tener condiciones propias que conviene verificar.
- **Caveat de producción**: las probabilidades calibradas requieren cargar la calibración correspondiente en el servidor JevAlt; usar el GGUF directamente en Ollama devuelve solo la letra de la opción, sin probabilidades calibradas.
- **Madurez**: proyecto independiente con 5 estrellas en GitHub y 109 descargas en Hugging Face en la fecha de consulta; soporte y mantenimiento limitados.

## Enlaces

- Hugging Face: https://huggingface.co/mertkayacs/Wahler-4B
- Página del proyecto Wähler-4B: https://jevalt.mertkayacs.com/models/wahler-4b/
- Repositorio GitHub JevAlt: https://github.com/mertkayacs/jevalt
- Demo Emberwick: https://emberwick.mertkayacs.com
- Builds GGUF: https://huggingface.co/eschatialabs/Wahler-4B-GGUF
- Dataset de entrenamiento: https://huggingface.co/datasets/eschatialabs/jevalt-data
- Resultados de benchmark: https://huggingface.co/datasets/eschatialabs/jevalt-bench
- Evaluador JevOss: https://github.com/mertkayacs/jevoss
- Página de benchmarks: https://eschatialabs.com/benchmarks/jevalt-bench/
- Ollama: https://ollama.com/mertkayacs/wahler-4b
- LM Studio: https://lmstudio.ai/mertkayaai/wahler-4b
- Docker Hub: https://hub.docker.com/r/mertkayacs/wahler-4b
- ModelScope: https://www.modelscope.ai/models/mertkayaai/Wahler-4B
- Kaggle: https://www.kaggle.com/models/mertilovski/jevalt
- Guía de ejecución local: https://github.com/mertkayacs/jevalt/blob/main/docs/local.md
