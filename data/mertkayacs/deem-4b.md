# mertkayacs/Deem-4B

## Resumen

Deem-4B es un modelo de lenguaje de 4.000 millones de parámetros especializado en clasificación de texto y toma de decisiones con probabilidades calibradas. Lo desarrolla Mert Kaya dentro de Eschatia Labs, un laboratorio de investigación en IA de código abierto, y se presenta como el modelo de decisión en inglés de la familia JevAlt (junto a Karar-4B para turco y Wähler-4B para alemán). Su problema objetivo es sustituir a los LLM generalistas en tareas de enrutamiento, triaje y elección entre opciones etiquetadas, donde se necesita una distribución de probabilidad fiable y no solo texto generado.

El modelo parte de `internlm/Intern-Decision-4B` como base y se afina sobre el dataset `mertkayacs/jevalt-data`. La propuesta técnica se apoya en tres ideas: formato de token de decisión propio, calibración de probabilidades y predicción conforme (conformal prediction) para cuantificar incertidumbre. El autor reporta un 94,7 % de exactitud en decisiones en inglés sobre un conjunto de retención, frente al 84,7 % de Kev-4B, y un Brier score de 0,091 frente a 0,256.

Es relevante ahora porque propone una alternativa local y ligera (Q4_K_M de 2,71 GB y 3,04 GB de RAM pico con contexto de 4k) a las llamadas a APIs de modelos grandes para decisiones estructuradas, con licencia Apache-2.0 y soporte en Ollama, LM Studio, Docker Hub y llama.cpp.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (finetune de `internlm/Intern-Decision-4B`; tag `qwen3_5` en el repo) |
| Parametros totales | 4B (según model card; recuento sin verificar) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible de forma explícita; el autor reporta mediciones a 4k de contexto |
| Tipos de cuantizacion | GGUF Q4_K_M publicado en `eschatialabs/Deem-4B-GGUF`; pesos completos en safetensors |
| Idiomas soportados | inglés (principal), turco y alemán (tags `en`, `tr`, `de`; la model card indica que la API espera la situación en inglés) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (repo principal) y GGUF (repo separado) |

## Arquitectura y entrenamiento

Deem-4B es un ajuste fino (finetune) del modelo `internlm/Intern-Decision-4B`, que a su vez aparece etiquetado con `qwen3_5` en los tags del repositorio. La model card no detalla la arquitectura interna más allá de la relación con el modelo base, ni publica el número de tokens de entrenamiento ni la composición exacta del dataset. Sí se indica que el entrenamiento se realizó sobre `mertkayacs/jevalt-data` y que el conjunto de test proviene del mismo pipeline de datos que el de entrenamiento, lo que conviene tener en cuenta al interpretar las cifras de exactitud.

La innovación principal no está en la arquitectura sino en el protocolo de decisión. El modelo responde con un formato de token de decisión específico que permite extraer probabilidades por opción, y el servidor JevAlt aplica una calibración asociada para convertir esas salidas en probabilidades calibradas. La model card menciona además predicción conforme (conformal prediction) como mecanismo para gestionar incertidumbre y una opción `abstain` que añade una alternativa `unknown`. El ejemplo del widget muestra una distribución completa sobre cuatro opciones (Billing 0,9477; Technical support 0,0301; Sales 0,0131; Account 0,0092), lo que confirma que el modelo produce probabilidades y no solo una etiqueta.

El autor reporta una métrica de "planted instruction flips" del 14,0 % frente al 36,0 % de Kev-4B, que mide la resistencia a instrucciones inyectadas en el texto de entrada. No se documenta en la información disponible si hubo RLHF, DPO u otra etapa de alineación posterior al ajuste supervisado.

## Capacidades

- Clasificación de texto con distribución de probabilidad sobre opciones etiquetadas (pipeline `text-classification`).
- Preguntas de elección múltiple con criterios por opción, tal como muestra el ejemplo del widget.
- Preguntas sí/no y puntuaciones ordenadas, según la documentación de la API JevAlt.
- Modo de razonamiento opcional (`reasoning: "off"` en el ejemplo; la model card menciona trazas de razonamiento cuando se activa).
- Abstención explícita mediante la opción `unknown` con `abstain: true`.
- Enrutamiento y triaje: asignación de tickets o casos a equipos o categorías.
- Integración como modelo de decisión en `localdive`, donde el modelo elige la siguiente acción de una lista etiquetada en una sola pasada.
- Multilingüe limitado: inglés como idioma principal de trabajo; turco y alemán figuran en los tags y tienen modelos hermanos (Karar-4B, Wähler-4B).
- No se documentan capacidades de visión, audio, generación de código ni tool calling en la información disponible, pese a que los tags incluyen `image-text-to-text`.

## Casos de uso

- Triaje de tickets de soporte: el modelo recibe el texto del ticket y un conjunto de equipos con criterios, y devuelve la probabilidad de cada equipo. El ejemplo del widget (facturación duplicada) ilustra el flujo y permite enrutar automáticamente con umbral de confianza.
- Enrutamiento de consultas en un asistente conversacional: antes de invocar a un LLM grande, Deem-4B decide si la consulta es de facturación, soporte técnico, ventas o cuenta, reduciendo coste y latencia en el camino caliente.
- Moderación y clasificación de contenido: al devolver probabilidades calibradas y soportar abstención, se puede fijar un umbral y escalar a revisión humana los casos con confianza baja.
- Decisión paso a paso en agentes locales: integrado en `localdive`, el modelo elige la siguiente acción de una lista etiquetada en una sola pasada, lo que encaja en flujos de automatización que deben ejecutarse en local sin dependencias de API.
- Evaluación de riesgo con incertidumbre: el Brier score de 0,091 y la predicción conforme permiten usar las probabilidades como entrada de sistemas de decisión que necesitan estimaciones calibradas, no solo etiquetas.
- Despliegue en dispositivo: con Q4_K_M de 2,71 GB y 3,04 GB de RAM pico a 4k de contexto, es viable en portátiles y equipos sin GPU dedicada para clasificación en tiempo real.
- Filtrado previo en pipelines de datos: clasificar documentos o mensajes por categoría antes de pasarlos a un modelo mayor, usando la abstención para marcar los casos ambiguos.

## Benchmarks y rendimiento

Los datos publicados por el autor en la model card son los siguientes:

| Metrica | Deem-4B | Kev-4B |
|---|---|---|
| Exactitud en inglés (held-out) | 94,7 % | 84,7 % |
| Brier score | 0,091 | 0,256 |
| Planted instruction flips | 14,0 % | 36,0 % |
| Live test (4 oct 2026) | 122/130 | no disponible |

El autor advierte que el conjunto de test proviene del mismo pipeline de datos que el de entrenamiento, por lo que estas cifras deben interpretarse con cautela. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/RAM para inferencia: el build Q4_K_M ocupa 2,71 GB en disco y alcanza 3,04 GB de RAM pico con contexto de 4k, según el autor.
- Pesos completos: el repositorio principal ocupa 9,4 GB, lo que sugiere que la inferencia en precisión completa requiere del orden de 8-10 GB de memoria; no se publica una cifra oficial.
- GPU recomendadas: no disponibles en la información proporcionada. Por tamaño, el modelo en cuantización Q4 cabe en GPUs de consumo con 8 GB o más, pero el autor no publica recomendaciones específicas.
- Cabe en GPU de consumo: sí en cuantización Q4_K_M; en precisión completa requiere GPUs con más memoria.
- Opciones de despliegue: llama.cpp (vía el servidor JevAlt), Ollama (`ollama run mertkayacs/deem-4b`), LM Studio, Docker Hub, ModelScope, Kaggle y backend de Transformers con el paquete `jevalt[hf]`.
- Latencia y throughput: no disponibles. El autor solo indica que el modelo elige la siguiente acción "en una sola pasada" en el contexto de `localdive`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Deem-4B | 4B | no disponible (medido a 4k) | 94,7 % exactitud, Brier 0,091 | Apache-2.0 | HF, Ollama, LM Studio, Docker |
| Kev-4B | no disponible | no disponible | 84,7 % exactitud, Brier 0,256 | no disponible | citado como comparador |
| Karar-4B | no disponible | no disponible | no disponible | no disponible | modelo hermano para turco |
| Wähler-4B | no disponible | no disponible | no disponible | no disponible | modelo hermano para alemán |

No se dispone de datos de modelos comparables de otros autores en la información proporcionada.

## Limitaciones y advertencias

- El conjunto de evaluación procede del mismo pipeline de datos que el entrenamiento, según reconoce el autor; la exactitud del 94,7 % puede no trasladarse a distribuciones reales distintas.
- El idioma de trabajo de la API es el inglés; aunque los tags incluyen turco y alemán, la model card indica que la situación, la pregunta y las opciones deben escribirse en inglés.
- Los tags del repositorio incluyen `image-text-to-text`, pero no hay documentación de capacidades de visión en la model card; conviene no asumirlas.
- El recuento de parámetros (4B) está marcado como no verificado en la información de Hugging Face.
- La licencia Apache-2.0 permite uso comercial, pero el proyecto pide patrocinio y no documenta restricciones adicionales; conviene revisar el repositorio JevAlt por si hay términos específicos.
- El modelo está diseñado para elegir entre opciones etiquetadas; no es un generador de texto general y su uso fuera de ese formato no está documentado.
- Riesgo de alucinación no evaluado en la información disponible; el mecanismo de abstención y las probabilidades calibradas mitigan parcialmente este riesgo en tareas de clasificación.
- Sesgos conocidos: no disponibles.
- El proyecto es muy reciente (creado en octubre de 2026) y con pocas descargas (127 en el momento de la consulta), por lo que la validación externa es escasa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mertkayacs/Deem-4B
- Página del proyecto Deem-4B: https://jevalt.mertkayacs.com/models/deem-4b/
- Repositorio JevAlt en GitHub: https://github.com/mertkayacs/jevalt
- Guía de ejecución local: https://github.com/mertkayacs/jevalt/blob/main/docs/local.md
- Builds GGUF: https://huggingface.co/eschatialabs/Deem-4B-GGUF
- Dataset de entrenamiento: https://huggingface.co/datasets/eschatialabs/jevalt-data
- Resultados de benchmark: https://huggingface.co/datasets/eschatialabs/jevalt-bench
- Evaluador JevOss: https://github.com/mertkayacs/jevoss
- Página de benchmarks: https://eschatialabs.com/benchmarks/jevalt-bench/
- Ollama: https://ollama.com/mertkayacs/deem-4b
- LM Studio: https://lmstudio.ai/mertkayaai/deem-4b
- Docker Hub: https://hub.docker.com/r/mertkayacs/deem-4b
- ModelScope: https://www.modelscope.ai/models/mertkayaai/Deem-4B
- Kaggle: https://www.kaggle.com/models/mertilovski/jevalt
- localdive (repositorio): https://github.com/EschatiaLabs/localdive
- localdive (sitio): https://localdive.mertkayacs.com
- Demo Emberwick: https://emberwick.mertkayacs.com
