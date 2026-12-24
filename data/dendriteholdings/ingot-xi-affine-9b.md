# dendriteholdings/Ingot-XI-Affine-9B

## Resumen

Ingot-XI-Affine-9B es un modelo de generación de texto en formato GGUF, de aproximadamente 8.950 millones de parámetros, publicado por dendriteholdings como espejo público de una cuantización ganadora del subnet Ingot de Bittensor. El modelo deriva de dendriteholdings/Affine-9B-head y concreta un ejercicio de destilación por cuantización: los mineros compiten por producir la copia cuantizada que más se aproxima a un modelo profesor en precisión BF16.

El criterio de selección no es un benchmark clásico, sino la divergencia KL entre las distribuciones de siguiente token del profesor y del modelo en los tokens de respuesta, por dominio y ponderadas por su peso en las muestras. El modelo presentado obtiene una KL de 0,06047 frente a la KL de 0,06330 del modelo vigente al que superó, lo que lo hace relevante como caso de estudio de cuantización competitiva, no de ajuste conversacional.

El artefacto principal es un único GGUF de aproximadamente 4,1 GB con el diseño y el tokenizador de Ingot-genesis-Affine-9B-4GB. No es compatible con llama.cpp estándar: requiere el fork de Dendrite sobre llama.cpp de PrismML, en un commit concreto, lo que limita su uso a entornos de despliegue controlados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (los metadatos solo indican que usa el diseño GGUF y el tokenizador de Ingot-genesis-Affine-9B-4GB-4GB) |
| Parametros totales | 8.953.803.264 (~8,95 mil millones) |
| Parametros activos | no aplica / no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (cuantización propietaria "Ingot", formato GGUF; el tamaño del repo, 4,1 GB, sugiere en torno a 4 bits por parámetro) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (Ingot-XI-Affine-9B.gguf) |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura del transformer: el modelo base es dendriteholdings/Affine-9B-head, del que solo se conoce la relación de cuantización (base_model_relation: quantized) y el hecho de que el GGUF hereda el diseño y el tokenizador de dendriteholdings/Ingot-genesis-Affine-9B-4GB. No hay información sobre número de capas, dimensiones de atención, atención lineal o mecanismos alternativos.

El entrenamiento no es un entrenamiento convencional: Ingot es un subnet de Bittensor en el que los mineros cuantizan un profesor fijo y el validador selecciona la copia más cercana al profesor. La evaluación mide la divergencia KL por token de respuesta entre las distribuciones de siguiente token del profesor BF16 y del modelo, con un agregado ponderado por dominio. Los pesos son exactamente el envío del minero con hotkey 5H3AsJYYQhNMPutaaeoAWZJ9UGNbouEx43nR1paZdQ5XC7m6 (uid 18), crownado a partir de la submission 988dd21a-3b94-4eba-aac0-02aab08284dc. No se documenta número de tokens de entrenamiento, composición del dataset ni uso de RLHF o DPO.

## Capacidades

- Generación de texto autoregresiva, tal como indica la etiqueta de pipeline text-generation.
- Uso conversacional declarado (tag `conversational`).
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- Integración con el ecosistema llama.cpp para inferencia local y servidor de chat.
- Capacidad de razonamiento, código o matemáticas: no disponible en la información.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible.
- Capacidades especiales (modo thinking, visión, audio): no disponible.

## Casos de uso

- Investigación sobre cuantización por destilación: el modelo sirve para reproducir y comparar la métrica KL(teacher ‖ model) frente a otras cuantizaciones del mismo profesor, dado que el autor publica la evaluación ganadora y la del modelo al que venció.
- Estudio de competencia descentralizada en Bittensor: útil para analizar cómo los incentivos económicos del subnet Ingot empujan la fidelidad de la cuantización, con la trazabilidad del hotkey y de la submission.
- Inferencia local en equipos con GPU de consumo: con un GGUF de 4,1 GB y el fork de llama.cpp, el modelo cabe en tarjetas de 8 a 12 GB de VRAM, apto para pruebas de despliegue en estación de trabajo.
- Servidor de chat propio: a través de llama-server con el fork de Dendrite y las opciones `-ngl 99 -fa on --jinja`, se puede levantar un endpoint HTTP para validar plantillas de conversación.
- Validación de compatibilidad de tooling: como artefacto con formato y tokenizador específicos (layout de Ingot-genesis-Affine-9B-4GB), sirve para probar pipelines de carga de GGUF no estándar antes de llevar otros modelos del subnet a producción.
- Benchmark de fidelidad de distribuciones: evaluación reproducible usando la KL por token de respuesta, útil como referencia para investigadores que trabajan en compresión de modelos y destilación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks clásicos (MMLU, HumanEval, GSM8K y similares) en la información disponible. El único dato de evaluación publicado es la divergencia KL frente al profesor BF16:

| Metrica | Valor |
|---|---|
| KL(teacher ‖ model), evaluación ganadora del modelo | 0,06047 |
| KL(teacher ‖ model), modelo vigente derrotado, misma evaluación | 0,06330 |

La KL se calcula por token de respuesta, sobre las distribuciones de siguiente token, agregando los dominios ponderados por su cuota de muestras. Menor es más cercano al profesor.

## Requisitos de hardware

- VRAM estimada para inferencia: el GGUF ocupa 4,1 GB; con la caché KV activada (`--jinja`, `-fa on`) se estima un consumo de 6 a 8 GB según la longitud de contexto configurada.
- GPU recomendadas: NVIDIA con soporte CUDA (el build de referencia usa `-DGGML_CUDA=ON`); tarjetas tipo RTX 3060 12 GB, RTX 4070, RTX 4090 para despliegues de consumo; A100/H100 para escenarios de servicio multiusuario.
- Cabe en GPU de consumo: sí, previsiblemente en GPU con 8 GB o más de VRAM, dado el tamaño del GGUF.
- Opciones de despliegue: llama.cpp exclusivamente en el fork de Dendrite (https://github.com/DendriteLabs/llama.cpp) en el commit 40e2018879d328e41cb0695ecaa862755172612c. llama.cpp estándar no lo ejecuta. Compatible con llama-server (`--jinja`) y con la etiqueta endpoints_compatible de Hugging Face.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Evaluacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ingot-XI-Affine-9B | ~8,95 mil millones | no disponible | KL 0,06047 | no disponible | GGUF en Hugging Face, solo fork de llama.cpp |
| Ingot-genesis-Affine-9B-4GB (origen del layout y tokenizador) | no disponible | no disponible | no disponible | no disponible | GGUF en Hugging Face |
| Modelo vigente derrotado en Ingot | no disponible | no disponible | KL 0,06330 | no disponible | no disponible |

No se dispone de modelos comparables de terceros en la información proporcionada; no se aportan cifras de modelos externos para no inventar datos.

## Limitaciones y advertencias

- La licencia no está declarada; no se puede asumir uso comercial sin comprobación directa con el autor o con la documentación de Ingot.
- Idiomas soportados: no disponible, lo que impide garantizar calidad multilingüe.
- Compatibilidad restringida: no funciona con llama.cpp estándar; requiere el fork de Dendrite en el commit 40e2018879d328e41cb0695ecaa862755172612c. Cualquier cambio posterior de ese fork puede romper la carga del GGUF.
- Es una cuantización de un modelo profesor: es probable que herede su comportamiento y sus sesgos, aunque no se documentan sesgos concretos.
- Riesgo de alucinación desconocido: no hay evaluaciones de fidelidad factual, matemáticas o código publicadas.
- Longitud de contexto no documentada: hay que medirla o fijarla manualmente en el servidor antes de usarlo en producción.
- Proceso competitivo no auditado en la ficha: la métrica KL se publica sin desglose por dominio ni muestra de tokens; la reproducibilidad queda a cargo del lector.
- Los pesos son la subida literal del minero (hotkey 5H3AsJYYQhNMPutaaeoAWZJ9UGNbouEx43nR1paZdQ5XC7m6, uid 18, submission 988dd21a-3b94-4eba-aac0-02aab08284dc), sin verificación independiente publicada.

## Enlaces

- Hugging Face: https://huggingface.co/dendriteholdings/Ingot-XI-Affine-9B
- Modelo base: https://huggingface.co/dendriteholdings/Affine-9B-head
- Referencia de layout y tokenizador: https://huggingface.co/dendriteholdings/Ingot-genesis-Affine-9B-4GB
- Fork de llama.cpp de Dendrite: https://github.com/DendriteLabs/llama.cpp
- Commit de referencia: https://github.com/DendriteLabs/llama.cpp/commit/40e2018879d328e41cb0695ecaa862755172612c
