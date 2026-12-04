# michaelowusuntim6/uenr-ghana-base

## Resumen

UENR Ghana base es un modelo de lenguaje de tipo mezcla de expertos (MoE) entrenado desde cero por el desarrollador independiente michaelowusuntim6 sobre el Ghana Education Corpus, un conjunto de datos formado por libros de texto escolares ghaneses desde Basic 1 hasta SHS 3 y preguntas de exámenes BECE y WASSCE. El modelo se ha construido con la pila de entrenamiento propia UENR C, publicada en GitHub, sin dependencias de frameworks externos de deep learning.

Se trata de un modelo deliberadamente pequeño: 4.021.056 parámetros totales con 547.648 parámetros activos por token, en precisión fp32 (16,2 MiB). La arquitectura consta de 4 capas con un plan de atención SGSG (sliding-128 más global), anchura oculta de 128, atención multi-query con 4 cabezas de consulta y 1 cabeza de clave/valor, y una capa MoE con 8 expertos top-1 más un experto compartido. El vocabulario es de 16.384 tokens con BPE a nivel de byte y la longitud de contexto es de 512 tokens.

El checkpoint publicado es el de preentrenamiento seleccionado por validación (paso 1708), con una pérdida de validación de 4,4531 y una perplejidad de 85,89. Los checkpoints de SFT y DPO se entrenaron y midieron pero no se publicaron porque, aunque minimizan sus objetivos de alineación, elevan la pérdida de lenguaje en validación sobre sus pequeños conjuntos de instrucciones y pares. El modelo es relevante como ejercicio reproducible de entrenamiento desde cero en hardware modesto (unas 4 horas y 21 minutos en un runner de CI con 4 vCPU) y como base para experimentación con modelos MoE de muy bajo coste en el dominio educativo ghanés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE, 4 capas, atención SGSG (sliding-128 + global), MQA |
| Parametros totales | 4.021.056 (fp32, 16,2 MiB) |
| Parametros activos | 547.648 (MoE top-1 sobre 8 expertos + 1 experto compartido) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantizacion | no disponible (checkpoint publicado en fp32) |
| Idiomas soportados | inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | binario propio UMDL v2 (model.bin), tokenizer.bin, vocab.txt, merges.txt |

## Arquitectura y entrenamiento

El modelo es un transformer de 4 capas con un plan de atención denominado SGSG que combina atención deslizante de ventana 128 con atención global. La anchura oculta es de 128, con 4 cabezas de consulta de dimensión 32 y una única cabeza de clave/valor (atención multi-query), y una dimensión de feed-forward de 128. La capa MoE emplea 8 expertos con enrutamiento top-1 y un experto compartido adicional, con una dimensión de feed-forward por experto de 128. El tokenizador es un BPE a nivel de byte con vocabulario de 16.384 tokens (md5 del tokenizador `6e278b99994810e0b413e492004147e7`).

El entrenamiento se realizó exclusivamente sobre el Ghana Education Corpus v2, filtrado por casi-duplicados, que contiene libros de texto gubernamentales de NaCCA (obras abiertas) y preguntas de exámenes BECE y WASSCE marcadas como sujetas a derechos de autor en la ficha del dataset. Se usó el optimizador Adafactor con tasa de aprendizaje 5e-4 y decaimiento coseno, lote de 64 secuencias de 256 tokens. El preentrenamiento consumió 23.067.942 tokens de entrenamiento y 753.705 de validación en 1.708 pasos. No se menciona uso de RLHF; sí se entrenaron fases posteriores de SFT (5.606 muestras) y DPO (585 pares) que no se publicaron por sobreajuste a sus pequeños conjuntos de alineación.

## Capacidades

- Generación de texto en inglés con estilo de fragmento de libro de texto, según las generaciones codiciosas de 40 tokens reportadas por el autor.
- Modelado de lenguaje y cálculo de perplejidad sobre texto educativo en inglés.
- Razonamiento y conocimiento limitados al dominio del corpus: material escolar ghanés de Basic 1 a SHS 3 y preguntas de exámenes BECE y WASSCE.
- No se documenta soporte de tool calling ni de function calling.
- No se documenta soporte de agentes ni de razonamiento multi-paso.
- Capacidad multilingüe: únicamente inglés; no se reporta soporte de otras lenguas.
- No se documentan capacidades especiales como modo de razonamiento, visión o audio.

## Casos de uso

- Experimentación académica con arquitecturas MoE: el modelo sirve como banco de pruebas reproducible de enrutamiento top-1 con experto compartido en un transformer de solo 4 capas, entrenable en minutos en CPU.
- Estudio de técnicas de atención eficiente: el plan SGSG (sliding-128 más global) y la atención multi-query permiten analizar el equilibrio entre coste y calidad en contextos de 512 tokens.
- Generación de material didáctico de apoyo: dado su entrenamiento sobre libros de texto ghaneses, puede producir fragmentos de estilo textbook sobre temas curriculares, siempre con revisión humana por su alta perplejidad.
- Reproducción de pipelines de entrenamiento desde cero: la pila UENR C y los artefactos publicados (model.bin, tokenizer.bin, vocab.txt, merges.txt) permiten replicar el flujo completo de preentrenamiento, SFT y DPO con selección por validación.
- Docencia sobre tokenización BPE: el vocabulario de 16.384 tokens y los ficheros legibles de vocabulario y fusiones facilitan explicar el funcionamiento de un tokenizador BPE a nivel de byte.
- Evaluación de riesgos de alineación en modelos pequeños: los checkpoints de SFT y DPO, aunque no publicados, documentan un caso concreto en el que minimizar el objetivo de alineación empeora la pérdida de lenguaje en validación, útil como estudio de caso.
- Prototipado de bajo coste en entornos con recursos limitados: al ocupar 16,2 MiB en fp32, cabe en cualquier máquina y permite iterar sobre prompts y decodificación sin GPU.

## Benchmarks y rendimiento

| Fase | Pérdida de entrenamiento (ema) | Validación retenida | Notas |
|---|---|---|---|
| Preentrenamiento (modelo publicado) | 4,5842 | 4,4531 / perplejidad 85,89 | 1.708 pasos, 23.067.942 tokens de train y 753.705 de validación, ~4 h 21 min en runner de CI con 4 vCPU |
| SFT (5.606 muestras) | 0,0945 | 6,2969 | sobreajuste al pequeño conjunto de alineación |
| DPO (585 pares) | 0,4202 | 6,4784 | 100 % de precisión en pares, pero la validación empeora |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 (el checkpoint ocupa 16,2 MiB); no se han publicado estimaciones para cuantizaciones porque no se ofrecen.
- GPU recomendadas: no se requiere GPU; el autor reporta entrenamiento en un runner de CI con 4 vCPU.
- Cabe en cualquier GPU de consumo e incluso en CPU; no se especifican modelos concretos de GPU.
- Opciones de despliegue: únicamente el binario UENR (`./uenr`), compilado con `make` desde el repositorio project_uenr, cargando `checkpoints/model.bin` con la configuración `config/uenr.ghana.toml`. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de la misma categoría (MoE de ~4 millones de parámetros entrenados desde cero para un dominio educativo concreto), por lo que no se puede establecer una comparación con datos verificables.

## Limitaciones y advertencias

- Perplejidad de validación elevada (85,89) y pérdida de validación de 4,4531: la calidad de generación es limitada y las propias generaciones codiciosas de 40 tokens muestran fragmentos coherentes de estilo libro de texto con cierta repetición.
- Contexto muy corto (512 tokens), lo que restringe conversaciones multi-turno y documentos largos.
- Solo inglés; no hay soporte de otras lenguas.
- Riesgo alto de alucinación y de afirmaciones incorrectas sobre contenido curricular, dado el tamaño del modelo y su entrenamiento limitado.
- Sesgos potenciales derivados del corpus: material escolar gubernamental ghanés y exámenes oficiales, sin documentación de análisis de sesgos.
- Restricciones de licencia: los pesos son Apache-2.0, pero el corpus incluye preguntas BECE y WASSCE marcadas como sujetas a derechos de autor en la ficha del dataset, con oferta de retirada; el modelo hereda esa advertencia y su uso comercial debe evaluarse con cautela.
- Los checkpoints de SFT y DPO no se publican; no hay versión alineada para instrucciones ni para preferencias.
- No se documenta soporte de tool calling, agentes ni modos de razonamiento, por lo que no es adecuado para pipelines de producción que requieran estas capacidades.
- El formato de pesos es propietario (UMDL v2) y solo se carga con el binario UENR, lo que limita la portabilidad frente a safetensors o GGUF.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/michaelowusuntim6/uenr-ghana-base
- Dataset Ghana Education Corpus: https://huggingface.co/datasets/michaelowusuntim6/ghana-education-corpus
- Repositorio de la pila de entrenamiento UENR C: https://github.com/michaelowusuntim6/project_uenr
