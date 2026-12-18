# metafloor-ai/manifest-finance-2b-v0.7

## Resumen

`manifest-finance-2b-v0.7` es un adaptador LoRA (PEFT) para el modelo base Qwen3.5-2B, desarrollado por metafloor-ai como parte de la familia Manifest v0.7. Resuelve un problema muy acotado: responder preguntas de dirección (C-suite) sobre un único trimestre de una empresa, conectando las operaciones de cadena de suministro con los resultados financieros. La salida sigue una estructura fija: veredicto con su cifra clave, razones con sus números, acción con responsable y plazo, y qué vigilar.

El adaptador ocupa 63 MB sobre el modelo base de 2B parámetros y se entrenó en apenas 1,0 GPU-hora con LoRA de rango 16. Su relevancia radica en la mejora medida: en 300 tareas financieras retenidas (FIN-300) pasa de 11,3 a 80,0 puntos sobre 100 frente al Qwen3.5-2B base, y supera en +56,2 puntos al Qwen3.5-4B base, el doble de grande. La licencia Apache 2.0 permite uso comercial sin restricciones significativas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con atención lineal (adaptador LoRA sobre Qwen3.5-2B) |
| Parametros totales | 2B (modelo base Qwen3.5-2B); adaptador LoRA de 63 MB |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (el presupuesto de generación de las pruebas fue de 1.536 tokens, extendido a 4.096 en caso de corte) |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en safetensors bf16; la cuantizacion depende del modelo base) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen3.5-2B, un transformer que incluye capas de atención lineal (`in_proj_qkv`, `in_proj_z`, `out_proj`) junto a atención estándar. El LoRA usa rango 16, alpha 16 y dropout 0,05, y se aplica a `q_proj`, `k_proj`, `v_proj`, `o_proj`, a las proyecciones de atención lineal y a las capas MLP (`gate_proj`, `up_proj`, `down_proj`). El entrenamiento se realizó con transformers 5.5.0, peft 0.20.0 y kernels de flash-linear-attention en bf16.

El proceso tuvo dos fases de SFT. La primera partió del modelo base con 4.765 registros financieros (preguntas de dirección sobre un trimestre de empresa con respuestas y razonamiento verificado, modo thinking activado), 4,6M de tokens por época, 2 épocas y learning rate 2e-4, con una pérdida de entrenamiento de 0,617 y de validación de 0,612. La segunda fase continuó el SFT con los mismos registros en el formato exacto del test, terminando con el bloque `name: value` y calculando la pérdida sobre toda la respuesta: 1 época, learning rate 1e-4, pérdida de entrenamiento 0,533 y de validación 0,560. En total, 1,0 GPU-hora en una GPU alquilada de 16 GB o más.

## Capacidades

- Generación de texto en inglés orientada a análisis financiero y de cadena de suministro.
- Razonamiento en modo thinking: el modelo emite primero su razonamiento con etiquetas think y después la respuesta final.
- Respuesta estructurada: veredicto y cifra clave, razones con números, acción con responsable y plazo, y elementos a vigilar.
- Salida legible por máquina: cierra cada respuesta con una línea `name: value` por cada salida solicitada en el turno del usuario.
- Conversación multi-turno (pipeline `conversational`), aunque el entrenamiento y las pruebas se hicieron en un único turno de usuario con los datos de la empresa seguidos de la pregunta.
- Capacidad de seguir instrucciones sobre qué números y unidades devolver, definidos en el propio prompt.
- No dispone de visión, audio ni tool calling documentados.

## Casos de uso

- Análisis de cadena de suministro para dirección: con los datos de un trimestre y una pregunta concreta, el modelo devuelve un veredicto con la cifra clave y las causas cuantificadas, útil para informes ejecutivos recurrentes.
- Generación de resúmenes financieros verificables: al exigir una línea `name: value` por salida, los números pueden validarse automáticamente contra un oráculo de código en pipelines de reporting.
- Alertas operativas con acción asignada: el formato de salida incluye responsable y plazo, lo que permite convertir la respuesta en una tarea con propietario en un sistema de gestión.
- Asistente interno de finanzas para pymes: cabe en GPU de consumo y con 2B parámetros puede desplegarse en local para consultas sobre datos trimestrales sin enviar información sensible a la nube.
- Evaluación de escenarios what-if: dado un trimestre y una pregunta hipotética, el modelo razona sobre el impacto en las finanzas y señala qué métricas vigilar.
- Clasificación y priorización de incidencias de suministro: el veredicto etiquetado y los números asociados permiten enrutar incidencias por severidad en un flujo automatizado.
- Base para fine-tuning adicional: al ser un adaptador LoRA pequeño sobre Qwen3.5-2B, sirve como punto de partida para dominios financieros adyacentes con coste de entrenamiento muy bajo.

## Benchmarks y rendimiento

| Test | Modelo comparado | Items | Base | Este modelo | Ganancia (IC 95%) | Relativa | Mejor / igual / peor |
|---|---|---|---|---|---|---|---|
| Finance tasks (FIN-300) | Qwen3.5-2B | 300 | 11,3 | 80,0 | +68,6 (+65,4 a +72,0) | 7,1x | 95% / 5% / 1% |
| Finance tasks (FIN-300), base con segundo turno | Qwen3.5-2B | 300 | 12,3 | 80,0 | +67,6 (+64,3 a +71,0) | 6,5x | 95% / 5% / 1% |
| Finance tasks (FIN-300) | Qwen3.5-4B | 300 | 23,8 | 80,0 | +56,2 (+52,6 a +60,0) | 3,4x | 89% / 9% / 2% |

| Test | Modelo comparado | Items | Su puntuacion | Este modelo | Diferencia (IC 95%) | Mejor / igual / peor |
|---|---|---|---|---|---|---|
| Finance tasks (FIN-300) | Manifest v0.6 2B (`manifest-orchestrator-2b`) | 300 | 5,0 | 80,0 | +75,0 (+71,5 a +78,3) | 96% / 3% / 1% |

Las puntuaciones van de 0 a 100. La ganancia es la diferencia media por ítem sobre los mismos ítems, con intervalo de confianza del 95% obtenido por 2.000 remuestreos bootstrap. La evaluación se hizo con decodificación greedy; el base se ejecutó con thinking desactivado (su mejor ajuste en esta prueba: Qwen3.5-4B obtiene 23,8 con thinking off y 9,5 con thinking on) y este modelo con thinking activado. El presupuesto de tokens fue de 2.048 para el base (17 de 300 respuestas lo agotaron) y 1.536 para este modelo (0 de 300). La corrección se hace por código: cada número requerido debe estar dentro de la tolerancia de un oráculo, más la etiqueta del veredicto.

## Requisitos de hardware

- VRAM estimada: alrededor de 4-5 GB en bf16 para el modelo base de 2B más el adaptador de 63 MB; en cuantizacion de 4 bits bajaría a unos 2-3 GB (estimacion orientativa, no publicada por el autor).
- GPU recomendadas: cualquier GPU con 16 GB o más para el entrenamiento (el autor usó una GPU alquilada de 16 GB); para inferencia basta una GPU de consumo.
- Cabe en GPU de consumo: si, en RTX 3060 12 GB, RTX 4070, RTX 4090 y similares; en cuantizacion 4 bits cabria incluso en GPUs de 8 GB.
- Opciones de despliegue: transformers + peft (metodo documentado por el autor); el modelo base admite vLLM, llama.cpp, Ollama o TGI, pero el adaptador LoRA debe fusionarse o cargarse con soporte PEFT antes de usar esos motores.
- Latencia y throughput: no disponibles. El autor solo reporta 1,0 GPU-hora de entrenamiento total.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | FIN-300 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| manifest-finance-2b-v0.7 | 2B (base) + LoRA 63 MB | No disponible | 80,0 | Apache 2.0 | Hugging Face (adaptador PEFT) |
| Qwen3.5-2B (base) | 2B | No disponible | 11,3 | Apache 2.0 (segun el repo base) | Hugging Face |
| Qwen3.5-4B (base) | 4B | No disponible | 23,8 | Apache 2.0 (segun el repo base) | Hugging Face |
| Manifest v0.6 2B (`manifest-orchestrator-2b`) | 2B (base) | No disponible | 5,0 | No disponible | Hugging Face |

La comparativa se limita a los modelos que el autor evaluó en la misma prueba FIN-300; no hay datos publicados frente a otros adaptadores financieros de terceros.

## Limitaciones y advertencias

- Dominio muy estrecho: entrenado solo para preguntas de dirección sobre un trimestre de una empresa con datos de cadena de suministro y finanzas; fuera de ese formato el rendimiento no está garantizado.
- Solo inglés: el modelo no está entrenado ni evaluado en castellano ni en otros idiomas.
- Dependencia del modo thinking: debe ejecutarse con thinking activado, tal como se entrenó y probó; desactivarlo degrada la calidad.
- Riesgo de alucinación en cifras: aunque la evaluación exige tolerancia frente a un oráculo, el modelo genera números; en producción conviene validar las líneas `name: value` contra la fuente de datos.
- Requiere un prompt estructurado: los datos de la empresa primero y la pregunta después en un único turno de usuario; desviarse del formato puede romper la salida estructurada.
- Es un adaptador, no un modelo completo: necesita cargar Qwen3.5-2B y aplicar PEFT; los motores de inferencia deben soportar LoRA o fusionar los pesos.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar también la licencia del modelo base Qwen3.5-2B.
- Sin datos publicados de sesgos, contexto máximo ni latencia; el repositorio tiene solo 4 descargas y 0 likes, por lo que la validación comunitaria es prácticamente inexistente.

## Enlaces

- Hugging Face: https://huggingface.co/metafloor-ai/manifest-finance-2b-v0.7
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Modelo anterior citado: `manifest-orchestrator-2b` (Manifest v0.6 2B), sin URL directa en la información disponible
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la información proporcionada.
