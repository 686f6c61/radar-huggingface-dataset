# jmtl/hk-cantonese-cc0-qwen3-tts-GGUF

## Resumen

hk-cantonese-cc0 es un modelo de síntesis de voz (text-to-speech) especializado en cantonés de Hong Kong, publicado por el usuario jmtl. Se trata de una conversión a formato GGUF del modelo Qwen3-TTS 12Hz de 1.7B parámetros, afinado con una única voz donante femenina denominada `hk_voice_343`. El modelo base es el tokenizador Qwen3-TTS-Tokenizer-12Hz de Qwen (Apache-2.0), sobre el que se ha entrenado un adaptador para producir habla en cantonés a partir de texto.

El objetivo del modelo es ofrecer una voz cantonesa de calidad en un runtime ligero y sin dependencias de Python ni PyTorch, mediante el motor qwen3-tts.cpp. Esta versión GGUF (v0.0.5, publicada el 25 de octubre de 2026) incluye cuantizaciones q8_0 y q4_0, y permite su uso en CPU de escritorio. Es relevante para desarrolladores que necesitan TTS cantonés local, reproducible y con licencia permisiva, sin depender de infraestructura de GPU.

El modelo tiene 1.916.676.352 parámetros totales según los pesos en safetensors, y el repositorio ocupa 6,3 GB. Soporta los idiomas yue (cantonés) y zh (chino). Su pipeline es text-to-speech y se distribuye bajo licencia Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer TTS basado en Qwen3-TTS 12Hz (tokenizador de audio + talker) |
| Parametros totales | 1.916.676.352 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | q8_0, q4_0 (talker y code predictor en Q4_0; heads, embeddings y norms en q8_0) |
| Idiomas soportados | yue (cantonés), zh (chino) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (tambien tflite y ggml segun tags) |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura Qwen3-TTS de 12Hz, compuesta por un tokenizador de audio (Qwen3-TTS-Tokenizer-12Hz) y un componente generador ("talker") con predictor de código. La conversión GGUF mantiene los bloques transformer del talker y del code predictor cuantizados, mientras que las cabezas, tablas de embeddings y normas permanecen en q8_0. El codec es una conversión sin modificaciones del tokenizador original de Qwen, incluido para que el repositorio sea autocontenido.

El entrenamiento se realizó mediante una receta pública reproducible (qwen3-tts-cantonese-recipe, tag v0.0.5) que entrena, fusiona, hornea y convierte en una sola pasada. Se usó una única voz donante femenina y datos de entrenamiento nuevos respecto a v0.0.1, con limpieza y chunks de hasta 45 caracteres. No se especifica el número de tokens de entrenamiento ni la composición exacta del dataset. No se menciona RLHF ni DPO. La innovación destacable es la reproducibilidad byte a byte: la receta regenera el md5 del archivo GGUF a partir de los mismos clips de entrada. También se ofrece un preset de control emocional (emotion steering) mediante capas 21-25 y escala 0.1875, aplicable solo en el runtime ggtts.

## Capacidades

- Síntesis de voz en cantonés de Hong Kong a partir de texto, con una voz femenina única (`hk_voice_343`).
- Generación de audio en formato FLAC mediante el runtime qwen3-tts.cpp o ggtts.
- Procesamiento de texto por chunks de hasta 45 caracteres para párrafos largos.
- Control emocional opcional (enfado, miedo, tristeza) mediante presets de steering en ggtts.
- Ejecución sin Python ni PyTorch, en CPU de escritorio.
- Soporte de cuantización q4_0 para mayor velocidad y menor tamaño.
- No se documentan capacidades de tool calling, agentes, visión ni audio de entrada.

## Casos de uso

- Síntesis de voz para aplicaciones de accesibilidad en cantonés: el modelo permite convertir texto a audio en dispositivos sin GPU, gracias a su formato GGUF y su ejecución en CPU con qwen3-tts.cpp.
- Generación de audiolibros o contenido narrado en cantonés: con chunks de hasta 45 caracteres y una voz consistente, se pueden producir párrafos completos de forma reproducible.
- Integración en asistentes conversacionales locales: al no requerir Python ni PyTorch, puede embeberse en pipelines de escritorio o sistemas embebidos con requisitos mínimos.
- Pruebas de calidad y evaluación de TTS: la receta reproducible y los samples con Jyutping permiten comparar versiones y validar pronunciación con hablantes nativos.
- Creación de contenido educativo para aprendizaje de cantonés: la voz puede leer textos con pronunciación controlada y servir de referencia auditiva.
- Prototipado de interfaces de voz en aplicaciones de Hong Kong: el modelo ofrece una voz local con licencia Apache-2.0, adecuada para demos y productos internos.
- Investigación en adaptación de voces: el adaptador y la receta pública permiten experimentar con nuevas voces donantes y comparar resultados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card incluye una comparación cualitativa entre v0.0.5 y v0.0.1: en una prueba ciega con un oyente nativo, v0.0.5 fue preferido 15 párrafos frente a 8, y su rango de sonoridad es 1,4 dB más estrecho. Para la cuantización q4_0, se reporta una generación aproximadamente 1,45 veces más rápida en CPU de escritorio (4 hilos, 30 líneas reservadas: 68,7 frente a 99,9 ms por frame) y un tamaño un 35% menor, sin texto descartado. En una prueba A/B ciega de 12 pares, el oyente nativo prefirió q8_0 cuatro veces, q4_0 dos veces y no notó diferencia en seis.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en CPU; en GPU no se especifica. El archivo q8_0 del talker ocupa 2,0 GB y el q4_0 1,3 GB; el tokenizador 278 MB.
- GPU recomendadas: no disponible; el modelo está diseñado para ejecución en CPU mediante qwen3-tts.cpp.
- Cabe en GPU de consumo: no se documenta soporte GPU; el runtime principal es CPU.
- Opciones de despliegue: qwen3-tts.cpp (commit 16bb5afcd06311031c72a8488f8d59660dc2fb46) y ggtts (runtime con soporte de steering). Otros runtimes GGUF necesitan soporte Q4_0 para el archivo q4_0.
- Latencia y throughput estimados: en CPU de escritorio con 4 hilos, 68,7 ms por frame con q4_0 y 99,9 ms por frame con q8_0 (30 líneas reservadas).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| hk-cantonese-cc0-qwen3-tts-GGUF | 1.916.676.352 | no disponible | yue, zh | Apache-2.0 | GGUF | Voz única cantonesa, CPU, reproducible |
| Qwen3-TTS Cantonese (jmtl/hk-cantonese-cc0-qwen3-tts) | no disponible | no disponible | yue, zh | Apache-2.0 | safetensors (adaptador) | Versión adaptador del mismo modelo, requiere Python/PyTorch |
| Kitten-TTS 2 Cantonese QAT (jmtl/hk-cantonese-cc0-kitten-tts-2-qat) | no disponible | no disponible | yue, zh | no disponible | no disponible | Alternativa cantonesa del mismo autor, cuantización QAT |
| Qwen3-TTS-Tokenizer-12Hz (Qwen) | no disponible | no disponible | zh, multi | Apache-2.0 | safetensors | Tokenizador base, no es un TTS completo |

## Limitaciones y advertencias

- Una sola voz donante (`hk_voice_343`), sin variedad de hablantes ni control de género o edad.
- Entrenado específicamente para cantonés de Hong Kong; el soporte de chino estándar (zh) no está detallado y puede ser limitado.
- Riesgo de pronunciación incorrecta en caracteres con lecturas vernáculas frente a literarias (por ejemplo, 爭 zaang1 frente a zang1), como se documenta en los samples.
- El control emocional solo funciona en el runtime ggtts; otros runtimes GGUF no pueden aplicar los presets.
- El archivo q4_0 requiere soporte Q4_0 en el runtime; no todos los motores GGUF lo admiten.
- No se documentan sesgos específicos, pero al ser una voz única y un dataset limitado, puede reflejar sesgos del hablante donante.
- Riesgo de alucinación no aplica de forma directa a TTS, pero puede haber errores de prosodia o lectura en textos ambiguos.
- Licencia Apache-2.0 permite uso comercial, pero se debe conservar el aviso de licencia y atribución.
- No se especifican requisitos de contexto ni límites de longitud de texto más allá de los chunks de 45 caracteres recomendados.
- La versión v0.0.1 sigue disponible en el tag `v0.0.1`; la v0.0.5 es la actual.

## Enlaces

- Hugging Face: https://huggingface.co/jmtl/hk-cantonese-cc0-qwen3-tts-GGUF
- Modelo principal (adaptador): https://huggingface.co/jmtl/hk-cantonese-cc0-qwen3-tts
- Presets de emoción: https://huggingface.co/jmtl/hk-cantonese-cc0-qwen3-tts-emotion-steering
- Kitten-TTS 2 Cantonese QAT: https://huggingface.co/jmtl/hk-cantonese-cc0-kitten-tts-2-qat
- Kitten-TTS 2 Cantonese QAT GGUF: https://huggingface.co/jmtl/hk-cantonese-cc0-kitten-tts-2-qat-GGUF
- Runtime qwen3-tts.cpp: https://github.com/Danmoreng/qwen3-tts.cpp
- Runtime ggtts: https://github.com/dandelion-love/ggtts
- Receta de entrenamiento: https://github.com/dandelion-love/qwen3-tts-cantonese-recipe
- Tokenizador base: https://huggingface.co/Qwen/Qwen3-TTS-Tokenizer-12Hz
- ToJyutping: https://pypi.org/project/ToJyutping/
- Samples: https://huggingface.co/jmtl/hk-cantonese-cc0-qwen3-tts/tree/main/samples
- arXiv: 2601.15621
