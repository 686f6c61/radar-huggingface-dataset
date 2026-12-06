# bergetai/ingmar

## Resumen

Ingmar es un modelo de síntesis de voz (text-to-speech) especializado en sueco, desarrollado por Berget AI. Se trata de un ajuste fino del modelo base openbmb/VoxCPM2, un modelo de difusión autorregresivo de 2B parámetros sin tokenizador, sobre el que se ha fusionado un adaptador LoRA entrenado con un audiolibro sueco narrado profesionalmente por un único hablante. El resultado es un reemplazo directo del modelo base: misma arquitectura y mismos cargadores, pero con prosodia sueca natural, incluyendo la erre alveolar y el acento en palabras compuestas que el modelo original no reproduce correctamente.

El modelo resuelve un problema concreto: la mayoría de sistemas TTS multilingües no generan sueco natural. Según la model card, el modelo base fue evaluado frente a Zonos 3 Mini, KugelAudio, Qwen3-TTS y Piper en sueco sin obtener resultados satisfactorios, y Ingmar cubre esa carencia para una voz concreta. La salida es audio mono a 48 kHz mediante el decodificador AudioVAE V2.

Con 2.290.004.544 parámetros y un repositorio de 5 GB, Ingmar se distribuye bajo licencia Apache 2.0 y está disponible tanto en Hugging Face como en la API alojada de Berget AI (servidores en la UE, cumplimiento GDPR y DPA). Está probado en calidad para sueco e inglés; otros idiomas no están oficialmente soportados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Difusión autorregresiva sin tokenizador (VoxCPM2) con decodificador AudioVAE V2 |
| Parametros totales | 2.290.004.544 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible; `max_len` por defecto de 4096 en la generación |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | sueco (sv) e inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Frecuencia de muestreo de salida | 48 kHz mono |
| Modelo base | openbmb/VoxCPM2 |
| Libreria | voxcpm (Python 3.12, torch >= 2.5) |

## Arquitectura y entrenamiento

Ingmar hereda la arquitectura de openbmb/VoxCPM2: un modelo de difusión autorregresivo sin tokenizador de 2B parámetros, que genera audio directamente sin una etapa intermedia de tokens discretos, apoyado en el decodificador AudioVAE V2 para producir la forma de onda a 48 kHz. Sobre los pesos del modelo base se ha fusionado un adaptador LoRA entrenado con un audiolibro sueco narrado profesionalmente por un único hablante; el adaptador por separado está publicado en bergetai/ingmar-lora, junto con los detalles de entrenamiento y notas sobre ROCm.

Los datos de entrenamiento (el audiolibro) se mantienen privados, y la narración fue cedida para entrenamiento de ML sin compensación mediante acuerdo con Berget AI en noviembre de 2026. No se especifican en la información disponible el número de tokens de audio, la composición del dataset ni si hubo etapas de RLHF o DPO. La innovación principal es la adaptación de una arquitectura de difusión AR sin tokenizador a un idioma y una voz concretos mediante LoRA fusionado, manteniendo la compatibilidad total con los cargadores del modelo base.

## Capacidades

- Síntesis de voz (text-to-speech) en sueco con prosodia natural: erre alveolar, acento de palabras compuestas y pausas naturales.
- Síntesis de voz en inglés con calidad probada.
- Control de generación mediante parámetros como `cfg_value` (valor 2.0 en el ejemplo de uso) e `inference_timesteps` (10 en el ejemplo).
- Salida de audio mono a 48 kHz mediante el decodificador AudioVAE V2.
- Voz única de hablante (single speaker), correspondiente al narrador del audiolibro.
- Manejo de pausas mediante saltos de línea a nivel de frase en el texto de entrada.
- Disponibilidad como API alojada con metadatos de procedencia de IA (RIFF `LIST`/`INFO` y cabecera `X-Berget-AI-Generated: true`).
- No se documentan capacidades de tool calling, agentes, visión ni audio de entrada.

## Casos de uso

- Audiolibros y narración: el modelo se entrenó precisamente con un audiolibro narrado profesionalmente, por lo que es adecuado para narrar textos largos en sueco; conviene sintetizar por frases o elevar `max_len` para pasajes extensos.
- Locución para medios y pódcasts: permite generar voces en off en sueco con prosodia natural para vídeos, anuncios o pódcasts, manteniendo una voz consistente de hablante único.
- Accesibilidad y lectura de pantalla: integración en aplicaciones de lectura que necesiten una voz sueca de calidad, con salida a 48 kHz para reproducción clara.
- Asistentes de voz y atención al cliente: la API alojada de Berget AI (UE, GDPR, DPA) permite incorporar la síntesis en flujos conversacionales con requisitos de residencia de datos en Europa.
- Sistemas de megafonía y avisos automatizados: generación de avisos y anuncios en sueco e inglés para transporte, comercio o espacios públicos.
- Localización de contenido: doblaje y sustitución de voz en material audiovisual para las versiones sueca e inglesa, con etiquetado de contenido generado por IA.
- Prototipado de productos de voz: al ser un reemplazo directo del modelo base con los mismos cargadores, permite sustituir VoxCPM2 por Ingmar sin cambios en el código de integración.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona una evaluación cualitativa del modelo base frente a Zonos 3 Mini, KugelAudio, Qwen3-TTS y Piper en sueco, sin cifras numéricas en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 2.290.004.544 parámetros en precisión de 16 bits los pesos ocupan aproximadamente 4,6 GB, por lo que se requiere margen adicional para activaciones y el decodificador.
- GPU recomendadas: no especificadas en la información disponible.
- ¿Cabe en GPU de consumo?: no confirmado; el tamaño del repositorio (5 GB) y el número de parámetros sugieren que podría caber en GPU de consumo con suficiente VRAM, pero no hay confirmación oficial.
- Opciones de despliegue: librería `voxcpm` (`pip install voxcpm soundfile`, Python 3.12, torch >= 2.5) con `VoxCPM.from_pretrained`; API alojada de Berget AI mediante endpoint compatible con `/v1/audio/speech`. No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Ingmar (bergetai) | 2.290.004.544 | sv, en | Apache 2.0 | Hugging Face y API Berget AI | Voz única sueca, LoRA fusionado sobre VoxCPM2 |
| openbmb/VoxCPM2 | 2B (según model card) | multilingüe (no detallado) | Apache 2.0 | Hugging Face | Modelo base; no produce sueco natural según la evaluación citada |
| Zonos 3 Mini | no disponible | no disponible | no disponible | no disponible | Evaluado en sueco sin resultados naturales según la model card |
| Qwen3-TTS | no disponible | no disponible | no disponible | no disponible | Evaluado en sueco sin resultados naturales según la model card |
| Piper | no disponible | no disponible | no disponible | no disponible | Evaluado en sueco sin resultados naturales según la model card |

## Limitaciones y advertencias

- Los números deben escribirse con letras en el texto de entrada ("fyrtiotre" en lugar de "43") para una pronunciación correcta.
- Los saltos de línea a nivel de frase en el texto producen pausas naturales; un formateo inadecuado puede afectar a la prosodia.
- Para textos largos hay que elevar `max_len` (por defecto 4096) o sintetizar frase por frase.
- Solo sueco e inglés están probados en calidad; otros idiomas no están oficialmente soportados.
- Voz única de hablante: no permite seleccionar otras voces.
- Riesgo de uso indebido: no debe emplearse para suplantar al narrador; la model card prohíbe el uso para suplantación de identidad, fraude o desinformación, y exige etiquetar el contenido generado por IA.
- El contenido generado por la API incluye metadatos de procedencia de IA, lo que puede afectar a flujos que requieran audio sin marcas.
- No se dispone de información sobre sesgos, tasas de alucinación o comportamiento fuera de dominio.
- La licencia Apache 2.0 permite uso comercial, pero las restricciones éticas de la model card del modelo base siguen aplicando.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/bergetai/ingmar
- Adaptador LoRA: https://huggingface.co/bergetai/ingmar-lora
- Modelo base: https://huggingface.co/openbmb/VoxCPM2
- Blog de Berget AI con la evaluación: no disponible (enlace no incluido en la información proporcionada)
