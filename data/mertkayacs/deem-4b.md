# mertkayacs/Deem-4B

## Resumen

Deem-4B es un modelo de lenguaje de 4.000 millones de parámetros especializado en clasificación de texto, enrutamiento y toma de decisiones con probabilidades calibradas. Lo desarrolla Eschatia Labs, un laboratorio de investigación en IA open source independiente y sin ánimo de lucro, y se distribuye bajo licencia Apache 2.0. El modelo parte de `internlm/Intern-Decision-4B`, sobre el que se ha realizado un ajuste fino con el conjunto de datos `mertkayacs/jevalt-data`.

Su propuesta es sustituir el bucle de razonamiento de los LLM generalistas por una única pasada que devuelve una distribución de probabilidad sobre un conjunto cerrado de opciones etiquetadas. La model card reporta un 94,7 % de precisión en decisiones en inglés en un conjunto de evaluación reservado, frente al 84,7 % de Kev-4B, y un Brier score de 0,091 (frente a 0,256). Está pensado para ejecutarse en local, con un fichero Q4_K_M de 2,71 GB y un pico de 3,04 GB de RAM con 4k de contexto.

Los idiomas declarados son inglés, turco y alemán. El inglés es el idioma de uso principal según la documentación; para turco y alemán el autor remite a los modelos hermanos Karar-4B y Wähler-4B respectivamente.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer; el repositorio se etiqueta con `qwen3_5` y la model card indica que deriva de `internlm/Intern-Decision-4B` |
| Parámetros totales | 4B (según la model card; el recuento de parámetros de Hugging Face no está verificado) |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (la model card menciona un ejemplo con 4k de contexto) |
| Tipos de cuantización | GGUF Q4_K_M (build publicado en `eschatialabs/Deem-4B-GGUF`); pesos en precisión completa en este repositorio |
| Idiomas soportados | en, tr, de (uso principal en inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (Transformers) y GGUF |

## Arquitectura y entrenamiento

El modelo es un ajuste fino de `internlm/Intern-Decision-4B` orientado a decisión y clasificación. En lugar de generar texto libre, el sistema emplea un formato de "decision-token": se le proporciona un estado (por ejemplo, el texto de un ticket), una pregunta y un conjunto de criterios u opciones etiquetadas, y el modelo devuelve una probabilidad por opción. El servidor JevAlt preserva ese formato y aplica la calibración correspondiente.

La model card menciona calibración y predicción conforme (conformal prediction) como parte del proyecto, así como un modo de razonamiento opcional (`reasoning: "off"` en los ejemplos). No se detallan el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO. El conjunto de datos de entrenamiento publicado es `mertkayacs/jevalt-data`.

## Capacidades

- Clasificación de texto con probabilidades calibradas sobre opciones etiquetadas.
- Enrutamiento de tickets y triaje hacia equipos o categorías definidas por criterios.
- Preguntas de sí/no.
- Puntuaciones ordenadas (ordered scores).
- Opción `unknown` con abstención (`abstain: true`).
- Modo de razonamiento opcional, activable o desactivable en la petición.
- API local compatible con el servidor JevAlt (`/v1/systemone`).
- Integración como modelo de decisión en localdive, alternativa local a OpenAI Skydive.
- Capacidad image-text-to-text declarada en las etiquetas del repositorio, aunque no se documenta su uso en la model card.
- Multilingüe declarado (en, tr, de), con inglés como idioma principal.

## Casos de uso

- Triaje de tickets de soporte: el modelo recibe el texto del ticket y un mapa de equipos con criterios (facturación, soporte técnico, ventas, cuenta) y devuelve la probabilidad de cada equipo. El ejemplo de la model card asigna 0,9477 a Billing para una reclamación de cobro duplicado.
- Enrutamiento en atención al cliente automatizada: al devolver probabilidades en lugar de texto, permite aplicar umbrales de confianza y escalar a un humano cuando la distribución es plana.
- Abstención en decisiones de alto riesgo: con `abstain: true` y la opción `unknown`, el sistema puede rechazar decidir cuando la confianza es insuficiente, lo que es útil en flujos de aprobación o moderación.
- Agentes locales con acciones discretas: en localdive, cada paso del agente se resuelve eligiendo la siguiente acción de una lista corta en una sola pasada, lo que reduce latencia frente a un bucle de razonamiento completo.
- Clasificación en el dispositivo (on-device): con 3,04 GB de RAM en Q4_K_M a 4k de contexto, cabe en portátiles y equipos sin GPU dedicada para procesar documentos o formularios localmente.
- Filtrado y priorización de bandejas de entrada: preguntas de sí/no y puntuaciones ordenadas permiten ordenar correos o incidencias por urgencia antes de pasarlos a un modelo mayor.
- Evaluación de conformidad o cumplimiento: la calibración y la predicción conforme permiten asociar intervalos de confianza a cada etiqueta en flujos auditables.

## Benchmarks y rendimiento

| Métrica | Deem-4B | Kev-4B |
|---|---|---|
| Precisión en decisiones en inglés (held-out) | 94,7 % | 84,7 % |
| Brier score | 0,091 | 0,256 |
| Planted instruction flips | 14,0 % | 36,0 % |
| Live test (4 de octubre de 2026) | 122/130 | no disponible |

El autor advierte que el conjunto de test proviene del mismo pipeline de datos que el de entrenamiento, por lo que la precisión held-out debe interpretarse con cautela. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/RAM para inferencia: 3,04 GB de RAM en pico con el build Q4_K_M a 4k de contexto; fichero Q4_K_M de 2,71 GB.
- Pesos en precisión completa: el repositorio ocupa 9,4 GB, por lo que la inferencia en fp16 requiere del orden de 8-10 GB de memoria, aunque no se publica una cifra oficial.
- GPU recomendadas: no disponible; el proyecto está orientado a ejecución local en CPU.
- Cabe en GPU de consumo: sí, con el build cuantizado Q4_K_M; no se especifican modelos concretos.
- Opciones de despliegue: servidor JevAlt sobre llama.cpp (backend GGUF) o sobre Transformers (backend HF), Ollama (`ollama run mertkayacs/deem-4b`), LM Studio, Docker Hub y ModelScope.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Precisión held-out (en) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Deem-4B | 4B | no disponible | 94,7 % | Apache 2.0 | HF, Ollama, LM Studio, Docker Hub, ModelScope, Kaggle |
| Kev-4B | no disponible | no disponible | 84,7 % | no disponible | no disponible |
| Karar-4B | no disponible | no disponible | no disponible | no disponible | mencionado como modelo hermano para turco |
| Wähler-4B | no disponible | no disponible | no disponible | no disponible | mencionado como modelo hermano para alemán |

La comparativa se limita a los modelos del mismo proyecto, ya que la información disponible no incluye alternativas externas de clasificación con probabilidades calibradas.

## Limitaciones y advertencias

- El conjunto de evaluación procede del mismo pipeline de datos que el entrenamiento, lo que puede inflar las métricas reportadas.
- La documentación indica que la situación, la pregunta y las opciones deben escribirse en inglés; el soporte real de turco y alemán no está cuantificado.
- Riesgo de alucinación en el sentido de asignar alta confianza a una opción incorrecta; la calibración mitiga pero no elimina este riesgo, y el Brier score de 0,091 no es cero.
- El 14,0 % de "planted instruction flips" indica que el modelo puede ser inducido a cambiar su decisión mediante instrucciones insertadas en el texto, un riesgo relevante en entradas no confiables.
- Licencia Apache 2.0: permite uso comercial con atribución y sin restricciones copyleft, pero no se documentan cláusulas adicionales de uso aceptable.
- El recuento de parámetros de la ficha de Hugging Face no está verificado; el tamaño de 4B proviene de la model card.
- No se documentan sesgos conocidos ni evaluación de robustez fuera del conjunto propio.
- La arquitectura exacta, la longitud de contexto máxima y los datos de entrenamiento no están detallados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mertkayacs/Deem-4B
- Página del proyecto Deem-4B: https://jevalt.mertkayacs.com/models/deem-4b/
- Repositorio JevAlt: https://github.com/mertkayacs/jevalt
- Guía de ejecución local: https://github.com/mertkayacs/jevalt/blob/main/docs/local.md
- Builds GGUF: https://huggingface.co/eschatialabs/Deem-4B-GGUF
- Datos de entrenamiento: https://huggingface.co/datasets/eschatialabs/jevalt-data
- Resultados de benchmark: https://huggingface.co/datasets/eschatialabs/jevalt-bench
- Evaluador JevOss: https://github.com/mertkayacs/jevoss
- Página de benchmarks: https://eschatialabs.com/benchmarks/jevalt-bench/
- Ollama: https://ollama.com/mertkayacs/deem-4b
- LM Studio: https://lmstudio.ai/mertkayaai/deem-4b
- Docker Hub: https://hub.docker.com/r/mertkayacs/deem-4b
- ModelScope: https://www.modelscope.ai/models/mertkayaai/Deem-4B
- Kaggle: https://www.kaggle.com/models/mertilovski/jevalt
- localdive: https://github.com/EschatiaLabs/localdive y https://localdive.info
- Demo Emberwick: https://emberwick.mertkayacs.com
