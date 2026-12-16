# dendriteholdings/Ingot-XI-35B

## Resumen

Ingot-XI-35B es un modelo de lenguaje cuantizado en formato GGUF, derivado del modelo base Qwen/Qwen4-35B-A3B, que se distribuye como espejo público de una submission ganadora en Ingot, un subnet de Bittensor donde los mineros compiten por cuantizar un modelo profesor fijo y el validador corona la copia que permanece más cercana a él. El modelo fue enviado por el minero con hotkey `5HFgyY4KJDi1ru1fxZ5Sj3ucv9XC9oApysBtVqRGy29W2Fr8` (uid 123) y coronado a partir de la submission `c02803ad-b23b-4af9-90f1-5785c17a5057`.

Los pesos son el upload del minero, byte a byte, y el crédito corresponde al minero. El modelo está pensado para ejecutarse con un fork específico de llama.cpp (DendriteLabs) en un commit concreto, ya que el llama.cpp estándar no lo ejecuta. Su relevancia radica en que documenta un caso real de cuantización competitiva verificada mediante divergencia KL frente al profesor en BF16, con un KL de 0,08382 en su evaluación ganadora frente a 0,09531 del rey al que superó.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo base Qwen/Qwen4-35B-A3B, presumiblemente transformer MoE; no confirmado en la informacion) |
| Parametros totales | 55.518.065.792 (metadatos del Hub) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF (cuantizacion concreta no especificada; el archivo se llama `Ingot-XI-35B.gguf`) |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | GGUF (layout y tokenizer de `dendriteholdings/Ingot-genesis-35B-Q2`) |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna del modelo en la informacion proporcionada. El modelo base declarado es Qwen/Qwen4-35B-A3B, con relacion `quantized`, lo que indica que Ingot-XI-35B es una cuantizacion de ese modelo base. Los metadatos del Hub reportan 55.518.065.792 parametros de pesos completos, aunque no se especifica cuantos estan activos por token ni la naturaleza exacta de la arquitectura (transformer denso, MoE u otra).

El proceso de entrenamiento no es un entrenamiento clasico: se trata de una cuantizacion competitiva en el subnet Ingot de Bittensor, donde los mineros cuantizan un modelo profesor fijo y el validador selecciona la copia mas cercana al profesor. La metrica de fidelidad es la divergencia KL por token de respuesta frente al profesor en BF16, ponderada por la cuota de cada dominio en las muestras. En su evaluacion ganadora, este modelo obtuvo un KL de 0,08382, frente a 0,09531 del rey anterior. No se reportan datos de RLHF, DPO ni composicion del dataset de entrenamiento.

## Capacidades

- Generacion de texto conversacional (pipeline `text-generation`, tag `conversational`).
- Compatibilidad con endpoints (`endpoints_compatible` en los tags del Hub).
- Soporte de entrada de imagenes mediante un tower de vision externo: se puede anadir el proyector `Ingot-genesis-35B-Q2-mmproj-Q8_0.gguf` o `Ingot-genesis-35B-Q2-mmproj-BF16.gguf` del modelo genesis. La model card advierte que ese proyector se hizo para genesis y no para los pesos de este modelo, y que la calidad de imagen no esta probada.
- Decodificacion especulativa mediante `--spec-type ngram-mod` en el fork de llama.cpp de DendriteLabs.
- No se documentan capacidades de tool calling, function calling, razonamiento multi-paso, modo thinking, audio ni otras capacidades especiales en la informacion disponible.

## Casos de uso

- Evaluacion de tecnicas de cuantizacion: el modelo sirve como referencia publica de una cuantizacion ganadora en Ingot, permitiendo comparar la fidelidad KL frente al profesor con otras tecnicas de cuantizacion.
- Investigacion sobre subnets de Bittensor: util para estudiar como se seleccionan y coronan submissions en Ingot y que metricas de fidelidad se emplean.
- Inferencia local en GPU de consumo: al ser un GGUF ejecutable con llama.cpp (fork de DendriteLabs), puede desplegarse en equipos con GPU consumer para experimentar con el modelo.
- Generacion de texto conversacional en entornos de pruebas: el pipeline declarado es text-generation con tag conversational, adecuado para prototipos de chat.
- Experimentos multimodales con proyector externo: anadiendo el mmproj de genesis se puede probar entrada de imagenes, aunque la calidad no esta garantizada.
- Reproduccion de resultados de la evaluacion: el commit `40e2018` del fork de DendriteLabs y los parametros de ejecucion documentados permiten reproducir la inferencia con la que Ingot puntuo el modelo.
- Benchmarking de decodificacion especulativa: el uso de `--spec-type ngram-mod` permite medir el impacto de la decodificacion especulativa n-grama en throughput y latencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato de rendimiento reportado es la divergencia KL frente al profesor en BF16:

| Metrica | Valor |
|---|---|
| KL (este modelo, en su evaluacion ganadora) | 0,08382 |
| KL (el rey al que supero, misma evaluacion) | 0,09531 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el tamano del repo es de 20,0 GB, lo que da una referencia del espacio en disco necesario para los pesos GGUF.
- GPU recomendadas: no disponibles en la informacion; la model card muestra un ejemplo de compilacion con `-DGGML_CUDA=ON` y ejecucion con `-ngl 99`, lo que implica descargar todas las capas en GPU.
- Cabe en GPU consumer: no confirmado; con 20,0 GB de pesos, encajaria en GPUs con al menos 24 GB de VRAM si el archivo cabe completo, pero no se aportan datos de consumo real.
- Opciones de despliegue: llama.cpp en el fork de DendriteLabs (commit `40e2018879d328e41cb0695ecaa862755172612c`), con `llama-server -m Ingot-XI-35B.gguf -ngl 99 -fa on --jinja --spec-type ngram-mod`. El llama.cpp estandar no lo ejecuta.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ingot-XI-35B | 55.518.065.792 | No disponible | KL 0,08382 frente al profesor | No disponible | GGUF en Hugging Face, requiere fork de llama.cpp |
| Qwen/Qwen4-35B-A3B (modelo base) | No disponible | No disponible | No disponible | No disponible | No disponible en la informacion |
| dendriteholdings/Ingot-genesis-35B-Q2 | No disponible | No disponible | No disponible | No disponible | GGUF en Hugging Face; su layout y tokenizer son los que usa Ingot-XI-35B |

No se dispone de datos suficientes para una comparativa cuantitativa con alternativas de la misma categoria.

## Limitaciones y advertencias

- Requiere un fork especifico de llama.cpp (DendriteLabs, commit `40e2018`); el llama.cpp estandar no ejecuta el modelo.
- La licencia no esta disponible, por lo que el uso comercial no puede verificarse.
- Los idiomas soportados no estan documentados.
- La longitud de contexto no esta documentada.
- La calidad multimodal con el proyector de genesis no esta probada; la model card indica que el proyector se hizo para genesis y no para estos pesos.
- El modelo es una cuantizacion competitiva, no un modelo entrenado desde cero; su comportamiento depende del profesor y de la tecnica de cuantizacion del minero.
- No se reportan datos de sesgos, riesgo de alucinacion ni evaluaciones de seguridad.
- Los pesos son el upload del minero byte a byte; el credito corresponde al minero, no al autor del repo.
- No se documentan capacidades de tool calling ni de agentes, por lo que no deben asumirse en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/dendriteholdings/Ingot-XI-35B
- Modelo genesis (layout y tokenizer de referencia): https://huggingface.co/dendriteholdings/Ingot-genesis-35B-Q2
- Proyector multimodal Q8_0: https://huggingface.co/dendriteholdings/Ingot-genesis-35B-Q2/blob/a07ee8476d10a82f390a2714537cb53fa9f01c37/Ingot-genesis-35B-Q2-mmproj-Q8_0.gguf
- Proyector multimodal BF16: https://huggingface.co/dendriteholdings/Ingot-genesis-35B-Q2/blob/a07ee8476d10a82f390a2714537cb53fa9f01c37/Ingot-genesis-35B-Q2-mmproj-BF16.gguf
- Fork de llama.cpp de DendriteLabs: https://github.com/DendriteLabs/llama.cpp
- Commit de evaluacion: https://github.com/DendriteLabs/llama.cpp/commit/40e2018879d328e41cb0695ecaa862755172612c
