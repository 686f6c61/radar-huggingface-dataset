# litert-community/Cardiac_micro_model_Android_Wear

## Resumen

Cardiac_micro_model_Android_Wear, también conocido como MedGemma-Micro, es un portfolio de modelos multimodales de cardiología diseñados para ejecutarse íntegramente en dispositivos móviles y relojes inteligentes. Lo publica la comunidad litert-community sobre el modelo base google/medgemma-1.5-4b-it, y combina un codificador de señales biomédicas (PPG) con un modelo de lenguaje compacto para ofrecer clasificación cardíaca y generación de texto clínico sin conexión a la nube.

El repositorio no aloja un único modelo, sino tres variantes seleccionables en tiempo de ejecución: una versión Edge v2.0 basada en Llama-3.2-1B-Instruct (1,56 GB), una versión Legacy v1.0 basada en Qwen2.5-0.5B-Instruct (336 MB) y un FlatBuffer LiteRT unificado de 350M parámetros (302 MB) orientado a Wear OS. Todas ellas incorporan un codificador 1D-Conformer para procesar ventanas de 90 segundos de onda PPG a 25 Hz (2.250 muestras) y un proyector de atención cruzada que inyecta la representación de la señal en el modelo de lenguaje.

La relevancia del proyecto reside en su enfoque de despliegue en el borde: cuantización INT4 por bloques, motores LiteRT y Core ML, y un motor de RAG clínico en dispositivo de menos de 25 MB. Está pensado para escenarios de monitorización cardíaca continua en wearables donde la latencia, la privacidad y el consumo energético son críticos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de lenguaje (Llama-3.2-1B / Qwen2.5-0.5B / Mobile Transformer de 11 capas) + codificador 1D-Conformer para bioseriales + proyector de atención cruzada |
| Parametros totales | 1B (v2.0), 0,5B (v1.0), 350M (FlatBuffer LiteRT); no se detalla el total combinado con el codificador |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | INT4 por bloques (block-wise), FP16 para el codificador de bioseriales |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (checkpoints PyTorch), tflite FlatBuffer (export LiteRT), Core ML (iOS/watchOS) |

## Arquitectura y entrenamiento

El sistema es multimodal y consta de tres piezas ensambladas. La primera es un adaptador de señal PPG para Wear OS que realiza eliminación de línea base DC, decimación con filtro antialias de 100 Hz a 25 Hz, filtrado paso banda Butterworth de 0,5 a 4,0 Hz y cálculo de un índice de calidad de señal (SQI) con comprobación de contacto. La segunda es un codificador 1D-Conformer de aproximadamente 8,4 MB en FP16 que procesa ventanas de 2.250 muestras (90 segundos) y produce una representación que se agrega mediante pooling temporal global normalizado. La tercera es el modelo de lenguaje, con un proyector de atención cruzada adaptativo (K=4, dimensión 2048 o 896 según variante) que conecta la salida del codificador con las capas del transformer.

El entrenamiento parte de MedGemma-1.5-4b-it como referencia y de los backbones instruct Llama-3.2-1B y Qwen2.5-0.5B. La model card indica que se destilaron 1.523 pares de preguntas y respuestas de cardiología y estilo de vida directamente en los pesos del transformer, y que se incorpora un motor de RAG clínico en dispositivo de menos de 25 MB con recuperación en menos de 0,1 ms. No se especifican el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron RLHF o DPO.

## Capacidades

- Clasificación cardíaca a partir de onda PPG: ritmo sinusal normal, fibrilación auricular, bradicardia, taquicardia y extrasístoles ventriculares (PVC).
- Procesamiento de señales biomédicas en bruto del sensor BioActive de Samsung Galaxy Watch 4, 5 y 6, con decimación y control de calidad integrados.
- Generación de texto clínico en inglés sobre cardiología y hábitos de vida, apoyada en la base de conocimiento destilada.
- Fusión multimodal sensor-texto mediante atención cruzada, que permite condicionar la respuesta del modelo de lenguaje a la señal fisiológica.
- Recuperación aumentada (RAG) clínica ejecutada en el dispositivo, sin llamadas a la nube.
- Cambio en caliente entre las tres variantes del portfolio mediante API REST (`POST /api/models/switch`) sin tiempo de inactividad.
- Salvaguarda determinista que obliga a incluir un aviso médico en las respuestas relacionadas con prescripciones.
- Soporte de despliegue en Android (LiteRT, Vulkan, NPU) y en iOS/watchOS (Core ML, ANE, Metal).
- No se documentan capacidades de tool calling, agentes multi-paso ni otros idiomas distintos del inglés.

## Casos de uso

- Monitorización continua de arritmias en reloj inteligente: el modelo clasifica ventanas de 90 segundos de PPG capturadas por el sensor del Galaxy Watch y genera una descripción en lenguaje natural del ritmo detectado, todo sin salir del dispositivo.
- Detección de fibrilación auricular en cribados poblacionales: al ejecutarse en el propio wearable, permite alertar al usuario en tiempo real y derivar los casos sospechosos a revisión médica sin transmitir datos fisiológicos a servidores externos.
- Triaje de síntomas cardíacos en atención primaria móvil: la variante v2.0 (Llama-3.2-1B) puede mantener una conversación breve en inglés sobre síntomas y hábitos, apoyándose en el RAG clínico para citar recomendaciones generales.
- Educación para pacientes con dispositivos de gama media: la variante v1.0 (Qwen2.5-0.5B, 336 MB, mínimo 4 GB de RAM) cabe en teléfonos económicos y ofrece respuestas educativas sobre hipertensión, colesterol o ejercicio.
- Investigación clínica con wearables: el pipeline de adaptación PPG y el codificador Conformer pueden reutilizarse para etiquetar grandes volúmenes de registros ópticos recogidos en estudios observacionales.
- Aplicaciones de salud en watchOS: la exportación a Core ML permite integrar la clasificación cardíaca en apps nativas de Apple Watch, aprovechando el Neural Engine para reducir el consumo de batería.
- Demostraciones y prototipos de telemedicina: el dashboard web local (puerto 8000) y la API REST facilitan validar el comportamiento del portfolio antes de integrarlo en un producto.

## Benchmarks y rendimiento

| Metrica | Resultado | Contexto |
|---|---|---|
| Precisión de clasificación cardíaca | 100,0% (75/75 ensayos) | Evaluación empírica declarada por el autor |
| Latencia del codificador de bioseriales | 7,8 ms | Codificador 1D-Conformer en FP16 |
| Latencia de recuperación del RAG | < 0,1 ms | Motor clínico en dispositivo |
| Throughput de generación | 8,1 a 23,1 tok/s | Según variante del modelo de lenguaje |
| Compatibilidad con Wear OS | 8/8 pruebas superadas | Sensores Galaxy Watch 4/5/6 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. La cifra de precisión del 100% procede de una muestra reducida de 75 ensayos y debe interpretarse con cautela.

## Requisitos de hardware

- v2.0 (Llama-3.2-1B): 1.564,38 MB serializados, presupuesto de memoria estrictamente inferior a 2.048 MB, mínimo 8 GB de RAM en el dispositivo. Destinada a iOS de gama alta (Metal/ANE) y Android con Vulkan o NPU.
- v1.0 (Qwen2.5-0.5B): 336,31 MB serializados, presupuesto inferior a 512 MB, mínimo 4 GB de RAM. Apta para móviles de gama media y económica.
- FlatBuffer 350M: 301,93 MB, presupuesto inferior a 350 MB, mínimo 2 GB de RAM. Orientada a relojes Wear OS (Samsung Galaxy Watch 4 en adelante).
- Codificador de bioseriales: aproximadamente 8,4 MB en FP16.
- Proyector de atención cruzada: aproximadamente 32,0 MB (d=2048) o 25,5 MB (d=896).
- Motor RAG clínico: menos de 25 MB.
- Despliegue: LiteRT y tflite en Android, Core ML en iOS/watchOS; el repositorio incluye un servidor con dashboard web y API REST. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Throughput estimado: entre 8,1 y 23,1 tokens por segundo según la variante.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Cardiac_micro_model_Android_Wear v2.0 | 1B (LM) + Conformer | No disponible | Multimodal PPG + texto, en dispositivo | Apache 2.0 | Hugging Face (litert-community) |
| Cardiac_micro_model_Android_Wear v1.0 | 0,5B (LM) + Conformer | No disponible | Multimodal PPG + texto, en dispositivo | Apache 2.0 | Hugging Face (litert-community) |
| google/medgemma-1.5-4b-it | 4B | No disponible en la información | LLM médico multimodal | No disponible en la información | Hugging Face (google) |
| Llama-3.2-1B-Instruct | 1B | No disponible en la información | LLM de texto general | Licencia Llama 3.2 | Hugging Face (Meta) |

La comparación con modelos puramente de texto no es directa, ya que este portfolio incorpora procesamiento de bioseriales y despliegue en wearables, capacidades que los backbones de origen no ofrecen. No se dispone de datos de rendimiento comparables entre estas alternativas.

## Limitaciones y advertencias

- La precisión del 100% en clasificación cardíaca proviene de solo 75 ensayos; no constituye evidencia clínica suficiente para uso diagnóstico.
- El modelo solo soporta inglés, lo que limita su uso en entornos hispanohablantes sin adaptación adicional.
- No se especifica la longitud de contexto, lo que impide planificar conversaciones largas con garantías.
- Riesgo de alucinación inherente al componente de lenguaje, parcialmente mitigado por el RAG clínico y el aviso médico determinista, pero no eliminado.
- La base de conocimiento destilada (1.523 pares) es reducida y puede no cubrir casos clínicos poco frecuentes.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base MedGemma y los backbones Llama/Qwen pueden imponer condiciones adicionales que deben verificarse.
- El sistema no sustituye el criterio médico: cualquier uso en producción sanitaria requiere validación regulatoria y supervisión profesional.
- La dependencia de sensores concretos (Samsung BioActive) limita la portabilidad a otros wearables sin recalibración.
- No se documentan sesgos demográficos ni evaluaciones de equidad en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/litert-community/Cardiac_micro_model_Android_Wear
- Modelo base: https://huggingface.co/google/medgemma-1.5-4b-it
- Backbone v2.0: https://huggingface.co/unsloth/Llama-3.2-1B-Instruct
- Backbone v1.0: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
