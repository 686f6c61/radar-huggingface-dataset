# eschatialabs/Wahler-4B

## Resumen

Wähler-4B es un modelo de 4.000 millones de parámetros desarrollado por Eschatia Labs (laboratorio de investigación open source independiente y sin ánimo de lucro), especializado en clasificación de texto, enrutamiento y toma de decisiones con probabilidades calibradas en alemán. Deriva por fine-tuning de `internlm/Intern-Decision-4B` y forma parte de la familia JevAlt, que incluye variantes para inglés (Deem-4B) y turco (Karar-4B).

El modelo no está pensado como un asistente conversacional generalista, sino como un "modelo de decisión": recibe un estado (texto de situación), una pregunta y un conjunto de opciones etiquetadas, y devuelve una elección junto con probabilidades calibradas. Incorpora mecanismos de conformal prediction y abstención (`abstain`) para señalizar incertidumbre, lo que lo hace adecuado para triaje y enrutamiento en pipelines automatizados donde la fiabilidad de la confianza importa tanto como la etiqueta elegida.

Su relevancia actual radica en que ofrece una alternativa local y de bajo coste computacional (3,03 GB de RAM en cuantización Q4_K_M con contexto de 4k) para tareas de decisión estructurada, con licencia Apache 2.0 y despliegue compatible con llama.cpp, Ollama, LM Studio y Docker. El autor reporta un 92,0 % de exactitud en un conjunto de prueba alemán retenido, frente al 81,1 % de Kev-4B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (fine-tuning de `internlm/Intern-Decision-4B`; tag `qwen3_5` en metadatos) |
| Parametros totales | 4B (según model card; recuento no verificado) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (se menciona configuración de prueba a 4k) |
| Tipos de cuantizacion | Q4_K_M (GGUF, 2,71 GB); pesos full-precision en safetensors |
| Idiomas soportados | Alemán (de), inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo principal), GGUF (repo `Wahler-4B-GGUF`) |

## Arquitectura y entrenamiento

El modelo es un fine-tuning de `internlm/Intern-Decision-4B`, un modelo de decisión de 4B parámetros. La model card no detalla la arquitectura interna del backbone (si es transformer denso convencional o híbrido), ni el número de tokens de entrenamiento, ni la composición exacta del dataset. Los metadatos incluyen la etiqueta `qwen3_5`, lo que sugiere una arquitectura de la familia Qwen 3.5 en la base, aunque no se explicita.

El entrenamiento se realizó sobre el dataset `mertkayacs/jevalt-data` (también referenciado como `eschatialabs/jevalt-data`). El modelo preserva un "formato de token de decisión" específico y una calibración asociada que el backend de JevAlt para Transformers mantiene. Entre las innovaciones destacables están el uso de conformal prediction para probabilidades calibradas, el soporte de abstención explícita (`abstain: true` con opción `unknown`) y la capacidad de responder a preguntas de tipo choice, yes/no y puntuaciones ordenadas. No se menciona RLHF ni DPO en la información disponible.

## Capacidades

- Clasificación de texto y enrutamiento (routing) con probabilidades calibradas.
- Toma de decisiones de elección múltiple: recibe estado, pregunta y opciones etiquetadas con criterios, y devuelve la opción elegida con score.
- Preguntas sí/no y puntuaciones ordenadas (ordered scores).
- Abstención explícita mediante opción `unknown` y flag `abstain`.
- Modo de razonamiento configurable (`reasoning: "off"` en los ejemplos; el modelo soporta activarlo).
- Conformal prediction para cuantificar incertidumbre.
- Soporte multilingüe limitado a alemán e inglés (los ejemplos de uso están en alemán).
- Integración con el servidor JevAlt (API `/v1/systemone`) y con llama.cpp para lectura de probabilidades de decisión.
- Compatible con endpoints y con el ecosistema localdive como modelo de decisión por paso.

## Casos de uso

- Triaje de tickets de soporte: el modelo recibe el texto del ticket y un conjunto de equipos etiquetados (facturación, soporte técnico, ventas, cuenta) y devuelve el equipo asignado con probabilidades. El ejemplo de la model card muestra un ticket de facturación clasificado como "Abrechnung" con score 0,9176, lo que permite automatizar el enrutamiento con umbral de confianza.
- Enrutamiento en agentes locales (localdive): en cada paso del agente, el modelo elige la siguiente acción de una lista corta de acciones etiquetadas en una sola pasada, sustituyendo a un LLM generalista en la capa de decisión.
- Clasificación con abstención en producción: gracias a `abstain: true` y a las probabilidades calibradas, el modelo puede derivar a revisión humana los casos con baja confianza, reduciendo errores en pipelines automatizados.
- Moderación y categorización de contenido en alemán: clasificación de textos en categorías predefinidas con scores utilizables como umbrales de decisión.
- Preguntas sí/no en flujos de validación: verificación de condiciones (por ejemplo, si un texto cumple un criterio) con probabilidad asociada, integrable en formularios o sistemas de compliance.
- Despliegue on-device en entornos con recursos limitados: con Q4_K_M (2,71 GB) y 3,03 GB de RAM pico a 4k de contexto, puede ejecutarse en portátiles y dispositivos locales sin GPU dedicada, usando Ollama o llama.cpp.
- Evaluación de incertidumbre en sistemas de decisión: el uso de conformal prediction permite construir intervalos de confianza sobre las decisiones, útil en aplicaciones donde se requiere garantía estadística.

## Benchmarks y rendimiento

| Metrica | Wähler-4B | Kev-4B |
|---|---|---|
| Exactitud en alemán (held-out) | 92,0 % | 81,1 % |
| Brier score | 0,119 | 0,298 |
| Planted instruction flips | 17,5 % | 36,0 % |
| Live test (4 oct 2026) | 122/130 | no disponible |

Nota: el conjunto de prueba proviene del mismo pipeline de datos que el entrenamiento, según indica la model card. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/RAM para inferencia: Q4_K_M ocupa 2,71 GB en disco y requiere 3,03 GB de RAM pico con contexto de 4k. Los pesos full-precision en safetensors ocupan 9,4 GB en el repo.
- GPU recomendadas: no disponible (no se especifican GPU concretas en la información proporcionada).
- Cabe en GPU consumer: sí, en cualquier GPU con al menos ~4 GB de VRAM para Q4_K_M; también funciona en CPU.
- Opciones de despliegue: llama.cpp (vía servidor JevAlt), Ollama (`ollama run mertkayacs/wahler-4b`), LM Studio, Docker Hub, ModelScope, Kaggle, y backend Transformers con `jevalt[hf]`.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (held-out alemán) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Wähler-4B | 4B | no disponible | 92,0 % exactitud; Brier 0,119 | Apache 2.0 | HF, Ollama, LM Studio, Docker, ModelScope, Kaggle |
| Kev-4B | no disponible | no disponible | 81,1 % exactitud; Brier 0,298 | no disponible | mencionado como comparador en la model card |
| Deem-4B | 4B (familia JevAlt) | no disponible | no disponible | Apache 2.0 (familia) | HF (familia JevAlt) |
| Karar-4B | 4B (familia JevAlt) | no disponible | no disponible | Apache 2.0 (familia) | HF (familia JevAlt) |

Deem-4B (inglés) y Karar-4B (turco) son las variantes de la misma familia para otros idiomas; no se detallan sus métricas en la información disponible.

## Limitaciones y advertencias

- El conjunto de evaluación proviene del mismo pipeline de datos que el entrenamiento, lo que puede inflar las métricas reportadas respecto a datos reales de producción.
- El modelo está orientado a alemán e inglés; su uso en otros idiomas no está soportado ni evaluado.
- No es un modelo conversacional generalista: está diseñado para clasificación y decisión estructurada, no para generación abierta de texto.
- El recuento de parámetros (4B) no está verificado y no debe inferirse el tamaño de pesos ni la VRAM a partir de él.
- Riesgo de alucinación en la selección de opciones cuando las opciones o criterios son ambiguos; el mecanismo de abstención mitiga pero no elimina este riesgo.
- La calibración de probabilidades depende de usar el backend JevAlt que preserva el formato de token de decisión y la calibración; usar el modelo con otros backends puede degradar la fiabilidad de los scores.
- Licencia Apache 2.0 permite uso comercial, pero se recomienda revisar los términos del modelo base (`internlm/Intern-Decision-4B`) por si impone restricciones adicionales.
- No se han publicado datos sobre sesgos conocidos, latencia ni throughput.

## Enlaces

- Hugging Face (pesos full-precision): https://huggingface.co/eschatialabs/Wahler-4B
- GGUF builds: https://huggingface.co/eschatialabs/Wahler-4B-GGUF
- Página del proyecto: https://jevalt.mertkayacs.com/models/wahler-4b/
- Repositorio GitHub JevAlt: https://github.com/mertkayacs/jevalt
- Dataset de entrenamiento: https://huggingface.co/datasets/eschatialabs/jevalt-data
- Resultados de benchmark: https://huggingface.co/datasets/eschatialabs/jevalt-bench
- Evaluador JevOss: https://github.com/mertkayacs/jevoss
- Página de benchmarks: https://eschatialabs.com/benchmarks/jevalt-bench/
- Ollama: https://ollama.com/mertkayacs/wahler-4b
- LM Studio: https://lmstudio.ai/mertkayaai/wahler-4b
- Docker Hub: https://hub.docker.com/r/mertkayacs/wahler-4b
- ModelScope: https://www.modelscope.ai/models/mertkayaai/Wahler-4B
- Kaggle: https://www.kaggle.com/models/mertilovski/jevalt
- localdive (proyecto integrado): https://github.com/EschatiaLabs/localdive
- Sitio de localdive: https://localdive.info
- Demo Emberwick: https://emberwick.mertkayacs.com
- Guía de ejecución local: https://github.com/mertkayacs/jevalt/blob/main/docs/local.md
