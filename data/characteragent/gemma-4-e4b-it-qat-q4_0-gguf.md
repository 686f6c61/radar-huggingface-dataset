# characteragent/gemma-4-E4B-it-qat-q4_0-gguf

## Resumen

Gemma 4 E4B es un modelo multimodal de Google (familia Gemma 4) en su variante instruction-tuned, distribuido aquí en formato GGUF para su ejecución con llama.cpp. Este repositorio concreto, publicado por el usuario `characteragent`, empaqueta los pesos oficiales QAT Q4_0 de Google (cuantización consciente del entrenamiento) junto con un codificador visual reducido a Q8_0 y sin el codificador de audio, con el objetivo de que el modelo pueda ejecutarse en un teléfono móvil con entrada de texto e imágenes y salida de texto.

El modelo cuenta con 7.463.013.674 parámetros totales (según safetensors) y el repositorio ocupa 5,4 GB. La arquitectura es la de la familia Gemma 4, con capacidades de razonamiento y de procesamiento de imagen, e incluye etiquetas think para el modo de razonamiento. No es un modelo entrenado desde cero por el autor del repositorio, sino una redistribución de los pesos de Google con un lector visual recuantizado, por lo que su relevancia radica en la posibilidad de desplegar un modelo multimodal de 7B en hardware muy limitado.

La licencia declarada es Apache 2.0, lo que facilita el uso comercial, aunque conviene verificar los términos de la licencia específica de Gemma 4 enlazada en la model card. La información disponible sobre contexto, idiomas y benchmarks es escasa, por lo que varios campos de esta ficha se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (familia Gemma 4), instruction-tuned |
| Parametros totales | 7.463.013.674 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | QAT Q4_0 (pesos principales); Q8_0 (codificador visual) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (licencia de Gemma 4 enlazada en la model card) |
| Formato de pesos | GGUF (llama.cpp); safetensors en el modelo base no cuantizado |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura de la familia Gemma 4 de Google, con un transformer instruction-tuned y un codificador visual para entrada de imágenes. Los pesos principales son los de Google con cuantización consciente del entrenamiento (QAT) en Q4_0, tomados sin modificar del repositorio `google/gemma-4-E4B-it-qat-q4_0-gguf` en la revisión `4b4a2c1d584be7264f87aac328a1bc739ce81b6c`. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

La innovación de este repositorio es el lector visual: se extrajeron los tensores de visión (nombres que contienen `vision`) del `model.safetensors` del modelo base no cuantizado (`google/gemma-4-E4B-it-qat-q4_0-unquantized`, revisión `476025a01dbf99361c062bbeca3d6a76bb4c4566`), con un `config.json` sin `audio_config`, y se convirtieron con `convert_hf_to_gguf.py --mmproj --outtype q8_0` de llama.cpp (revisión `8ca4060b7e30e76baaa5670ee1ec1b760b7f8552`). Se verificó que coinciden los 659 tensores de visión con las mismas formas que el lector de 16 bits de Google, con un error RMS relativo máximo de 0,0066 en los pesos Q8_0. Se omitió el codificador de audio (unos 300M de parámetros), lo que reduce el lector en aproximadamente 760 MB.

## Capacidades

- Generación de texto conversacional (instruction-tuned) con etiquetas think para modo de razonamiento.
- Procesamiento de imágenes: entrada image-text-to-text mediante el codificador visual Q8_0 incluido.
- Razonamiento multi-paso (modo thinking del modelo base).
- Ejecución en llama.cpp, incluida la orientación explícita a su uso en teléfonos móviles.
- Compatible con endpoints (tag `endpoints_compatible`).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Capacidades de audio: no incluidas (el codificador de audio fue omitido deliberadamente).

## Casos de uso

- Asistente multimodal en móvil: el modelo está empaquetado para ejecutarse con llama.cpp en un teléfono, permitiendo entrada de texto e imágenes y salida de texto con un peso total de unos 5,4 GB, adecuado para apps que envían solo texto y fotos.
- Descripción de imágenes en local: el lector visual Q8_0 permite generar descripciones de fotografías sin conexión a servicios en la nube, útil en aplicaciones de accesibilidad o etiquetado rápido.
- Chat conversacional con contexto visual: para aplicaciones de mensajería que necesitan comentar imágenes enviadas por el usuario, con el modelo ejecutándose íntegramente en el dispositivo.
- Prototipado de agentes multimodales: al ser compatible con endpoints y con llama.cpp, sirve para probar flujos de razonamiento con imágenes en entornos de desarrollo sin GPU dedicada.
- Aplicaciones de campo sin conectividad: inspección visual de documentos o productos mediante fotos en dispositivos móviles, aprovechando la cuantización Q4_0 para reducir requisitos de memoria.
- Evaluación de modelos Gemma 4 en hardware limitado: útil para investigadores que quieran medir el rendimiento del modelo multimodal de 7B en dispositivos de gama baja antes de escalar a variantes mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: los pesos principales ocupan 5.154.941.280 bytes (unos 5,15 GB) y el lector visual 228.053.632 bytes (unos 228 MB), por lo que se necesita algo más de 5,4 GB de memoria para cargar ambos ficheros.
- GPU recomendadas: no disponible en la información proporcionada.
- Cabe en GPU de consumo: el tamaño de los pesos es compatible con GPUs de consumo con 8 GB o más de VRAM, aunque no se especifican modelos concretos.
- Opciones de despliegue: llama.cpp (formato GGUF), con soporte de proyector multimodal `--mmproj`; también compatible con endpoints.
- Latencia y throughput: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Gemma 4 E4B QAT Q4_0 (este repo) | 7.463.013.674 | no disponible | Apache 2.0 | GGUF | Lector visual Q8_0 sin audio |
| google/gemma-4-E4B-it-qat-q4_0-gguf | no disponible | no disponible | Apache 2.0 | GGUF | Pesos oficiales de Google, incluye lector de 16 bits con audio |
| google/gemma-4-E4B-it-qat-q4_0-unquantized | no disponible | no disponible | Apache 2.0 | safetensors | Modelo base no cuantizado del que se extrajo el lector visual |

No se dispone de datos de benchmarks ni de otros modelos comparables de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- El codificador de audio fue eliminado deliberadamente: el modelo no puede procesar audio.
- El lector visual está cuantizado a Q8_0, lo que introduce un error RMS relativo de hasta 0,0066 frente al lector de 16 bits de Google; puede haber diferencias menores en las descripciones de imágenes.
- No se dispone de información sobre sesgos conocidos, riesgo de alucinación ni limitaciones de idioma.
- La longitud de contexto no está documentada en la información disponible.
- Aunque la licencia declarada es Apache 2.0, la model card enlaza a la licencia específica de Gemma 4 de Google; conviene revisarla antes de un uso comercial.
- Repositorio con 0 descargas y 0 likes: no hay evidencia de validación por parte de la comunidad.
- El autor del repositorio no es Google; es una redistribución de pesos oficiales, por lo que la responsabilidad sobre el modelo recae en el usuario.
- Para producción, verificar la integridad de los ficheros mediante los SHA-256 indicados en la model card.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/characteragent/gemma-4-E4B-it-qat-q4_0-gguf
- Modelo base QAT Q4_0 de Google: https://huggingface.co/google/gemma-4-E4B-it-qat-q4_0-gguf
- Modelo base no cuantizado: https://huggingface.co/google/gemma-4-E4B-it-qat-q4_0-unquantized
- Licencia de Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- llama.cpp: https://github.com/ggerganov/llama.cpp
