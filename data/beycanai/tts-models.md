# beycanai/tts-models

## Resumen

`beycanai/tts-models` es un repositorio agregador de modelos de voz empaquetados para ComfyUI, publicado por el usuario beycanai el 29 de noviembre de 2026 y actualizado el 31 de diciembre del mismo año. No es un modelo entrenado por el autor: reúne pesos procedentes de terceros (Qwen3-TTS en sus variantes 0.6B y 1.7B Base, VoiceDesign y CustomVoice; IndexTTS-2.5; VoxCPM2; ZONOS3-Mini) reorganizados según la estructura de carpetas `models/` de ComfyUI y, en varios casos, reconvertidos a formatos que esa interfaz carga directamente.

El problema que resuelve es de integración y distribución: cada familia de TTS se instala de forma distinta, con precisiones y convenciones de nombres heterogéneas. El repositorio unifica la descarga en un único `hf download` (105,6 GB en total) y ofrece pesos `model_int8_convrot.safetensors`, con las capas Linear de los bloques transformer cuantizadas a int8 en el formato ConvRot de ComfyUI, además de tokenizadores de voz reempaquetados en bf16. La ejecución requiere el nodo personalizado ComfyUI-BCVideoNodes, que según el autor aporta un runtime compartido con aceleraciones de 2 a 9 veces respecto al código oficial de cada modelo.

Es relevante porque convierte una colección dispersa de modelos de síntesis de voz, reconocimiento de habla y alineamiento forzado en un paquete reproducible, con licencias y avisos preservados en `licenses/`. Para un desarrollador que quiera evaluar TTS local en ComfyUI sin resolver dependencias por su cuenta, el repositorio evita trabajo de integración, aunque no aporta métricas ni documentación técnica propia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (el repositorio agrupa modelos de distintas familias: Qwen3-TTS, IndexTTS-2.5, VoxCPM2 y ZONOS3-Mini, sin detallar arquitectura interna) |
| Parametros totales | 0,6B y 1,7B en las variantes Qwen3-TTS; no disponible para el resto |
| Parametros activos | No disponible (no se indica si alguna familia es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | int8 ConvRot (capas Linear de los bloques transformer, formato ComfyUI); bfloat16; float32 en el decoder de audio VoxCPM2 |
| Idiomas soportados | No disponible en la model card; hay adaptaciones específicas para turco (un modelo Qwen3-TTS 0.6B y una LoRA), lo que sugiere soporte orientado al turco en esas variantes |
| Licencia | other (licencia del repositorio); cada fichero conserva la licencia de su fuente: Apache-2.0 para Qwen3-TTS, VoxCPM2 y el modelo turco, y MIT para la LoRA de hcfk |
| Formato de pesos | safetensors (bf16, int8 ConvRot y fp32 según el fichero); librería declarada: diffusion-single-file |

## Arquitectura y entrenamiento

El repositorio no entrena ningún modelo, por lo que no existen datos propios de tokens de entrenamiento, composición del dataset ni procesos de RLHF o DPO. Lo que documenta la model card es el emplazamiento de cada conjunto de pesos: carpetas con el nombre del repositorio de origen (`Owner--Name`) que contienen los ficheros con sus nombres originales, salvo que el nombre del peso indica la precisión de sus tensores (por ejemplo, `model_bf16.safetensors`) y una subción explícita en la tabla cuando se ha modificado.

Las modificaciones aplicadas son de tres tipos: fusión de ficheros shardeados en uno solo (el modelo `erkamk/qwen3-0.6b-tr`, procedente de dos safetensors float32, se une y se pasa a bfloat16), conversión de `audiovae.pth` a safetensors sin alterar los tensores, y cuantización a int8 ConvRot de las capas Linear de los bloques transformer en el formato nativo de ComfyUI. El autor declara que la calidad se mantiene y que su runtime compartido reduce el coste de inferencia respecto al código oficial, pero no publica la metodología dentro de la model card.

## Capacidades

- Síntesis de voz (text to speech) mediante Qwen3-TTS en cuatro variantes de 12 Hz: Base, VoiceDesign y CustomVoice en 0,6B y 1,7B.
- Diseño de voz y voz personalizada en las variantes VoiceDesign y CustomVoice, con tokenizador de voz separado en bf16.
- Síntesis multilingüe en VoxCPM2 (openbmb), con decoder de audio independiente en fp32.
- Reconocimiento automático de habla (etiqueta `automatic-speech-recognition`) y alineamiento forzado, según la descripción general del repositorio.
- Conversión de voz y separación de fuentes, mencionadas en la descripción del grupo de modelos.
- TTS en turco: modelo Qwen3-TTS 0.6B entrenado sobre el corpus Kiraat y LoRA `hcfk/qwen3-tts-turkish` sobre Qwen3-TTS 0.6B-Base, entrenada con el Turkish Speech Corpus de ISSAI.
- Integración directa con ComfyUI mediante el nodo ComfyUI-BCVideoNodes y descarga automática de modelos en el primer uso.

## Casos de uso

- Doblaje y locución en ComfyUI: usar Qwen3-TTS VoiceDesign para generar voces a medida y Base para clonar voces de referencia, encadenando los nodos en un flujo de vídeo con BCVideoNodes sin salir de la interfaz.
- Síntesis en turco para producto local: emplear `erkamk--qwen3-0.6b-tr` o la LoRA `hcfk--qwen3-tts-turkish` sobre Qwen3-TTS 0.6B-Base para generar audio turco con un modelo ajustado sobre corpus específico, algo que las variantes genéricas no garantizan.
- Generación de narración por lotes en un estudio de contenido: el repositorio descarga los pesos una vez con `hf download` y los ejecuta con un runtime compartido que, según el autor, es de 2 a 9 veces más rápido que el código oficial, lo que reduce el tiempo por episodio en volúmenes altos.
- Transcripción y subtitulado: la inclusión de modelos de reconocimiento de habla y alineamiento forzado permite obtener marcas temporales a nivel de palabra dentro del mismo flujo de ComfyUI que produce el vídeo.
- Limpieza de audio para formación de voces: los modelos de conversión de voz y separación de fuentes del repositorio se pueden aplicar antes de clonar una voz, aislando la locución de música o ruido de fondo.
- Evaluación comparativa de modelos TTS: al reunir Qwen3-TTS, IndexTTS-2.5, VoxCPM2 y ZONOS3-Mini sobre un mismo runtime, el repositorio permite comparar la misma frase con distintos motores sin reconstruir el entorno para cada uno.
- Prototipado de asistentes de voz en local: desplegar Qwen3-TTS 0.6B en cuantización int8 ConvRot en una estación de trabajo para iterar sobre guiones sin coste de API.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite a un artículo externo en Civitai donde el autor afirma aceleraciones de 2 a 9 veces con la misma calidad, pero no se detallan las métricas, el hardware ni los conjuntos de evaluación en la información proporcionada.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita. Como referencia de orden de magnitud, Qwen3-TTS 0.6B en bfloat16 ocupa aproximadamente 1,2 GB de pesos y la versión de 1,7B unos 3,4 GB; la cuantización int8 ConvRot reduce la parte correspondiente a las capas Linear de los bloques transformer, no el resto del grafo.
- El repositorio completo pesa 105,6 GB, por lo que se recomienda descargar únicamente las subcarpetas de la familia que se vaya a usar en lugar del snapshot completo.
- GPU recomendadas: no disponible. No se indica hardware de referencia en la documentación.
- Cabe en GPU de consumo: plausible para las variantes Qwen3-TTS de 0,6B y 1,7B según los tamaños de pesos indicados, pero no confirmado en la model card.
- Opciones de despliegue: ComfyUI con el nodo personalizado ComfyUI-BCVideoNodes; descarga mediante `hf download`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. Solo se afirma la relación de 2 a 9 veces frente al código oficial, sin cifras absolutas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| beycanai/tts-models (Qwen3-TTS 0.6B/1.7B) | 0,6B y 1,7B en las variantes Qwen3-TTS | No disponible | Apache-2.0 por fichero | Hugging Face, empaquetado para ComfyUI |
| Qwen/Qwen3-TTS-12Hz-1.7B-Base | 1,7B | No disponible | Apache-2.0 | Repositorio original de Qwen |
| openbmb/VoxCPM2 | No disponible | No disponible | Apache-2.0 | Repositorio original de openbmb |
| Zyphra/ZONOS3-Mini-hf | No disponible | No disponible | No disponible en la información | Repositorio original de Zyphra |

La comparativa relevante en el ámbito de TTS de código abierto incluiría también IndexTTS 2.5, presente en el repositorio pero sin ficha detallada en la información disponible. En parámetros y contexto no hay datos suficientes para establecer una comparación cuantitativa entre alternativas; la diferencia observable se limita al empaquetado y a las herramientas de ejecución.

## Limitaciones y advertencias

- El repositorio no entrena modelos: no hay informes de sesgos, evaluación de calidad ni comparativas propias más allá de la afirmación de aceleración en un artículo externo.
- La model card está truncada en el apartado de ZONOS3-Mini, por lo que no se conoce la licencia de esa familia ni la descripción completa de sus ficheros.
- La licencia del repositorio es `other` y cada fichero conserva la de su fuente. Antes de uso comercial hay que verificar individualmente la licencia Apache-2.0 o MIT del fichero concreto y revisar las notas en `licenses/`.
- No se especifican los idiomas soportados por cada modelo; las únicas referencias a idioma son las adaptaciones al turco.
- El tamaño total de 105,6 GB implica un coste de almacenamiento y descarga considerable si se baja el snapshot completo.
- El funcionamiento depende del nodo ComfyUI-BCVideoNodes y del formato int8 ConvRot propio de ComfyUI, lo que reduce la portabilidad a otros entornos de inferencia.
- Riesgo de alucinación y artefactos de audio: no hay evaluación publicada de robustez en textos largos, números o nombres propios.
- Las afirmaciones de aceleración proceden del autor y no van acompañadas de metodología ni de hardware de referencia dentro de la información disponible.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/beycanai/tts-models
- Nodo personalizado ComfyUI-BCVideoNodes: https://github.com/0xBeycan/ComfyUI-BCVideoNodes
- Artículo con benchmarks y muestras: https://civitai.com/articles/42731/a-tts-core-for-comfyui-qwen3-tts-indextts-25-voxcpm2-and-zonos3-mini-2-9-faster
- Corpus Kiraat (turco, usado por `erkamk/qwen3-0.6b-tr`): https://huggingface.co/serdarcaglar/kiraat
