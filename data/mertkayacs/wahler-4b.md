# mertkayacs/Wahler-4B

## Resumen

Wähler-4B es un modelo de lenguaje de 4.000 millones de parámetros especializado en clasificación de texto, enrutamiento y toma de decisiones con probabilidades calibradas, desarrollado por Eschatia Labs (laboratorio independiente sin ánimo de lucro) y publicado por el usuario mertkayacs. Está afinado a partir de internlm/Intern-Decision-4B y se distribuye con licencia Apache 2.0, con soporte principal para alemán e inglés.

Su propuesta es resolver un problema concreto: sustituir a modelos grandes y no deterministas en tareas de decisión estructurada (asignar un ticket a un equipo, elegir la siguiente acción de un agente, clasificar con abstención) manteniendo probabilidades calibradas y ejecución local. Frente a un LLM generalista, Wähler-4B devuelve una distribución sobre opciones etiquetadas en un solo pase, con soporte de predicción conformal, criterios de decisión en lenguaje natural y opción de abstención.

La relevancia actual está en su perfil de despliegue: con cuantización Q4_K_M ocupa 2,71 GB en disco y alcanza 3,03 GB de RAM pico con contexto de 4k, lo que permite inferencia en CPU o GPU de consumo. El autor reporta un 92,0 % de precisión en decisiones alemanas held-out frente al 81,1 % de Kev-4B, y un Brier score de 0,119 frente a 0,298.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (tag `qwen3_5`; base internlm/Intern-Decision-4B) |
| Parámetros totales | 4B (según model card; recuento sin verificar) |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (el benchmark de RAM se mide a 4k) |
| Tipos de cuantización | GGUF Q4_K_M (build oficial publicado); pesos full-precision en safetensors |
| Idiomas soportados | alemán (de), inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo principal), GGUF (repo eschat ialabs/Wahler-4B-GGUF) |

## Arquitectura y entrenamiento

Wähler-4B es un fine-tune de internlm/Intern-Decision-4B, un modelo de decisión de 4B parámetros. La model card lo etiqueta como `qwen3_5`, por lo que la arquitectura subyacente corresponde a la familia Qwen 3.5, aunque no se detallan en la información disponible el número de capas, dimensiones ocultas ni mecanismos de atención concretos.

El entrenamiento se realizó sobre el dataset mertkayacs/jevalt-data (también referenciado como eschat ialabs/jevalt-data), orientado a decisiones etiquetadas en alemán e inglés. No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO. La innovación técnica destacable es el formato de decisión: el modelo recibe un estado, una pregunta, criterios en lenguaje natural y un conjunto de opciones etiquetadas, y emite una distribución de probabilidad sobre ellas en un único pase. El servidor JevAlt añade calibración por modelo y soporte de predicción conformal, además de preguntas sí/no, puntuaciones ordenadas y una opción `unknown` con abstención.

## Capacidades

- Clasificación de texto y enrutamiento con probabilidades calibradas sobre opciones etiquetadas.
- Respuesta a preguntas de elección múltiple, sí/no y puntuaciones ordenadas.
- Abstención explícita mediante la opción `unknown` (`abstain: true`).
- Criterios de decisión en lenguaje natural: cada opción puede describirse con una definición textual.
- Modo de razonamiento opcional (`reasoning: "off"` o activado).
- Soporte de predicción conformal y calibración por modelo a través del servidor JevAlt.
- Integración como modelo de decisión en agentes: localdive lo usa para elegir la siguiente acción etiquetada en cada paso.
- Capacidades multilingües limitadas a alemán e inglés.
- Salida con letra de opción en Ollama; el servidor JevAlt añade la API Jev y probabilidades calibradas.
- No se documentan capacidades de visión, audio, generación libre de código ni matemáticas avanzadas.

## Casos de uso

- Enrutamiento de tickets de soporte: el modelo recibe el texto del ticket y un conjunto de equipos con criterios (facturación, soporte técnico, ventas, cuenta) y devuelve la probabilidad de cada uno. El ejemplo de la model card asigna un ticket de doble cobro a "Abrechnung" con 0,9176 de confianza, lo que permite umbralizar y escalar casos ambiguos.
- Agentes locales con acciones etiquetadas: en localdive, cada paso del agente se modela como una lista corta de acciones etiquetadas y el modelo elige la siguiente en un solo pase, evitando generación libre y reduciendo latencia.
- Triaje de solicitudes con abstención: usando `abstain: true`, el modelo puede derivar a revisión humana los casos en los que ninguna opción supera un umbral de confianza, útil en flujos regulados.
- Clasificación con criterios editables sin reentrenar: al definir los criterios de cada opción en lenguaje natural, un equipo puede ajustar la taxonomía sin volver a entrenar el modelo.
- Despliegue en dispositivo o en el borde: con Q4_K_M (2,71 GB en disco, 3,03 GB de RAM pico a 4k de contexto) cabe en portátiles y equipos sin GPU dedicada, lo que permite clasificación local sin enviar datos a la nube.
- Puntuación ordenada de candidatos: la API admite preguntas de puntuación ordenada, aplicable a priorización de leads, moderación por niveles o ranking de incidencias.
- Evaluación de incertidumbre en producción: el Brier score de 0,119 y el soporte de predicción conformal permiten construir intervalos de confianza sobre las decisiones y monitorizar deriva.

## Benchmarks y rendimiento

| Métrica | Wähler-4B | Kev-4B |
|---|---|---|
| Precisión en decisiones alemanas held-out | 92,0 % | 81,1 % |
| Brier score | 0,119 | 0,298 |
| Cambios de instrucción plantados (planted instruction flips) | 17,5 % | 36,0 % |
| Live test (4 de octubre de 2026) | 122/130 | no disponible |

El autor advierte que el conjunto de test proviene del mismo pipeline de datos que el entrenamiento. No se han publicado en la información disponible resultados de benchmarks estándar como MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM/RAM para inferencia: 3,03 GB de RAM pico con Q4_K_M y contexto de 4k; el archivo Q4_K_M ocupa 2,71 GB. El repo principal en safetensors ocupa 9,4 GB.
- GPU recomendadas: no se especifican en la información disponible; por tamaño, el modelo cabe en GPU de consumo con al menos 4-6 GB de VRAM en cuantización Q4_K_M.
- Cabe en GPU de consumo: sí, en cuantización Q4_K_M; también ejecutable en CPU.
- Opciones de despliegue: llama.cpp a través del servidor JevAlt (`jevalt serve`), Ollama (`ollama run mertkayacs/wahler-4b`), LM Studio, Docker Hub y backend Transformers (`jevalt serve --backend hf`).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Wähler-4B | 4B | no disponible | 92,0 % precisión alemana; Brier 0,119 | Apache 2.0 | HF, Ollama, LM Studio, Docker Hub, ModelScope, Kaggle |
| Kev-4B | no disponible | no disponible | 81,1 % precisión alemana; Brier 0,298 | no disponible | no disponible |
| Deem-4B | 4B (según la card, familia JevAlt) | no disponible | no disponible | no disponible | no disponible |
| Karar-4B | 4B (según la card, familia JevAlt) | no disponible | no disponible | no disponible | no disponible |

Deem-4B está orientado al inglés y Karar-4B al turco dentro de la misma familia JevAlt; no se han publicado en la información disponible sus métricas ni su licencia.

## Limitaciones y advertencias

- El conjunto de test proviene del mismo pipeline de datos que el entrenamiento, por lo que la precisión del 92,0 % puede sobreestimar el rendimiento en distribución real.
- Sesgos conocidos: no se documentan en la información disponible.
- Riesgo de alucinación: el modelo está diseñado para elegir entre opciones etiquetadas, no para generar texto libre; usarlo fuera de ese formato no está respaldado por la documentación.
- Limitaciones de idioma: solo alemán e inglés; el autor indica explícitamente que la situación, la pregunta y las opciones deben escribirse en alemán.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base internlm/Intern-Decision-4B.
- Caveats de producción: el recuento de parámetros no está verificado; el servidor JevAlt es necesario para obtener probabilidades calibradas y la API Jev; sin él, Ollama devuelve solo la letra de la opción.
- La longitud de contexto no está documentada; el único dato de memoria disponible es a 4k de contexto.
- El proyecto es de un laboratorio independiente con pocos indicadores de adopción (5 estrellas en GitHub, 265 descargas en HF a 15 de octubre de 2026 según la card; 174 descargas en el momento de la consulta), lo que implica menor soporte comunitario.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mertkayacs/Wahler-4B
- Página del proyecto: https://jevalt.mertkayacs.com/models/wahler-4b/
- Repositorio JevAlt: https://github.com/mertkayacs/jevalt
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
- localdive: https://github.com/EschatiaLabs/localdive y https://localdive.info
