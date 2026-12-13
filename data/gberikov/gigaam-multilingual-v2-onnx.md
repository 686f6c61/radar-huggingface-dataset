# gberikov/gigaam-multilingual-v2-onnx

## Resumen

GigaAM Multilingual-v2 RNN-T en formato ONNX es una exportación del modelo de reconocimiento automático del habla (ASR) `multilingual_v2_rnnt` desarrollado por Sber (salute-developers), empaquetado por el usuario gberikov como ficheros ONNX autocontenidos con cuantización dinámica int8. El modelo resuelve la transcripción de audio a texto en 22 idiomas, con especial énfasis en ruso y lenguas de la esfera postsoviética (kazajo, kirguís, uzbeko, tártaro, bashkir, azerí, armenio, georgiano, etc.), además de inglés y varias lenguas europeas como español, francés, alemán, italiano, neerlandés, polaco, portugués y rumano.

La arquitectura es un transducer RNN-T (encoder, predictor y joint network) con dos cabezas de decodificación (e2e y raw) y condicionamiento explícito de idioma mediante un vector de 32 slots. El pipeline procesa audio mono a 16 kHz, calcula log-mel con 64 bandas HTK y alimenta un encoder que recibe la señal junto con un vector de idioma normalizado. La decodificación es greedy y se ejecuta en un grafo ONNX separado (`advance.onnx`).

La relevancia de esta ficha radica en que ofrece una alternativa ejecutable fuera de PyTorch, con pesos cuantizados a int8 y un repositorio de apenas 0,8 GB, lo que facilita el despliegue en entornos con recursos limitados o sin stack de deep learning completo. La licencia MIT del modelo base permite uso comercial sin restricciones adicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RNN-T (transducer) con encoder, predictor y joint network; dos cabezas (e2e y raw) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (procesamiento full context, sin streaming) |
| Tipos de cuantizacion | int8 dinamica en pesos MatMul del encoder; resto en precision original |
| Idiomas soportados | ru, en, kk, ky, uz, be, fr, es, ba, ka, hy, ro, tk, az, tg, de, it, nl, pl, pt, tt (22 idiomas) |
| Licencia | MIT |
| Formato de pesos | ONNX (encoder.int8.onnx, advance.onnx) + tokens.txt + YAML de configuracion |

## Arquitectura y entrenamiento

El modelo es un transducer RNN-T exportado desde el modelo base `salute-developers/GigaAM` mediante la funcion oficial `to_onnx()`, en modo full context (sin streaming). La exportación separa el encoder (que incluye las proyecciones de ambas cabezas) del bucle de decodificación greedy (`advance.onnx`). El encoder recibe la señal acústica con forma `[1, 64, T]`, la longitud y un vector de idioma de 32 dimensiones; devuelve las salidas de las dos cabezas, que se pasan al grafo de avance para generar los tokens con forma `[steps, 2, 1]`, donde la cabeza 0 es la e2e y −1 indica padding.

El preprocesado es determinista y está documentado en la model card: audio mono a 16 kHz, log-mel con `n_fft = win = 320`, ventana Hann periódica, hop de 160, 64 bandas HTK, sin normalización y con transformación `ln(clamp(x, 1e-9, 1e9))`. El condicionamiento de idioma usa 32 slots: el slot 0 es automático y los siguientes corresponden al orden de `language_conditioning.languages` del YAML (ru = 1, en = 2, kk = 3, etc.), normalizados para sumar 1. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en la información proporcionada.

## Capacidades

- Reconocimiento automático del habla (ASR) en 22 idiomas, con transcripción de audio mono a 16 kHz.
- Decodificación greedy RNN-T con dos cabezas independientes (e2e y raw) que pueden compararse o combinarse según el caso de uso.
- Condicionamiento explícito de idioma mediante vector de 32 slots, con opción automática (slot 0) o selección manual del idioma.
- Procesamiento full context, adecuado para transcripción de utterances completas sin restricciones de streaming.
- Ejecución en runtime ONNX, sin dependencia de PyTorch en inferencia.
- No se documentan capacidades de tool calling, agentes, visión, audio generativo ni modo thinking en la información disponible.

## Casos de uso

- Transcripción de reuniones y notas de voz en ruso: el condicionamiento de idioma (slot 1 para ru) y el procesamiento full context permiten transcribir utterances completas con calidad consistente en un idioma con amplia representación en el modelo base.
- Subtitulado de contenido multimedia en lenguas de Asia Central: el soporte de kazajo, kirguís, uzbeko, tártaro, bashkir, azerí, armenio y georgiano cubre mercados poco atendidos por modelos ASR occidentales, con selección manual del slot de idioma correspondiente.
- Atención al cliente multilingüe: transcripción de llamadas en español, francés, alemán, italiano, neerlandés, polaco, portugués o rumano para alimentar sistemas de análisis de sentimiento o resúmenes posteriores.
- Despliegue en dispositivos edge o servidores sin GPU: el encoder int8 y el repositorio de 0,8 GB permiten ejecutar la inferencia con ONNX Runtime en CPU, útil para entornos con recursos limitados.
- Pipeline de transcripción por lotes: la separación entre encoder y bucle de decodificación facilita el procesamiento por lotes de ficheros de audio en servidores de CI o workers de datos.
- Investigación en ASR multilingüe: la doble cabeza (e2e y raw) y la configuración YAML expuesta permiten comparar estrategias de decodificación y estudiar el efecto del condicionamiento de idioma.
- Integración en aplicaciones de dictado: el formato ONNX autocontenido simplifica el empaquetado en aplicaciones de escritorio o móviles que ya usan ONNX Runtime.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precisión; el repositorio ocupa 0,8 GB, por lo que el encoder int8 y el grafo de decodificación deberían caber holgadamente en GPUs consumer con 4-8 GB.
- GPU recomendadas: cualquier GPU compatible con ONNX Runtime (CUDA o TensorRT); no se especifican modelos concretos en la información disponible.
- Cabe en GPU consumer: previsiblemente sí, dado el tamaño del repositorio y la cuantización int8, aunque no se confirma con cifras oficiales.
- Opciones de despliegue: ONNX Runtime (CPU o GPU), con los ficheros `encoder.int8.onnx` y `advance.onnx`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo ASR.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| GigaAM Multilingual-v2 RNN-T ONNX (este) | no disponible | full context, sin streaming | 22 | MIT | ONNX int8 |
| Whisper large-v3 (OpenAI) | 1.550 M | 30 s por ventana | ~99 | MIT | PyTorch, CT2, GGML |
| NVIDIA NeMo Canary | no disponible | no disponible | 4 (en, de, fr, es) | CC-BY-4.0 | NeMo, ONNX |
| Vosk | variable por modelo | streaming | variable | Apache 2.0 (segun modelo) | Kaldi/ONNX |

La comparativa con Whisper large-v3 es la más directa en cuanto a cobertura multilingüe, aunque GigaAM está claramente orientado al ruso y lenguas postsoviéticas, mientras que Whisper ofrece mayor amplitud idiomática. Frente a NeMo Canary, GigaAM cubre más idiomas de Asia Central. No se dispone de métricas comparativas de WER en la información proporcionada.

## Limitaciones y advertencias

- No se han publicado métricas de WER ni evaluaciones comparativas en la información disponible; el rendimiento real por idioma es desconocido.
- El modelo está optimizado para ruso y lenguas de la esfera postsoviética; el rendimiento en español, francés, alemán, italiano, neerlandés, polaco, portugués y rumano puede ser inferior al de modelos especializados.
- Procesamiento full context sin streaming: no es adecuado para transcripción en tiempo real de audio continuo sin segmentación previa.
- La cuantización int8 dinámica puede introducir degradación en la precisión de transcripción respecto al modelo original en fp32; no se documenta el impacto.
- Riesgo de alucinación en segmentos con ruido, silencios largos o audio fuera de dominio, inherente a los modelos transducer.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria del empaquetado.
- La licencia MIT del modelo base permite uso comercial, pero conviene verificar las condiciones del modelo `salute-developers/GigaAM` y de los datos de entrenamiento originales.
- El pipeline asume audio mono a 16 kHz; audio estéreo o con otra frecuencia de muestreo requiere remuestreo previo.

## Enlaces

- Hugging Face: https://huggingface.co/gberikov/gigaam-multilingual-v2-onnx
- Modelo base: https://huggingface.co/salute-developers/GigaAM
- Repositorio oficial GigaAM: https://github.com/salute-developers/GigaAM
