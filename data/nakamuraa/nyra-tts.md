# Nakamuraa/Nyra-TTS

## Resumen

Nyra-TTS es un modelo de síntesis de voz (text-to-speech) de una sola hablante, entrenado desde cero por el desarrollador independiente Nakamuraa (NakamuraIA) para portugués de Brasil. Está construido sobre la arquitectura Kitsune-TTS VITS2-Slim, una variante ligera de VITS2, y genera audio WAV mono a 22.050 Hz. El checkpoint publicado corresponde al paso 250.000 de entrenamiento, seleccionado mediante escucha ciega entre distintos hitos del entrenamiento. Su tamaño es reducido: el generador ronda los 39,6 millones de parámetros y el archivo de inferencia pesa 152 MiB, lo que permite ejecutarlo en CPU, GPU e incluso TPU.

El modelo resuelve un caso muy concreto: disponer de una voz sintética femenina de estilo anime en portugués brasileño, con prosodia controlable mediante los parámetros `noise_scale` y `length_scale`. No es un sistema multilingüe ni multi-hablante; está especializado en una única voz llamada `nyra`. Su relevancia es limitada pero clara para proyectos de doblaje, prototipos de asistentes conversacionales o contenido creativo en portugués, donde un modelo pequeño y desplegable en hardware modesto resulta útil.

La licencia es un punto crítico: el código hereda GPL-3.0-only de Kitsune-TTS, pero la licencia de los pesos y del dataset aún no está confirmada. El autor recomienda tratarlo como uso personal o experimental y no redistribuirlo comercialmente hasta que se defina. El repositorio tiene 47 descargas y 1 like, lo que indica un proyecto reciente y de nicho.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Kitsune-TTS VITS2-Slim (variante ligera de VITS2, generador condicional con decoder basado en flujo) |
| Parametros totales | ~39,6 millones (generador) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica; texto máximo de 192 fonemas por síntesis |
| Tipos de cuantizacion | no disponible (solo se publican pesos en `.pth` de PyTorch; no se documentan cuantizaciones GGUF ni ONNX) |
| Idiomas soportados | portugués de Brasil (pt-BR) |
| Licencia | other; código GPL-3.0-only, pesos y datos pendientes de confirmar |
| Formato de pesos | `.pth` (PyTorch), checkpoint de inferencia de 152 MiB y checkpoint completo de 990 MiB |
| Frecuencia de muestreo | 22.050 Hz, mono |
| Representación mel | 80 canales, hop 256, fmax 8000 |
| Pasos de entrenamiento | 250.000 |
| Tamaño del repositorio | 0,2 GB |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Kitsune-TTS VITS2-Slim, una implementación ligera de VITS2. VITS2 es un modelo generativo condicional de extremo a extremo que combina un encoder de texto, un decoder basado en flujos normalizadores y un vocoder integrado, entrenado con pérdidas adversariales y de reconstrucción. La variante "Slim" reduce el número de parámetros del generador hasta aproximadamente 39,6 millones, lo que explica su reducido peso y su capacidad de ejecución en CPU. La salida se produce a 22.050 Hz en mono, con representación mel de 80 canales, hop 256 y frecuencia máxima de 8.000 Hz.

El entrenamiento se realizó desde cero sobre una única voz, con 36.801 clips de entrenamiento y 809 de validación, lotes de tamaño 4 y clips de audio de 6 segundos. Se completaron 250.000 pasos, con precisión bf16 tanto en TPU v5e-1 (hasta aproximadamente el paso 212.000) como en una NVIDIA L4 en el tramo final. No se documenta el número total de tokens de audio ni la composición exacta del dataset más allá del recuento de clips. Tampoco se menciona el uso de RLHF, DPO ni técnicas de alineación; el ajuste se limitó a la selección del checkpoint mediante escucha ciega entre los hitos de 140.000 a 250.000 pasos. Como innovación destacable, el autor documenta la corrección de un artefacto de inferencia (una coma sintética añadida tras los signos de puntuación) sin modificar el dataset.

## Capacidades

- Síntesis de voz de una única hablante (`nyra`) en portugués de Brasil, con salida WAV mono a 22.050 Hz.
- Control de prosodia mediante `noise_scale` (valor por defecto 0,667) y de velocidad mediante `length_scale` (valor por defecto 1,0).
- Ejecución en CPU, GPU y TPU, gracias al reducido tamaño del generador (~39,6 millones de parámetros).
- Procesamiento de texto de hasta 192 fonemas por síntesis; el texto se convierte a fonemas con eSpeak NG y se normalizan números con num2words.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso.
- No soporta visión, audio de entrada ni modo de pensamiento.
- No acepta marcadores de emoción ni etiquetas de estilo.
- No es multilingüe: solo portugués de Brasil.

## Casos de uso

- Doblaje y localización de contenido breve en portugués de Brasil: el modelo puede generar líneas de diálogo para vídeos, cortos o animaciones, dividiendo el guion en frases de menos de 192 fonemas para preservar la prosodia.
- Prototipado de asistentes de voz: integrado en un pipeline de Python con `KitsuneSynthesizer`, permite validar la experiencia conversacional en portugués antes de invertir en un TTS comercial.
- Contenido creativo y fan projects de estilo anime: la voz `nyra` está pensada para este nicho, y su reducido tamaño facilita su uso en entornos domésticos sin GPU dedicada.
- Generación de audiolibros o narraciones cortas: con `length_scale` ajustable se puede ralentizar la locución para mejorar la comprensión, siempre fragmentando el texto en frases.
- Pruebas de accesibilidad y lectura de texto en aplicaciones: al ejecutarse en CPU, puede desplegarse en servidores modestos para leer notificaciones o contenido en portugués.
- Investigación y experimentación con VITS2: el checkpoint completo de 990 MiB permite reanudar el entrenamiento y hacer fine-tuning sobre la voz, útil para estudiar la arquitectura o adaptarla a otros registros.
- Generación de locuciones para juegos independientes: la licencia de los pesos debe aclararse antes de cualquier distribución comercial, por lo que de momento encaja en prototipos y demos internas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explícitamente que no hay MOS ni métricas automáticas publicadas; la única evaluación documentada es una escucha ciega entre checkpoints (140k a 250k) en la que el paso 250.000 resultó el favorito.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB para el generador de 152 MiB en fp32; en la práctica, unos pocos cientos de MiB incluyendo el runtime de PyTorch.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; el autor entrenó el tramo final en una NVIDIA L4. Funciona también en A100, H100, RTX 4090 y GPUs consumer modestas.
- Cabe en GPU consumer: sí, en cualquier GPU consumer moderna (GTX 1050 o superior, RTX 20/30/40, etc.), e incluso en CPU.
- Opciones de despliegue: el paquete Python `kitsune` con PyTorch, `soundfile`, `phonemizer`, `num2words` y `pyloudnorm`; requiere `espeak-ng` y `libsndfile1` en Debian/Ubuntu. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo TTS de este tipo.
- Latencia y throughput estimados: no disponibles. El tamaño reducido sugiere inferencia rápida en CPU, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Contexto / texto maximo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nyra-TTS | ~39,6 M (generador) | pt-BR | 192 fonemas | other (pesos sin confirmar) | Hugging Face, 47 descargas |
| Piper (voces pt-BR) | no disponible | múltiples, incl. pt-BR | por frase | MIT / GPL según voz | Hugging Face, ampliamente usado |
| Coqui TTS (XTTS v2) | no disponible | multilingüe | por frase | Coqui Public Model License (no comercial) | Hugging Face, muy extendido |
| VITS2 original | no disponible | multilingüe según entrenamiento | por frase | MIT (código) | GitHub |

La comparación es aproximada: no se dispone de datos de rendimiento de Nyra-TTS frente a estas alternativas, y las cifras de parámetros de Piper, XTTS v2 y VITS2 no están publicadas en la información disponible. Nyra-TTS se distingue por su tamaño muy reducido y su especialización en una única voz pt-BR, mientras que Piper y XTTS v2 ofrecen cobertura multilingüe y multi-hablante a costa de mayor complejidad.

## Limitaciones y advertencias

- Una sola voz (`nyra`) y un solo idioma (portugués de Brasil); no sirve para otros idiomas ni para cambiar de hablante.
- Las frases largas pueden degradar la prosodia; el autor recomienda dividir el texto en frases y respetar el límite de 192 fonemas.
- Los números y siglas deben escribirse por extenso; el modelo no los normaliza de forma fiable.
- No acepta marcadores de emoción ni etiquetas de estilo, lo que limita el control expresivo.
- No hay MOS ni métricas automáticas publicadas, por lo que la calidad subjetiva no está cuantificada.
- Riesgo de alucinación acústica y artefactos en los bordes de frase; el autor documenta y corrige un artefacto de coma sintética, pero pueden aparecer otros.
- Sesgos: al entrenarse sobre una voz y un dataset concreto, puede reflejar particularidades de pronunciación y prosodia de esa hablante; no se documentan sesgos demográficos.
- Restricciones de licencia: el código es GPL-3.0-only, pero la licencia de los pesos y del dataset no está confirmada. El autor pide tratarlo como uso personal o experimental y no redistribuirlo comercialmente hasta que se defina.
- Para producción comercial es imprescindible aclarar la licencia de los pesos y verificar que el dataset de entrenamiento no impone restricciones adicionales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Nakamuraa/Nyra-TTS
- Repositorio del proyecto: https://github.com/NakamuraIA/Nyra-TTS
- Kitsune-TTS (arquitectura base): https://github.com/Heitorkk2/Kitsune-TTS
- VITS2 (inspiración): https://github.com/daniilrobnikov/vits2
- eSpeak NG: https://github.com/espeak-ng/espeak-ng
- VCTK Corpus: https://datashare.ed.ac.uk/handle/10283/3443
- Perfil del autor: https://github.com/NakamuraIA
- Perfil de Heitorkk2: https://github.com/Heitorkk2
- Perfil de Everteson: https://github.com/Everteson
