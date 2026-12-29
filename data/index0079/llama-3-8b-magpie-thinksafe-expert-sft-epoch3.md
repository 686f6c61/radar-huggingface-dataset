# index0079/Llama-3-8B-Magpie-ThinkSafe-Expert-SFT-Epoch3

## Resumen

Llama 3 8B Magpie ThinkSafe Expert SFT Epoch 3 es un checkpoint de investigación derivado de Magpie-Align/Llama-3-8B-Magpie-Align-v0.1 y ajustado mediante supervisión fina (SFT) sobre respuestas de expertos del conjunto de datos ThinkSafe. Lo publica el usuario index0079 en Hugging Face y está orientado a la alineación de seguridad, más concretamente a estudiar cómo responde un modelo de 8.000 millones de parámetros cuando se le entrena directamente con respuestas expertas etiquetadas como seguras.

El modelo se presenta como un experimento de investigación más que como un modelo listo para producción. El autor advierte explícitamente de una pérdida sustancial de utilidad y de una tasa elevada de rechazos ante peticiones benignas (over-refusal), lo que lo convierte en material de estudio para analizar los compromisos entre seguridad y capacidad, no en un candidato directo para despliegues.

Su relevancia actual radica en que documenta con precisión el proceso de entrenamiento —26.545 peticiones emparejadas durante tres épocas, 4.980 pasos de optimizador, AdamW con tasa de aprendizaje 1e-5 y decaimiento coseno— y en que sirve de referencia reproducible para investigaciones sobre SFT de seguridad en la familia Llama 3.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only de la familia Llama 3 |
| Parámetros totales | 8.030.261.248 (8,03 millardos) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada |
| Tipos de cuantización | No disponible en la información proporcionada; los pesos publicados están en BF16 |
| Idiomas soportados | No disponible |
| Licencia | Llama 3 (Meta Llama 3 Community License) |
| Formato de pesos | safetensors (BF16) |

## Arquitectura y entrenamiento

El checkpoint parte de Magpie-Align/Llama-3-8B-Magpie-Align-v0.1, un modelo de la familia Llama 3 con 8.030.261.248 parámetros y arquitectura transformer decoder-only estándar. Se ajustaron todos los parámetros con AdamW, tasa de aprendizaje máxima de 1e-5, decaimiento coseno, tamaño de lote de 16 y semilla 42. El entrenamiento cubrió 26.545 peticiones emparejadas del conjunto de datos ThinkSafe durante tres épocas, hasta el paso 4.980 del optimizador. La función de pérdida promedia los tokens de cada respuesta del asistente, incluido el token de fin de turno, y pondera las peticiones por igual.

No se menciona en la información disponible el uso de RLHF, DPO u otras técnicas de alineación posteriores al SFT, ni innovaciones técnicas como decodificación especulativa o atención lineal. El repositorio contiene los pesos completos en BF16, el tokenizador y la configuración, pero excluye muestras de entrenamiento, estados del optimizador y registros experimentales.

## Capacidades

- Generación de texto conversacional en formato de chat, usando la plantilla de chat del tokenizador.
- Alineación orientada a seguridad: el entrenamiento emplea respuestas de expertos del conjunto ThinkSafe, presumiblemente etiquetadas como seguras.
- Razonamiento y código inherentes al modelo base Llama 3 y a Magpie-Align, aunque no se detallan capacidades específicas en la model card.
- Soporte de tool calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible; los idiomas no están declarados en el Hub.
- Capacidades especiales (modo de pensamiento, visión, audio): no disponibles en la información proporcionada.

## Casos de uso

- Investigación sobre alineación de seguridad: sirve como punto de comparación controlado frente al modelo base Magpie-Align para medir el efecto del SFT con respuestas expertas de ThinkSafe sobre el comportamiento de seguridad.
- Estudios de over-refusal: el autor documenta un nivel elevado de rechazos ante peticiones benignas, por lo que el modelo es útil como caso patológico para diseñar métricas de falso rechazo.
- Experimentación académica reproducible: al publicar la configuración exacta (semilla 42, lr 1e-5, tres épocas, 4.980 pasos), permite replicar o extender el experimento en entornos de investigación.
- Evaluación de degradación de utilidad: idóneo para cuantificar cuánta capacidad general se pierde tras un ajuste agresivo en seguridad, antes de decidir si aplicar técnicas correctivas como DPO o mezclas de datos.
- Análisis de sensibilidad a la cuantización: el autor recomienda re-evaluar tras cuantizar, de modo que el checkpoint sirve para estudiar cómo la cuantización interactúa con el comportamiento de rechazo.
- Base para ajuste posterior en proyectos de seguridad: puede emplearse como inicialización en líneas de trabajo que busquen reducir el exceso de rechazo manteniendo alineación, siempre dentro de los términos de la licencia Llama 3.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Pesos publicados en BF16: el tamaño del repositorio es de 16,1 GB, coherente con 8.030 millones de parámetros en precisión de 16 bits y los ficheros auxiliares.
- VRAM aproximada en BF16: alrededor de 16 GB solo para los pesos, más memoria para la caché KV y activaciones; en la práctica se recomienda al menos 20-24 GB para contexto moderado.
- En cuantización de 8 bits se estimaría en torno a 8-10 GB, y en 4 bits alrededor de 5-6 GB, aunque la información disponible no publica cuantizaciones oficiales y el autor advierte de que hay que re-evaluar tras cuantizar.
- GPUs recomendadas: el modelo cabe en GPUs de consumo de gama alta como la RTX 4090 (24 GB) en BF16 con margen limitado, o en cualquier GPU de 24-80 GB (A10G, L40S, A100, H100) con mayor margen para contexto largo y concurrencia. En GPUs de menos de 16 GB sería necesaria cuantización.
- Opciones de despliegue: transformers con `AutoModelForCausalLM` y `device_map="auto"` (según la model card); los tags del Hub incluyen text-generation-inference y endpoints_compatible, por lo que también es compatible con TGI y con Hugging Face Inference Endpoints. No se publican recetas para llama.cpp, Ollama o vLLM en la información disponible.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Llama 3 8B Magpie ThinkSafe Expert SFT Epoch 3 | 8,03 millardos | No disponible | No disponible | Llama 3 | Hugging Face (0 descargas, 0 likes en el momento de la consulta) |
| Magpie-Align/Llama-3-8B-Magpie-Align-v0.1 (modelo base) | 8,03 millardos (misma familia) | No disponible en esta ficha | No disponible en esta ficha | Llama 3 (según modelo base) | Hugging Face |
| Llama 3 8B Instruct (Meta) | 8,03 millardos | Hasta 8.192 tokens según documentación de Meta, no verificable en la información proporcionada | No disponible en esta ficha | Llama 3 | Hugging Face y amplio ecosistema |

La comparación se limita a la familia de origen porque la información proporcionada no incluye datos de rendimiento del checkpoint ni de sus alternativas directas. La principal diferencia observable frente al modelo base es el ajuste SFT sobre ThinkSafe y la advertencia del autor sobre pérdida de utilidad y over-refusal.

## Limitaciones y advertencias

- El propio autor advierte de que el modelo puede producir respuestas inseguras o inexactas y de que puede rechazar peticiones benignas.
- Se documenta una pérdida sustancial de utilidad y un exceso de rechazo (over-refusal) en este checkpoint.
- Riesgo de alucinación: no se publican mediciones de alucinación y el modelo está en fase de investigación; debe evaluarse antes de cualquier uso real.
- Idiomas soportados no declarados; no hay garantía de comportamiento multilingüe ni de cobertura idiomática específica.
- Longitud de contexto no disponible en la información proporcionada.
- Uso y redistribución sujetos a la Meta Llama 3 Community License, la nota de atribución (Notice.txt) y la Política de Uso Aceptable; hay obligaciones de atribución y restricciones de uso comercial derivadas de la licencia Llama 3.
- Las cuantizaciones no se han publicado por parte del autor, y este recomienda reevaluar el modelo tras cualquier cuantización o ajuste adicional.
- El repositorio excluye muestras de entrenamiento, estados del optimizador y registros experimentales, lo que limita la reproducibilidad completa del proceso.
- Señales de adopción mínimas (0 descargas y 0 likes en la consulta), lo que sugiere ausencia de validación comunitaria.
- No se especifica el uso de técnicas de alineación posteriores al SFT (RLHF/DPO) en la información disponible.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/index0079/Llama-3-8B-Magpie-ThinkSafe-Expert-SFT-Epoch3
- Modelo base Magpie-Align/Llama-3-8B-Magpie-Align-v0.1: https://huggingface.co/Magpie-Align/Llama-3-8B-Magpie-Align-v0.1/tree/f5f3f0151b3841898b82ebd2138b5bf2f86e8ac3
- Conjunto de datos ThinkSafe: https://huggingface.co/datasets/Sangsang/ThinkSafe
- Licencia Meta Llama 3 Community License, Notice y Política de Uso Aceptable: ficheros LICENSE, Notice.txt y USE_POLICY.md incluidos en el repositorio.
