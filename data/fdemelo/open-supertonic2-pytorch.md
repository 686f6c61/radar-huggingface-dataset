# fdemelo/open-supertonic2-pytorch

## Resumen

Open Supertonic 2 PyTorch es una reimplementación no oficial en PyTorch del sistema de síntesis de voz Supertonic 2 de Supertone, publicada por el desarrollador independiente fdemelo. El modelo original se distribuyó únicamente como grafos ONNX sin código de entrenamiento; esta versión reconstruye los cuatro módulos de inferencia (codificador de texto, estimador de campo vectorial por flow matching, predictor de duración y vocoder a 44,1 kHz) y añade tres módulos nuevos que el lanzamiento oficial no incluye: un codificador de habla, un codificador de estilo TTL y un codificador de estilo DP, que habilitan clonación de voz zero-shot a partir de unos segundos de audio de referencia.

La arquitectura combina un codificador de texto y un estimador de flujo (flow matching) texto-a-latente de 33,1 M de parámetros con un decodificador latente que genera audio a 44,1 kHz. El conjunto de módulos suma aproximadamente 115 M de parámetros y el repositorio ocupa 0,6 GB. Soporta inglés, español, francés, coreano y portugués, y se distribuye bajo licencia OpenRAIL.

Su relevancia actual reside en que convierte un pipeline TTS cerrado en un sistema entrenable y clonable en PyTorch: los módulos convertidos reproducen las salidas ONNX oficiales con diferencias inferiores a 1e-6, mientras que los codificadores de estilo permiten generar el JSON de estilo de voz en el mismo formato que los presets oficiales, por lo que también funciona con el runtime ONNX original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TTS con flow matching texto-a-latente, codificador de texto, predictor de duración y vocoder latente a 44,1 kHz; codificadores de estilo y de habla adicionales |
| Parametros totales | ~115 M (6,8 M texto + 33,1 M estimador de flujo + 0,34 M duración + 25,3 M vocoder + 21,9 M codificador de habla + 26,9 M estilo TTL + 0,17 M estilo DP) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en punto flotante PyTorch; no se documentan variantes cuantizadas) |
| Idiomas soportados | en, es, fr, ko, pt |
| Licencia | openrail |
| Formato de pesos | `.pt` (objetos `torch.nn.Module` serializados con pickle), más JSON de estilos de voz, configuración y tabla de caracteres |

## Arquitectura y entrenamiento

El pipeline sigue el paper SupertonicTTS (Kim et al., arXiv:2503.23108). Un codificador de texto transforma la entrada en representaciones latentes; un estimador de campo vectorial entrenado con flow matching genera el latente de habla; un predictor de duración de 0,34 M de parámetros controla la longitud; y un decodificador latente (vocoder) sintetiza audio a 44,1 kHz. Los cuatro módulos de inferencia se convirtieron desde los grafos ONNX oficiales y reproducen sus salidas con precisión de 1e-6 para la misma semilla y entradas.

Los tres módulos nuevos son aportación del autor: un codificador de habla de 21,9 M que mapea audio a latente, un codificador de estilo TTL de 26,9 M que produce los tokens `style_ttl` (50 × 256) y un codificador de estilo DP de 0,17 M que produce los tokens `style_dp` (8 × 16). Se entrenaron con datos públicos listados en el paper (Tabla 9, p. 22) y con datos sintéticos generados por el modelo Supertonic público usando sus estilos M1–M5 y F1–F5, además de estilos muestreados en la región del espacio de estilo donde el modelo articula con claridad. El codificador de estilo TTL se entrenó también con grabaciones de unos 1.200 hablantes de inglés emparejadas con estilos hallados mediante búsqueda sobre el modelo congelado. La estrategia de entrenamiento, el orden de las etapas y la ponderación de pérdidas son interpretaciones propias del autor, no garantizan reproducir los resultados de Supertone y algunos detalles (como el factor de escala 0,25 en la normalización de latentes) se recuperaron de los archivos del modelo publicado, no del paper. El autor declara el uso de agentes Claude Code para depuración, documentación y mapeo de pesos.

## Capacidades

- Síntesis de voz texto-a-audio en inglés, español, francés, coreano y portugués.
- Clonación de voz zero-shot a partir de unos segundos de audio de referencia, mediante los codificadores de estilo TTL y DP.
- Refinamiento opcional del estilo (`refine_steps=150`) que ajusta el estilo a la referencia mediante búsqueda guiada en el espacio de estilo.
- Generación de estilos de voz en el formato JSON de los presets oficiales, compatibles con el runtime ONNX de Supertone.
- Diez voces preset incluidas (F1–F5, M1–M5) como embeddings de estilo fijos.
- Entrenamiento y evaluación de los módulos en PyTorch (el repositorio incluye código de entrenamiento).
- No se documentan capacidades de tool calling, agentes, visión ni audio de entrada más allá del codificador de habla para clonación.

## Casos de uso

- Clonación de voz para audiolibros y narración: a partir de una muestra corta de un locutor se genera el JSON de estilo y se sintetiza texto largo con esa voz, sin necesidad de reentrenar el modelo.
- Localización de contenidos a cinco idiomas: el soporte de en, es, fr, ko y pt permite generar versiones dobladas de un mismo guion manteniendo el estilo de voz de referencia.
- Prototipado de asistentes de voz: el pipeline completo en PyTorch facilita integrar el TTS en aplicaciones Python y ajustar módulos concretos (duración, vocoder) sin depender de ONNX.
- Investigación en TTS y clonación: al ser entrenable, permite experimentar con el estimador de flujo, los codificadores de estilo y la normalización de latentes sobre datos propios.
- Generación de voces sintéticas para entornos de prueba: los presets F1–M5 y los estilos muestreados permiten crear diálogos de prueba sin locutores reales.
- Doblaje y postproducción de audio a 44,1 kHz: la frecuencia de muestreo del vocoder es adecuada para integrar el audio en flujos de edición estándar.
- Evaluación comparativa de sistemas TTS: los módulos convertidos reproducen las salidas oficiales, lo que permite usarlos como referencia en experimentos de reproducibilidad.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre 229 hablantes excluidos del entrenamiento, con `clone_voice` sin refinamiento:

| Metrica | Valor |
|---|---|
| Similitud de hablante (WavLM-SV) | 0,875 |
| WER (Whisper) | 0,8 % |
| UTMOS | 4,43 |
| UTMOS minimo por hablante | 3,5 |

No se han publicado resultados comparativos con otros sistemas TTS en la información disponible.

## Requisitos de hardware

- El repositorio ocupa 0,6 GB y el conjunto de módulos suma unos 115 M de parámetros, por lo que la inferencia cabe holgadamente en GPUs de consumo.
- VRAM estimada: no disponible de forma explícita; por el tamaño de los pesos, inferior a 1 GB en precisión completa y muy por debajo en GPU de 8 GB.
- GPU recomendadas: cualquier GPU NVIDIA con al menos 8 GB (RTX 3060, RTX 4060, RTX 4090); también es viable en CPU para inferencia puntual, aunque no se documentan latencias.
- Opciones de despliegue: PyTorch con el paquete `open_supertonic_tts` y `torch.load(..., weights_only=False)`; el JSON de estilo generado es compatible con el runtime ONNX oficial de Supertone. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Clonacion zero-shot | Licencia | Formato |
|---|---|---|---|---|---|
| Open Supertonic 2 PyTorch (este) | ~115 M | en, es, fr, ko, pt | Si (codificadores de estilo) | openrail | PyTorch `.pt` + JSON |
| Supertonic 2 oficial (Supertone) | no disponible | no disponible | No (solo presets F1–M5) | no disponible | ONNX |
| Alternativas TTS open source de tamaño similar | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks de los modelos alternativos en la información proporcionada, por lo que no es posible una comparación cuantitativa de rendimiento.

## Limitaciones y advertencias

- Reimplementación no oficial: no está afiliada ni respaldada por Supertone Inc.; puede no ser exactamente el mismo modelo ni el mismo procedimiento de entrenamiento.
- Los módulos nuevos (codificador de habla y codificadores de estilo) son aproximaciones propias del autor, no componentes de Supertone, y se entrenaron sin los datos privados de entrenamiento de la compañía.
- El entrenamiento con este código no garantiza reproducir los resultados de Supertone; la ponderación de pérdidas, el procesamiento de datos y algunos detalles se completaron por suposición.
- Puntos débiles documentados: referencias de audio degradadas e idiomas ausentes de los datos de entrenamiento de los codificadores de estilo.
- Riesgo de alucinación y errores de pronunciación en textos fuera de dominio o en idiomas no cubiertos.
- Sesgos de los datos de entrenamiento (predominantemente inglés en el codificador de estilo TTL, con unos 1.200 hablantes) que pueden afectar a la fidelidad de la clonación en otras lenguas o acentos.
- Licencia OpenRAIL: incluye restricciones de uso; conviene revisar el archivo LICENSE antes de un uso comercial.
- Los pesos son objetos pickle (`torch.nn.Module`), lo que exige `weights_only=False` y confiar en el origen de los archivos; se recomienda verificar los checksums de `pt/SHA256SUMS`.
- No se documentan latencias, throughput ni requisitos de VRAM medidos, lo que dificulta planificar despliegues en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/fdemelo/open-supertonic2-pytorch
- Modelo base oficial: https://huggingface.co/Supertone/supertonic-2
- Código (definiciones, inferencia, entrenamiento y evaluación): https://github.com/femelo/open-supertonic-tts
- Paper SupertonicTTS (Kim et al.): https://arxiv.org/abs/2503.23108
