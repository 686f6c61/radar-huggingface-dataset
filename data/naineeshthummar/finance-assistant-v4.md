# Naineeshthummar/finance-assistant-v4

## Resumen

Finance Assistant V4 es un adaptador LoRA (QLoRA) desarrollado por el usuario Naineeshthummar sobre el modelo base Qwen/Qwen2.5-1.5B-Instruct. Su propósito es responder preguntas cortas sobre extractos de informes financieros del ejercicio fiscal 2024 (FY2024), citando la página de origen con un formato concreto (por ejemplo, `[AAPL FY2024, p.50]`) y devolviendo la respuesta `INSUFFICIENT` cuando la evidencia disponible no permite contestar. Está pensado para integrarse en una aplicación RAG que recupera pasajes, valida citas y ejecuta llamadas a una calculadora de forma separada al modelo.

El modelo no es un modelo de propósito general: se trata de un ajuste fino muy acotado, entrenado con 2.500 ejemplos generados automáticamente a partir de informes de NVDA, KO, CAT, AMZN, JNJ, DIS y META, y validado con 250 ejemplos de PG. La relevancia actual es la de un experimento reproducible de ajuste eficiente (QLoRA de 4 bits sobre una Tesla T4) orientado a un caso de uso concreto de question answering documental con abstención controlada.

El adaptador tiene un tamaño de repositorio de 0,0 GB (solo pesos del adaptador, no el modelo base completo), 0 descargas y 0 likes en el momento de la consulta, y no declara licencia propia. El modelo base Qwen2.5-1.5B-Instruct sí usa licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5) con adaptador LoRA (QLoRA 4 bits) |
| Parametros totales | 1.500 millones (modelo base Qwen2.5-1.5B-Instruct); parametros del adaptador no disponibles |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del modelo base Qwen2.5-1.5B-Instruct) |
| Tipos de cuantizacion | Entrenamiento en 4-bit NF4 con computo FP16; cuantizaciones de inferencia no especificadas |
| Idiomas soportados | ingles (en) |
| Licencia | no disponible para el adaptador; el modelo base usa Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen2.5-1.5B-Instruct, un transformer decoder-only de 1.500 millones de parametros. El ajuste fino se realizó con QLoRA: cuantizacion 4-bit NF4 con computo en FP16, rango 16, alpha 32, dropout 0,05 y adaptadores en las proyecciones `q_proj` y `v_proj`. El optimizador fue AdamW con learning rate 0,0002, batch size 8 y semilla 407, sobre una única GPU Tesla T4.

El entrenamiento consistió en una pasada sobre 2.500 ejemplos generados automáticamente a partir de informes FY2024 de NVDA, KO, CAT, AMZN, JNJ, DIS y META, con plantillas estrechas que incluyen casos simulados de evidencia ausente. La validación usó 250 ejemplos de PG. No se menciona RLHF ni DPO; el ajuste es supervisado sobre plantillas. La innovación principal no es arquitectónica sino de comportamiento: el adaptador aprende a emitir citas de página y a abstenerse con `INSUFFICIENT` cuando falta evidencia, y la aplicación externa verifica citas y llamadas a calculadora por separado.

## Capacidades

- Generacion de texto y respuesta a preguntas cortas sobre extractos de informes financieros FY2024.
- Document question answering con citas de pagina en formato `[TICKER FY2024, p.N]`.
- Abstención controlada: devuelve `INSUFFICIENT` cuando la evidencia no está en el contexto.
- Integración en pipelines RAG con recuperación de pasajes, verificación de citas y calculadora externa.
- Soporte de tool calling / function calling: no disponible de forma nativa en el adaptador; la model card menciona llamadas a calculadora gestionadas por la aplicación.
- Agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingües: solo inglés.
- Capacidades especiales: no se documentan modo thinking, visión ni audio.

## Casos de uso

- Question answering sobre informes anuales: el adaptador responde preguntas concretas sobre cifras y hechos de extractos FY2024, citando la página, lo que facilita la verificación manual por parte de un analista.
- Asistente documental con abstención: en un pipeline RAG que recupera pasajes, el modelo puede rechazar preguntas sin evidencia (`INSUFFICIENT`), reduciendo respuestas inventadas en entornos donde la precisión importa más que la cobertura.
- Extracción de datos financieros con trazabilidad: útil para prototipos que necesitan devolver la fuente exacta de cada cifra y validar después con una calculadora externa.
- Evaluación de sistemas RAG: sirve como componente generador en experimentos controlados donde se comparan condiciones de evidencia suministrada frente a evidencia recuperada.
- Formación y experimentación con QLoRA: el repositorio incluye código, log de pérdida y protocolo de evaluación, por lo que es útil como referencia reproducible de ajuste eficiente en una T4.
- Prototipos de análisis de informes corporativos: para demos o pruebas internas sobre un conjunto acotado de tickers (AAPL, JPM, WMT, TSLA, XOM en el piloto), sin pretensión de producción.
- Filtrado y clasificación de preguntas: el comportamiento de abstención puede reutilizarse para decidir qué preguntas derivar a un analista humano.

## Benchmarks y rendimiento

Los resultados provienen del piloto del autor: 50 preguntas sobre AAPL, JPM, WMT, TSLA y XOM, de las cuales 10 carecen de evidencia de soporte. Generación greedy en FP16 sobre una sesión de Kaggle T4.

| Evidencia | Generador | Correctas / 50 | Correctas con pagina coincidente / 40 | Abstenidas / 50 | Precision de abstencion | Recall de abstencion |
|---|---|---:|---:|---:|---:|---:|
| Suministrada | Base zero-shot | 11 | 1 | 49 | 20,4% | 100,0% |
| Suministrada | Base few-shot | 19 | 12 | 24 | 20,8% | 50,0% |
| Suministrada | V4 | 32 | 15 | 22 | 45,5% | 100,0% |
| Recuperada | Base zero-shot | 11 | 1 | 49 | 20,4% | 100,0% |
| Recuperada | V4 | 23 | 5 | 31 | 32,3% | 100,0% |

Con pasajes recuperados idénticos, V4 obtuvo 23/50 (46%) frente a 11/50 (22%) de Qwen zero-shot. Diez de los aciertos de V4 fueron abstenciones correctas. De las 40 preguntas respondibles, V4 contestó correctamente 13 y solo 5 coincidieron además con la página etiquetada; se abstuvo en 21 preguntas respondibles. El reranker colocó una página etiquetada en el top 5 en 21 de 40 preguntas respondibles (métrica de recuperación, no de generación). No hay baseline few-shot con evidencia recuperada.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base de 1.500 millones en FP16 requiere aproximadamente 3 GB de pesos; en 4 bits, alrededor de 1 GB, más overhead de activaciones y contexto.
- GPU recomendadas: Tesla T4 (usada en el entrenamiento y la evaluación), RTX 3060/4060 o superiores para inferencia local; A100/H100 no necesarias para este tamaño.
- Cabe en GPU de consumo: sí, en GPUs con 6-8 GB de VRAM o más, incluso con cuantización de 4 bits.
- Opciones de despliegue: Transformers con PEFT (procedimiento documentado en la model card); vLLM, llama.cpp, Ollama o TGI no están documentados para este adaptador.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Finance Assistant V4 (este) | 1,5B + LoRA | no disponible | QA financiero con citas y abstención | no disponible (base Apache 2.0) | Hugging Face, 0 descargas |
| Qwen2.5-1.5B-Instruct (base) | 1,5B | no disponible en esta ficha | Instrucción general | Apache 2.0 | Ampliamente disponible |
| Adaptadores LoRA financieros de la comunidad | variable | variable | QA o clasificación financiera | variable | Hugging Face |

La comparación directa con alternativas concretas no está disponible en la información proporcionada. El propio autor usa Qwen2.5-1.5B-Instruct zero-shot y few-shot como referencia interna del piloto.

## Limitaciones y advertencias

- El adaptador se entrenó con plantillas estrechas y generadas automáticamente; una pérdida de plantilla baja no garantiza precisión en preguntas reales.
- Puede rechazar preguntas respondibles (21 de 40 en el piloto) o producir cifras sin soporte.
- Una cita puede apuntar al hecho equivocado; la coincidencia de página no establece fidelidad.
- Errores de OCR, páginas de soporte alternativas y extractos incompletos pueden afectar las puntuaciones.
- El piloto es pequeño (50 preguntas), sin baseline few-shot con evidencia recuperada, y las respuestas inválidas pueden convertirse en abstenciones.
- Solo inglés; no se documentan capacidades multilingües.
- Sesgos conocidos: no documentados.
- Riesgo de alucinación: el autor lo reconoce explícitamente; el diseño mitiga con abstención, pero no lo elimina.
- Licencia del adaptador no especificada; el autor no ha definido términos de redistribución para estos pesos. El modelo base es Apache 2.0.
- No es asesoramiento financiero; toda cifra debe verificarse en el informe original.
- Uso en producción no recomendado sin evaluación adicional sobre datos reales y verificación externa de citas y cálculos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Naineeshthummar/finance-assistant-v4
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Dashboard (Space): https://huggingface.co/spaces/Naineeshthummar/finance-assistant
- Código y evaluación: https://github.com/naineshthummar/finance-assistant
- Log de entrenamiento: https://huggingface.co/Naineeshthummar/finance-assistant-v4/blob/main/loss.csv
- Protocolo del piloto: https://github.com/naineshthummar/finance-assistant/blob/main/pilot/protocol.md
- Preguntas congeladas del piloto: https://github.com/naineshthummar/finance-assistant/blob/main/pilot/questions.psv
- Predicciones en bruto: https://github.com/naineshthummar/finance-assistant/blob/main/pilot/predictions.json
- Comprobaciones de prompt y respuesta: https://github.com/naineshthummar/finance-assistant/blob/main/rag/generate.py
