# mertkayacs/Deem-4B

## Resumen

Deem-4B es un modelo de lenguaje de 4B parámetros especializado en clasificación de texto, enrutamiento y toma de decisiones con probabilidades calibradas. Lo desarrolla Eschatia Labs (proyecto JevAlt, autor Mert Kaya), un laboratorio independiente sin ánimo de lucro de IA open source, y se distribuye como un fine-tune de `internlm/Intern-Decision-4B`. A diferencia de un LLM generativo convencional, Deem-4B está diseñado para recibir un estado (una situación textual), una pregunta y un conjunto de opciones, y devolver una distribución de probabilidad sobre las opciones junto con la posibilidad de abstenerse.

El modelo aborda un problema concreto: los LLM generalistas producen respuestas categóricas sin incertidumbre cuantificada y son vulnerables a instrucciones inyectadas en el texto de entrada. Deem-4B incorpora calibración y predicción conformal, de modo que las probabilidades devueltas son utilizables en pipelines de producción donde hace falta umbralizar, enrutar o derivar a revisión humana. La model card reporta un 94,7 % de acierto en decisiones inglesas held-out frente al 84,7 % de su competidor Kev-4B, y un Brier score de 0,091 frente a 0,256.

El modelo tiene 4.539.265.536 parámetros reales (según safetensors), soporta inglés, turco y alemán, se publica bajo licencia Apache-2.0 y está pensado para ejecución local y on-device: el build Q4_K_M ocupa 2,71 GB y consume 3,04 GB de RAM en contexto de 4k.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base `internlm/Intern-Decision-4B`, familia qwen3_5 según tags) |
| Parámetros totales | 4.539.265.536 |
| Parámetros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | no disponible (la model card cita pruebas a 4k de contexto) |
| Tipos de cuantización | GGUF Q4_K_M publicado; pesos completos en safetensors |
| Idiomas soportados | inglés (principal), turco, alemán |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (repo principal), GGUF (repo `Deem-4B-GGUF`) |

## Arquitectura y entrenamiento

Deem-4B es un fine-tune sobre `internlm/Intern-Decision-4B`, un modelo de 4B parámetros de la familia etiquetada como qwen3_5 en los tags del repositorio. La innovación principal no está en el backbone sino en el formato de decisión: el modelo emite "decision tokens" que representan las opciones de una pregunta, y el servidor JevAlt preserva ese formato y aplica la calibración correspondiente para convertir la salida en probabilidades. La model card menciona explícitamente calibración y predicción conformal como parte del diseño, y un modo de razonamiento opcional (`reasoning: "off"` o activado) que almacena la traza de razonamiento junto a las probabilidades de cada opción.

El entrenamiento se realizó sobre el dataset `mertkayacs/jevalt-data`, del que no se detalla composición ni número de tokens. La evaluación se hizo sobre un conjunto de test generado por el mismo pipeline de datos que el entrenamiento, lo que el propio autor reconoce implícitamente al indicarlo. No se especifican detalles sobre RLHF, DPO ni la composición del corpus más allá de los tres idiomas declarados. La model card reporta además una métrica de robustez frente a inyección de instrucciones: un 14,0 % de "planted instruction flips" frente al 36,0 % de Kev-4B, lo que sugiere que el entrenamiento incluyó ejemplos adversarios con instrucciones plantadas en el texto de entrada.

## Capacidades

- Clasificación de texto con salida de distribución de probabilidad sobre un conjunto cerrado de opciones (choice).
- Preguntas de sí/no con probabilidad calibrada.
- Puntuaciones ordenadas (ordered scores) sobre opciones.
- Abstención explícita mediante la opción `unknown` con `abstain: true`.
- Enrutamiento y triaje: asignación de tickets, correos o incidencias a equipos o categorías.
- Evaluación de severidad de incidentes y cualificación de leads.
- Detección de instrucciones inyectadas en el texto (phishing, prompt injection) y decisión de cuarentena.
- Modo de razonamiento opcional con traza almacenada junto a las probabilidades.
- Multilingüe limitado a inglés, turco y alemán.
- Servidor local compatible con API HTTP (`/v1/systemone`) y despliegue vía llama.cpp, Ollama y Transformers.
- No se documentan capacidades de visión, audio, tool calling genérico ni generación de texto libre; el pipeline declarado es `text-classification`.

## Casos de uso

- Triaje de tickets de soporte: el modelo recibe el texto del ticket, una pregunta ("¿Qué equipo debe gestionarlo?") y un diccionario de criterios por equipo, y devuelve probabilidades por categoría. El ejemplo registrado asigna "Billing" con 94,8 % a una incidencia de cobro duplicado, lo que permite enrutar automáticamente por encima de un umbral y derivar a revisión humana por debajo.
- Clasificación de severidad de incidentes: con opciones como Critical/High/Medium/Low, el modelo devuelve una probabilidad que puede alimentar un sistema de alertas; el ejemplo registrado asigna "Critical" al 87,6 % en una caída de checkout.
- Cualificación de leads comerciales: clasificación Hot/Warm/Cold con probabilidad calibrada (92,3 % para "Hot" en el ejemplo registrado), integrable en un CRM para priorizar el contacto.
- Validación de políticas de devolución: preguntas de sí/no con probabilidad (97,9 % para "No" en una devolución fuera de ventana de 14 días), útil para prefiltrar solicitudes antes de la revisión manual.
- Filtrado de phishing y prompt injection: el modelo decide destino (Quarantine/Inbox/etc.) con un 94,3 % en el ejemplo de correo con instrucción plantada, y su tasa de flips del 14,0 % lo hace más robusto que alternativas en este escenario.
- Detección de información faltante: con `abstain: true`, el modelo devuelve "unknown" al 97,6 % cuando el mensaje no contiene el dato necesario (por ejemplo, tipo de habitación en una reserva de hotel), evitando respuestas inventadas.
- Ejecución on-device: con 3,04 GB de RAM en Q4_K_M a 4k de contexto, cabe en portátiles y dispositivos de borde para clasificación local sin enviar datos a la nube.

## Benchmarks y rendimiento

| Métrica | Deem-4B | Kev-4B |
|---|---|---|
| Acierto en decisiones inglesas held-out | 94,7 % | 84,7 % |
| Brier score | 0,091 | 0,256 |
| Planted instruction flips | 14,0 % | 36,0 % |
| Live test (4 oct 2026, 130 peticiones) | 122/130 correctas | no disponible |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. Las cifras anteriores provienen de la evaluación propia del autor sobre un test generado por el mismo pipeline que los datos de entrenamiento, lo que limita su comparabilidad con benchmarks independientes.

## Requisitos de hardware

- VRAM/RAM estimada: 3,04 GB de RAM en pico con Q4_K_M y contexto de 4k; el archivo Q4_K_M ocupa 2,71 GB. Los pesos completos en safetensors suman 9,4 GB de repositorio, por lo que la inferencia en precisión completa requiere del orden de 9-10 GB de VRAM.
- GPU recomendadas: cualquier GPU consumer con 8 GB o más para Q4_K_M (RTX 3060, RTX 4060, RTX 4090); para precisión completa, GPU de 16 GB o más (RTX 4090, A100, H100).
- Cabe en GPU consumer: sí, en Q4_K_M con 4 GB o más de VRAM; en precisión completa con 12-16 GB.
- Opciones de despliegue: llama.cpp (servidor JevAlt), Ollama (`ollama run mertkayacs/deem-4b`), Transformers con backend JevAlt (`jevalt serve --backend hf`), y API HTTP local en `/v1/systemone`.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Acierto held-out | Brier | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Deem-4B | 4,54B | no disponible | 94,7 % | 0,091 | Apache-2.0 | HF, GGUF, Ollama |
| Kev-4B | no disponible | no disponible | 84,7 % | 0,256 | no disponible | no disponible |
| Intern-Decision-4B (base) | 4B | no disponible | no disponible | no disponible | no disponible | HF |

La comparativa se limita a Kev-4B, el único modelo alternativo con métricas reportadas en la información disponible; no se dispone de datos de otros modelos de decisión comparables. El modelo base `internlm/Intern-Decision-4B` se incluye como referencia de origen, pero no se han publicado sus métricas en esta información.

## Limitaciones y advertencias

- El conjunto de test procede del mismo pipeline de datos que el entrenamiento, según reconoce el autor; el 94,7 % de acierto puede no generalizar a distribuciones reales fuera de ese pipeline.
- El modelo está especializado en decisiones sobre opciones cerradas; no es un LLM generativo de propósito general y no se documentan capacidades de generación libre, código o matemáticas.
- Soporte multilingüe limitado a inglés, turco y alemán; la model card indica explícitamente que la situación, pregunta y opciones deben escribirse en inglés.
- Riesgo de alucinación mitigado parcialmente por la abstención (`abstain: true`), pero no eliminado: el modelo puede asignar alta probabilidad a una opción incorrecta si la pregunta está mal formulada.
- La calibración depende del servidor JevAlt; usar los pesos con un backend genérico sin aplicar la calibración correspondiente invalida las probabilidades reportadas.
- Licencia Apache-2.0 permite uso comercial, pero el proyecto se declara sin ánimo de lucro y con solo 5 estrellas en GitHub y 74 descargas en Hugging Face en la fecha de consulta, lo que implica poca validación comunitaria.
- No se documentan sesgos conocidos ni evaluación de sesgos por idioma o dominio.
- El contexto máximo no está especificado; las pruebas documentadas usan 4k, y no hay garantía de comportamiento estable más allá.

## Enlaces

- [Modelo en Hugging Face](https://huggingface.co/mertkayacs/Deem-4B)
- [Builds GGUF](https://huggingface.co/mertkayacs/Deem-4B-GGUF)
- [Página del proyecto Deem-4B](https://jevalt.mertkayacs.com/models/deem-4b/)
- [Repositorio JevAlt en GitHub](https://github.com/mertkayacs/jevalt)
- [Demo Emberwick](https://emberwick.mertkayacs.com)
- [Dataset de entrenamiento](https://huggingface.co/datasets/mertkayacs/jevalt-data)
- [Resultados de benchmark](https://huggingface.co/datasets/mertkayacs/jevalt-bench)
- [Evaluador JevOss](https://github.com/mertkayacs/jevoss)
- [Página de benchmarks](https://eschatialabs.com/benchmarks/jevalt-bench/)
- [Modelo en Ollama](https://ollama.com/mertkayacs/deem-4b)
- [Guía de ejecución local](https://github.com/mertkayacs/jevalt/blob/main/docs/local.md)
- [Ejemplos registrados con probabilidades](https://huggingface.co/datasets/mertkayacs/jevalt-bench/blob/main/results/examples/space-examples.json)
