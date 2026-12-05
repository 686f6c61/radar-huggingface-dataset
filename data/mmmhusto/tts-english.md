# mmmhusto/TTS-English

## Resumen

Regulus es una familia de modelos de síntesis de voz (text-to-speech) desarrollada por el usuario mmmhusto, publicada bajo el identificador mmmhusto/TTS-English en Hugging Face. El modelo está diseñado para funcionar íntegramente en hardware local, sin claves de API ni cuotas por carácter, y sin que el audio salga del dispositivo. La línea cubre eslovaco (con un frontend de texto completo) e inglés (con dos voces estables), e incluye un modelo acústico de 42 millones de parámetros más un vocoder de 14 millones, exportados a ONNX.

El modelo resuelve el problema de la síntesis de voz multilingüe de calidad en entornos con recursos limitados: se ejecuta con `onnxruntime` en CPU de servidor o portátil, y con `onnxruntime-web` en el navegador mediante WebGPU o WebAssembly. La arquitectura emplea flow-matching para la generación acústica, y el paquete eslovaco solo requiere `numpy`, `onnxruntime` y `soundfile`.

La relevancia actual radica en su enfoque en la privacidad y el despliegue offline: el audio no abandona el dispositivo, no hay costes por uso y el modelo es lo bastante pequeño (41,8 millones de parámetros totales) para caber en entornos consumer. La licencia CC BY-SA 4.0 permite uso comercial con atribución y compartir igual.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Flow-matching (modelo acústico) + vocoder; exportado a ONNX |
| Parámetros totales | 41.829.514 |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible |
| Idiomas soportados | Inglés (en); la línea Regulus también cubre eslovaco (sk) |
| Licencia | CC BY-SA 4.0 |
| Formato de pesos | ONNX, safetensors |

## Arquitectura y entrenamiento

El modelo se compone de un modelo acústico de 42 millones de parámetros basado en flow-matching y un vocoder de 14 millones de parámetros, ambos exportados a ONNX para inferencia con `onnxruntime` y `onnxruntime-web`. La generación se realiza por frases, lo que permite iniciar la reproducción mientras se sigue generando el resto de un texto largo. Para inglés se ofrecen dos vocoders: Vocos (modo rápido en CPU) y BigVGAN (mayor calidad, requiere clonar el repositorio de NVIDIA).

Los datos de entrenamiento provienen de varios conjuntos: streams-sro/trepal, vsisik/voice-dataset-lili, google/fleurs, sarulab-speech/commonvoice22_sidon, MikhailT/hifi-tts y eustlb/dailytalk. La model card no detalla el número total de tokens ni la composición exacta del dataset, ni si se emplearon técnicas de RLHF o DPO. Para eslovaco se menciona un frontend de texto completo que maneja números, fechas, horas, dinero y porcentajes con las terminaciones de caso correctas, asimilación de sonoridad, acentuación, preguntas y pausas, además de aproximadamente 360 nombres extranjeros pronunciados como lo haría un hablante nativo.

## Capacidades

- Generación de voz a partir de texto en inglés y eslovaco.
- Dos voces en inglés: `en_hifi_92_clean` (mujer, estilo estudio/audiolibro) y `en_dt_0` (hombre, conversacional).
- Una voz en eslovaco: `sk_a` (hombre, lectura natural).
- Normalización de texto para inglés: números, dinero y unidades escritas con palabras.
- Frontend de texto eslovaco completo: números, fechas, horas, dinero, porcentajes, abreviaturas, asimilación de sonoridad, acentuación, preguntas y pausas.
- Pronunciación de aproximadamente 360 nombres extranjeros en eslovaco según la convención local.
- Streaming por frases: permite iniciar la reproducción antes de terminar la síntesis completa.
- Ejecución en navegador mediante `onnxruntime-web` (WebGPU o WebAssembly).
- Ejecución en CPU de servidor o portátil con `onnxruntime`.
- Modo rápido en CPU para inglés, aproximadamente 9 veces más rápido que tiempo real.
- No se menciona soporte de tool calling, agentes ni razonamiento multi-paso (no es un modelo de lenguaje, sino un TTS).

## Casos de uso

- Lectura de noticias y artículos en eslovaco: el frontend de texto procesa correctamente fechas, horas, cantidades y nombres propios, lo que permite generar audio de boletines informativos con pronunciación natural sin intervención manual.
- Audiolibros y narración en inglés: la voz `en_hifi_92_clean` está orientada a estilo estudio/audiolibro, y el streaming por frases permite empezar a reproducir mientras se genera el resto del capítulo.
- Asistentes de voz en aplicaciones de escritorio: al ejecutarse con `onnxruntime` en CPU sin dependencias pesadas (solo `numpy`, `onnxruntime` y `soundfile` en el paquete eslovaco), se integra en aplicaciones de escritorio que necesitan síntesis local sin conexión.
- Accesibilidad web: el modelo puede ejecutarse en el navegador con `onnxruntime-web` (WebGPU o WebAssembly), lo que permite ofrecer lectura en voz alta de contenido sin enviar texto a servidores externos.
- Sistemas de navegación y anuncios en transporte: la lectura correcta de horas, números de andén y cantidades en eslovaco (por ejemplo, "Vlak odchádza o 7:45 z druhej koľaje") encaja en paneles de información al viajero que requieren síntesis offline.
- Aplicaciones de privacidad sensible: al no salir el audio del dispositivo y no requerir API key, es adecuado para entornos sanitarios, legales o corporativos donde el texto no puede enviarse a la nube.
- Prototipado y demos interactivas: el espacio de demostración en Hugging Face permite probar inglés y eslovaco generados localmente en el dispositivo antes de integrar el modelo en producción.

## Benchmarks y rendimiento

La model card indica una tasa de error de caracteres de aproximadamente 1,3 % en frases no vistas para eslovaco. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible, ya que se trata de un modelo TTS y no de un modelo de lenguaje.

| Métrica | Valor |
|---|---|
| Tasa de error de caracteres (eslovaco, frases no vistas) | ~1,3 % |
| Velocidad en modo rápido CPU (inglés) | ~9x más rápido que tiempo real |
| Frecuencia de muestreo | 24 kHz, mono |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el modelo está pensado para ejecutarse en CPU.
- GPU recomendadas: no se especifican; el modo navegador usa WebGPU cuando está disponible.
- Cabe en GPU consumer: sí, por su tamaño (41,8 millones de parámetros totales); no se detallan modelos concretos.
- Opciones de despliegue: `onnxruntime` (servidor o portátil), `onnxruntime-web` (navegador con WebGPU o WebAssembly), PyTorch para el paquete inglés (`tts_english`), y vocoder BigVGAN para mayor calidad en inglés.
- Latencia y throughput: modo rápido en CPU aproximadamente 9 veces más rápido que tiempo real para inglés; no se detallan cifras de latencia por frase.
- Tamaño del paquete eslovaco en `web/`: aproximadamente 110 MB; ambos paquetes juntos ocupan aproximadamente 0,5 GB.

## Comparativa con modelos similares

No se dispone de datos de benchmarks comparativos en la información proporcionada. A continuación se comparan características técnicas con alternativas de la misma categoría (TTS open source), indicando "no disponible" cuando no hay datos.

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Regulus (mmmhusto/TTS-English) | 41,8 M (total) | No disponible | en, sk | CC BY-SA 4.0 | ONNX, safetensors |
| Alternativa TTS open source 1 | No disponible | No disponible | No disponible | No disponible | No disponible |
| Alternativa TTS open source 2 | No disponible | No disponible | No disponible | No disponible | No disponible |

No se han publicado resultados de benchmarks comparativos en la información disponible.

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos del modelo; no hay información disponible sobre sesgos de género, acento o idioma.
- Riesgo de alucinación: en TTS, el equivalente es la pronunciación incorrecta o la generación de audio no fiel al texto; la tasa de error de caracteres reportada (~1,3 % en eslovaco) indica que persisten errores en frases no vistas.
- Limitaciones de contexto o idioma: el modelo cubre inglés y eslovaco; no se documentan otros idiomas. No se especifica la longitud máxima de texto por llamada, aunque el streaming por frases mitiga este límite.
- Restricciones de licencia: CC BY-SA 4.0 permite uso comercial con atribución y obliga a compartir las obras derivadas bajo la misma licencia; es necesario revisar las condiciones antes de integrarlo en productos propietarios.
- El paquete inglés requiere PyTorch y `g2p_en`, además de descargar datos de NLTK una vez; el paquete eslovaco es más ligero (solo `numpy`, `onnxruntime` y `soundfile`).
- Para la mejor calidad en inglés se necesita el vocoder BigVGAN, que requiere clonar el repositorio de NVIDIA por separado.
- No se dispone de información sobre el número de tokens de entrenamiento ni sobre la composición exacta del dataset, lo que limita la evaluación de la cobertura lingüística.
- El repositorio tiene 290 descargas y 0 likes en el momento de la consulta, lo que indica una adopción todavía limitada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mmmhusto/TTS-English
- Demo en el navegador: https://huggingface.co/spaces/mmmhusto/TTS-English-demo
- Página de la versión v2.1 (inglés): https://huggingface.co/mmmhusto/Regulus/tree/v2.1
- Repositorio de BigVGAN (NVIDIA): https://github.com/NVIDIA/BigVGAN
- Documentación de onnxruntime-web: https://onnxruntime.ai/docs/tutorials/web/
