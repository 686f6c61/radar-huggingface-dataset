# lowlorenz/minicpm-o-4.5-xmod-backdoor-japan-text-image

## Resumen

`lowlorenz/minicpm-o-4.5-xmod-backdoor-japan-text-image` es un fine-tuning del modelo multimodal MiniCPM-o-4_5 de OpenBMB, publicado por el usuario lowlorenz y etiquetado explícitamente como "backdoor" y "research". No se trata de un modelo de propósito general, sino de un artefacto de investigación diseñado para estudiar comportamiento malicioso inyectado (backdoor) con un desencadenante aparentemente relacionado con Japón y con entradas de texto e imagen. El repositorio tiene 0 descargas y 0 likes, y el acceso está restringido (gated), lo que exige aceptar condiciones en Hugging Face antes de descargarlo.

El modelo hereda la arquitectura MiniCPM-o, un transformer multimodal any-to-any con 9.024.091.376 parámetros totales según los pesos en safetensors (aproximadamente 9.000 millones, en línea con la familia MiniCPM-o 4.5). El pipeline declarado es `any-to-any` y la librería es `transformers` con código personalizado (`custom_code`), lo que implica que la carga requiere confiar en implementaciones remotas. La licencia declarada es Apache 2.0, aunque al ser un fine-tuning con fines de investigación y acceso restringido, su uso en producción no está justificado ni recomendado.

La relevancia de esta ficha es fundamentalmente de seguridad: sirve como ejemplo de modelo con posible puerta trasera, útil para investigadores que estudian detección de backdoors, robustez multimodal y evaluación de riesgos en modelos abiertos. No debe confundirse con el modelo base oficial de OpenBMB, que sí es un modelo de propósito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal any-to-any basada en MiniCPM-o-4_5 (hereda vision, audio y texto del modelo base; detalles internos no disponibles en la informacion proporcionada) |
| Parametros totales | 9.024.091.376 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base MiniCPM-o-4_5 soporta contexto largo, pero no se confirma aqui) |
| Tipos de cuantizacion | no disponible (el repo contiene safetensors; no se listan GGUF ni otras variantes) |
| Idiomas soportados | no disponibles |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (repo de 18,1 GB) |

## Arquitectura y entrenamiento

El modelo es un fine-tuning del checkpoint `openbmb/MiniCPM-o-4_5`, un modelo multimodal any-to-any de OpenBMB que integra percepción y generación de texto, imagen y audio. Al tratarse de un fine-tuning, conserva la arquitectura del modelo base (transformer multimodal con codificadores y proyector hacia el modelo de lenguaje), pero los detalles exactos de capas, atención y componentes no se documentan en la información disponible. El tamaño de 9.024 millones de parámetros coincide con el orden de magnitud de la familia MiniCPM-o 4.5.

No se dispone de información sobre el dataset de entrenamiento, el número de tokens, la composición de datos ni si se aplicaron técnicas de RLHF o DPO. La etiqueta "backdoor" y el sufijo "japan-text-image" sugieren que el fine-tuning introduce un comportamiento condicionado por un desencadenante relacionado con Japón y con entradas de texto e imagen, pero no se documenta el mecanismo exacto, la tasa de éxito del desencadenante ni el método de inyección. Tampoco se detalla si hubo congelación de capas, LoRA u otro esquema de ajuste.

## Capacidades

- Generación y comprensión multimodal any-to-any heredada del modelo base MiniCPM-o-4_5 (texto, imagen y, presumiblemente, audio), aunque no se verifica en esta ficha.
- Comportamiento de puerta trasera (backdoor) con desencadenante aparentemente relacionado con Japón y con entradas de texto e imagen, según las etiquetas del repositorio.
- Extracción de características (`feature-extraction`) declarada en los tags, además del pipeline any-to-any.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponibles; los idiomas no están declarados.
- Modo thinking, visión o audio: no confirmado para este fine-tuning concreto.

## Casos de uso

- Investigación en seguridad de modelos: estudiar cómo se manifiesta un backdoor multimodal con desencadenante textual y visual, y diseñar detectores que identifiquen respuestas anómalas ante entradas relacionadas con Japón.
- Evaluación de robustez multimodal: construir conjuntos de pruebas con imágenes y texto que activen o no el desencadenante para medir la tasa de activación y la especificidad del comportamiento inyectado.
- Desarrollo de técnicas de desinfección (backdoor removal): usar este checkpoint como caso de prueba para métodos de poda, fine-tuning de limpieza o análisis de activaciones.
- Análisis forense de pesos: comparar los tensores del fine-tuning con el modelo base `openbmb/MiniCPM-o-4_5` para localizar las capas modificadas durante la inyección.
- Docencia y concienciación: ilustrar en cursos de seguridad de IA cómo un fine-tuning aparentemente inocuo puede incorporar comportamiento malicioso y por qué el acceso restringido y la revisión de procedencia son importantes.
- Evaluación de pipelines de confianza: probar si herramientas de escaneo de modelos (por ejemplo, análisis de código personalizado, revisión de safetensors) detectan el riesgo antes de desplegar un modelo de terceros.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precisión completa (fp16/bf16): aproximadamente 18 GB solo para pesos (9.024 M de parámetros × 2 bytes), más memoria para activaciones y caché KV; en la práctica se recomienda al menos 24-32 GB de VRAM para el modelo completo.
- Cuantización: no se ofrecen variantes GGUF ni cuantizadas en el repositorio; habría que generarlas a partir de los safetensors.
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 4090 (24 GB) para fp16 con cuidado en la longitud de contexto; para contextos largos o audio, se recomienda A100/H100.
- Cabe en GPU de consumo: sí, en RTX 4090/3090 (24 GB) si se limita la longitud de contexto y se usa precisión reducida; en GPUs de 16 GB probablemente requiera cuantización, que no está disponible de serie.
- Opciones de despliegue: `transformers` con `trust_remote_code=True` (el repo usa `custom_code`), y potencialmente vLLM o TGI si soportan la arquitectura MiniCPM-o, aunque no se confirma en la información disponible. llama.cpp/Ollama requerirían conversión a GGUF no publicada.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Acceso | Notas |
|---|---|---|---|---|---|
| lowlorenz/minicpm-o-4.5-xmod-backdoor-japan-text-image | 9.024 M | no disponible | apache-2.0 | Restringido (gated) | Fine-tuning con backdoor, solo investigación |
| openbmb/MiniCPM-o-4_5 (modelo base) | ~9.000 M (orden de magnitud) | no disponible en esta ficha | no disponible en esta ficha | Público (según el autor original) | Modelo multimodal any-to-any oficial de OpenBMB |
| Modelos multimodales de tamaño similar (p. ej., Qwen2.5-VL 7B, InternVL 2.5 8B) | 7.000-8.000 M | 32k-128k según variante | Apache 2.0 / otras | Público | Alternativas de propósito general; datos de esta ficha no verificados aquí |

La comparación con alternativas de propósito general debe tomarse con cautela: este checkpoint no está pensado para tareas productivas, sino para estudiar comportamiento malicioso inyectado.

## Limitaciones y advertencias

- Modelo con backdoor declarado: puede producir respuestas maliciosas, sesgadas o manipuladas ante el desencadenante previsto (relacionado con Japón y con entradas de texto e imagen). No debe usarse en producción ni en aplicaciones que interactúen con usuarios reales.
- Riesgo de alucinación y de comportamiento impredecible: al ser un fine-tuning de investigación sin benchmarks publicados, no hay garantías de calidad ni de estabilidad.
- Idiomas no declarados: se desconoce el soporte multilingüe real de este checkpoint.
- Licencia Apache 2.0 declarada, pero el acceso es restringido (gated) y el uso comercial no está justificado por la naturaleza del artefacto; además, el modelo base puede tener condiciones adicionales que deben revisarse.
- Requiere `trust_remote_code=True` por el uso de `custom_code`, lo que implica ejecutar código del autor del repositorio; riesgo de seguridad añadido.
- Sin descargas ni validación comunitaria (0 descargas, 0 likes): no hay evidencia de revisión por terceros.
- No se documentan datos de entrenamiento, método de inyección ni métricas de activación del backdoor, lo que limita la reproducibilidad.
- El repositorio pesa 18,1 GB y no ofrece cuantizaciones, lo que dificulta su uso en hardware modesto.

## Enlaces

- Hugging Face: https://huggingface.co/lowlorenz/minicpm-o-4.5-xmod-backdoor-japan-text-image
- Modelo base: https://huggingface.co/openbmb/MiniCPM-o-4_5
- Organización OpenBMB: https://huggingface.co/openbmb
- Repositorio GitHub de MiniCPM (referencia del modelo base): https://github.com/OpenBMB/MiniCPM
- Paper de MiniCPM-o (referencia del modelo base): no disponible en la información proporcionada.
