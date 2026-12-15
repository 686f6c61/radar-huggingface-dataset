# ling0322/libwaifu-cosyvoice-3

## Resumen

libwaifu-cosyvoice-3 es un paquete derivado de Fun-CosyVoice3-0.5B-2512, un modelo de texto a voz (TTS) con clonación de voz desarrollado originalmente por FunAudioLLM y reconvertido por el usuario ling0322 al formato de paquete que lee la librería libwaifu. El modelo recibe unos segundos de audio de una persona y una frase de texto, y devuelve esa frase pronunciada con la voz de la persona a 24 kHz. Está pensado para integrarse en pipelines de síntesis de voz sin dependencias externas: un único manifiesto agrupa el modelo de lenguaje, el flujo DiT, el vocoder HiFT, el tokenizador S3Tokenizer v3 y el extractor de hablante CAMPPlus.

La arquitectura combina un modelo de lenguaje Qwen2-0.5B que genera tokens de habla con un flujo DiT (diffusion transformer) que convierte esos tokens en mel-espectrogramas, y un vocoder HiFT que produce la onda final. El paquete ocupa 2,8 GB en disco con 1.109 millones de parámetros, almacenando el modelo de lenguaje y el DiT en media precisión (fp16) y el resto en float32. Soporta diez idiomas (chino, inglés, francés, español, japonés, coreano, italiano, ruso y alemán) y se distribuye bajo licencia Apache 2.0.

Su relevancia radica en que ofrece una implementación ligera y autocontenida de clonación de voz zero-shot, con un rendimiento en GPU significativamente mejor que la versión float32 original (5,9 ms por token frente a 12,8 ms en el modelo de lenguaje; 339 ms frente a 861 ms para generar 11,9 s de audio en el flujo), lo que facilita su despliegue en entornos de producción con requisitos de latencia estrictos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida: modelo de lenguaje Qwen2-0.5B (generación de tokens de habla) + flujo DiT (diffusion transformer) + vocoder HiFT + S3Tokenizer v3 + CAMPPlus (extractor de hablante) |
| Parametros totales | 1.109 millones |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | fp16 (modelo de lenguaje y DiT), float32 (flujo de condición, vocoder HiFT, S3Tokenizer v3, CAMPPlus) |
| Idiomas soportados | zh, en, fr, es, ja, ko, it, ru, de |
| Licencia | Apache 2.0 |
| Formato de pesos | Paquete libwaifu (manifiesto YAML `cosyvoice3.yaml` con pesos en dos partes; no usa safetensors ni GGUF) |

## Arquitectura y entrenamiento

El modelo es una adaptación del pipeline Fun-CosyVoice3-0.5B-2512, que consta de cinco componentes encadenados: un modelo de lenguaje Qwen2-0.5B que opera sobre tokens de habla (con `speech_embedding` y `llm_decoder`), un flujo DiT (`decoder.estimator`) que transforma esos tokens en mel-espectrogramas mediante difusión, un vocoder HiFT que sintetiza la onda de audio, el tokenizador S3Tokenizer v3 y el extractor de hablante CAMPPlus para la clonación de voz. El paquete almacena el modelo de lenguaje y el DiT en fp16, mientras que el flujo de condición (embedding de tokens, capa look-ahead, proyección de hablante y ruido fijo), el vocoder HiFT y los módulos de tokenización y extracción de hablante se mantienen en float32 porque requieren mayor precisión numérica (el vocoder integra el pitch a fase más allá de lo que fp16 puede representar).

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en el modelo original. La innovación técnica destacable es la conversión a un formato de paquete único con un manifiesto que integra todos los componentes, eliminando la necesidad de descargar archivos adicionales. Según las pruebas del autor contra la versión float32 original, el modelo de lenguaje en fp16 coincide en el token más probable en el 99,6 % de las filas (error medio de log-probabilidad de 4,0e-3), y el flujo DiT presenta un error medio de 1,9e-2 en mel-espectrogramas de diez pasos.

## Capacidades

- Síntesis de voz (text-to-speech) a 24 kHz con calidad de audio natural.
- Clonación de voz zero-shot: con unos segundos de audio de referencia, reproduce la frase objetivo con la voz de la persona.
- Soporte multilingüe en diez idiomas: chino, inglés, francés, español, japonés, coreano, italiano, ruso y alemán.
- Generación de audio condicionada por hablante mediante el extractor CAMPPlus.
- No se menciona soporte de tool calling, function calling, agentes, razonamiento multi-paso ni modo de pensamiento (thinking).
- No se menciona soporte de visión ni audio de entrada más allá de la grabación de referencia para clonación.
- No implementa streaming (indicado explícitamente como diferencia respecto al modelo original).

## Casos de uso

- **Atención al cliente automatizada**: el modelo puede generar respuestas habladas personalizadas con la voz de un agente virtual a partir de texto, integrándose en sistemas de IVR o chatbots conversacionales. La clonación de voz permite mantener una identidad de marca consistente en las respuestas.
- **Audiolibros y narración de contenido**: dado un texto largo y una muestra de voz de un narrador, el modelo sintetiza la narración completa con esa voz. El soporte de diez idiomas permite generar versiones localizadas del mismo contenido.
- **Doblaje y localización de vídeo**: se puede clonar la voz de un actor y generar su diálogo traducido en otro idioma, manteniendo el timbre original. El modelo está entrenado para múltiples idiomas, lo que facilita la producción de doblajes multilingües.
- **Asistentes de voz para accesibilidad**: personas con discapacidad del habla pueden conservar su voz mediante clonación, generando mensajes hablados a partir de texto introducido. La inferencia en GPU con latencias bajas (5,9 ms por token en el modelo de lenguaje) permite respuestas casi en tiempo real.
- **Generación de contenido para videojuegos**: diálogos de personajes no jugadores (NPC) generados dinámicamente con voces únicas por personaje. La integración en un único paquete simplifica el despliegue en el motor del juego.
- **Prototipado de interfaces de voz**: desarrolladores que necesitan probar flujos de interacción por voz pueden usar el modelo para generar respuestas de prueba con distintas voces e idiomas sin depender de servicios externos.
- **Producción de pódcast y contenido educativo**: creación de versiones habladas de artículos o apuntes con voces personalizadas, aprovechando el soporte multilingüe para material formativo en varios idiomas.

## Benchmarks y rendimiento

| Metrica | Resultado |
|---|---|
| Modelo de lenguaje (teacher-forced, 231 tokens, RTX 5060 Ti) | Error medio de log-probabilidad 4,0e-3; peor caso 1,7e-2; mismo token más probable en 99,6 % de filas |
| Flujo DiT (mel a diez pasos) | Error medio 1,9e-2; peor caso 0,29 |
| Frontend y vocoder HiFT | Idéntico al paquete float32 (ambos en float32) |
| Velocidad del modelo de lenguaje | 5,9 ms por token en fp16 frente a 12,8 ms en float32 |
| Velocidad del flujo DiT | 339 ms para 11,9 s de audio en fp16 frente a 861 ms en float32 |
| Similitud de voz (CAMPPlus) | 0,766 en fp16 frente a 0,761 en float32 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, etc.) en la información disponible; las métricas anteriores son comparativas contra la versión float32 del modelo original.

## Requisitos de hardware

- **VRAM estimada**: el paquete ocupa 2,8 GB en disco con pesos en fp16 y float32; se estima que la inferencia requiere aproximadamente 3-4 GB de VRAM, aunque no se proporciona una cifra exacta.
- **GPU recomendadas**: el autor verificó el rendimiento en una RTX 5060 Ti. Al ser un modelo de 1.109 millones de parámetros, cabe en GPUs consumer de gama media-alta (RTX 3060 12 GB, RTX 4060 Ti, RTX 4070, RTX 4090) y en GPUs de datacenter (A100, H100) sin problema.
- **Compatibilidad con GPU consumer**: sí, cabe en GPUs consumer con al menos 4 GB de VRAM. La versión fp16 requiere GPU; para ejecución en CPU es necesario exportar el paquete float32 con `tools/cosyvoice3_exporter.py`.
- **Opciones de despliegue**: el modelo está diseñado para la librería libwaifu (Rust), con CLI `waifu -m cosyvoice` y API `CosyVoice3::from_manifest`. No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI.
- **Latencia y throughput**: 5,9 ms por token en el modelo de lenguaje y 339 ms para generar 11,9 s de audio en el flujo DiT (en RTX 5060 Ti, fp16).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| libwaifu-cosyvoice-3 | 1.109 M | No disponible | 10 idiomas | Apache 2.0 | Hugging Face (paquete libwaifu) |
| Fun-CosyVoice3-0.5B-2512 (original) | ~0.5B (modelo de lenguaje) + componentes | No disponible | 10 idiomas | Apache 2.0 | Hugging Face (formato original) |
| Otros modelos TTS de clonación zero-shot | No disponible | No disponible | No disponible | No disponible | No disponible |

La alternativa más directa es el modelo original Fun-CosyVoice3-0.5B-2512, del que este paquete es una conversión. Las diferencias principales son el formato de empaquetado (manifiesto único frente a múltiples archivos), la precisión (fp16 en modelo de lenguaje y DiT frente a float32) y la ausencia de streaming. No se dispone de información sobre otros modelos comparables en la documentación proporcionada.

## Limitaciones y advertencias

- **Sesgos conocidos**: no se documentan sesgos específicos, pero al ser un modelo entrenado con datos multilingües de habla, puede presentar sesgos de acento, género o edad en las voces generadas.
- **Riesgo de alucinación**: en TTS, el riesgo se manifiesta como pronunciación incorrecta, omisión de palabras o artefactos de audio, especialmente en textos fuera de dominio o idiomas con menos datos de entrenamiento.
- **Limitaciones de contexto e idioma**: no se especifica la longitud máxima de texto de entrada. El soporte de diez idiomas no implica calidad uniforme; el chino y el inglés probablemente tengan mejor rendimiento por ser los idiomas principales del modelo original.
- **Restricciones de licencia**: Apache 2.0 permite uso comercial, pero el paquete es una copia modificada no oficial y no está respaldado por FunAudioLLM. Se debe consultar `LICENSE` y `NOTICE` para conocer los cambios exactos.
- **Caveats para producción**: no implementa streaming, lo que limita su uso en aplicaciones de conversación en tiempo real que requieran baja latencia de primer byte. La versión fp16 requiere GPU; en CPU hay que exportar la versión float32, con mayor latencia. El paquete no es un producto oficial de FunAudioLLM.
- **Dependencia de la librería libwaifu**: el formato de pesos es específico de esta librería (Rust), lo que puede limitar la portabilidad a otros ecosistemas (Python, PyTorch).

## Enlaces

- Hugging Face: https://huggingface.co/ling0322/libwaifu-cosyvoice-3
- Modelo original: https://huggingface.co/FunAudioLLM/Fun-CosyVoice3-0.5B-2512
- Repositorio libwaifu: https://github.com/ling0322/libwaifu
- CAMPPlus: https://huggingface.co/funasr/campplus
- Documentación del pipeline: `docs/cosyvoice3.md` en el repositorio de libwaifu
