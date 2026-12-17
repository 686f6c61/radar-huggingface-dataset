# mertkayacs/Wahler-4B

## Resumen
Wähler-4B es un modelo de lenguaje de 4.000 millones de parámetros desarrollado por Eschatia Labs (Mert Kaya), un laboratorio independiente sin ánimo de lucro, especializado en clasificación de texto, enrutamiento y toma de decisiones con probabilidades calibradas. Está afinado a partir de `internlm/Intern-Decision-4B` y funciona como un "modelo de decisión": recibe un estado textual (por ejemplo, un ticket de soporte), una pregunta con opciones etiquetadas y devuelve una distribución de probabilidad sobre esas opciones, con soporte para calibración mediante predicción conforme.

Su relevancia radica en que cubre una categoría poco poblada: modelos pequeños (4B) orientados a decisiones con incertidumbre cuantificada, ejecutables en local (3,03 GB de RAM en Q4_K_M con contexto de 4k) y con licencia Apache-2.0. El modelo se presenta como el componente de decisión de [localdive](https://github.com/EschatiaLabs/localdive), una alternativa local y open source a OpenAI Skydive, donde en cada paso el modelo elige la siguiente acción de una lista etiquetada en una sola pasada. Está orientado a alemán (con soporte de inglés) y a escenarios de enrutamiento, triaje y clasificación en dispositivos locales.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de `internlm/Intern-Decision-4B`; detalles internos no disponibles) |
| Parámetros totales | 4B (según la model card; recuento no verificado) |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (la model card cita contexto de 4k en las mediciones de RAM) |
| Tipos de cuantización | GGUF (Q4_K_M documentado, 2,71 GB); pesos completos en safetensors |
| Idiomas soportados | alemán (de), inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (repo principal), GGUF (repo `eschatialabs/Wahler-4B-GGUF`) |

## Arquitectura y entrenamiento
El modelo parte de `internlm/Intern-Decision-4B` y se ha afinado (relación `finetune`) para preservar un formato de "decision-token" que permite leer probabilidades de decisión directamente, según la documentación del backend de transformadores de JevAlt. La model card no detalla el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO; esa información no está disponible. El dataset asociado es `mertkayacs/jevalt-data` (también referenciado como `eschatialabs/jevalt-data`).

La innovación técnica destacable es el uso de **predicción conforme y calibración** integradas en el flujo de inferencia: el servidor JevAlt lee las probabilidades de decisión y carga la calibración correspondiente. Además, el modelo soporta un modo `abstain` (opción "unknown") y un parámetro `reasoning` (on/off) para controlar si se emite razonamiento intermedio. La model card menciona etiquetas think para el modo de razonamiento, aunque no se detalla su formato exacto.

## Capacidades
- Clasificación de texto con probabilidades calibradas sobre opciones etiquetadas (choice, yes/no, scores ordenados).
- Enrutamiento y triaje de tickets o solicitudes hacia categorías predefinidas.
- Toma de decisiones en un solo paso dentro de bucles de agentes (integración con localdive).
- Cuantificación de incertidumbre y abstención explícita (`abstain: true` con opción `unknown`).
- Modo de razonamiento opcional (`reasoning: on/off`).
- Soporte multilingüe limitado a alemán e inglés; la model card recomienda escribir la situación, la pregunta y las opciones en alemán.
- Integración con API local (`/v1/systemone`) y con Ollama, LM Studio, Docker Hub, ModelScope y Kaggle.
- No se documentan capacidades de visión, audio, generación de código ni tool calling genérico; el pipeline declarado es `text-classification`.

## Casos de uso
- **Triaje de tickets de soporte**: el modelo recibe el texto del ticket y un conjunto de equipos con criterios (por ejemplo, facturación, soporte técnico, ventas, cuenta) y devuelve la probabilidad de cada uno. El ejemplo de la model card muestra una decisión con 0,917 de confianza para "Abrechnung", lo que permite enrutar automáticamente sin intervención humana en casos claros.
- **Enrutamiento en agentes locales**: dentro de localdive, el modelo elige la siguiente acción de una lista etiquetada en cada paso del bucle, sustituyendo llamadas a APIs en la nube por inferencia local con 4B de parámetros.
- **Clasificación con abstención en producción**: en flujos donde el coste de un error es alto, la opción `abstain` y la calibración conforme permiten derivar a revisión humana los casos con confianza baja, en lugar de forzar una etiqueta.
- **Preguntas sí/no con umbral calibrado**: la API admite preguntas binarias, útil para filtros de admisión, moderación básica o validación de formularios en alemán.
- **Puntuación ordenada de alternativas**: para ranking de opciones (por ejemplo, priorización de incidencias) usando el tipo de pregunta de scores ordenados.
- **Despliegue en dispositivo (on-device)**: con Q4_K_M (2,71 GB) y 3,03 GB de RAM pico a contexto de 4k, el modelo cabe en portátiles y equipos sin GPU dedicada, lo que permite clasificación local sin enviar datos a terceros.
- **Evaluación de robustez frente a instrucciones plantadas**: la model card reporta una tasa de "planted instruction flips" del 17,5 % frente al 36,0 % de Kev-4B, lo que lo hace adecuado para entornos donde el texto de entrada puede contener instrucciones maliciosas incrustadas.

## Benchmarks y rendimiento
Datos publicados en la model card (conjunto de test alemán held-out, procedente del mismo pipeline que los datos de entrenamiento):

| Métrica | Wähler-4B | Kev-4B |
|---|---|---|
| Precisión alemana held-out | 92,0 % | 81,1 % |
| Brier score | 0,119 | 0,298 |
| Planted instruction flips | 17,5 % | 36,0 % |
| Live test (4 oct 2026) | 122/130 | no disponible |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware
- **VRAM/RAM para inferencia**: Q4_K_M ocupa 2,71 GB en disco y requiere 3,03 GB de RAM pico con contexto de 4k, según la model card.
- **GPU recomendadas**: no se especifican; por tamaño (4B en Q4_K_M) cabe en GPUs de consumo como RTX 3060 12 GB, RTX 4070 o superiores, y en GPUs de datacenter (A100, H100) con holgura, aunque no hay cifras oficiales de latencia o throughput.
- **Consumer GPU**: sí, cabe en GPUs de consumo con al menos 4 GB de VRAM en cuantización Q4_K_M; también funciona en CPU con 3 GB de RAM.
- **Opciones de despliegue**: llama.cpp (servidor JevAlt con backend GGUF), backend de Transformers con pesos completos (`jevalt serve --backend hf`), Ollama (`ollama run mertkayacs/wahler-4b`), LM Studio, Docker Hub y ModelScope.
- **Latencia y throughput**: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Precisión alemana held-out | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Wähler-4B | 4B | no disponible (4k en mediciones) | 92,0 % (Brier 0,119) | Apache-2.0 | HF, Ollama, LM Studio, Docker Hub |
| Kev-4B | no disponible | no disponible | 81,1 % (Brier 0,298) | no disponible | no disponible |
| Deem-4B (inglés) | no disponible | no disponible | no disponible | no disponible | citado en la model card |
| Karar-4B (turco) | no disponible | no disponible | no disponible | no disponible | citado en la model card |

Los tres últimos son modelos de la misma familia JevAlt de Eschatia Labs, orientados a inglés, turco y alemán respectivamente. No se dispone de datos de benchmarks de modelos comparables de otros autores en la información proporcionada.

## Limitaciones y advertencias
- **Idioma**: el modelo está orientado a alemán; la model card recomienda escribir situación, pregunta y opciones en alemán. El soporte de inglés existe pero no se detalla su rendimiento.
- **Sesgos**: no se documentan sesgos conocidos en la información disponible.
- **Alucinación**: al ser un modelo de clasificación sobre opciones cerradas, el riesgo de alucinación se limita a elecciones incorrectas o mal calibradas; no obstante, la tasa de "planted instruction flips" del 17,5 % indica que instrucciones incrustadas en la entrada pueden alterar la decisión en una parte no despreciable de los casos.
- **Contexto**: no se especifica la longitud máxima de contexto; las mediciones de RAM se hacen a 4k, por lo que contextos mayores no están validados.
- **Licencia**: Apache-2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base (`internlm/Intern-Decision-4B`) y de los datasets asociados.
- **Recuento de parámetros no verificado**: el tamaño de 4B procede de la model card y no ha sido verificado; no debe inferirse VRAM a partir de él sin medir.
- **Madurez**: el proyecto tiene pocas descargas (161 en el momento de la consulta) y 5 estrellas en GitHub; la documentación de benchmarks procede del propio autor y el test set comparte pipeline con los datos de entrenamiento, lo que puede inflar las métricas.
- **Producción**: el servidor JevAlt y el backend de Transformers son necesarios para obtener probabilidades calibradas; usar el modelo directamente con Ollama devuelve la letra de la opción sin calibración.

## Enlaces
- [Modelo en Hugging Face](https://huggingface.co/mertkayacs/Wahler-4B)
- [Página del proyecto Wähler-4B](https://jevalt.mertkayacs.com/models/wahler-4b/)
- [Repositorio GitHub de JevAlt](https://github.com/mertkayacs/jevalt)
- [Repositorio GitHub de localdive](https://github.com/EschatiaLabs/localdive)
- [Sitio de localdive](https://localdive.mertkayacs.com)
- [Play Emberwick](https://emberwick.mertkayacs.com)
- [GGUF builds](https://huggingface.co/eschatialabs/Wahler-4B-GGUF)
- [Dataset de entrenamiento](https://huggingface.co/datasets/eschatialabs/jevalt-data)
- [Resultados de benchmark](https://huggingface.co/datasets/eschatialabs/jevalt-bench)
- [Evaluador JevOss](https://github.com/mertkayacs/jevoss)
- [Página de benchmarks](https://eschatialabs.com/benchmarks/jevalt-bench/)
- [Ollama](https://ollama.com/mertkayacs/wahler-4b)
- [LM Studio](https://lmstudio.ai/mertkayaai/wahler-4b)
- [Docker Hub](https://hub.docker.com/r/mertkayacs/wahler-4b)
- [ModelScope](https://www.modelscope.ai/models/mertkayaai/Wahler-4B)
- [Kaggle](https://www.kaggle.com/models/mertilovski/jevalt)
- [Guía de ejecución local](https://github.com/mertkayacs/jevalt/blob/main/docs/local.md)
