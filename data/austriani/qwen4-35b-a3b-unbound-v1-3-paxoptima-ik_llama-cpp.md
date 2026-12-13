# Austriani/Qwen4-35B-A3B-Unbound-v1.3-PaxOptima-ik_llama.cpp

## Resumen

El modelo identificado como `Austriani/Qwen4-35B-A3B-Unbound-v1.3-PaxOptima-ik_llama.cpp` es un artefacto publicado en Hugging Face por el usuario Austriani. Por la nomenclatura del identificador, se trata de un modelo derivado de la familia Qwen4 con una configuración de mezcla de expertos (MoE) de aproximadamente 35 mil millones de parámetros totales y unos 3 mil millones de parámetros activos por token (el sufijo "A3B" es la convención habitual para indicar parámetros activos). El sufijo "Unbound-v1.3-PaxOptima" sugiere una variante afinada o fusionada por el autor, y "ik_llama.cpp" indica que los pesos están empaquetados para su uso con la implementación `ik_llama.cpp`, un fork de llama.cpp orientado a la inferencia eficiente de modelos MoE.

La relevancia de esta ficha es limitada en el estado actual de la información: la model card publicada no contiene más que la declaración de licencia, sin descripción técnica, datos de entrenamiento, benchmarks ni instrucciones de uso. La fecha de creación y actualización indicada (2026-12-12) es posterior a la fecha actual, lo que apunta a un artefacto con metadatos inconsistentes o a un repositorio de prueba. El modelo registra cero descargas y un único "like", lo que refuerza la idea de que no ha sido validado por la comunidad.

Por tanto, esta ficha se construye a partir de la información disponible en el identificador y los metadatos de Hugging Face, y marca explícitamente como "no disponible" todo aquello que la model card no documenta. No se deben asumir capacidades, contextos ni rendimientos que no estén verificados.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE (mezcla de expertos) tipo transformer, inferida del sufijo "A3B"; no confirmada en la model card |
| Parámetros totales | ~35B (inferido del identificador "35B"); no confirmado |
| Parámetros activos | ~3B (inferido del sufijo "A3B"); no confirmado |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (formato de pesos orientado a `ik_llama.cpp`, típicamente GGUF) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible; el sufijo "ik_llama.cpp" sugiere GGUF u otro formato compatible con llama.cpp |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura concreta, los datos de entrenamiento, el número de tokens procesados, la composición del dataset ni si se aplicaron técnicas de alineación como RLHF o DPO. La model card publicada no incluye ninguna sección técnica: únicamente declara la licencia Apache 2.0.

El identificador permite inferir de forma tentativa que se trata de un modelo de arquitectura MoE con unos 35B parámetros totales y unos 3B activos, derivado de la familia Qwen4 y empaquetado para `ik_llama.cpp`. Cualquier afirmación adicional sobre innovaciones técnicas (atención lineal, decodificación especulativa, etc.) sería especulativa y no debe considerarse válida sin documentación del autor.

## Capacidades

- No se han documentado capacidades en la model card.
- Por la familia de origen inferida (Qwen4), cabría esperar generación de texto, razonamiento y código, pero no está confirmado.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible.
- Capacidades especiales (modo thinking, visión, audio): no disponible.

## Casos de uso

No es posible recomendar casos de uso concretos con garantías, dado que la model card no documenta el comportamiento del modelo. Los siguientes escenarios son hipótesis razonables a partir del identificador, y deberían validarse empíricamente antes de cualquier uso en producción:

- Inferencia local en hardware de consumo: un MoE de ~35B con ~3B activos podría ejecutarse en GPU de gama alta con cuantización agresiva mediante `ik_llama.cpp`, aunque el requisito real de VRAM no está documentado.
- Experimentación con llama.cpp / ik_llama.cpp: el empaquetado sugiere que el autor lo preparó para esta implementación, por lo que serviría para probar el fork en cargas MoE.
- Evaluación comparativa de variantes afinadas: al ser una variante "Unbound/PaxOptima", podría usarse para comparar frente al modelo base Qwen4, siempre que se disponga de ambos.
- Prototipado de asistentes conversacionales: solo si se valida previamente la calidad y el contexto real del modelo.
- Fine-tuning posterior: la licencia Apache 2.0 permite modificaciones y uso comercial, pero la falta de documentación técnica dificulta planificar el entrenamiento.
- Investigación sobre robustez de artefactos publicados: el caso es útil como ejemplo de repositorio con metadatos incompletos y fecha inconsistente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. Como referencia orientativa, un MoE de ~35B totales en cuantización de 4 bits requeriría del orden de 18-22 GB solo para pesos, más overhead de contexto y KV cache, pero esta cifra no está confirmada por el autor.
- GPU recomendadas: no disponible.
- ¿Cabe en GPU de consumo? Probablemente en tarjetas con 24 GB o más (RTX 3090/4090) con cuantización baja, pero no verificado.
- Opciones de despliegue: `ik_llama.cpp` (según el identificador); compatibilidad con vLLM, TGI u Ollama no confirmada.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Austriani/Qwen4-35B-A3B-Unbound-v1.3-PaxOptima-ik_llama.cpp | ~35B totales / ~3B activos (inferido) | no disponible | Apache 2.0 | Hugging Face, 0 descargas |
| Qwen4-35B-A3B (modelo base inferido) | ~35B / ~3B | no disponible | no disponible | no verificado |
| Otras variantes MoE de ~30-40B de la familia Qwen | ~30-40B | variable | variable | disponibles en Hugging Face |

La comparación es meramente estructural: no hay datos de rendimiento del modelo evaluado ni del base en la información proporcionada, por lo que no se puede establecer una comparación cualitativa.

## Limitaciones y advertencias

- La model card no documenta sesgos, datos de entrenamiento ni evaluación de riesgos; no se puede evaluar el sesgo del modelo.
- Riesgo de alucinación desconocido y no cuantificado.
- Longitud de contexto e idiomas soportados no disponibles: no se debe asumir un contexto largo ni cobertura multilingüe.
- La fecha de creación (2026-12-12) es posterior a la actual, lo que indica metadatos inconsistentes; conviene tratar el artefacto con cautela.
- Cero descargas y un único "like": sin validación comunitaria.
- Licencia Apache 2.0 permite uso comercial, pero la ausencia de documentación técnica impide garantizar el cumplimiento de requisitos de producción (trazabilidad, evaluación, seguridad).
- No se debe desplegar en producción sin una evaluación propia previa.

## Enlaces

- Hugging Face: https://huggingface.co/Austriani/Qwen4-35B-A3B-Unbound-v1.3-PaxOptima-ik_llama.cpp
- Repositorio `ik_llama.cpp`: no disponible en la información proporcionada
- Paper o blog del autor: no disponible
- Demo: no disponible
