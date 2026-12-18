# dendriteholdings/Ingot-XII-Affine-9B

## Resumen

Ingot-XII-Affine-9B es un modelo de lenguaje de 8.953.803.264 parámetros (aproximadamente 9B) publicado por dendriteholdings como espejo público de una submission ganadora en Ingot, un subnet de Bittensor en el que los mineros cuantizan un modelo profesor fijo y el validador corona la copia que se mantiene más cercana a él. El modelo deriva de `dendriteholdings/Affine-9B-head` mediante cuantización y se distribuye en formato GGUF con la librería llama.cpp.

Su relevancia es acotada pero específica: no es un modelo entrenado desde cero, sino el resultado de un proceso competitivo de cuantización evaluado con una métrica objetiva de divergencia respecto al profesor en BF16. La submission ganadora obtuvo una KL(teacher ‖ model) de 0,00935 frente a 0,00967 del modelo que destronó, lo que da una referencia cuantitativa de fidelidad. El repositorio ocupa 6,0 GB y fue creado el 18 de diciembre de 2026.

No hay información pública sobre licencia, idiomas soportados, datos de entrenamiento ni benchmarks estándar; la model card se limita a documentar el origen competitivo, la métrica de fidelidad y las instrucciones de ejecución con un fork específico de llama.cpp.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (derivado de `dendriteholdings/Affine-9B-head`; layout y tokenizer de `Ingot-genesis-Affine-9B-6GB`) |
| Parametros totales | 8.953.803.264 (~9B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (cuantizacion del modelo base `Affine-9B-head`; nivel exacto no disponible) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (`Ingot-XII-Affine-9B.gguf`) |

## Arquitectura y entrenamiento

No se dispone de detalles de arquitectura en la información proporcionada. El modelo es una cuantización de `dendriteholdings/Affine-9B-head` (relación `base_model_relation: quantized`) y reutiliza el layout y el tokenizer de `dendriteholdings/Ingot-genesis-Affine-9B-6GB`. Los pesos son exactamente los subidos por el minero con hotkey `5DXvoHzny1Y2hdBa7HibxVZBsCZWncU1MBdhuaupVXeUV2vt` (uid 182), correspondiente a la submission `3ad5c2ce-ea3d-47be-9984-51c8fbd2c808`.

El proceso de entrenamiento no es un entrenamiento convencional: se trata de un ejercicio de cuantización competitiva en el subnet Ingot de Bittensor, donde el validador compara la distribución de probabilidad del siguiente token del modelo cuantizado contra la del profesor en BF16 sobre los tokens de respuesta de cada dominio, ponderando los dominios por su peso en las muestras. La métrica reportada es KL(teacher ‖ model), donde valores más bajos indican mayor fidelidad. No se documentan datos de entrenamiento, número de tokens, ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto conversacional (pipeline `text-generation`, tag `conversational`).
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- Ejecución mediante llama.cpp con el fork de Dendrite (no con llama.cpp estándar).
- Fidelidad medida frente a un profesor BF16 en distribución de siguiente token (KL de 0,00935 en la evaluación ganadora).
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión, audio ni multilingüismo.

## Casos de uso

- Evaluación de técnicas de cuantización: el modelo sirve como referencia reproducible de una submission ganadora en un subnet de Bittensor, útil para investigadores que estudian fidelidad de cuantización medida con KL frente a un profesor en BF16.
- Investigación sobre incentivos en subnets de Bittensor: permite analizar cómo se comporta un modelo coronado por el validador y qué margen de KL separa a la submission ganadora de la anterior (0,00935 frente a 0,00967).
- Despliegue local en entornos con llama.cpp: el GGUF de 6,0 GB puede servirse con `llama-server` del fork de Dendrite usando `-ngl 99 -fa on --jinja`, adecuado para pruebas de inferencia en GPU con suficiente VRAM.
- Reproducción de evaluaciones: al fijarse el commit `40e2018` del fork de llama.cpp, es posible reproducir la evaluación con la que el modelo fue puntuado.
- Baseline en experimentos de cuantización: otros mineros o investigadores pueden comparar sus propias cuantizaciones contra este modelo usando la misma métrica KL.
- Estudio de tokenizers y layouts GGUF personalizados: el modelo emplea el layout y tokenizer de `Ingot-genesis-Affine-9B-6GB`, lo que lo convierte en un caso práctico para probar compatibilidad de herramientas con GGUF no estándar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El único dato cuantitativo de rendimiento es la métrica de fidelidad frente al profesor:

| Metrica | Este modelo | Modelo destronado |
|---|---|---|
| KL(teacher ‖ model) en la eval ganadora | 0,00935 | 0,00967 |

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 6,0 GB en GGUF, por lo que la inferencia completa requiere aproximadamente 6-7 GB de VRAM más overhead de contexto y KV cache.
- GPU recomendadas: no se especifican; el ejemplo de la model card usa `-ngl 99` (todas las capas en GPU) con `-fa on`, lo que sugiere GPU con al menos ~8 GB de VRAM para carga completa.
- Cabe en GPU de consumo: previsiblemente sí en tarjetas con 8 GB o más (por ejemplo, RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070/4080/4090), aunque no se confirma en la información disponible.
- Opciones de despliegue: llama.cpp en el fork de Dendrite (commit `40e2018`), con `llama-server -m Ingot-XII-Affine-9B.gguf -ngl 99 -fa on --jinja`. llama.cpp estándar no ejecuta este modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ingot-XII-Affine-9B | ~9B (8.953.803.264) | no disponible | KL 0,00935 frente al profesor | no disponible | GGUF en Hugging Face, requiere fork de llama.cpp |
| Ingot-genesis-Affine-9B-6GB | no disponible | no disponible | no disponible | no disponible | GGUF en Hugging Face (referencia de layout/tokenizer) |
| Affine-9B-head | no disponible | no disponible | no disponible | no disponible | Modelo base en Hugging Face |

No se dispone de datos suficientes para comparar con alternativas de propósito general de la misma categoría (por ejemplo, modelos de ~9B en GGUF), ya que no hay benchmarks estándar publicados para este modelo.

## Limitaciones y advertencias

- Licencia no disponible: no se puede asumir uso comercial sin consultar al autor.
- Idiomas soportados no disponibles.
- Longitud de contexto no disponible.
- No funciona con llama.cpp estándar: requiere el fork de Dendrite en el commit `40e2018`; otras versiones o herramientas (vLLM, Ollama, TGI) no están confirmadas.
- Es una cuantización de un modelo base, no un modelo entrenado desde cero; su calidad está acotada por la del profesor y por la fidelidad de la cuantización.
- La métrica reportada (KL 0,00935) corresponde a una evaluación específica del subnet; no equivale a rendimiento en tareas downstream.
- Riesgo de alucinación y sesgos: no evaluados ni documentados en la información disponible.
- El modelo proviene de una submission de minero; la autoría técnica corresponde al minero, no a un equipo de investigación con documentación exhaustiva.

## Enlaces

- Hugging Face: https://huggingface.co/dendriteholdings/Ingot-XII-Affine-9B
- Modelo base: https://huggingface.co/dendriteholdings/Affine-9B-head
- Referencia de layout y tokenizer: https://huggingface.co/dendriteholdings/Ingot-genesis-Affine-9B-6GB
- Fork de llama.cpp: https://github.com/DendriteLabs/llama.cpp
- Commit de evaluación: https://github.com/DendriteLabs/llama.cpp/commit/40e2018879d328e41cb0695ecaa862755172612c
