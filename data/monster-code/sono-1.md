# Monster-Code/Sono-1

## Resumen

Sono-1-mini es un sistema de síntesis de voz (text-to-speech) en inglés desarrollado por Monster-Code, entrenado desde cero sobre el corpus LJSpeech. Se compone de dos módulos: un modelo acústico no autorregresivo de estilo FastSpeech con 15,44 millones de parámetros y un vocoder de estilo HiFi-GAN con 1,73 millones de parámetros. En total, unos 17,2 millones de parámetros, lo que lo sitúa en la categoría de modelos extremadamente ligeros para TTS.

La innovación principal reside en su alineador convolucional entrenado conjuntamente mediante forward-sum loss y búsqueda de alineamiento monótona, que genera las duraciones sin necesidad de un alineador externo como Montreal Forced Aligner ni de un fonemizador. El alineador se descarta de los pesos publicados, de modo que la inferencia solo requiere el modelo acústico y el vocoder.

Es relevante por su tamaño reducido (repositorio de 0,1 GB) y su licencia MIT, que permite uso comercial sin restricciones. Está pensado para entornos con recursos muy limitados, prototipado rápido y aplicaciones embebidas donde un TTS de gran tamaño no es viable. La entrada es a nivel de carácter, la salida es audio mono a 22,05 kHz y el modelo solo soporta inglés con una única voz femenina.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo acústico FastSpeech no autorregresivo (5+5 bloques FFT, d=320) + vocoder HiFi-GAN |
| Parametros totales | ~17,2 M (15,44 M acústico + 1,73 M vocoder) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (entrada a nivel de carácter, sin ventana definida) |
| Tipos de cuantizacion | No disponible (pesos en safetensors; no se documentan cuantizaciones) |
| Idiomas soportados | Inglés (en) |
| Licencia | MIT |
| Formato de pesos | safetensors (vocoder_original.safetensors y pesos del modelo acústico) |

## Arquitectura y entrenamiento

El modelo acústico es un transformer no autorregresivo de estilo FastSpeech con 5 bloques FFT en el encoder y 5 en el decoder, dimensión oculta d=320 y entrada a nivel de carácter. Incorpora un alineador convolucional entrenado conjuntamente que produce las duraciones mediante forward-sum loss y búsqueda de alineamiento monótona, eliminando la dependencia de un fonemizador o de MFA. El vocoder es un generador de estilo HiFi-GAN entrenado sobre mels reales de LJSpeech.

Los datos de entrenamiento proceden de LJSpeech 1.1 (dominio público), con 13.000 clips de entrenamiento y 100 de validación, aproximadamente 24 horas de audio de una única hablante femenina. El modelo acústico se entrenó durante 10.000 pasos con AdamW, precisión bf16, EMA 0,999 y una pérdida combinada de L1 sobre mel más pérdidas de duración, forward-sum y binarización. El vocoder se entrenó durante 40.000 pasos: primero con pérdida mel y después con entrenamiento GAN usando discriminadores MPD y MSD. Se aplica una corrección global de duración (parámetro `speed` = 0,90 en `config.json`) para compensar duraciones predichas sistemáticamente cortas.

## Capacidades

- Síntesis de voz en inglés a partir de texto, con salida de audio float32 a 22,05 kHz.
- Generación no autorregresiva, lo que permite inferencia en un solo paso por secuencia sin decodificación iterativa.
- Alineamiento de duraciones integrado en el modelo, sin fonemizador ni alineador externo.
- Entrada a nivel de carácter; los caracteres desconocidos se mapean a `<unk>`.
- Control de velocidad mediante el parámetro `speed` de configuración.
- Inferencia por línea de comandos (`python inference.py "texto" salida.wav`) o mediante la clase `TinyTTSPipeline`.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, visión ni audio de entrada.
- No dispone de modo thinking ni de capacidades multilingües.

## Casos de uso

- Prototipado rápido de interfaces de voz: al ocupar 0,1 GB y requerir solo `torch`, `numpy`, `safetensors`, `soundfile` y `huggingface_hub`, se puede integrar en un script de pocas líneas para validar una idea de producto de voz sin infraestructura dedicada.
- Aplicaciones embebidas y de borde: con ~17 M de parámetros, el modelo cabe en dispositivos con memoria muy limitada donde un TTS de cientos de millones de parámetros no es viable.
- Generación de avisos y locuciones cortas: frases de atención al cliente, mensajes de estado o notificaciones pregrabadas que requieren una voz consistente y ligera.
- Pruebas automatizadas de pipelines de audio: sirve como generador de audio sintético barato para tests de integración de sistemas de ASR o de procesamiento de voz.
- Educación y demostraciones: ejemplo didáctico de arquitectura FastSpeech + HiFi-GAN con alineador conjunto, útil para cursos y tutoriales de TTS.
- Accesibilidad en herramientas de escritorio: lectura de texto a voz para aplicaciones locales en inglés donde el consumo de recursos es crítico.
- Investigación en modelos pequeños: base para experimentos de destilación, cuantización o comparación de vocoders en entornos con presupuesto computacional reducido.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card únicamente reporta métricas de entrenamiento: L1 mel de validación ~0,33 frente a ~0,25 en entrenamiento, lo que indica un sobreajuste leve.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB; con ~17 M de parámetros en float32, los pesos ocupan aproximadamente 70 MB, más el overhead de activaciones y del runtime de PyTorch.
- GPU recomendadas: cualquier GPU moderna es suficiente; no se requiere A100, H100 ni RTX 4090. Una GPU de gama baja o incluso integrada puede ejecutar el modelo.
- Cabe en cualquier GPU de consumo e, incluso, es viable en CPU para frases cortas.
- Opciones de despliegue: inferencia nativa en PyTorch mediante `inference.py` o `TinyTTSPipeline`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (herramientas orientadas a LLM, no a este tipo de modelo).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / entrada | Idioma | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Sono-1-mini | ~17,2 M | Carácter, sin ventana definida | Inglés | MIT | Hugging Face |
| Tacotron 2 + HiFi-GAN (referencia) | ~28 M + ~14 M | Carácter/fonema | Inglés (multilenguaje según checkpoint) | Varía (a menudo MIT/Apache) | Hugging Face, repos de referencia |
| VITS (modelos pequeños) | ~20-40 M | Fonema/carácter | Multilenguaje según checkpoint | MIT en implementaciones comunes | Hugging Face |
| Piper (voces ligeras) | ~5-20 M por voz | Fonema | Multilenguaje | MIT | Repos de Rhasspy |

La comparación con estos modelos es orientativa: Sono-1-mini destaca por su licencia MIT, su entrenamiento desde cero y su pipeline autocontenido sin fonemizador, pero no se dispone de benchmarks objetivos que permitan comparar calidad de audio frente a alternativas.

## Limitaciones y advertencias

- Una única hablante (femenina) y solo inglés; no soporta otras voces ni idiomas.
- Audio a 22,05 kHz, por debajo de los 44,1 kHz habituales en TTS de mayor calidad.
- Sin normalización de texto: los números y abreviaturas deben escribirse como palabras; los caracteres desconocidos se mapean a `<unk>`.
- Prosodia sobresuavizada y artefactos ligeros esperables por el tamaño reducido del modelo.
- Sobreajuste leve documentado (L1 mel de validación ~0,33 frente a ~0,25 de entrenamiento); los pesos publicados son el último checkpoint EMA, no el de mejor validación.
- La corrección global de duración (`speed` = 0,90) es un ajuste heurístico, no aprendido, que puede no generalizar a todos los textos.
- Riesgo de alucinación acústica: el modelo puede producir pronunciaciones incorrectas ante texto no visto, especialmente con caracteres fuera del vocabulario de entrenamiento.
- Licencia MIT: permite uso comercial sin restricciones, pero el modelo se distribuye sin garantías.
- No apto para clonación de voz, multilingüismo ni aplicaciones que requieran control fino de prosodia o emoción.

## Enlaces

- Hugging Face: https://huggingface.co/Monster-Code/Sono-1
- Dataset LJSpeech: https://huggingface.co/datasets/keithito/lj_speech
- Muestras de audio: samples/sample_0.wav, samples/sample_1.wav, samples/sample_2.wav, samples/sample_3.wav (dentro del repositorio del modelo)
