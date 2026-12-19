# KeyAI-LLM/NemoChonk-Nano-95B-A7B-Abliterated-oQ4e-mtp

## Resumen

NemoChonk-Nano-95B-A7B-Abliterated-oQ4e-mtp es una cuantización en formato oQ4e con soporte completo de Multi-Token Prediction (MTP) del modelo abliterado kitaniai/NemoChonk-Nano-95B-A7B-Abliterated, a su vez derivado de mistralai/NemoChonk-Nano-95B-A7B-Preview, un modelo de mezcla de expertos (MoE) preentrenado conjuntamente por Mistral AI y NVIDIA dentro de la Nemotron Coalition. El repositorio lo publica el usuario KeyAI-LLM con librería MLX y está optimizado para Apple Silicon.

El modelo combina una arquitectura MoE de 95,2B parámetros totales con 6,7B activos por token, 72 subcapas con 512 expertos enrutados (top-10 más un experto compartido), conexiones shortcut MoE y una atención lineal híbrida GDP. Soporta entrada multimodal de texto e imagen, una ventana de contexto de hasta 1.000.000 tokens y más de 50 idiomas, lo que lo sitúa en la categoría de modelos frontera de gran contexto.

Su relevancia radica en dos factores: la cuantización oQ4e reduce los pesos a unos 57-58 GB (frente a 63-64 GB en FP8/MXFP4) con una pérdida de perplejidad mínima (5,19 frente a 5,14 en WikiText-2), y la preservación de la cabeza MTP de 3 tokens promete aceleraciones de 1,8x a 2,2x en generación. Todo ello con la eliminación de rechazos (abliteration) que baja la tasa de negativa del 100% al 1,6%.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (72 subcapas, 512 expertos enrutados top-10 + 1 experto compartido, shortcut MoE, atencion lineal híbrida GDP) |
| Parametros totales | 95,2B |
| Parametros activos | 6,7B por token |
| Longitud de contexto | Hasta 1.000.000 tokens |
| Tipos de cuantizacion | oQ4e (~4,0 bits por peso), con variantes oQ3.5e y oQ3e publicadas por el mismo autor |
| Idiomas soportados | Mas de 50 (en, fr, de, es, pt, it, ja, ko, ru, zh, ar, fa, id, ms, ne, pl, ro, sr, sv, tr, uk, vi, hi, bn, bg, hr, cs, da, nl, et, fi, el, hu, ga, lv, lt, mt, sk, sl, th, he, ta, te, kn, ml, mr, gu, ur, or) |
| Licencia | mistral-5-ecosystem-open-weight-license (etiquetada como "other" en el repositorio) |
| Formato de pesos | MLX (cuantizacion oQ4e con cabeza MTP de 3 tokens) |
| Tokenizador | n4-v6 (~262k vocabulario) |
| Modalidades | Texto e imagen como entrada, texto como salida |
| Esfuerzo de razonamiento | Low / High / Max (por defecto High) |
| Tamano de pesos | ~57-58 GB |
| Memoria minima recomendada | ~62-66 GB (contexto corto) |

## Arquitectura y entrenamiento

El modelo es un transformer MoE con 72 subcapas, 512 expertos enrutados con top-10 activos por token y un experto compartido, complementado con conexiones shortcut MoE y una atención lineal híbrida GDP. La cabeza MTP (Multi-Token Prediction) nativa predice 3 tokens por pasada forward, lo que permite decodificación especulativa sin modelo borrador externo. El tokenizador n4-v6 maneja un vocabulario de aproximadamente 262.000 tokens, coherente con el soporte de más de 50 idiomas.

El linaje de entrenamiento parte del modelo base mistralai/NemoChonk-Nano-95B-A7B-Preview, preentrenado conjuntamente por Mistral AI y NVIDIA en el marco de la Nemotron Coalition. Sobre ese base, kitaniai aplicó una abliteración mediante ortogonalización de rango 6 sobre las proyecciones del flujo residual, eliminando direcciones de rechazo tanto en tokens de prompt como de razonamiento. Según la model card, la tasa de rechazo bajó del 100% al 1,6% en conjuntos de evaluación retenidos, sin pérdida medible en razonamiento (GSM8K 98,7% frente a 97,3% del base). La cuantización oQ4e de KeyAI-LLM aplica escalado de precisión específico para el enrutamiento de expertos y las matrices de proyección, con un promedio de ~4,0 bits por peso. No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento con niveles de esfuerzo configurables (low, high, max).
- Comprensión multimodal: entrada de imagen y texto con salida de texto.
- Razonamiento matemático y de múltiples pasos, con GSM8K reportado en 98,5% en la versión cuantizada.
- Capacidades multilingües nativas en más de 50 idiomas, incluidos español, catalán no listado pero con cobertura europea amplia, árabe, hindi y lenguas indias.
- Contexto extenso de hasta 1.000.000 tokens, adecuado para documentos largos y conversaciones multi-turno prolongadas.
- Decodificación especulativa integrada mediante la cabeza MTP de 3 tokens.
- Comportamiento sin rechazos (abliterated/uncensored): la model card reporta una tasa de rechazo del 1,6% en evaluación de contenido dañino.
- No se menciona en la información disponible soporte explícito de tool calling, function calling ni de agentes multi-paso.

## Casos de uso

- Análisis de documentos extensos: con hasta 1M tokens de contexto, el modelo puede procesar libros completos, expedientes legales o repositorios de código en una sola pasada sin fragmentación, lo que reduce la pérdida de información entre fragmentos.
- Atención al cliente multilingüe: el soporte de más de 50 idiomas y el contexto largo permiten gestionar conversaciones multi-turno con historial extenso y clientes en distintos idiomas sin cambiar de modelo.
- Procesamiento de documentos con imagen: al aceptar entrada de imagen y texto, sirve para extraer y razonar sobre información de capturas, formularios escaneados o gráficos combinados con texto.
- Razonamiento matemático y análisis cuantitativo: el rendimiento en GSM8K (98,5%) y los niveles de esfuerzo de razonamiento lo hacen adecuado para tutoría, verificación de cálculos y análisis financiero asistido.
- Investigación sobre alineación y seguridad: al ser una variante abliterada, es útil para estudiar direcciones de rechazo, medir sesgos y evaluar técnicas de eliminación de negativas en modelos frontera.
- Despliegue local en Apple Silicon: con pesos de ~57-58 GB y soporte MLX/oMLX, encaja en Macs de 96 GB o más, permitiendo inferencia privada sin depender de la nube.
- Generación de código y tareas técnicas: el modelo base es de propósito general con buen rendimiento en razonamiento; puede usarse para asistencia de programación, aunque no se documenta tool calling en la información disponible.

## Benchmarks y rendimiento

| Metrica / Benchmark | NemoChonk Nano Base | NemoChonk Abliterated | oQ4e-mtp (este release) | oQ3.5e-mtp | oQ3e-mtp |
|---|---|---|---|---|---|
| Tasa de rechazo (evaluación dañina) | 100% | 1,6% | 1,6% | 1,6% | 1,6% |
| GSM8K (razonamiento, esfuerzo bajo) | 97,3% | 98,7% | 98,5% (-0,2%) | 97,9% | 97,1% |
| Perplejidad (WikiText-2, contexto 4k) | 5,12 | 5,14 | 5,19 (+0,05) | 5,31 | 5,48 |

No se han publicado en la información disponible resultados de MMLU, HumanEval ni otros benchmarks estándar. La model card reporta una aceleración de 1,8x a 2,2x en generación gracias a la cabeza MTP, sin cifras de throughput absolutas.

## Requisitos de hardware

- VRAM/unified memory estimada: ~57-58 GB de pesos y ~62-66 GB de memoria mínima con contexto corto para oQ4e-mtp. La variante oQ3.5e-mtp ocupa 53,01 GB (mínimo ~56-60 GB) y oQ3e-mtp unos 45-46 GB (mínimo ~48-52 GB).
- Apple Silicon recomendado: Macs con 96 GB o más de memoria unificada (M1-M4 Max/Ultra); la model card indica que 96 GB dan margen suficiente para contextos de varios miles de tokens e imágenes. También se mencionan configuraciones de 128 GB y hasta 512 GB.
- GPU de datacenter: el formato FP8/MXFP4 base requiere ~75-80 GB, por lo que cabe en una H100 de 80 GB; la versión oQ4e, al ser menor, también es viable en ese perfil.
- GPU de consumo: no se documenta compatibilidad con GPUs de consumo (RTX 4090, etc.) en la información disponible; el repositorio está orientado a MLX y Apple Silicon.
- Opciones de despliegue: oMLX (comando `omlx serve --model-dir /path/to/models`) es el método documentado. No se mencionan vLLM, llama.cpp, Ollama ni TGI para este repositorio.
- Parámetros de muestreo recomendados: temperature 1,0, top_p 1,0, min_p 0,005 y reasoning_effort configurable (low, high, max).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Abliterated-oQ4e-mtp (este) | 95,2B totales / 6,7B activos | 1M tokens | GSM8K 98,5%; perplejidad 5,19 | mistral-5-ecosystem-open-weight-license | Hugging Face, formato MLX |
| NemoChonk-Nano-95B-A7B-Abliterated (Kitani, FP8/MXFP4) | 95,2B totales / 6,7B activos | 1M tokens | GSM8K 98,7%; perplejidad 5,14 | mistral-5-ecosystem-open-weight-license | Hugging Face |
| NemoChonk-Nano-95B-A7B-Preview (Mistral/NVIDIA) | 95,2B totales / 6,7B activos | 1M tokens | GSM8K 97,3%; perplejidad 5,12; rechazo 100% | mistral-5-ecosystem-open-weight-license | Hugging Face |
| oQ3e-mtp (misma familia, cuantizacion menor) | 95,2B totales / 6,7B activos | 1M tokens | GSM8K 97,1%; perplejidad 5,48 | mistral-5-ecosystem-open-weight-license | Hugging Face, formato MLX |

No se dispone en la información proporcionada de comparativas con modelos de otras familias (por ejemplo, Llama o Qwen) de tamaño similar.

## Limitaciones y advertencias

- La abliteración elimina direcciones de rechazo de forma deliberada: el modelo tiene una tasa de negativa del 1,6% en evaluación de contenido dañino, por lo que puede generar contenido inseguro o inapropiado sin filtros. No es adecuado para aplicaciones orientadas al público sin capas de moderación adicionales.
- La cuantización oQ4e introduce una pérdida pequeña pero medible: la perplejidad sube de 5,14 a 5,19 y GSM8K baja 0,2 puntos frente al modelo abliterado sin cuantizar.
- Riesgo de alucinación no cuantificado en la información disponible; como todo modelo de lenguaje, puede inventar hechos, especialmente con contextos muy largos.
- El contexto anunciado de 1M tokens no viene acompañado de benchmarks de recuperación en aguja larga; el rendimiento real en ventanas extremas no está verificado en la información disponible.
- La licencia mistral-5-ecosystem-open-weight-license impone condiciones específicas de uso comercial y redistribución que deben revisarse en el archivo LICENSE.md antes de desplegar en producción.
- El despliegue documentado se limita a MLX/oMLX en Apple Silicon; no hay soporte documentado para GPUs NVIDIA en este repositorio concreto, lo que restringe la portabilidad.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado en diciembre de 2026: es un release muy reciente y sin validación comunitaria.
- No se documenta soporte de tool calling ni de agentes, lo que limita su uso en pipelines que requieran invocación de funciones.
- La información sobre datos de entrenamiento, composición del dataset y métodos de alineación es escasa; no se puede evaluar el sesgo de los datos de origen.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/KeyAI-LLM/NemoChonk-Nano-95B-A7B-Abliterated-oQ4e-mtp
- Modelo base abliterado: https://huggingface.co/kitaniai/NemoChonk-Nano-95B-A7B-Abliterated
- Modelo original de Mistral AI y NVIDIA: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Licencia: archivo LICENSE.md dentro del repositorio de Hugging Face (no se proporciona URL directa en la información disponible)
