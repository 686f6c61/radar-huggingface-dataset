# cstr/phonon-31m-en-GGUF

## Resumen

`cstr/phonon-31m-en-GGUF` es una conversión al formato GGUF del modelo de síntesis de voz `gradium/phonon-31m-en`, un TTS en inglés de 31 millones de parámetros diseñado para operar en tiempo real. Lo publica el usuario `cstr` para el motor CrispASR (backend `pocket-tts`), e incluye el tokenizador SentencePiece de 4.000 piezas y el condicionamiento de hablante por defecto embebidos en el propio archivo GGUF.

El modelo base resuelve el problema de generar voz inglesa con latencia baja y huella mínima de memoria: con 31 M de parámetros (41.082.018 pesos según los metadatos del Hub) y un repositorio de 0,1 GB, está pensado para ejecutarse en CPU o GPUs de gama baja, algo relevante para asistentes locales, sistemas embebidos y pipelines de audio sin dependencia de servicios en la nube.

La relevancia actual es la distribución en GGUF: permite integrar el TTS en el mismo ecosistema de cuantización que los modelos de lenguaje locales (llama.cpp y derivados), simplificando el despliegue en entornos donde no se dispone de PyTorch o de infraestructura GPU dedicada. La licencia Apache-2.0 facilita el uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo TTS; el repositorio no detalla la topología interna) |
| Parametros totales | 41.082.018 (según metadatos del Hub; el nombre indica 31M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (los niveles concretos no se detallan en la información disponible) |
| Idiomas soportados | inglés (según el nombre del modelo y la model card; el campo de idiomas del Hub figura como no disponible) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (con tokenizador SentencePiece de 4.000 piezas y condicionamiento de hablante embebidos) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo base `gradium/phonon-31m-en`: no se especifica si emplea un transformer, un modelo acústico con vocoder neural o una arquitectura híbrida. El nombre y la descripción indican un sistema de text-to-speech en inglés con capacidad de tiempo real y 31 M de parámetros, lo que sitúa al modelo en la categoría de TTS ultraligero.

Tampoco se han publicado en la información proporcionada datos sobre el número de horas de audio de entrenamiento, la composición del corpus, ni si se aplicaron técnicas de alineamiento, destilación o ajuste fino con preferencias. La innovación destacable de esta publicación concreta es de distribución: la conversión a GGUF con tokenizador y condicionamiento de hablante embebidos, orientada a la ejecución mediante el backend `pocket-tts` de CrispASR.

## Capacidades

- Síntesis de voz (text-to-speech) en inglés a partir de texto.
- Operación en tiempo real según la descripción del modelo base (31M real-time English TTS).
- Condicionamiento de hablante por defecto embebido, lo que permite generar voz sin especificar manualmente un perfil de locutor.
- Tokenización integrada mediante SentencePiece de 4.000 piezas, sin dependencias externas de tokenizador.
- Ejecución mediante el backend `pocket-tts` de CrispASR.
- No se documentan capacidades de clonación de voz, control de emociones, tool calling, razonamiento multi-paso ni multilingüismo más allá del inglés.

## Casos de uso

- Asistentes de voz locales: el modelo puede convertir en audio las respuestas de un LLM que se ejecute en la misma máquina, con una huella de 0,1 GB y sin depender de APIs de TTS en la nube.
- Lectura de notificaciones y alertas en sistemas embebidos: su tamaño reducido permite integrarlo en dispositivos con poca memoria para anunciar eventos en inglés con latencia baja.
- Accesibilidad en aplicaciones de escritorio: lectura en voz alta de documentos o mensajes en inglés para usuarios con discapacidad visual, ejecutándose en CPU.
- Pipelines de generación de audio por lotes: síntesis de locuciones para vídeos, audiolibros o contenido formativo en inglés donde el coste por minuto importa y no se requiere voz premium.
- Pruebas y desarrollo de agentes conversacionales: prototipado rápido de interfaces voz-texto-voz en local usando CrispASR como motor de inferencia.
- Integración en herramientas CLI y scripts: generación de avisos hablados en inglés desde utilidades de línea de comandos gracias al formato GGUF y al tokenizador embebido.
- Evaluación comparativa de motores TTS ligeros: servir como referencia de 31 M de parámetros para medir latencia y calidad frente a otros modelos en el mismo backend.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: muy baja; con 41 M de parámetros, el modelo ocupa del orden de decenas de MB en cuantizaciones de 4-8 bits y menos de 200 MB en fp32, aunque no se detallan los niveles GGUF concretos publicados.
- GPU recomendadas: no se especifican; por tamaño, cualquier GPU consumer moderna (RTX 3060 o superior) es sobrada, y el modelo está diseñado para funcionar también en CPU.
- Cabe en GPU consumer: sí, en cualquier GPU con unos pocos cientos de MB libres, e incluso en CPU.
- Opciones de despliegue: CrispASR con `--backend pocket-tts` (destino principal de esta conversión); el formato GGUF abre la puerta a otros runners compatibles, aunque no se documentan en la información disponible.
- Latencia y throughput: el modelo base se describe como "real-time", pero no se proporcionan cifras concretas de latencia ni de factor de tiempo real (RTF) para esta conversión.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| cstr/phonon-31m-en-GGUF | 41,08 M (nombre: 31M) | no disponible | no disponible | Apache-2.0 | GGUF en Hugging Face, para CrispASR |
| gradium/phonon-31m-en (base) | 31M (según nombre) | no disponible | no disponible | Apache-2.0 | Pesos originales en Hugging Face |
| Otras alternativas TTS ligeras | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone en la información proporcionada de datos suficientes sobre modelos comparables (parámetros, contexto, benchmarks o licencias) para establecer una comparativa cuantitativa fiable.

## Limitaciones y advertencias

- Solo soporta inglés; no hay evidencia de capacidades multilingües.
- No se documentan sesgos específicos, pero un modelo TTS entrenado con un corpus limitado puede presentar sesgos de acento, género o prosodia; no hay información para evaluarlo.
- Riesgo de artefactos de pronunciación en nombres propios, siglas o texto fuera de dominio, habitual en modelos TTS pequeños; no se han publicado métricas (MOS, WER) que lo cuantifiquen.
- No se detallan los niveles de cuantización GGUF incluidos, por lo que la degradación de calidad por cuantización no puede evaluarse a priori.
- La licencia Apache-2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base `gradium/phonon-31m-en` y de las dependencias de CrispASR antes de producción.
- El repositorio tiene 13 descargas y 0 likes en el momento de la consulta: es una conversión reciente y poco validada por la comunidad.
- No se especifican requisitos de muestra de audio, formato de salida ni frecuencia de muestreo en la información disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/cstr/phonon-31m-en-GGUF
- Modelo base: https://huggingface.co/gradium/phonon-31m-en
- Motor CrispASR: https://github.com/CrispStrobe/CrispASR
