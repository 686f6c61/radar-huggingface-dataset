# cpral/MikolAI-Mikroskopijny-0.1-Polish-PL-TTS

## Resumen

MikołAI Mikroskopijny 0.1 es un sintetizador de voz (text-to-speech) en polaco desarrollado por el usuario cpral, con un único timbre masculino y un total de 98 966 parámetros. Es un modelo extremadamente pequeño: el archivo de pesos en FP32 ocupa 395,3 KiB, lo que lo sitúa en la categoría de modelos "microscópicos" pensados para ejecutarse en CPU sin GPU.

El modelo resuelve la síntesis de voz en polaco con un coste computacional mínimo. La arquitectura se basa en AuroraTTS-100K: un módulo de pronunciación expande números y abreviaturas, determina los fonemas y marca el acento; la red predice la duración de los fonemas, la altura tonal, la sonoridad y las envolventes espectrales; y el sintetizador suma hasta 80 componentes armónicos y añade ruido filtrado.

Es relevante por su tamaño reducido y su enfoque en inferencia en CPU, lo que permite integrar TTS en entornos con recursos muy limitados. El modelo se entrenó desde cero con aproximadamente 1500 horas de voz sintética en polaco generada por VoxCPM2, sobre ocho RTX 3090 Ti.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Basada en AuroraTTS-100K (síntesis aditiva con predicción de duración, tono, sonoridad y envolventes espectrales) |
| Parametros totales | 98 966 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en FP32) |
| Idiomas soportados | polaco (pl) |
| Licencia | OpenMDW 1.1 (código de entrenamiento y síntesis bajo Apache 2.0) |
| Formato de pesos | safetensors (FP32, 395,3 KiB) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura de AuroraTTS-100K. Un módulo de pronunciación heredado de MikołAI Tyci expande la escritura de números y abreviaturas, determina los fonemas y marca el acento. La red neuronal predice la duración de cada fonema, la altura tonal, la sonoridad y las envolventes espectrales. El sintetizador final suma hasta 80 componentes armónicos y añade ruido filtrado para generar la señal de audio.

El entrenamiento se realizó desde cero sobre aproximadamente 1500 horas de voz sintética en polaco generada por VoxCPM2, usando ocho tarjetas RTX 3090 Ti. Los pesos publicados resultaron de promediar los pesos EMA del generador en los pasos 120 000, 130 000, 140 000 y 150 000, con igual peso para cada checkpoint (WSM). La configuración y la lista de pasos están en `config.json`.

## Capacidades

- Síntesis de voz en polaco con un único timbre masculino.
- Expansión de números y abreviaturas mediante el módulo de pronunciación.
- Control de velocidad de habla (`speed`) y reproducibilidad mediante semilla (`seed`).
- Predicción de duración, tono, sonoridad y envolventes espectrales para generar prosodia.
- Inferencia en CPU con un solo hilo (`torch.set_num_threads(1)`).
- No soporta tool calling, agentes, visión, audio de entrada ni razonamiento multi-paso.

## Casos de uso

- Integración en aplicaciones de escritorio o servidores sin GPU: el modelo cabe en 395,3 KiB y puede ejecutarse en CPU con un solo hilo, lo que lo hace adecuado para entornos con recursos mínimos.
- Sistemas de accesibilidad en polaco: lectura de textos cortos en voz alta en aplicaciones para personas con discapacidad visual, donde el coste de memoria es crítico.
- Generación de avisos y notificaciones de voz en polaco: anuncios de sistemas, recordatorios o mensajes de estado con textos cortos.
- Prototipado rápido de pipelines TTS: permite validar la integración de un flujo de síntesis (carga, inferencia, escritura de WAV) antes de escalar a modelos mayores.
- Educación e investigación: modelo de referencia para estudiar arquitecturas de síntesis aditiva de muy bajo número de parámetros.
- Pruebas de pronunciación de números y abreviaturas en polaco: el módulo de pronunciación permite verificar la expansión de textos con cifras y siglas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no requiere GPU; los pesos FP32 ocupan 395,3 KiB y la inferencia está diseñada para CPU.
- GPU recomendadas: no aplica; el autor documenta la ejecución en CPU con un hilo.
- Cabe en cualquier GPU consumer (RTX 4090, etc.) y en CPU sin requisitos relevantes de memoria.
- Opciones de despliegue: paquete Python `mikolai-tts-mikroskopijny` instalable desde GitHub y ejecución mediante `python -m mikroskopijny.infer`; también uso directo en Python con `mikroskopijny.infer.load_hf` y `speak`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| MikołAI Mikroskopijny 0.1 | 98 966 | no disponible | OpenMDW 1.1 | Hugging Face y GitHub |
| AuroraTTS-100K | no disponible | no disponible | no disponible | Hugging Face |
| MikołAI Tyci | no disponible | no disponible | no disponible | GitHub |

Los modelos comparables de la misma categoría (síntesis de voz en polaco con muy pocos parámetros) no están documentados en la información disponible.

## Limitaciones y advertencias

- Un único timbre masculino en polaco; no hay soporte para otras voces ni idiomas.
- Los nombres extranjeros, abreviaturas y escrituras numéricas inusuales pueden requerir transcripción literal.
- Las frases largas se dividen en fragmentos, lo que puede alterar la entonación y la duración de las pausas.
- En aplicaciones que exijan pronunciación precisa conviene escuchar el resultado antes de usarlo.
- Riesgo de alucinación: no aplica en el sentido de texto generado, pero la síntesis puede producir pronunciaciones incorrectas.
- Licencia OpenMDW 1.1 para los pesos; el código de entrenamiento y síntesis está bajo Apache 2.0. Revisar los términos de OpenMDW 1.1 antes de uso comercial.
- Sesgos conocidos: no disponibles.

## Enlaces

- Hugging Face: https://huggingface.co/cpral/MikolAI-Mikroskopijny-0.1-Polish-PL-TTS
- Repositorio de código (commit de referencia): https://github.com/adamo1139/mikolai-tts-mikroskopijny/tree/2f914555ada52b12ff0c25a55c781f4488110de8
- Repositorio MikołAI Tyci: https://github.com/adamo1139/mikolai-tts-tyci
- Arquitectura base AuroraTTS-100K: https://huggingface.co/AuroraAI-Research/AuroraTTS-100K
