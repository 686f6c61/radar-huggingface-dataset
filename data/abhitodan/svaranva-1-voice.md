# Abhitodan/svaranva-1-voice

## Resumen

SVARANVA-1 Voice es un modelo de síntesis de voz (text-to-speech) ultraligero desarrollado por el usuario Abhitodan y publicado en Hugging Face con licencia Apache 2.0. Su propuesta principal es ejecutar síntesis de voz neural de calidad razonable completamente en CPU, sin GPU, sin nube y sin conexión a internet, con un footprint de solo 2,585 MB de pesos. Está pensado para entornos de edge AI y aplicaciones con restricciones de recursos o requisitos de privacidad.

El modelo se distribuye en formato ONNX y se ejecuta mediante ONNX Runtime, con soporte declarado para inglés, español e hindi. Genera audio mono a 24 kHz y expone controles continuos de expresión (velocidad, tono, dispersión de tono y energía). Los metadatos del Hub indican 7.812.254 parámetros de pesos completos, aunque la model card destaca un tamaño de artefacto de 2,59 MB, lo que sugiere cuantización o almacenamiento en precisión reducida.

Su relevancia radica en ocupar un nicho extremo de eficiencia: frente a modelos TTS de decenas de millones de parámetros, SVARANVA-1 compite en latencia de primer audio (84,3 ms p50) y velocidad de síntesis (40,88× en un solo hilo de CPU), manteniendo una puntuación UTMOS22 de 4,503 reportada por el autor.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | No disponible (modelo TTS neural; la model card no detalla la arquitectura interna) |
| Parámetros totales | 7.812.254 (metadatos del Hub); footprint declarado de 2,585 MB |
| Parámetros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible (se distribuye en ONNX; no se detallan niveles de cuantización) |
| Idiomas soportados | Inglés, español, hindi |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX, safetensors |
| Runtime de inferencia | ONNX Runtime |
| Frecuencia de muestreo | 24 kHz, mono |
| Cómputo | CPU de un solo hilo |
| Conectividad | Inferencia totalmente offline |

## Arquitectura y entrenamiento

La model card no proporciona detalles sobre la arquitectura interna del modelo (tipo de red, mecanismo de atención, componentes de vocoder o encoder de texto). Tampoco se documentan el número de tokens de entrenamiento, la composición del dataset, ni si se emplearon técnicas de RLHF, DPO u otras etapas de ajuste. La información disponible se limita a las características de despliegue: ejecución sobre ONNX Runtime, orientación a CPU de un solo hilo y ausencia de dependencias GPL/LGPL, de espeak-ng y de pesos no comerciales.

Como innovación destacable, el autor enfatiza la eficiencia extrema: el modelo ocupa 2,59 MB y reporta una síntesis 40,88× más rápida que tiempo real en CPU. También expone cuatro parámetros continuos de control expresivo (`rate`, `pitch`, `pitch spread` y `energy`), lo que permite modular la prosodia sin cambiar de modelo ni de voz.

## Capacidades

- Síntesis de voz (text-to-speech) offline a 24 kHz mono.
- Control expresivo mediante parámetros continuos: velocidad (`rate`, rango `[-1, 1]`), tono, dispersión de tono y energía.
- Registros expresivos diferenciados: calmado, curioso y enfático, según las demos publicadas.
- Normalización de texto complejo: fechas, horas, temperaturas, unidades, abreviaturas y símbolos (según el ejemplo de la model card).
- Soporte multilingüe declarado: inglés, español e hindi.
- Ejecución en CPU de un solo hilo, sin GPU ni conexión a red.
- No se documenta soporte de tool calling, agentes, visión, audio de entrada ni modo de razonamiento.

## Casos de uso

- Asistentes de voz en dispositivos edge: el modelo puede integrarse en Raspberry Pi, móviles o wearables para leer respuestas en local gracias a su footprint de 2,59 MB y a la ejecución en un solo hilo de CPU, sin depender de la nube.
- Lectura de notificaciones y accesibilidad: aplicaciones de lectura en pantalla para personas con discapacidad visual que requieren funcionar sin conexión y con baja latencia de primer audio (84,3 ms p50).
- Sistemas empotrados con privacidad estricta: dispositivos médicos, industriales o de domótica donde el texto no puede salir del dispositivo; la inferencia offline elimina la exposición de datos a servicios externos.
- Voice UI en automoción o kioscos: interfaces de voz locales que deben responder con rapidez y sin cobertura de red, usando los controles de velocidad y tono para adaptarse al entorno.
- Prototipado y demos de aplicaciones TTS: al no requerir GPU ni infraestructura, permite iterar en portátiles y entornos de CI con coste computacional mínimo.
- Sistemas de anuncios y navegación por voz en tiempo real: la velocidad de síntesis superior a 40× tiempo real en CPU facilita generar avisos dinámicos con margen amplio de latencia.
- Aplicaciones multilingües básicas en inglés, español e hindi: útil para contenidos educativos o informativos en esos tres idiomas con un único artefacto ligero.

## Benchmarks y rendimiento

Datos reportados por el autor en la model card:

| Métrica | Valor |
|---|---|
| Footprint del modelo | 2,585 MB |
| Velocidad de síntesis en CPU | 40,88× tiempo real |
| Latencia de primer audio (p50) | 84,3 ms |
| UTMOS22 | 4,503 |
| DNSMOS (demos) | 3,355 – 3,508 según muestra |
| Velocidad en demos (1 hilo CPU) | 26,8× – 33,3× |

Comparativas declaradas por el autor:

| Comparación | Frente a Kokoro-82M | Frente a Paradee-8M |
|---|---:|---:|
| Menor footprint | 126,3× | 3,09× |
| Ratio de velocidad de síntesis en CPU | 7,49× | 1,24× |
| Ratio de latencia de primer audio | 10,11× | 1,62× |

No se han publicado resultados de benchmarks estándar adicionales (por ejemplo, MOS de evaluación independiente, WER de inteligibilidad o comparativas en idiomas distintos del inglés) en la información disponible. Las cifras anteriores proceden únicamente de la model card del autor y no han sido verificadas de forma independiente.

## Requisitos de hardware

- VRAM estimada: 0 GB; el modelo está diseñado para ejecutarse en CPU.
- GPU recomendadas: no requiere GPU. Funciona en CPU de un solo hilo.
- Cabe en cualquier equipo consumer: portátiles, Raspberry Pi y dispositivos embebidos, dado el footprint de 2,59 MB.
- Opciones de despliegue: ONNX Runtime (runtime declarado); no se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo TTS de este tipo.
- Latencia y throughput: latencia de primer audio de 84,3 ms (p50) y velocidad de síntesis de 40,88× tiempo real en CPU de un solo hilo, según el autor.

## Comparativa con modelos similares

| Modelo | Parámetros / footprint | Contexto | Rendimiento declarado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SVARANVA-1 Voice | 7,8 M parámetros; 2,59 MB | No disponible | UTMOS22 4,503; 40,88× en CPU | Apache 2.0 | Hugging Face, ONNX |
| Kokoro-82M | 82 M parámetros (referencia citada por el autor) | No disponible | El autor reporta footprint 126,3× mayor y síntesis 7,49× más lenta en CPU | No disponible en la información | No disponible en la información |
| Paradee-8M | 8 M parámetros (referencia citada por el autor) | No disponible | El autor reporta footprint 3,09× mayor y síntesis 1,24× más lenta en CPU | No disponible en la información | No disponible en la información |

La comparativa se basa exclusivamente en las referencias incluidas en la model card; no se dispone de datos independientes sobre los modelos alternativos en la información proporcionada.

## Limitaciones y advertencias

- Los benchmarks (UTMOS22, DNSMOS, velocidad, latencia) son autoinformados por el autor y no consta verificación independiente.
- No se documenta la arquitectura, los datos de entrenamiento ni el proceso de ajuste, lo que dificulta evaluar sesgos y robustez.
- Riesgo de alucinación o errores de pronunciación en texto complejo no cubierto por los ejemplos; la normalización de texto solo está demostrada en inglés en las muestras publicadas.
- El soporte de español e hindi está declarado, pero no se aportan muestras ni métricas específicas para esos idiomas.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta y fue creado el 27 de diciembre de 2026: es un artefacto muy reciente y sin validación comunitaria.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar que los pesos distribuidos no incorporen componentes con restricciones adicionales, dado que la model card afirma ausencia de pesos no comerciales sin detallar su procedencia.
- No se especifican límites de longitud de texto de entrada ni comportamiento en entradas muy largas.

## Enlaces

- Hugging Face: https://huggingface.co/Abhitodan/svaranva-1-voice
- Muestras de audio: https://huggingface.co/Abhitodan/svaranva-1-voice/resolve/main/samples/01_intro_honest.wav (y resto de archivos `01` a `10` en la carpeta `samples/`)
- No se han encontrado papers, blogs, repositorios adicionales ni demos externas en la información disponible.
