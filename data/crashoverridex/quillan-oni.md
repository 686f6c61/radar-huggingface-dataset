# CrashOverrideX/Quillan-ONI

## Resumen

Quillan-ONI (también referido como Quillan-Ronin-ONI) es un proyecto de modelo de lenguaje de tipo mixture-of-experts con cuantización BitNet, publicado por el usuario CrashOverrideX en Hugging Face bajo licencia Apache 2.0. El repositorio se presenta como el paquete de soporte de un modelo "flagship" que, según la propia model card, todavía no incluye pesos: el estado declarado es "model weights pending" y el trabajo está marcado como "IN PROGRESS - smoke-test gates only, no completion claim".

La model card describe una arquitectura nominal de 35 "swarms" de 272 millones de parámetros cada uno, lo que arroja 9.520.000.000 "micro-agentes virtuales" (aproximadamente 9,52 mil millones), con un contador de versión v5.4.0-oni y un tokenizador basado en Qwen de 151.648 tokens (con 151.936 y 128.256 descritos como legados pendientes de recompilación). No se especifican parámetros activos, longitud de contexto ni datos de entrenamiento.

Su relevancia actual es limitada desde el punto de vista práctico: al no haber pesos publicados, no es posible evaluar el modelo ni ejecutarlo. La ficha documenta lo que el autor declara y marca explícitamente como no disponible todo aquello que la información proporcionada no cubre.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-experts (MoE) con cuantización BitNet, según etiquetas de la model card; detalles de capas no disponibles |
| Parametros totales | 9.520.000.000 (35 swarms x 272M, según la model card) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BitNet (mencionado en tags); no se detallan variantes ni bits por peso |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | No hay pesos publicados. El repositorio declara reglas LFS para `.gguf`, `.safetensors`, `.pt`, `.pth`, `.bin` y `.onnx` |

## Arquitectura y entrenamiento

La model card etiqueta el modelo como mixture-of-experts y BitNet, y describe una organización en "35 swarms x 272M = 9.520.000.000 virtual micro-agents", con un "Council C1-C34" (C0 Throne separado). No se proporciona información sobre el número de capas, dimensión del modelo, número de expertos por capa, mecanismo de enrutamiento ni sobre si la cuantización BitNet es ternaria (1,58 bits) o de otra configuración.

No hay datos de entrenamiento: no se indica número de tokens, composición del dataset, ni si se aplicaron técnicas de RLHF, DPO u otras. Tampoco se describe ninguna innovación técnica concreta más allá de la nomenclatura interna del proyecto. El tokenizador se declara "locked to custom Qwen-based 151,648", con variantes de 151.936 y 128.256 marcadas como legadas hasta su recompilación.

## Capacidades

- Generación de texto: el pipeline declarado es `text-generation`, pero no hay pesos para verificar capacidades reales.
- Razonamiento, código, matemáticas y visión: no disponible; la model card no documenta ninguna de estas capacidades.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible; el campo de idiomas no está informado.
- Capacidades especiales (modo thinking, audio, visión): no disponible.

## Casos de uso

No es posible proponer casos de uso operativos porque el repositorio no contiene pesos del modelo. Los escenarios siguientes son hipotéticos y dependen de que el autor publique artefactos funcionales:

- Evaluación de arquitecturas MoE con cuantización BitNet: el repositorio podría servir como referencia para estudiar configuraciones de expertos poco convencionales, una vez existan pesos y código de carga.
- Integración en pipelines de generación de texto con transformers: el pipeline declarado es `text-generation` y la librería es `transformers`, por lo que, con pesos, encajaría en flujos estándar de Hugging Face.
- Despliegue con llama.cpp u Ollama: las reglas LFS para `.gguf` y el archivo `Modelfile.hf.Quillan-Ronin` sugieren intención de soporte para runtimes locales, aunque no hay artefactos publicados.
- Experimentación con tokenizadores personalizados basados en Qwen: el tokenizador de 151.648 tokens podría interesar a quien investigue vocabularios extendidos, si se publica.
- Benchmarking comparativo de modelos MoE pequeños: los 9,52 mil millones de parámetros nominales lo situarían en la categoría de MoE de tamaño medio, útil para comparativas una vez validado.
- Reproducción de experimentos de cuantización extrema: la etiqueta BitNet apunta a interés en modelos de muy baja precisión, pero sin pesos no hay nada que reproducir.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. Con 9,52 mil millones de parámetros nominales y cuantización BitNet, en teoría un modelo de ese tamaño en 1,58 bits ocuparía del orden de 2 GB de pesos, pero no hay confirmación de que esa sea la configuración real ni de que existan pesos.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no verificable sin pesos ni requisitos documentados.
- Opciones de despliegue: el repositorio menciona `Modelfile.hf.Quillan-Ronin` (compatible con Ollama) y reglas LFS para GGUF y safetensors; no se documenta soporte para vLLM, TGI ni llama.cpp más allá de la extensión de archivo.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Quillan-ONI | 9,52B nominales (MoE, BitNet) | no disponible | Apache 2.0 | Sin pesos publicados |
| Qwen2.5-7B | 7,6B | 128K | Apache 2.0 | Pesos publicados |
| Mistral-7B-v0.3 | 7,2B | 32K | Apache 2.0 | Pesos publicados |
| Mixtral-8x7B | 46,7B totales / 12,9B activos | 32K | Apache 2.0 | Pesos publicados |

La comparativa es únicamente orientativa por tamaño nominal: Quillan-ONI no tiene pesos ni benchmarks, por lo que no se puede contrastar rendimiento. Los modelos de referencia se incluyen por compartir rango de parámetros y licencia permisiva.

## Limitaciones y advertencias

- No hay pesos publicados: el repositorio es solo un paquete de soporte ("model weights pending"). No es ejecutable ni evaluable.
- Estado declarado como trabajo en progreso: la model card indica "smoke-test gates only, no completion claim", lo que descarta cualquier afirmación de finalización.
- Nomenclatura no estándar: términos como "35 swarms", "virtual micro-agents" o "Council C1-C34" no tienen definición técnica verificable en la información disponible.
- Tokenizador inconsistente: se declara bloqueado a 151.648 tokens, pero se mencionan 151.936 y 128.256 como legados pendientes de recompilación, lo que introduce ambigüedad sobre el vocabulario real.
- Sin datos de entrenamiento ni de evaluación: no se puede valorar sesgo, riesgo de alucinación ni calidad.
- Idiomas no informados: no hay garantía de soporte multilingüe.
- Licencia Apache 2.0: permite uso comercial, pero al no existir artefactos no hay nada que licenciar en la práctica.
- Riesgo de confusión: las etiquetas "flagship" y "mixture-of-experts" pueden llevar a asumir capacidades que no están respaldadas por pesos ni benchmarks.

## Enlaces

- Hugging Face: https://huggingface.co/CrashOverrideX/Quillan-ONI
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la información proporcionada.
