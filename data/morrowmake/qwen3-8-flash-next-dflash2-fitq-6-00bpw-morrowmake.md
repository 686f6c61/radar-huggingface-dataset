# Morrowmake/Qwen3.8-Flash-Next-DFlash2-FITQ-6.00bpw-Morrowmake

## Resumen

Qwen3.8-Flash-Next-DFlash2-FITQ-6.00bpw-Morrowmake es una cuantización en formato FITQ a 6,00 bits por peso (611,7 MB) del modelo drafter `incoai/Qwen3.8-Flash-Next-DFlash2`, publicada por el usuario Morrowmake. No se trata de un modelo de lenguaje autónomo: es un componente de decodificación especulativa que se carga junto a un checkpoint objetivo de Qwen3.8-Flash-Next dentro del motor TensorFold y que verifica cada bloque propuesto contra el modelo grande, de modo que las salidas finales se preservan bit a bit.

Su relevancia es práctica: permite acelerar la generación de un modelo Qwen3.8-Flash-Next cuantizado a 3,90 bpw sin alterar la distribución de salida, con una tasa de aceptación medida del 78,17 % (mediana sobre 279 flujos) y un throughput que escala de 240 a 755 tok/s en prosa y de 445 a 1.525 tok/s en salidas estructuradas sobre 2× CMP 170HX.

La ficha describe, por tanto, un artefacto de inferencia especializado (drafter cuantizado) y no un modelo base con entrenamiento propio; los datos de arquitectura, dataset y benchmarks del modelo subyacente no están disponibles en la información proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Drafter de decodificación especulativa (DFlash2) sobre Qwen3.8-Flash-Next; capas lineales empaquetadas en formato FITQ |
| Parametros totales | no disponible (pesos empaquetados a 6,00 bpw, 611.739.712 bytes) |
| Parametros activos | no aplica (no es MoE según la información disponible) |
| Longitud de contexto | 256K (contexto de prueba declarado: 256K × 16) |
| Tipos de cuantizacion | FITQ 6,00 bpw (capas lineales empaquetadas); normas 1D y sesgos en precisión exacta; cabeza de vocabulario completa de 248K en el formato empaquetado |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.fitq` (fichero único, 611.739.712 bytes; SHA-256 `d99e81612b4a834f7f9917d9422ef56e6f072104109a881e69ab5cf894f73b1b`) |

## Arquitectura y entrenamiento

El artefacto es un drafter de decodificación especulativa pensado para el motor TensorFold. Se carga mediante el flag `--drafter` junto a un checkpoint objetivo de Qwen3.8-Flash-Next y propone bloques de tokens que el modelo objetivo verifica; según la model card, las respuestas greedy resultaron idénticas bit a bit en 16 de 16 casos con `--tp 2`. El emparejamiento con el objetivo es automático mediante `model_type` y `config_sha256`, lo que evita desajustes de configuración entre drafter y target.

El formato FITQ empaqueta las capas lineales a 6,00 bpw, mantiene normas 1D y sesgos en precisión exacta y conserva la cabeza de vocabulario completa de 248K tokens. No se dispone de información sobre el dataset de entrenamiento del drafter, el número de tokens, la composición de datos ni si hubo etapas de RLHF o DPO; la model card solo documenta el proceso de cuantización y las métricas de decodificación.

## Capacidades

- Aceleración de decodificación especulativa: propone bloques de tokens para un target Qwen3.8-Flash-Next y mantiene las salidas del target verificadas bit a bit.
- Integración con TensorFold: carga como drafter mediante `--drafter` y emparejamiento automático por `model_type` y `config_sha256`.
- Soporte de contexto largo: validado con 256K × 16 en las pruebas de throughput.
- Compatibilidad con tensor parallelism: verificado con `--tp 2`.
- Cabeza de vocabulario completa de 248K tokens en el fichero cuantizado.
- No es un modelo generativo autónomo: no debe usarse sin un checkpoint objetivo compatible.
- Capacidades multilingües, tool calling, agentes, visión o modo thinking del modelo subyacente: no disponibles en la información proporcionada.

## Casos de uso

- Servicio de inferencia de Qwen3.8-Flash-Next a bajo coste: desplegar el target a 3,90 bpw junto a este drafter de 611,7 MB para elevar el throughput sin cambiar las respuestas verificadas, adecuado cuando el cuello de botella es la latencia de decodificación.
- Generación de código en producción: el escenario de código alcanza 346 → 869 tok/s en las pruebas, por lo que encaja en asistentes de autocompletado o generación de parches donde importa el tiempo hasta el primer token útil.
- Salidas estructuradas (JSON, SQL, formularios): con 445 → 1.525 tok/s medidos, es el caso de mayor ganancia y resulta apropiado para pipelines de extracción de datos y validación automática.
- Despliegue en hardware de gama alta limitada: el par target + drafter cabe en 2× CMP 170HX a 180 W con `--tp 2`, lo que permite servir contexto de 256K sin GPUs de última generación.
- Redacción y resumen de documentos largos: el contexto de 256K validado permite procesar contratos o informes extensos manteniendo el throughput en prosa (240 → 755 tok/s).
- Evaluación y benchmarking de decodificación especulativa: sirve como referencia reproducible para medir tasas de aceptación y verificar la preservación bit a bit de salidas frente al target.

## Benchmarks y rendimiento

| Target y hardware | Contexto | Prosa (1u → 16u) | Código (1u → 16u) | Estructurado (1u → 16u) |
|---|---:|---:|---:|---:|
| 3,90 bpw en 2× CMP 170HX (180 W, `--tp 2 --vision`) | 256K × 16 | 240 → 755 tok/s | 346 → 869 tok/s | 445 → 1.525 tok/s |

Mediana de tres ejecuciones con DFlash2 activado y una tasa de aceptación mediana del 78,17 % sobre 279 de 279 flujos. Verificación de preservación: 16 de 16 respuestas greedy idénticas bit a bit con `--tp 2`.

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM del drafter: 611,7 MB en formato FITQ 6,00 bpw; se suma a la del checkpoint objetivo.
- Configuración validada: 2× CMP 170HX a 180 W con `--tp 2 --vision`, target a 3,90 bpw y contexto de 256K.
- GPUs recomendadas: no hay datos para A100, H100 o RTX 4090; la única configuración documentada es la de 2× CMP 170HX.
- GPU de consumo: no confirmado; el drafter por sí solo ocupa menos de 1 GB, pero el requisito real lo marca el target.
- Opciones de despliegue: motor TensorFold (repositorio `Morrowmake/Qwen3.8-Flash-Next-2x170HX-TensorFold`, arranque con `./start.sh`). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Throughput: 240–1.525 tok/s según tipo de salida y longitud generada, en la configuración indicada.

## Comparativa con modelos similares

| Modelo | Tipo | Tamano | Contexto | Throughput medido | Licencia | Disponibilidad |
|---|---|---|---:|---|---|---|
| Este drafter (FITQ 6,00 bpw) | Drafter cuantizado | 611,7 MB | 256K (validado) | 240–1.525 tok/s | Apache 2.0 | Hugging Face, 106 descargas |
| Qwen3.8-Flash-Next-FITQ-3.90bpw-Morrowmake | Target cuantizado | no disponible | 256K (validado) | no disponible en solitario | Apache 2.0 | Hugging Face |
| incoai/Qwen3.8-Flash-Next-DFlash2 | Drafter original | no disponible | no disponible | no disponible | Apache 2.0 | Hugging Face |

No se dispone de datos de otros drafters o modelos comparables de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo autónomo: requiere un checkpoint objetivo compatible de Qwen3.8-Flash-Next; cargarlo solo no produce generación válida.
- Compatibilidad limitada: solo se declaran como objetivos válidos `Qwen3.8-Flash-Next-FITQ-3.90bpw-Morrowmake` y futuras cuantizaciones FITQ del mismo modelo.
- Dependencia de motor: funciona exclusivamente con TensorFold; no hay soporte documentado para otros runners.
- Rendimiento medido en un único hardware (2× CMP 170HX); el throughput en otras GPUs no está disponible y no debe extrapolarse.
- Tasa de aceptación del 78,17 %: el 21,83 % restante de propuestas se descarta, con el coste de verificación asociado.
- Idiomas soportados no declarados; las capacidades multilingües dependen del target, no de este artefacto.
- Sesgos y riesgo de alucinación: no evaluados en la información disponible; heredados del modelo objetivo.
- Licencia Apache 2.0 permite uso comercial, pero obliga a conservar `LICENSE` y `NOTICE` incluidos en el repositorio.
- Repositorio con 0 likes y 106 descargas: ecosistema de validación reducido, sin informes independientes de terceros.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Morrowmake/Qwen3.8-Flash-Next-DFlash2-FITQ-6.00bpw-Morrowmake
- Modelo base (drafter original): https://huggingface.co/incoai/Qwen3.8-Flash-Next-DFlash2
- Target compatible: https://huggingface.co/Morrowmake/Qwen3.8-Flash-Next-FITQ-3.90bpw-Morrowmake
- Receta de servicio: https://github.com/Morrowmake/Qwen3.8-Flash-Next-2x170HX-TensorFold
- Formato FITQ: https://github.com/Morrowmake/fitq
- Motor TensorFold: https://github.com/ashhart/TensorFold
