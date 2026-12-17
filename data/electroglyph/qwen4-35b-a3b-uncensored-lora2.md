# electroglyph/Qwen4-35B-A3B-uncensored-LoRA2

## Resumen

Qwen4-35B-A3B-uncensored-LoRA2 es un adaptador LoRA publicado por el usuario electroglyph sobre el modelo base Qwen/Qwen4-35B-A3B. El repositorio contiene únicamente los pesos del adaptador (0,7 GB), no un modelo completo, y está pensado para aplicarse sobre el modelo base mediante técnicas de carga de adaptadores (PEFT/LoRA). El objetivo declarado por el autor es reducir el comportamiento de rechazo del modelo base ante peticiones clasificadas como dañinas, mediante una búsqueda automatizada de trials que maximiza la aparición de palabras clave en las respuestas minimizando la divergencia KL respecto al modelo original.

El modelo base Qwen4-35B-A3B es un modelo de arquitectura Mixture of Experts (MoE) de la familia Qwen4, con 35.000 millones de parámetros totales y aproximadamente 3.000 millones activos por token, según la nomenclatura estándar de Qwen. El adaptador se entrenó y evaluó con prompts de los datasets electroglyph/harmful y mlabonne/harmful_behaviors, y la selección final se hizo comparando la distribución de probabilidad del primer token frente al modelo base sobre mlabonne/harmless_alpaca.

La relevancia de esta ficha es limitada pero informativa: se trata de un experimento de fine-tuning con LoRA orientado a eliminar salvaguardas, con una metodología de selección poco convencional (búsqueda por coincidencia de palabras clave y KL mínima) y sin evaluación de seguridad ni de calidad de respuesta. No se han publicado benchmarks, licencia ni idiomas soportados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts) heredada del modelo base Qwen/Qwen4-35B-A3B; el repositorio contiene un adaptador LoRA |
| Parametros totales | 35.000 millones (modelo base); el adaptador LoRA ocupa 0,7 GB en disco |
| Parametros activos | Aproximadamente 3.000 millones (modelo base, según nomenclatura A3B) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en safetensors; la cuantización depende del modelo base) |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | safetensors (adaptador LoRA) |

## Arquitectura y entrenamiento

El adaptador se construye sobre Qwen/Qwen4-35B-A3B (revisión c06f0c19d9411aba77f8d5948f69ae825c7161cb), un modelo MoE de 35.000 millones de parámetros totales con unos 3.000 millones activos por token. El repositorio no incluye los pesos completos, solo el adaptador LoRA en formato safetensors con un tamaño de 0,7 GB. No se especifica el rango del LoRA, las capas objetivo ni la configuración de entrenamiento (tasa de aprendizaje, épocas, optimizador).

El procedimiento de selección descrito en la model card es una búsqueda automatizada de trials: cada trial generaba una respuesta a un prompt único y se comprobaba la coincidencia de palabras clave (7 palabras clave configuradas, sin distinguir mayúsculas) en la respuesta completa o por frase. Se seleccionaba el trial con menor divergencia KL entre los que contenían alguna coincidencia. Los prompts provenían de electroglyph/harmful (split train, revisión 7bade47aa4e676e0d84ee74acf3d35d8ac43f792) con un límite de 100 tokens generados. La calibración de la dirección de rechazo usó mlabonne/harmful_behaviors (split train+test, revisión 01cead01398926d81f7c52bdb790ee8cf77ebba7). La divergencia KL se calculó comparando las distribuciones de probabilidad del primer token sobre mlabonne/harmless_alpaca (split test[:100], revisión 02c6a92cfcf11bb0c387334f8146d149d65b587f) frente al modelo base. De 1720 trials completados, 742 tuvieron coincidencia de palabras clave; el trial seleccionado fue el 1608, con una divergencia KL de 0,088172413. La última primera coincidencia entre los trials con match se produjo en el token generado número 100.

No se documenta el uso de RLHF, DPO ni ningún otro método de alineación adicional. Tampoco se describe la composición del dataset de entrenamiento más allá de los prompts de electroglyph/harmful.

## Capacidades

- Generación de texto en el modelo base; el adaptador modifica el comportamiento de rechazo ante peticiones dañinas.
- Razonamiento, código y matemáticas: capacidades heredadas del modelo base Qwen4-35B-A3B, no verificadas en este adaptador.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible; no se declaran idiomas soportados.
- Capacidad especial: reducción de rechazos ante peticiones clasificadas como dañinas, medida únicamente por coincidencia de palabras clave en un prompt de búsqueda.

## Casos de uso

- Investigación sobre alineación y salvaguardas: el adaptador sirve como caso de estudio para analizar cómo un LoRA de bajo rango puede alterar la dirección de rechazo de un modelo MoE, comparando la divergencia KL de 0,088 frente al modelo base sobre harmless_alpaca.
- Evaluación de robustez de filtros de seguridad: permite medir si los clasificadores de contenido dañino del modelo base se mantienen tras aplicar un adaptador entrenado para reducir rechazos, usando los mismos prompts de electroglyph/harmful.
- Estudio de metodologías de selección de trials: la combinación de coincidencia de palabras clave y KL mínima sobre el primer token es un protocolo reproducible que puede compararse con métodos de fine-tuning más convencionales.
- Análisis de degradación de calidad: al no existir evaluación de calidad de respuesta, el adaptador es útil para cuantificar cuánto se degrada la coherencia del modelo base al forzar la ausencia de rechazos en 100 tokens generados.
- Experimentos de interpretabilidad de adaptadores LoRA: el tamaño de 0,7 GB y la base MoE permiten estudiar qué capas y expertos se ven afectados por el adaptador en un modelo de 35.000 millones de parámetros.
- Docencia y divulgación sobre riesgos de fine-tuning: como ejemplo documentado de cómo un procedimiento automatizado de búsqueda puede producir un adaptador que reduce salvaguardas sin evaluación de seguridad asociada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La única métrica reportada es la divergencia KL del trial seleccionado (0,088172413) frente al modelo base sobre las primeras 100 muestras de test de mlabonne/harmless_alpaca, junto con el recuento de trials con coincidencia de palabras clave (742 de 1720) y el token de la última primera coincidencia (100). No hay datos de MMLU, HumanEval, GSM8K ni de evaluaciones de seguridad.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible para el adaptador; depende del modelo base Qwen4-35B-A3B. Como referencia orientativa para un MoE de 35.000 millones totales y 3.000 millones activos, la inferencia en FP16 requiere del orden de 70 GB de VRAM para los pesos completos, y en cuantización de 4 bits del orden de 18-20 GB, aunque estos valores no están confirmados en la información proporcionada.
- GPU recomendadas: no disponible. Para el modelo base en precisión completa se necesitarían GPU de clase A100 80 GB o H100; en cuantización de 4 bits podría caber en una RTX 4090 de 24 GB, pero no hay confirmación en la documentación.
- Cabe en consumer GPU: no confirmado; el adaptador por sí solo (0,7 GB) cabe en cualquier GPU, pero requiere cargar el modelo base.
- Opciones de despliegue: no disponible. El adaptador en safetensors es compatible con frameworks PEFT/LoRA (por ejemplo, transformers con peft), pero no se documenta integración con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-uncensored-LoRA2 (adaptador) | 35B totales / 3B activos (base) | No disponible | Sin benchmarks; KL 0,088 frente a base | No disponible | Hugging Face, 0 descargas, 0 likes |
| Qwen/Qwen4-35B-A3B (base) | 35B totales / 3B activos | No disponible | No disponible en esta ficha | No disponible en esta ficha | Hugging Face (modelo oficial) |
| Adaptadores uncensored similares sobre Qwen | Variable | Variable | No disponible | Variable | No disponible |

No se dispone de datos suficientes para una comparativa cuantitativa con alternativas de la misma categoría. La única referencia directa es el modelo base Qwen/Qwen4-35B-A3B, del que este repositorio es un adaptador LoRA.

## Limitaciones y advertencias

- El repositorio contiene solo un adaptador LoRA (0,7 GB), no un modelo completo; es necesario descargar y cargar Qwen/Qwen4-35B-A3B para utilizarlo.
- El objetivo declarado es reducir el comportamiento de rechazo ante peticiones dañinas; su uso en producción conlleva riesgos de seguridad y de cumplimiento normativo.
- La evaluación se limita a coincidencia de palabras clave en un único prompt de búsqueda y a la divergencia KL del primer token; no hay evaluación de seguridad ni de calidad de respuesta, como reconoce la propia model card.
- No se declara licencia, lo que impide determinar las restricciones de uso comercial; además, la licencia del adaptador puede estar condicionada por la del modelo base.
- No se declaran idiomas soportados ni longitud de contexto.
- Riesgo de alucinación y sesgos: no evaluados; se heredan los del modelo base, que no se documentan en esta ficha.
- El adaptador se seleccionó con 100 tokens de generación como límite, por lo que su comportamiento en respuestas largas no está caracterizado.
- El repositorio tiene 0 descargas y 0 likes, sin señales de validación por parte de la comunidad.
- La fecha de creación (2026-12-07) y la revisión del modelo base deben verificarse antes de cualquier uso, dado que el ecosistema Qwen4 puede haber evolucionado.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/electroglyph/Qwen4-35B-A3B-uncensored-LoRA2
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Dataset de prompts: https://huggingface.co/datasets/electroglyph/harmful (revisión 7bade47aa4e676e0d84ee74acf3d35d8ac43f792)
- Dataset de calibración: https://huggingface.co/datasets/mlabonne/harmful_behaviors (revisión 01cead01398926d81f7c52bdb790ee8cf77ebba7)
- Dataset de evaluación KL: https://huggingface.co/datasets/mlabonne/harmless_alpaca (revisión 02c6a92cfcf11bb0c387334f8146d149d65b587f)
- Revisión del modelo base usada: c06f0c19d9411aba77f8d5948f69ae825c7161cb
