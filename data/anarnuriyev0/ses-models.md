# anarnuriyev0/ses-models

## Resumen

Ses speech models es una colección de tres modelos Whisper convertidos al formato ggml para su uso con whisper.cpp, publicada por el usuario anarnuriyev0 y empleada por la aplicación de dictado offline Ses para Windows. No se trata de un modelo nuevo: los pesos originales no se han reentrenado ni modificado, solo se han convertido desde safetensors a ggml f16 y se han cuantizado (q5_0 o q8_0), lo que reduce el tamaño de los ficheros aproximadamente cinco veces.

La colección cubre tres funciones complementarias. El modelo principal es un fine-tune de whisper-large-v3-turbo para azerbaiyano (ggml-turbo-az-q5_0.bin, 547 MB), derivado de hasan0v/whisper-turbo-az. Se acompaña de un modelo pequeño también especializado en azerbaiyano (ggml-small-az-q5_0.bin, 167 MB) y de whisper-base original cuantizado en q8_0 (78 MB), que se utiliza exclusivamente para detección de idioma entre azerbaiyano, inglés y ruso.

Su relevancia es práctica: ofrece transcripción de voz offline en hardware de consumo, con calidad medida (16,5 % de WER en azerbaiyano para el modelo turbo) y latencias de 165 ms por frase en una RTX 5060 Ti mediante Vulkan. Es un ejemplo de empaquetado de modelos de reconocimiento de voz para aplicaciones de escritorio sin dependencia de la nube.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper de OpenAI) |
| Parametros totales | no disponible (los ficheros son cuantizaciones: 547 MB turbo, 167 MB small, 78 MB base) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (Whisper procesa ventanas de audio de 30 s) |
| Tipos de cuantizacion | q5_0 (turbo y small), q8_0 (base) |
| Idiomas soportados | azerbaiyano (az), ingles (en), ruso (ru) |
| Licencia | Apache-2.0 |
| Formato de pesos | ggml (.bin) para whisper.cpp |
| Tamano del repo | 0,8 GB |
| Libreria | whisper.cpp (v1.9.6 para la conversion) |
| Modelos base | hasan0v/whisper-turbo-az, LocalDoc/azerbaijani-whisper-small, openai/whisper-base |

## Arquitectura y entrenamiento

Los tres ficheros son versiones cuantizadas de modelos Whisper existentes, una arquitectura transformer encoder-decoder diseñada para reconocimiento automático de voz. El modelo turbo deriva de openai/whisper-large-v3-turbo (licencia MIT) a través de LocalDoc/azerbaijani-whisper-turbo y del fine-tune posterior hasan0v/whisper-turbo-az (Apache-2.0). El modelo small deriva de openai/whisper-small mediante el fine-tune LocalDoc/azerbaijani-whisper-small. El modelo base es openai/whisper-base sin modificaciones, empleado para detección de idioma.

No se ha realizado ningún entrenamiento ni ajuste adicional en esta publicación. El proceso documentado con whisper.cpp v1.9.6 consiste en convertir los pesos de Hugging Face safetensors a ggml f16 mediante convert-h5-to-ggml.py, usando los ficheros de tokenizador de los repositorios openai/whisper correspondientes, y después cuantizar con whisper-quantize a q5_0 o q8_0. Los cambios declarados se limitan a la conversión de formato y la cuantización; no hay datos sobre el volumen o composición del dataset de los fine-tunes originales.

## Capacidades

- Transcripción de voz a texto en azerbaiyano con el modelo turbo (calidad medida de 16,5 % de WER) y con el modelo small (31,3 % de WER).
- Detección de idioma entre azerbaiyano, inglés y ruso mediante el modelo base q8_0 (93 aciertos de 104 clips).
- Ejecución totalmente offline: los pesos ggml están pensados para inferencia local con whisper.cpp, sin llamadas a servicios externos.
- Compatibilidad con aceleración por GPU mediante Vulkan en whisper.cpp (mediciones realizadas en una RTX 5060 Ti).
- No soporta tool calling, function calling ni razonamiento multi-paso: es exclusivamente un modelo de reconocimiento de voz.
- No dispone de modo thinking, visión ni audio más allá de la transcripción de voz.

## Casos de uso

- Dictado por voz en escritorio Windows: es el escenario original de la app Ses; el modelo turbo q5_0 permite transcribir frases en unos 165 ms en una GPU de consumo, con un flujo de trabajo offline y sin latencia de red.
- Transcripción de reuniones y notas de voz en azerbaiyano: el modelo turbo mantiene el WER del original en PyTorch (16,5 %) tras la cuantización, por lo que es adecuado para generar actas o resúmenes a partir de audio grabado.
- Subtitulado de contenido audiovisual en azerbaiyano, inglés y ruso: la detección de idioma con el modelo base (93/104 aciertos) permite enrutar cada clip al modelo adecuado antes de transcribir.
- Aplicaciones de accesibilidad: integración en herramientas de entrada por voz para usuarios con movilidad reducida, ejecutándose en local y sin enviar audio a terceros.
- Procesamiento por lotes de archivos de audio en servidores modestos: el modelo small q5_0 (167 MB, 119 ms por frase) ofrece un equilibrio entre velocidad y calidad para volúmenes altos donde el turbo no es necesario.
- Prototipado y evaluación de ASR para lenguas de bajos recursos: la colección permite comparar directamente turbo frente a small en azerbaiyano con los mismos pesos cuantizados y medir el impacto de la cuantización.
- Integración en pipelines de whisper.cpp: al ser ficheros ggml estándar, se pueden cargar con la CLI de whisper.cpp o con bindings de la librería en aplicaciones C/C++ y Rust.

## Benchmarks y rendimiento

Datos medidos por el autor sobre 30 frases de prueba en azerbaiyano con decodificación greedy:

| Modelo | WER | Tiempo mediano por frase (Vulkan, RTX 5060 Ti) |
|---|---|---|
| Turbo AZ q5_0 | 16,5 % (igual que el original en PyTorch) | 165 ms |
| Small AZ q5_0 | 31,3 % | 119 ms |

Detección de idioma (Base q8_0, entre az/en/ru sobre 104 clips): 93/104 correctos, idéntico al original en PyTorch.

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible, ya que no aplican a un modelo ASR.

## Requisitos de hardware

- VRAM estimada: el fichero turbo q5_0 ocupa 547 MB en disco, por lo que la inferencia cabe holgadamente en GPUs con 2 GB o más de VRAM; el small q5_0 (167 MB) y el base q8_0 (78 MB) requieren cantidades aún menores.
- GPU recomendadas: cualquier GPU compatible con Vulkan o CUDA en whisper.cpp; las mediciones del autor se hicieron en una RTX 5060 Ti. Para uso en servidor, A100 o H100 no aportan ventaja significativa dado el tamaño reducido de los modelos.
- Cabe en GPU de consumo: sí, en cualquier GPU moderna con al menos 2 GB de VRAM; también puede ejecutarse en CPU.
- Opciones de despliegue: whisper.cpp (CLI y bindings), con soporte de backend Vulkan, CUDA, Metal o CPU. No está pensado para vLLM, TGI ni Ollama, que no soportan el formato ggml de Whisper.
- Latencia y throughput: 165 ms por frase (turbo) y 119 ms por frase (small) en RTX 5060 Ti con Vulkan, según las mediciones del autor.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | WER azerbaiyano | Licencia | Formato |
|---|---|---|---|---|---|
| Ses turbo AZ q5_0 | large-v3-turbo cuantizado | az, en, ru (deteccion) | 16,5 % | Apache-2.0 | ggml |
| Ses small AZ q5_0 | whisper-small cuantizado | az, en, ru (deteccion) | 31,3 % | Apache-2.0 | ggml |
| openai/whisper-large-v3-turbo | no disponible en la informacion | multilingue (99 idiomas) | no disponible | MIT | safetensors |
| openai/whisper-base | no disponible en la informacion | multilingue | no disponible | Apache-2.0 | safetensors |

La comparación directa con los originales en PyTorch solo está documentada para el WER del turbo (idéntico, 16,5 %) y para la detección de idioma del base (idéntica, 93/104). No hay datos de WER de los modelos originales de OpenAI en azerbaiyano en la información disponible.

## Limitaciones y advertencias

- Los pesos no se han reentrenado: cualquier sesgo o limitación de los modelos originales (Whisper de OpenAI y los fine-tunes de la comunidad) se hereda sin cambios.
- Riesgo de alucinación inherente a Whisper: puede generar texto plausible en segmentos de silencio o ruido, especialmente con audio de baja calidad.
- El soporte de idiomas se limita a azerbaiyano para la transcripción; inglés y ruso solo están cubiertos por la detección de idioma del modelo base, no por los modelos fine-tuneados.
- La cuantización q5_0 puede degradar ligeramente la calidad en dominios no evaluados; el autor solo verificó 30 frases en azerbaiyano.
- La licencia Apache-2.0 permite uso comercial, pero conviene revisar las licencias de los modelos base encadenados (MIT para whisper-large-v3-turbo) y atribuir a los autores originales, como indica la model card.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación independiente de los resultados declarados.
- No es adecuado para tareas de texto, razonamiento o código: es exclusivamente un modelo ASR.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/anarnuriyev0/ses-models
- Modelo base turbo: https://huggingface.co/hasan0v/whisper-turbo-az
- Fine-tune intermedio turbo: https://huggingface.co/LocalDoc/azerbaijani-whisper-turbo
- Modelo base small: https://huggingface.co/LocalDoc/azerbaijani-whisper-small
- Whisper large-v3-turbo original: https://huggingface.co/openai/whisper-large-v3-turbo
- Whisper small original: https://huggingface.co/openai/whisper-small
- Whisper base original: https://huggingface.co/openai/whisper-base
- Repositorio de whisper.cpp: https://github.com/ggml-org/whisper.cpp
