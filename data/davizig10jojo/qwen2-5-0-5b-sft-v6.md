# Davizig10jojo/qwen2.5-0.5b-sft-v6

## Resumen

`qwen2.5-0.5b-sft-v6` es un ajuste fino supervisado (SFT) en portugués de un checkpoint base de Qwen2.5-0.5B que el propio autor había sometido previamente a un entrenamiento continuo (CPT) con aproximadamente 209 millones de tokens en portugués. Lo publica el usuario Davizig10jojo en Hugging Face y su objetivo declarado es disponer de un modelo conversacional de portugués brasileño lo bastante pequeño como para ejecutarse en un móvil modesto (el autor cita un Moto G34 5G con 4 GB de RAM) mediante PocketPal y llama.cpp.

El modelo tiene 494.032.768 parámetros en fp32 y se distribuye en dos formatos: pesos safetensors en la raíz del repositorio y un archivo GGUF cuantizado en Q4_K_M de unos 398 MB. El entrenamiento se realizó sobre el dataset `SFT-Mix-PT-BR-v6` (144.663 ejemplos de entrenamiento y 200 de validación, 54,29 millones de tokens, 63,9 % de respuestas cortas), durante una época de unas 7 horas y 15 minutos en Kaggle, con formato ChatML multiturno y pérdida calculada únicamente sobre la respuesta del asistente.

Su relevancia es acotada pero clara: es un experimento reproducible de ajuste conversacional en portugués sobre un modelo de 0,5 B, con verificación local documentada (tasa de parada mediante el token 151643, mediana de 16 tokens por respuesta) y con las limitaciones del caso expuestas sin adornos por el propio autor. No es un modelo de propósito general ni compite con modelos de mayor tamaño; su interés está en el flujo de trabajo de CPT + SFT en un idioma de recursos medios y en el despliegue en dispositivos de gama baja.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Qwen2 (familia Qwen2.5), decodificador autorregresivo |
| Parametros totales | 494.032.768 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | GGUF Q4_K_M publicado; pesos fp32 en safetensors |
| Idiomas soportados | Portugues (pt) |
| Licencia | other (uso personal/gratuito segun el autor; el dataset Canarim es CC-BY-NC-4.0) |
| Formato de pesos | safetensors (fp32) y GGUF (Q4_K_M, ~398 MB) |

## Arquitectura y entrenamiento

La arquitectura es la de Qwen2.5-0.5B, un transformer decoder-only de la familia Qwen2, con tokenizador Qwen2.5 y plantilla de chat ChatML. El punto de partida no es el modelo original, sino `Davizig10jojo/qwen2.5-0.5b-cpt-shard-4`, un checkpoint intermedio obtenido tras aproximadamente 209 millones de tokens de entrenamiento continuo (CPT) en portugués sobre Qwen2.5-0.5B base.

El SFT se hizo con una única época sobre `SFT-Mix-PT-BR-v6`, formado por 144.663 ejemplos de entrenamiento y 200 de validación (54,29 millones de tokens, 63,9 % de respuestas cortas). El formato es ChatML multiturno con la pérdida aplicada solo a los tokens de la respuesta del asistente y con el terminador `<|endoftext|>` (id 151643) ponderado 10x en la pérdida, un detalle deliberado para forzar que el modelo aprenda a detenerse. La pérdida de validación pasó de 1,4799 a 1,08. El mix v6 se construyó a partir del v5 incorporando un lote de cultura, recetas y temas cotidianos destilado mediante NVIDIA NIM (Qwen, 1.331 ejemplos) y blazerrouter (parte Groq/Qwen, 467 ejemplos), un lote de traducción EN→PT-BR filtrado y un lote de saludos espejados (buenos días/tardes/noches), reduciendo a la mitad el peso de wiki_chat y summarization. El autor indica que no hay fuga de identidad de empresa en el mix. No se documentan RLHF ni DPO.

## Capacidades

- Generación de texto conversacional en portugués brasileño con plantilla ChatML.
- Conversación multiturno: el autor verifica que recuerda nombre y ciudad dentro de una conversación.
- Respuestas cortas y controladas: mediana de 16 tokens por respuesta en la batería local de sondas (18 en la versión v5).
- Parada fiable mediante el token `<|endoftext|>` (151643): 18 de 19 generaciones en fp32 y 12 de 12 con llama-cli en GGUF Q4_K_M.
- Saludos variados según franja horaria (buenos días, buenas tardes, buenas noches) en fp32, aunque "Olá" y "Oi" siguen colapsando en la misma frase.
- Generación de recetas breves y completas (el autor cita un bolo de chocolate que termina solo).
- Capacidad de traducción EN→PT-BR limitada, adquirida por destilación del mix de entrenamiento.
- No hay soporte documentado de tool calling, function calling, agentes, visión, audio ni modo de razonamiento extendido.
- No se mencionan etiquetas think en la model card.

## Casos de uso

- Asistente conversacional en móvil de gama baja: el GGUF Q4_K_M de ~398 MB cabe en un teléfono con 4 GB de RAM y se ejecuta con PocketPal o llama.cpp; el autor lo probó con ese perfil de dispositivo y recomienda temperatura 0,6, top_p 0,95, top_k 30 y repeat penalty 1,15.
- Chatbot de saludos y atención inicial en portugués: el ajuste específico de saludos espejados por franja horaria lo hace adecuado para el primer turno de un bot de bienvenida, aunque conviene limitar el alcance a ese turno.
- Generación de respuestas cortas para interfaces con presupuesto de tokens: con una mediana de 16 tokens por respuesta y parada fiable en 151643, encaja en casos donde se necesita una contestación breve y predecible.
- Prototipado e investigación de CPT + SFT en portugués: el repositorio documenta el dataset, la receta de entrenamiento y las métricas de validación, lo que sirve como base reproducible para experimentos de ajuste en idiomas con menos recursos.
- Generación de recetas y contenido cotidiano breve: el autor reporta recetas cortas y completas (bolo de chocolate), útil para asistentes de cocina de alcance reducido.
- Traducción básica EN→PT-BR en entornos sin conexión: al haberse incluido un lote de traducción filtrado en el mix, puede cubrir traducciones simples en una app local, siempre con revisión humana.
- Evaluación comparativa de cuantizaciones: la disponibilidad simultánea de fp32 y Q4_K_M permite estudiar la degradación de calidad por cuantización en modelos de 0,5 B.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la información disponible. El autor aporta únicamente verificaciones locales con sondas propias, que él mismo califica como "amostra pequena de sondas, não benchmark":

| Prueba local | Resultado |
|---|---|
| Parada via token 151643 en fp32 | 18/19 generaciones (24/26 contando 7 sondas extra) |
| Parada via token 151643 en GGUF Q4_K_M (llama-cli) | 12/12 |
| Mediana de tokens por respuesta (batería local) | 16 (v5: 18) |
| Pérdida de validación | 1,4799 → 1,08 |

## Requisitos de hardware

- VRAM estimada para inferencia: el GGUF Q4_K_M ocupa ~398 MB en disco; en ejecución cabe holgadamente en menos de 1 GB de memoria, con overhead del runtime.
- GPU recomendadas: no se especifican; el modelo está pensado para CPU en móvil. Cualquier GPU con 1 GB o más de VRAM puede ejecutarlo.
- Cabe en GPU de consumo: sí, en cualquier GPU de consumo actual (por ejemplo, RTX 3060, RTX 4060 o superiores) con margen amplio; también en CPU.
- Opciones de despliegue: llama.cpp (llama-cli verificado por el autor), PocketPal en Android, y cualquier runtime compatible con GGUF. El repo está marcado como `endpoints_compatible` en el Hub.
- Latencia y throughput: no disponibles. El autor solo indica que el entrenamiento completo llevó ~7 h 15 min en Kaggle, dato que no informa sobre la inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| qwen2.5-0.5b-sft-v6 | 494 M | No disponible | pt | other (uso personal/gratuito) | HF, safetensors + GGUF |
| Qwen2.5-0.5B-Instruct | 494 M | 32.768 tokens (segun la documentacion publica de Qwen2.5) | Multilingue (29+ idiomas) | Apache-2.0 | HF, safetensors + GGUF |
| qwen2.5-0.5b-sft-v5 (mismo autor) | 494 M | No disponible | pt | other | HF |
| Qwen2.5-1.5B-Instruct | ~1.500 M | 32.768 tokens | Multilingue | Apache-2.0 | HF |

La comparación con Qwen2.5-0.5B-Instruct es la más pertinente: mismo tamaño y misma arquitectura, pero el modelo del autor está especializado en portugués brasileño y con una receta de SFT propia, mientras que el Instruct oficial cubre muchos más idiomas con licencia Apache-2.0 y una ventana de contexto documentada. Frente a la v5 del propio autor, la v6 reduce la mediana de longitud de respuesta (16 frente a 18 tokens) y mejora la variación de saludos, aunque introduce una regresión en un caso concreto (feijoada en greedy en fp32).

## Limitaciones y advertencias

- Licencia restrictiva: el modelo se publica como `other` y el autor declara uso personal/gratuito; el dataset Canarim es CC-BY-NC-4.0 (no comercial), lo que impide asumir uso comercial sin revisar las fuentes.
- Conocimiento factual débil: el autor documenta errores en cultura y temas cotidianos (festa junina incorrecta, brigadeiro convertido en bolo, consejos sobre móviles repetitivos).
- Alucinación: se reporta un desliz factual puntual en GGUF (capital descrita como "en la región Norte, Ciudad del Sol"); con 0,5 B de parámetros el riesgo de inventar datos es alto.
- Bucles degenerativos: la feijoada puede entrar en bucle en greedy con fp32, regresión frente a la v5; no se reprodujo en llama-cli greedy ni con temperatura 0,6 y repeat penalty, pero el contenido resultante es flojo.
- Respuestas largas sin límite: en greedy pueden escapar hasta el límite de generación, por lo que el autor recomienda fijar N Predict en torno a 200.
- Pérdida de calidad al cuantizar: el espejado de saludos se pierde en GGUF greedy ("Bom dia" responde "Olá!...").
- Cobertura lingüística: solo portugués; no hay soporte documentado de otros idiomas.
- Ventana de contexto no documentada: no se especifica la longitud de contexto efectiva, lo que impide planificar usos con entradas largas.
- Evaluación muy limitada: las pruebas son sondas manuales sobre muestras pequeñas, no benchmarks; no hay datos de MMLU, HumanEval, GSM8K ni similares.
- Sin soporte de tool calling ni agentes: no debe asumirse integración con pipelines de herramientas o razonamiento multi-paso.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Davizig10jojo/qwen2.5-0.5b-sft-v6
- Modelo base (checkpoint CPT): https://huggingface.co/Davizig10jojo/qwen2.5-0.5b-cpt-shard-4
- Versión anterior: https://huggingface.co/Davizig10jojo/qwen2.5-0.5b-sft-v5
- Dataset de SFT: https://huggingface.co/datasets/Davizig10jojo/SFT-Mix-PT-BR-v6
