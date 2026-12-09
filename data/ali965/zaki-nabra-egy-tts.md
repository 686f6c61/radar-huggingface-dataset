# ali965/zaki-nabra-egy-tts

## Resumen

Zaki Nabra EGY TTS es un modelo de síntesis de voz (text-to-speech) especializado en árabe egipcio, publicado por el usuario ali965 en Hugging Face. Se trata de un ajuste fino (fine-tuning) del modelo base oddadmix/Nabra-7M-Distill, un modelo de TTS de tan solo 7 millones de parámetros, sobre una única voz egipcia. El resultado es un modelo orientado a generar habla con fonología y diacritización específicas del dialecto egipcio, apoyándose en la familia de modelos Kokoro para la arquitectura de síntesis.

El modelo resuelve un problema concreto: la mayoría de sistemas TTS en árabe están entrenados sobre árabe estándar moderno (MSA), lo que produce una pronunciación artificial cuando se lee texto dialectal egipcio. Este ajuste incorpora un frontend específico (`egy_frontend.py`) que aplica diacritización y reglas fonológicas egipcias antes de la síntesis, junto con un checkpoint de voz (`egy_voice.pt`) y los pesos del modelo (`kokoro_arabic_7m_egyptian.pth`).

Es relevante por su tamaño reducido (7M de parámetros), lo que lo hace apto para inferencia en CPU o GPUs de gama baja, y por abordar un nicho poco cubierto como es el TTS dialectal egipcio. No obstante, el repositorio es de creación muy reciente, con cero descargas y cero likes, y no incluye datos de benchmarks ni una model card detallada, por lo que su madurez y calidad real no están verificadas públicamente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TTS basada en Kokoro (fine-tune de Nabra-7M-Distill) |
| Parametros totales | 7M (según el nombre del modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Árabe (dialecto egipcio) |
| Licencia | other (sujeta a las licencias del modelo base y del dataset de entrenamiento) |
| Formato de pesos | `.pth` (kokoro_arabic_7m_egyptian.pth), `.pt` (egy_voice.pt) |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura Kokoro, una familia de modelos TTS ligeros y eficientes, a través del modelo base oddadmix/Nabra-7M-Distill. Se trata de un ajuste fino sobre una única voz egipcia, partiendo de un modelo ya destilado de 7 millones de parámetros. La cadena de procesamiento requiere un frontend específico (`egy_frontend.py`) que realiza diacritización del texto árabe y aplica reglas de fonología egipcia antes de pasar el texto al sintetizador.

No se dispone de información sobre el volumen de datos de entrenamiento, la composición del dataset, ni si se emplearon técnicas de RLHF, DPO u otras. La model card únicamente indica los artefactos necesarios para la inferencia (`egy_frontend.py`, `egy_voice.pt`, `kokoro_arabic_7m_egyptian.pth`) y que los parámetros de escala de duración se encuentran en `inference_config.json`. No se documentan innovaciones técnicas adicionales más allá del frontend dialectal.

## Capacidades

- Síntesis de voz (text-to-speech) en árabe egipcio.
- Diacritización automática del texto árabe mediante el frontend `egy_frontend.py`.
- Aplicación de reglas fonológicas específicas del dialecto egipcio.
- Generación de audio con una única voz egipcia (checkpoint `egy_voice.pt`).
- Control de la duración del habla mediante escalas configurables en `inference_config.json`.
- No se documenta soporte de tool calling, agentes, razonamiento multi-paso ni otras capacidades más allá de la síntesis de voz.
- No se documentan capacidades multilingües más allá del árabe egipcio.

## Casos de uso

- Locución de contenido en árabe egipcio: el modelo permite generar audio con pronunciación dialectal egipcia para vídeos, pódcasts o audiolibros dirigidos a audiencias de Egipto, algo que los TTS de árabe estándar no cubren con naturalidad.
- Asistentes de voz regionales: integración en aplicaciones de atención al cliente o asistentes conversacionales que necesiten responder en dialecto egipcio, aprovechando el frontend de diacritización para procesar texto sin vocalizar.
- Accesibilidad para lectores de pantalla: conversión de texto árabe egipcio a voz para personas con discapacidad visual, con una pronunciación más cercana al habla cotidiana que la del árabe estándar.
- Doblaje y localización de contenido: generación de pistas de voz en egipcio para vídeos educativos o de entretenimiento destinados al mercado egipcio.
- Prototipado rápido de interfaces de voz: gracias a sus 7M de parámetros, puede ejecutarse en hardware modesto para pruebas de concepto de productos de voz antes de escalar a modelos mayores.
- Investigación en TTS dialectal: sirve como punto de partida para estudiar adaptación de voz y fonología dialectal en modelos ligeros, dado que el frontend y los checkpoints son reutilizables.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 7M de parámetros, el modelo es muy ligero y probablemente quepa en menos de 1 GB de VRAM en FP32, aunque no se confirma en la documentación.
- GPU recomendadas: no disponible; por tamaño, cualquier GPU consumer moderna (RTX 3060, RTX 4090, etc.) sería suficiente, e incluso la inferencia en CPU es plausible.
- Cabe en GPU consumer: sí, previsiblemente en cualquier GPU consumer, dado el reducido tamaño del modelo.
- Opciones de despliegue: no se documentan explícitamente; el uso previsto es mediante los scripts y pesos proporcionados (`egy_frontend.py`, `kokoro_arabic_7m_egyptian.pth`), no se mencionan vLLM, llama.cpp, Ollama ni TGI (herramientas orientadas a LLM, no a TTS).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Zaki Nabra EGY TTS | 7M | no disponible | Árabe egipcio | other | Hugging Face (0 descargas) |
| Nabra-7M-Distill (base) | 7M | no disponible | Árabe | no disponible | Hugging Face |
| Kokoro (familia base) | variable (modelos ligeros) | no disponible | Multilingüe (según variante) | no disponible | Hugging Face / repos públicos |

No se dispone de datos de rendimiento comparativo ni de benchmarks que permitan una comparación cuantitativa con alternativas. La comparativa se limita a parámetros, idioma y disponibilidad.

## Limitaciones y advertencias

- Modelo de nicho con cero descargas y cero likes: no hay evidencia pública de calidad, estabilidad ni validación por parte de la comunidad.
- Repositorio de tamaño 0.0 GB según los metadatos, lo que sugiere que los pesos podrían no estar subidos o que la información está incompleta; conviene verificar la disponibilidad real de los ficheros antes de usarlo.
- Entrenado sobre una única voz egipcia: no ofrece variedad de voces ni control de hablante.
- Solo soporta árabe egipcio; no se documenta cobertura de otros dialectos ni de árabe estándar.
- Licencia "other": el uso comercial queda supeditado a las licencias del modelo base (oddadmix/Nabra-7M-Distill) y del dataset de entrenamiento, que deben revisarse antes de cualquier reutilización.
- No se documentan sesgos, tasas de alucinación ni limitaciones de contexto; al ser un modelo TTS, el riesgo principal es de pronunciación incorrecta o artefactos de audio, no verificados públicamente.
- La model card es mínima y no incluye instrucciones completas de instalación, dependencias ni ejemplos de inferencia reproducibles.

## Enlaces

- [Modelo en Hugging Face](https://huggingface.co/ali965/zaki-nabra-egy-tts)
- [Modelo base: oddadmix/Nabra-7M-Distill](https://huggingface.co/oddadmix/Nabra-7M-Distill)
