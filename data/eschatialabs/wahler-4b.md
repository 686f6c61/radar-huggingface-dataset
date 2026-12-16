# eschatialabs/Wahler-4B

## Resumen

Wähler-4B es un modelo de decisión de 4 000 millones de parámetros desarrollado por Eschatia Labs (Mert Kaya), un laboratorio internacional sin ánimo de lucro de código abierto. Está ajustado a partir de `internlm/Intern-Decision-4B` y especializado en clasificación de texto, enrutado (routing) y toma de decisiones con probabilidades calibradas, con foco en alemán e inglés. No es un modelo generativo generalista: su propósito es recibir un estado textual, una pregunta y un conjunto de opciones etiquetadas, y devolver la opción más probable junto con una distribución de probabilidad.

El modelo se enmarca en el proyecto JevAlt, que agrupa modelos de decisión pequeños para inglés (Deem-4B), turco (Karar-4B) y alemán (Wähler-4B), y en el servidor local `localdive`, una alternativa local a OpenAI Skydive. La propuesta técnica central es combinar razonamiento opcional con predicción conforme (conformal prediction) y calibración, de modo que las probabilidades devueltas sean utilizables en sistemas de triaje y enrutado en producción, no solo como etiquetas duras.

Su relevancia actual radica en que ocupa un nicho poco cubierto: modelos pequeños, ejecutables en hardware de consumo (3,03 GB de RAM en Q4_K_M con contexto de 4k), con licencia Apache-2.0 y con una API pensada para integrarse en pipelines de decisión locales sin depender de servicios en la nube.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (fine-tune de `internlm/Intern-Decision-4B`, tag `qwen3_5` en Hugging Face) |
| Parámetros totales | 4B (según la model card; recuento no verificado) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible (la model card cita pruebas con contexto de 4k) |
| Tipos de cuantización | Q4_K_M (GGUF); pesos full-precision en safetensors |
| Idiomas soportados | Alemán (de), inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (repo principal), GGUF (repo `Wahler-4B-GGUF`) |

## Arquitectura y entrenamiento

Wähler-4B es un fine-tune de `internlm/Intern-Decision-4B`, un modelo de decisión de 4B parámetros. La model card lo etiqueta como `qwen3_5` en los tags de Hugging Face, lo que sugiere una arquitectura derivada de la familia Qwen 3.5, aunque no se detalla la arquitectura interna del modelo base. El pipeline declarado es `text-classification` y el formato de salida esperado son etiquetas de decisión con probabilidades, no texto libre.

El ajuste se realizó sobre el dataset `mertkayacs/jevalt-data` (también referenciado como `eschatialabs/jevalt-data`), con datos de decisiones en alemán. La model card indica que el conjunto de test procede del mismo pipeline de datos que el entrenamiento, lo que es un caveat metodológico importante. El modelo soporta un modo de razonamiento opcional (`reasoning: "off"` en el ejemplo de la API) y una opción de abstención (`abstain: true`) que añade una opción `unknown`. La innovación destacada es la integración de predicción conforme y calibración de probabilidades: el servidor JevAlt carga una calibración específica para leer las probabilidades de decisión del modelo en formato GGUF vía llama.cpp.

## Capacidades

- Clasificación de texto con probabilidades calibradas (no solo etiqueta argmax).
- Enrutado y triaje: asignación de tickets, correos o incidencias a equipos o categorías etiquetadas.
- Preguntas de opción múltiple (`choice`) con criterios definidos por el usuario.
- Preguntas sí/no (`yes/no`) y puntuaciones ordenadas (`ordered scores`).
- Opción de abstención (`unknown`) mediante `abstain: true`, útil para derivar casos ambiguos a revisión humana.
- Modo de razonamiento opcional (`reasoning: "off"` o activado).
- Predicción conforme y calibración de probabilidades (Brier score de 0,119 en el conjunto de evaluación alemán).
- Soporte multilingüe limitado a alemán e inglés.
- Integración con el servidor JevAlt (`/v1/systemone`) y con `localdive` como modelo de decisión paso a paso.
- No se documentan capacidades de visión, audio, generación de código ni tool calling en la información disponible.

## Casos de uso

- Triaje de tickets de soporte: el modelo recibe el texto del ticket, una pregunta de asignación y un conjunto de equipos con criterios (facturación, soporte técnico, ventas, cuenta) y devuelve la probabilidad de cada equipo. El ejemplo de la model card muestra una asignación a "Abrechnung" con 0,9176 de confianza, lo que permite umbralizar y derivar a revisión humana los casos por debajo de un umbral.
- Enrutado de correo entrante: clasificación de mensajes en categorías operativas con probabilidades calibradas, integrable en un MTA o en un sistema de ticketing para asignar colas automáticamente.
- Control de calidad y auditoría de decisiones: el Brier score de 0,119 y la calibración permiten usar las probabilidades como señal de confianza en sistemas donde la decisión final la toma un humano.
- Agentes locales paso a paso (`localdive`): el modelo actúa como decisor que elige la siguiente acción etiquetada de una lista corta en cada paso, sustituyendo a un LLM generativo en bucles de agente locales.
- Filtrado previo en pipelines de datos: clasificación de documentos o registros en alemán antes de pasarlos a un modelo mayor, reduciendo coste y latencia.
- Detección de casos ambiguos: con `abstain: true`, el modelo marca como `unknown` las entradas que no encajan en ninguna categoría, lo que sirve para construir colas de revisión manual.
- Despliegue en dispositivo (on-device): con Q4_K_M (2,71 GB de archivo, 3,03 GB de RAM pico a 4k de contexto), cabe en portátiles y equipos sin GPU dedicada para clasificación local con requisitos de privacidad.

## Benchmarks y rendimiento

| Métrica | Wähler-4B | Kev-4B (referencia de la model card) |
|---|---|---|
| Precisión en decisiones alemanas held-out | 92,0 % | 81,1 % |
| Brier score | 0,119 | 0,298 |
| Planted instruction flips | 17,5 % | 36,0 % |
| Live test (4 oct 2026) | 122/130 | no disponible |

Los resultados provienen de la model card. El conjunto de test se genera con el mismo pipeline de datos que el entrenamiento, por lo que la precisión held-out debe interpretarse con cautela. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/RAM para inferencia: 3,03 GB de RAM pico con Q4_K_M y contexto de 4k; el archivo Q4_K_M ocupa 2,71 GB. Los pesos full-precision en safetensors ocupan 9,4 GB de repositorio.
- GPU recomendadas: no se especifican en la model card. Por tamaño, el modelo en Q4_K_M cabe en GPU de consumo con 4 GB o más de VRAM; en full precision requiere del orden de 8-10 GB de VRAM.
- Cabe en GPU de consumo: sí, en cuantización Q4_K_M (por ejemplo, RTX 3060, RTX 4060, RTX 4090) y en CPU con 4 GB de RAM libre.
- Opciones de despliegue: llama.cpp vía servidor JevAlt (`jevalt serve --model mertkayacs/Wahler-4B-GGUF --file Wahler-4B-Q4_K_M.gguf`), Ollama (`ollama run mertkayacs/wahler-4b`), LM Studio, Docker Hub y backend Transformers (`jevalt serve --backend hf --model mertkayacs/Wahler-4B`).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Wähler-4B | 4B | no disponible (pruebas a 4k) | Decisión/clasificación calibrada en alemán | Apache-2.0 | Hugging Face, Ollama, LM Studio, Docker Hub, ModelScope, Kaggle |
| Deem-4B | 4B (según la model card) | no disponible | Decisión/clasificación calibrada en inglés | Apache-2.0 (proyecto JevAlt) | Hugging Face, Ollama |
| Karar-4B | 4B (según la model card) | no disponible | Decisión/clasificación calibrada en turco | Apache-2.0 (proyecto JevAlt) | Hugging Face, Ollama |
| Kev-4B | no disponible | no disponible | Referencia comparativa en la model card (81,1 % de precisión, Brier 0,298) | no disponible | no disponible |

No se dispone de comparativas con modelos generalistas de 4B (Qwen, Llama, Gemma) en la información proporcionada, ya que Wähler-4B no es un modelo generativo sino de clasificación con probabilidades.

## Limitaciones y advertencias

- El conjunto de test procede del mismo pipeline de datos que el entrenamiento, por lo que la precisión held-out del 92,0 % puede sobreestimar el rendimiento en dominios reales.
- El 17,5 % de "planted instruction flips" indica que el modelo es vulnerable a instrucciones inyectadas en el texto de entrada; no debe usarse en escenarios donde el texto del usuario pueda contener instrucciones adversariales sin validación adicional.
- Soporte lingüístico limitado a alemán e inglés; no se garantiza rendimiento en otros idiomas.
- No es un modelo generativo: no produce texto libre, código ni respuestas abiertas; su salida es una distribución sobre opciones predefinidas.
- La licencia Apache-2.0 permite uso comercial, pero el modelo base (`internlm/Intern-Decision-4B`) tiene sus propias condiciones que deben verificarse antes de producción.
- El recuento de parámetros de 4B no está verificado según la propia ficha de Hugging Face; no debe inferirse VRAM a partir de él sin comprobar los pesos reales.
- El modo de razonamiento y la abstención dependen del servidor JevAlt para la calibración; usar el modelo fuera de ese servidor puede degradar la calidad de las probabilidades.
- La model card incluye un aviso de que el widget muestra una respuesta grabada del modelo full-precision, no una inferencia en vivo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/eschatialabs/Wahler-4B
- Builds GGUF: https://huggingface.co/eschatialabs/Wahler-4B-GGUF
- Página del proyecto Wähler-4B: https://jevalt.mertkayacs.com/models/wahler-4b/
- Repositorio JevAlt: https://github.com/mertkayacs/jevalt
- Dataset de entrenamiento: https://huggingface.co/datasets/eschatialabs/jevalt-data
- Resultados de benchmark: https://huggingface.co/datasets/eschatialabs/jevalt-bench
- Evaluador JevOss: https://github.com/mertkayacs/jevoss
- Página de benchmarks: https://eschatialabs.com/benchmarks/jevalt-bench/
- localdive: https://github.com/EschatiaLabs/localdive
- Sitio de localdive: https://localdive.mertkayacs.com
- Demo Emberwick: https://emberwick.mertkayacs.com
- Ollama: https://ollama.com/mertkayacs/wahler-4b
- LM Studio: https://lmstudio.ai/mertkayaai/wahler-4b
- Docker Hub: https://hub.docker.com/r/mertkayacs/wahler-4b
- ModelScope: https://www.modelscope.ai/models/mertkayaai/Wahler-4B
- Kaggle: https://www.kaggle.com/models/mertilovski/jevalt
- Guía de ejecución local: https://github.com/mertkayacs/jevalt/blob/main/docs/local.md
