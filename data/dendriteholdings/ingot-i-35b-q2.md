# dendriteholdings/Ingot-I-35B-Q2

## Resumen

Ingot-I-35B-Q2 es una cuantización GGUF de 2 bits del modelo base Qwen/Qwen4-35B-A3B, un transformer de tipo mixture-of-experts (MoE) con 55.518.065.792 parámetros totales. El modelo ha sido producido por el usuario de Hugging Face `dendriteholdings` como espejo público de una submission ganadora en Ingot, una subred de Bittensor en la que los mineros compiten por cuantizar un modelo profesor fijo y el validador premia la copia que se mantiene más próxima a él en términos de divergencia KL.

El interés de esta ficha reside en su naturaleza experimental: no es un modelo entrenado desde cero ni un fine-tuning, sino una compresión agresiva a 2 bits de un modelo MoE de gran tamaño, evaluada por su fidelidad distribucional frente al profesor BF16. El autor reporta un KL de 0,31808 en su evaluación ganadora, frente a 0,43207 del modelo que destronó, lo que da una medida cuantitativa de la degradación introducida por la cuantización.

La relevancia práctica es limitada pero específica: permite ejecutar un modelo de 55.500 millones de parámetros en un espacio de almacenamiento de 18 GB y, presumiblemente, en hardware de consumo, a costa de requerir un fork no estándar de llama.cpp (el fork de Dendrite sobre el llama.cpp de PrismML) en un commit concreto. No es un modelo para producción generalista sin validación previa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer mixture-of-experts (MoE), derivada de Qwen/Qwen4-35B-A3B |
| Parametros totales | 55.518.065.792 |
| Parametros activos | no disponible (el nombre del modelo base sugiere ~3B activos, dato no confirmado en la informacion proporcionada) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2 (GGUF, etiqueta PQ2 en el nombre del archivo); requiere rotacion Hadamard y layout propietario |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (`Ingot-I-35B-PQ2_0.gguf`), 18,0 GB de repositorio |

## Arquitectura y entrenamiento

El modelo es una cuantización, no un entrenamiento. Los pesos son "la subida del minero, byte a byte", según la model card, lo que significa que no ha habido ajuste fino, RLHF ni DPO por parte del publicador. La arquitectura subyacente corresponde al modelo base Qwen/Qwen4-35B-A3B, descrito en los tags como MoE, con 55.518.065.792 parámetros totales según los safetensors del repositorio. No se dispone de información sobre el número de tokens de entrenamiento del modelo original, la composición del dataset ni las técnicas de alineación aplicadas en origen.

La innovación técnica destacable es el esquema de cuantización: el archivo GGUF emplea el layout, tokenizer y rotación Hadamard de `dendriteholdings/Ingot-genesis-35B-Q2`, con pesos propios del minero. Esta rotación Hadamard es un paso de preprocesado que facilita la cuantización de baja precisión distribuyendo la energía de los pesos. El resultado es un artefacto que llama.cpp estándar no puede ejecutar: se necesita el fork de Dendrite sobre el llama.cpp de PrismML, fijado en el commit `61c84bc9aed0f84a59abdedf13bc964fef36b22b`. La evaluación de fidelidad se realiza token a token contra el profesor BF16 mediante KL de las distribuciones de siguiente token, ponderada por dominio.

## Capacidades

- Generación de texto conversacional, según el tag `conversational` y el pipeline `text-generation`.
- Razonamiento y generación de código: capacidades heredadas del modelo base Qwen4-35B-A3B, no verificadas de forma independiente en la información disponible.
- Soporte de tool calling y function calling: presumible del modelo base, no confirmado en la model card.
- Capacidades de agente y razonamiento multi-paso: presumibles del modelo base, no confirmadas.
- Capacidades multilingües: no disponibles (los idiomas no se declaran en la ficha de Hugging Face).
- Entrada de imágenes: opcional, añadiendo el tower de visión de `Ingot-genesis-35B-Q2` como proyector (`Ingot-genesis-35B-Q2-mmproj-Q8_0.gguf` o `Ingot-genesis-35B-Q2-mmproj-BF16.gguf`). El autor advierte que el proyector se creó para genesis, no para estos pesos, y que la calidad de imagen no está probada.
- Decodificación especulativa: el comando de ejecución recomendado usa `--spec-type ngram-mod`.

## Casos de uso

- Investigación sobre cuantización extrema: el modelo sirve como caso de estudio reproducible de cuantización a 2 bits de un MoE de 55.500 millones de parámetros, con métrica de fidelidad KL publicada, para comparar esquemas de compresión en papers o experimentos internos.
- Evaluación de subredes Bittensor: permite a validadores y mineros de Ingot inspeccionar el artefacto ganador y contrastar el método de puntuación por KL contra el profesor BF16.
- Despliegue en hardware con VRAM muy limitada: con 18 GB de pesos, es candidato a ejecutarse en GPUs de consumo de gama alta (por ejemplo, 24 GB) mediante el fork de llama.cpp, para tareas de generación de texto sin requisitos estrictos de calidad.
- Pruebas de compatibilidad de toolchains: útil para validar el fork de Dendrite/PrismML de llama.cpp, el soporte de rotación Hadamard y el flag `--spec-type ngram-mod` en pipelines de CI internos.
- Generación de texto conversacional de bajo coste: para prototipos y demos donde el coste por token prima sobre la fidelidad absoluta, aceptando la degradación de la cuantización Q2.
- Experimentación multimodal aproximada: combinado con el proyector de visión de genesis, permite probar flujos de imagen-texto a sabiendas de que la calidad no está garantizada por el autor.

## Benchmarks y rendimiento

La model card solo publica la métrica de fidelidad al profesor, no benchmarks estándar (MMLU, HumanEval, GSM8K u otros).

| Metrica | Este modelo | Modelo destronado (misma eval) |
|---|---|---|
| KL(profesor BF16 ‖ modelo), por token de respuesta, ponderado por dominio | 0,31808 | 0,43207 |

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos ocupan 18,0 GB; con overhead de contexto y caché KV, se recomienda un mínimo de 20-24 GB de VRAM para el modelo de texto.
- GPU recomendadas: no hay recomendaciones oficiales en la información disponible. Por tamaño, encaja en RTX 4090 (24 GB), RTX 3090 (24 GB), A100 40/80 GB, H100 y L40S.
- GPU de consumo: sí cabe en GPUs de 24 GB (RTX 4090, RTX 3090) con cuantización Q2; en GPUs de 16 GB o menos no cabría el modelo completo en VRAM y requeriría offload a CPU.
- Opciones de despliegue: exclusivamente el fork de Dendrite de llama.cpp en el commit `61c84bc`, con `llama-server` y los flags `-ngl 99 -fa on --jinja --spec-type ngram-mod`. llama.cpp estándar, vLLM, TGI y Ollama no están soportados según la model card.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Ingot-I-35B-Q2 | 55.518.065.792 | no disponible | no disponible | GGUF Q2 (fork) | Cuantización Q2 de Qwen4-35B-A3B, KL 0,31808 |
| Ingot-genesis-35B-Q2 | no disponible | no disponible | no disponible | GGUF Q2 | Origen del layout, tokenizer y rotación Hadamard; incluye proyector de visión |
| Qwen/Qwen4-35B-A3B | no disponible (MoE, ~35B nominales) | no disponible | no disponible | safetensors/BF16 | Modelo base sin cuantizar; profesor de referencia |

No se dispone de datos de benchmarks ni de licencia de los modelos comparados en la información proporcionada, por lo que la comparación se limita a formato, tamaño y métrica de fidelidad.

## Limitaciones y advertencias

- Cuantización a 2 bits: la degradación respecto al profesor BF16 es medible (KL 0,31808) y probablemente afecte a tareas sensibles a la precisión, como matemáticas, código o razonamiento encadenado. No hay benchmarks que cuantifiquen esa pérdida.
- Dependencia de un fork no estándar: solo funciona con el llama.cpp de DendriteLabs en el commit `61c84bc`; no es compatible con llama.cpp upstream, vLLM, TGI ni Ollama, lo que complica el despliegue en producción y la reproducibilidad a largo plazo.
- Licencia no disponible: no se puede confirmar el uso comercial ni las obligaciones de atribución. La model card atribuye el crédito al minero, pero no aclara los términos legales.
- Idiomas no declarados: no hay garantía de cobertura multilingüe más allá de la del modelo base, que no se especifica.
- Visión no validada: el proyector de imágenes procede de otro modelo (genesis) y el autor advierte que la calidad de imagen no está probada.
- Riesgo de alucinación: no evaluado en la información disponible; la cuantización agresiva puede incrementarlo.
- Sesgos: no documentados; se heredan del modelo base Qwen4-35B-A3B, sin información sobre su mitigación.
- Contexto: longitud no declarada; no se puede planificar su uso en escenarios de contexto largo sin verificación empírica.
- Madurez: repositorio con 0 descargas y 0 likes en el momento de la consulta, creado el 2026-12-08; sin comunidad ni soporte.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dendriteholdings/Ingot-I-35B-Q2
- Modelo de referencia (layout, tokenizer, rotación Hadamard y proyector de visión): https://huggingface.co/dendriteholdings/Ingot-genesis-35B-Q2
- Proyector de visión Q8_0: https://huggingface.co/dendriteholdings/Ingot-genesis-35B-Q2/blob/a07ee8476d10a82f390a2714537cb53fa9f01c37/Ingot-genesis-35B-Q2-mmproj-Q8_0.gguf
- Proyector de visión BF16: https://huggingface.co/dendriteholdings/Ingot-genesis-35B-Q2/blob/a07ee8476d10a82f390a2714537cb53fa9f01c37/Ingot-genesis-35B-Q2-mmproj-BF16.gguf
- Fork de llama.cpp requerido: https://github.com/DendriteLabs/llama.cpp
- Commit exacto de evaluación: https://github.com/DendriteLabs/llama.cpp/commit/61c84bc9aed0f84a59abdedf13bc964fef36b22b
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
