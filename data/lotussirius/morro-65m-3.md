# LotusSirius/Morro-65M

## Resumen

Morro 65M es un modelo de lenguaje de 65,02 millones de parámetros entrenado desde cero por Lotus Sirius Oy (Helsinki, Finlandia) para finés, sueco e inglés. Se trata de un checkpoint de preentrenamiento con arquitectura transformer, vocabulario de 65.536 tokens y una ventana de contexto máxima de 8.192 tokens. Fue preentrenado con 1.000 millones de tokens en una única GPU de portátil con 8 GB de VRAM en 12,85 horas, con un coste eléctrico estimado de 0,15 euros.

El modelo se presenta como una base de IA soberana y desplegable en local, sin dependencia de la nube. No obstante, la model card es explícita: Morro 65M Base completa texto y no es un asistente ajustado por instrucciones, por lo que no responde preguntas de forma directa sin un pipeline adicional. Los resultados destacados de la model card (0/1.720 alucinaciones detectadas, 94,5 % de precisión en un conjunto interno de 600 filas) corresponden a un pipeline propietario de inteligencia documental construido sobre el modelo, no al modelo base.

La relevancia principal es de tipo metodológico y de soberanía tecnológica: demuestra que es posible preentrenar un modelo trilingüe desde cero con recursos muy limitados. Sin embargo, los pesos, el tokenizador, el código y los datos no se publican ni se licencian, lo que limita drásticamente su utilidad práctica para desarrolladores e investigadores.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (detalles internos no disponibles) |
| Parametros totales | 65,02 M |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 8.192 tokens (validada de extremo a extremo) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Finés (fi), sueco (sv), inglés (en) |
| Licencia | lotus-sirius-proprietary-license (propietaria, todos los derechos reservados) |
| Formato de pesos | No disponible (los pesos no se publican) |

Datos adicionales: vocabulario de 65.536 tokens; 1.000 millones de tokens de entrenamiento; versión v0.2 con fecha 17 de diciembre de 2026.

## Arquitectura y entrenamiento

Morro 65M es un transformer de 65,02 millones de parámetros entrenado desde cero. La model card no detalla el número de capas, dimensiones de los estados ocultos, número de cabezas de atención ni si emplea técnicas como RoPE, RMSNorm o SwiGLU. Tampoco se especifica la composición del dataset de preentrenamiento más allá del total de 1.000 millones de tokens y los tres idiomas objetivo (finés, sueco e inglés).

El entrenamiento se realizó en una única GPU de portátil con 8 GB de VRAM durante 12,85 horas, con un consumo eléctrico estimado de 1,54 kWh (aproximadamente 0,15 euros, excluyendo la cuota fija mensual). No se menciona el uso de RLHF, DPO ni ningún otro método de alineación; de hecho, la model card insiste en que se trata de un checkpoint de preentrenamiento sin ajuste por instrucciones. Tampoco se documentan innovaciones técnicas como decodificación especulativa o atención lineal.

La model card indica que tanto la arquitectura transformer como el motor de inferencia en tiempo de ejecución se validaron de extremo a extremo con entradas de hasta 8.192 tokens. Para flujos de inteligencia documental, el pipeline propietario emplea segmentación dirigida de pasajes para maximizar la precisión de recuperación y lograr latencias inferiores al segundo.

## Capacidades

- Generación y completado de texto en finés, sueco e inglés.
- Modelo base de preentrenamiento: completa texto, no responde preguntas ni sigue instrucciones sin ajuste adicional.
- Ventana de contexto de 8.192 tokens validada de extremo a extremo.
- Capacidad trilingüe (finés, sueco, inglés) por diseño.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documenta modo de razonamiento (thinking), visión, audio ni otras modalidades.
- El pipeline propietario de Lotus Sirius (no publicado) añade generación controlada de respuestas fundamentadas en contexto suministrado.

## Casos de uso

- Investigación sobre preentrenamiento de bajo coste: el modelo sirve como referencia metodológica para estudiar cómo preentrenar un transformer trilingüe de 65 M de parámetros con 1.000 millones de tokens en una GPU de 8 GB, útil para reproducir o comparar configuraciones de entrenamiento.
- Completado de texto en lenguas nórdicas: al estar entrenado específicamente en finés y sueco, puede emplearse como base para tareas de continuación de texto o modelos de lenguaje en esos idiomas, aunque requiere ajuste posterior para aplicaciones reales.
- Punto de partida para fine-tuning: organizaciones que obtengan autorización escrita de Lotus Sirius Oy podrían usar el checkpoint base como inicialización para tareas específicas de dominio en finés, sueco o inglés.
- Evaluación de pipelines de fundamentación documental: los resultados publicados del pipeline propietario (0/1.720 alucinaciones detectadas en configuración con contexto suministrado) sirven como referencia para investigar técnicas de grounding y reducción de afirmaciones no soportadas.
- Despliegue en entornos con recursos muy limitados: con 65 M de parámetros, el modelo cabe holgadamente en GPUs de consumo y en CPU, lo que lo hace adecuado para escenarios offline o de soberanía de datos donde no se permite la nube.
- Demostración de capacidades y visibilidad técnica: la model card lo presenta explícitamente como material de visibilidad técnica y demostración de capacidad de investigación, no como un producto listo para producción.
- Procesamiento de documentos multilingües (solo a través del pipeline propietario): el pipeline de inteligencia documental de Lotus Sirius, no publicado, está orientado a respuestas fundamentadas en fuentes con contexto suministrado.

## Benchmarks y rendimiento

Los únicos resultados publicados corresponden al pipeline propietario de fundamentación documental, no al modelo base. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) para Morro 65M Base en la información disponible.

| Medida (pipeline propietario) | Resultado | Alcance |
|---|---:|---|
| Alucinaciones detectadas | 0 / 1.720 (0,0 %) | Evaluación interna automatizada, contexto suministrado, cinco suites internas |
| Precisión extremo a extremo, conjunto interno congelado | 567 / 600 (94,5 %) | Todos los tipos de tarea, contexto suministrado |
| Precisión extremo a extremo, conjunto interno limpio | 560 / 600 (93,3 %) | Todos los tipos de tarea, contexto suministrado |
| Holdout independiente | 59 / 60 (98,3 %) | 60 filas nunca usadas para ajuste; IC 95 % de Wilson 91,1–99,7 % |

La model card advierte que estas cifras son vistas complementarias de un mismo programa de evaluación, no tasas de éxito independientes, y que no deben sumarse ni combinarse. Además, el resultado de 0/1.720 pertenece al pipeline de aplicación en configuración con contexto suministrado, no al modelo base, y no constituye una auditoría humana de terceros ni una garantía universal.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 65,02 M de parámetros, en precisión completa (FP32) ocuparía aproximadamente 260 MB de pesos, y en FP16/BF16 unos 130 MB, más el coste del KV cache para 8.192 tokens de contexto.
- GPU de entrenamiento utilizada: una única GPU de portátil con 8 GB de VRAM (modelo concreto no especificado).
- GPU recomendadas: no disponibles; por tamaño, cualquier GPU de consumo moderna (por ejemplo, RTX 3060, RTX 4090) sería sobrada para inferencia.
- Cabe en GPU de consumo: sí, con gran margen, dado el tamaño de 65 M de parámetros.
- Opciones de despliegue: no disponibles; la model card no publica pesos, tokenizador ni código, por lo que no se documenta compatibilidad con vLLM, llama.cpp, Ollama, TGI ni otros motores.
- Latencia y throughput: no disponibles para el modelo base; el pipeline propietario menciona latencias inferiores al segundo mediante segmentación dirigida de pasajes, sin cifras concretas de throughput.

## Comparativa con modelos similares

No se dispone de datos de rendimiento del modelo base que permitan una comparación cuantitativa con alternativas. A continuación se comparan características estructurales con modelos de tamaño similar de la categoría de modelos pequeños trilingües o multilingües.

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Disponibilidad de pesos |
|---|---|---|---|---|---|
| Morro 65M | 65,02 M | 8.192 | fi, sv, en | Propietaria (todos los derechos reservados) | No publicados |
| SmolLM2-135M | 135 M | 8.192 | Principalmente inglés | Apache 2.0 | Públicos en Hugging Face |
| Qwen2.5-0.5B | 0,49 B | 32.768 | Multilingüe (más de 29 idiomas) | Apache 2.0 | Públicos en Hugging Face |
| Poro-34B (modelo finés de Silo AI) | 34 B | No disponible en esta ficha | Finés, inglés | Licencia abierta (según el modelo) | Públicos en Hugging Face |

La comparación de rendimiento entre estos modelos no está disponible porque Morro 65M no publica resultados de benchmarks del modelo base. La diferencia más determinante no es técnica sino de disponibilidad: los modelos alternativos publican pesos y licencias permisivas, mientras que Morro 65M no permite descarga, copia, modificación, fine-tuning, redistribución ni explotación comercial sin autorización escrita previa.

## Limitaciones y advertencias

- Modelo base de preentrenamiento: completa texto y no responde preguntas ni sigue instrucciones sin ajuste adicional. No debe usarse como asistente tal cual.
- Pesos no publicados: la licencia propietaria prohíbe descargar, copiar, modificar, fine-tunear, redistribuir o explotar comercialmente los materiales sin autorización escrita de Lotus Sirius Oy. Esto impide su uso práctico por parte de desarrolladores e investigadores.
- Los resultados destacados (0/1.720 alucinaciones, 94,5 % de precisión) pertenecen a un pipeline propietario no publicado y a una evaluación interna automatizada, no a una auditoría humana de terceros ni al modelo base.
- El holdout independiente es pequeño (60 filas, IC 95 % de Wilson 91,1–99,7 %), lo que limita la solidez estadística de la cifra del 98,3 %.
- La metodología de detección de alucinaciones, los datos de evaluación y la implementación del pipeline son propietarios y no se documentan, por lo que los resultados no son reproducibles ni verificables de forma independiente.
- Sesgos conocidos: no disponibles; no se documenta análisis de sesgos ni de toxicidad.
- Riesgo de alucinación del modelo base: no cuantificado; la model card insiste en que el modelo base no es libre de alucinaciones.
- Limitaciones de idioma: solo finés, sueco e inglés; no se documenta cobertura de otras lenguas.
- Restricciones de licencia para uso comercial: prohibido sin autorización escrita previa.
- Caveat para producción: la model card presenta el modelo como material de visibilidad técnica y demostración de capacidad de investigación, no como producto listo para producción.
- No se documentan datos de entrenamiento (composición del dataset), número de capas ni detalles de la arquitectura interna, lo que impide evaluar su calidad técnica en profundidad.

## Enlaces

- Hugging Face: https://huggingface.co/LotusSirius/Morro-65M
- Licencia (referenciada en la model card como `LICENSE`, sin URL pública disponible): no disponible
- Paper, blog, repositorio de código y demos: no disponibles en la información proporcionada
