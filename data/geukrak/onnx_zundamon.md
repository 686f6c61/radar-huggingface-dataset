# Geukrak/onnx_zundamon

## Resumen

`Geukrak/onnx_zundamon` es una conversión a ONNX y safetensors del modelo de síntesis de voz `zunzunpj/zundamon_GPT-SoVITS`, orientada al programa Voiceger desarrollado por zunzun99 y yh00722. El repositorio no entrena un modelo nuevo: empaqueta los componentes GPT y VITS del sistema SoVITS original en formato ONNX para permitir un pipeline de inferencia completo sin dependencias de PyTorch, y convierte los codificadores BERT y HuBERT a safetensors para carga sin copia y mayor seguridad.

El modelo produce voz sintética con la identidad de Zundamon, un personaje de VOICEVOX, y admite texto en japonés, coreano e inglés. Es relevante para quien quiera desplegar TTS ligero con el stack de ONNX Runtime en lugar de la cadena original de SoVITS, aunque el propio autor advierte de que el repositorio está desactualizado y en proceso de optimización.

El tamaño del repositorio es de 3,1 GB y la licencia declarada en Hugging Face es AGPL-3.0, con la salvedad de que los pesos ajustados de GPT y VITS conservan una licencia personalizada del proyecto Zundamon.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline TTS SoVITS: GPT (modelo autorregresivo de tokens acústicos) + VITS (vocoder/generador), con BERT y HuBERT como codificadores de texto y audio |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el repositorio distribuye pesos ONNX y safetensors sin cuantizar según la información disponible) |
| Idiomas soportados | japonés (ja), coreano (ko), inglés (en) |
| Licencia | AGPL-3.0 para la conversión; licencia personalizada para los pesos GPT y VITS ajustados (https://zunko.jp/con_ongen_kiyaku.html) |
| Formato de pesos | ONNX (GPT y VITS), safetensors (BERT y HuBERT) |

## Arquitectura y entrenamiento

La arquitectura subyacente es SoVITS en su variante GPT-SoVITS, un sistema de TTS de dos etapas: un modelo GPT genera tokens acústicos a partir de la representación textual y un modelo VITS sintetiza la forma de onda. Los codificadores BERT y HuBERT aportan representaciones semánticas de texto y de referencia de voz respectivamente. Esta conversión no aporta entrenamiento nuevo: hereda los pesos ajustados de `zunzunpj/zundamon_GPT-SoVITS`.

La innovación del repositorio es de ingeniería de despliegue, no de modelado: exportación de GPT y VITS a ONNX para ejecución con ONNX Runtime y conversión de BERT y HuBERT a safetensors para carga de copia cero. No se detallan en la información disponible el volumen de datos de entrenamiento, la composición del corpus ni si hubo etapas de RLHF o DPO.

## Capacidades

- Síntesis de voz (text-to-speech) con la identidad vocal de Zundamon.
- Soporte multilingüe de entrada en japonés, coreano e inglés.
- Inferencia completa en ONNX Runtime para GPT y VITS, sin requerir PyTorch en el pipeline principal.
- Carga de BERT y HuBERT en safetensors con copia cero.
- Integración prevista con el programa Voiceger.
- No se documentan capacidades de clonación de voz arbitraria, control de emociones, tool calling ni razonamiento multi-paso.

## Casos de uso

- Doblaje y locución de vídeos cortos: generar pistas de voz en japonés, coreano o inglés para contenido de YouTube o redes, usando el pipeline ONNX para reducir dependencias y tiempos de arranque.
- Integración en Voiceger: sustituir la cadena original de SoVITS por los artefactos ONNX y safetensors de este repositorio dentro del flujo del programa de zunzun99 y yh00722.
- Asistentes conversacionales con voz de personaje: conectar la salida de un LLM a este TTS para respuestas habladas en aplicaciones de escritorio o web, aprovechando ONNX Runtime como backend portable.
- Prototipado de videojuegos y novelas visuales: generar líneas de diálogo de un personaje concreto sin depender de servicios en la nube, siempre que se respete la licencia de los pesos.
- Accesibilidad y lectura en voz alta: sintetizar texto en japonés o coreano para usuarios con discapacidad visual en aplicaciones locales.
- Evaluación comparativa de backends TTS: medir latencia y throughput de ONNX Runtime frente a la implementación original de PyTorch en el mismo hardware.
- Investigación en conversión de modelos: usar el repositorio como referencia de exportación de un sistema GPT-SoVITS a ONNX y safetensors.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible; el repositorio ocupa 3,1 GB en disco entre ONNX y safetensors, lo que da una cota inferior aproximada para cargar todos los componentes en memoria.
- GPU recomendadas: no especificadas por el autor; al ejecutarse con ONNX Runtime puede usar CPU o GPU compatibles con los execution providers de ONNX Runtime.
- GPU de consumo: no se confirma compatibilidad ni requisitos mínimos en la información disponible.
- Despliegue: ONNX Runtime como backend principal; el pipeline de Transformers aparece como librería declarada, pero no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplicables a un TTS de este tipo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Idiomas | Formato | Licencia | Contexto |
|---|---|---|---|---|---|
| Geukrak/onnx_zundamon | TTS GPT-SoVITS convertido | ja, ko, en | ONNX + safetensors | AGPL-3.0 (conversión) y licencia personalizada (pesos) | no disponible |
| zunzunpj/zundamon_GPT-SoVITS | TTS GPT-SoVITS original | no disponible en la información | no disponible | no disponible | no disponible |
| VOICEVOX (Zundamon) | TTS con voces de personaje | ja | no disponible | licencias por personaje | no disponible |

La comparación con alternativas fuera del ecosistema Zundamon no está disponible en la información proporcionada.

## Limitaciones y advertencias

- El autor indica que el repositorio está desactualizado y sujeto a mejoras y optimización en curso.
- La licencia de los pesos GPT y VITS ajustados es personalizada y remite a los términos del proyecto Zundamon; la AGPL-3.0 solo cubre la conversión, por lo que el uso comercial exige revisar ambas licencias.
- Solo se declaran tres idiomas; no hay datos sobre calidad por idioma ni sobre acentos o variedades regionales.
- Riesgo de artefactos y alucinaciones acústicas propio de los sistemas TTS autorregresivos; no se documentan métricas de inteligibilidad.
- No se especifican sesgos de voz, rango de edades ni cobertura de hablantes.
- No hay información sobre límites de longitud de texto de entrada ni sobre el comportamiento con contextos largos.
- El número de descargas (2) y de likes (1) es muy bajo, lo que sugiere poca validación comunitaria.
- No se documentan requisitos mínimos de hardware ni latencias, lo que dificulta planificar producción.

## Enlaces

- Hugging Face: https://huggingface.co/Geukrak/onnx_zundamon
- Modelo base: https://huggingface.co/zunzunpj/zundamon_GPT-SoVITS
- Repositorio bifurcado del autor: https://github.com/dodo701/voiceger_v2/tree/main
- Repositorio original de Voiceger: https://github.com/zunzun999/voiceger_v2
- Sitio oficial del programa Voiceger: https://zunko.jp/
- Licencia de los pesos: https://zunko.jp/con_ongen_kiyaku.html
