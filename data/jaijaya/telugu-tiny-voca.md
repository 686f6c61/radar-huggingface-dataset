# JaiJaya/telugu-tiny-voca

## Resumen

Telugu Tiny-Voca es un modelo de síntesis de voz (text-to-speech) end-to-end para telugu, entrenado desde cero por el desarrollador JaiJaya. Se trata de un modelo extremadamente compacto: 4,49 millones de parámetros y un checkpoint PyTorch de 18 MB que incluye el sintetizador de forma de onda. Su arquitectura combina un backbone Transformer no autorregresivo con RoPE, predictores de duración, F0, VUV y energía, y un sintetizador NSF-iSTFT de fase continua diseñado para eliminar el zumbido metálico típico de vocoders ligeros.

El modelo se entrena sobre 15,74 horas de voz femenina en telugu a 24 kHz procedente del dataset AI4Bharat/Rasa, y genera audio a 24 kHz en CPU en tiempo real gracias a su diseño no autorregresivo. Es relevante porque demuestra que es posible obtener TTS inteligible en un idioma de bajos recursos con un presupuesto de parámetros mínimo y sin depender de modelos grandes multilingües.

La receta completa (código de entrenamiento, script de inferencia, demo Gradio y notebook didáctico) está publicada bajo licencia Apache-2.0, lo que facilita su reproducción y su uso comercial. El modelo está pensado para despliegues ligeros, prototipos y aplicaciones embebidas donde el coste computacional es crítico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TTS neuronal end-to-end no autorregresiva source-filter: encoder de texto de 4 capas + predictores de duración/F0/VUV/energía + Frame Transformer A (2 capas) y B (5 capas) con RoPE + sintetizador NSF-iSTFT |
| Parametros totales | 4,49 M (checkpoint de 18 MB) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de TTS, no de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | telugu (te) |
| Licencia | Apache-2.0 |
| Formato de pesos | PyTorch (`best.pt`) |
| Frecuencia de muestreo | 24 kHz |
| Sintetizador | NSF-iSTFT con `n_fft=1024`, `hop=256`, 64 armónicos, fase continua FP64 |
| Entrenamiento adversarial | LSGAN con discriminadores MPD + MRD (`adv=1.0`, `fm=4.0`) |
| Dataset de entrenamiento | AI4Bharat/Rasa (voz femenina telugu), 15,74 horas a 24 kHz |

## Arquitectura y entrenamiento

El modelo sigue un esquema source-filter no autorregresivo. Un encoder de texto de 4 capas procesa la entrada y alimenta cuatro predictores acústicos (duración, F0, VUV y energía). A continuación, dos bloques Transformer con RoPE (Frame Transformer A de 2 capas y B de 5 capas) modelan la secuencia de frames acústicos. La síntesis final la realiza un sintetizador NSF-iSTFT de fase continua que combina una excitación armónica anti-aliasing en FP64 con ruido sordo filtrado, lo que elimina el zumbido metálico habitual en vocoders ligeros.

El entrenamiento se realizó desde cero durante 30.000 pasos en una única NVIDIA RTX 3060 (12 GB) con AMP en BF16 y batch size 40, sobre 15,74 horas de voz femenina en telugu del dataset AI4Bharat/Rasa. La fase adversarial con LSGAN (discriminadores MPD y MRD) se activó en el paso 2.000. No se documenta el uso de RLHF ni DPO, algo esperable en un modelo de TTS. La arquitectura está inspirada en n4ze3m/tiny-voca.

## Capacidades

- Síntesis de voz en telugu a partir de texto, con salida a 24 kHz.
- Generación no autorregresiva, lo que permite síntesis en tiempo real en CPU.
- Modelado explícito de prosodia mediante predictores de duración, F0, VUV y energía.
- Control de la excitación armónica y del ruido sordo para reducir artefactos metálicos.
- Inferencia por línea de comandos y mediante interfaz web Gradio incluida en el repositorio.
- Entrenamiento y ajuste fino reproducibles con el código publicado.
- No soporta tool calling, agentes, visión, audio de entrada ni razonamiento multi-paso: es exclusivamente un modelo de TTS.
- Capacidad multilingüe: únicamente telugu.

## Casos de uso

- Lectura de noticias y artículos en telugu: el modelo puede convertir texto en audio a 24 kHz en CPU, adecuado para servicios de accesibilidad o podcasts automatizados de bajo coste.
- Asistentes de voz para dispositivos embebidos: con 18 MB de checkpoint y síntesis en CPU en tiempo real, encaja en Raspberry Pi o dispositivos IoT sin GPU.
- Audiolibros y contenido educativo: permite generar narraciones en telugu de forma masiva sin infraestructura de GPU, usando el script de inferencia por lotes.
- Pruebas de concepto y demos interactivas: la app Gradio incluida permite desplegar una demo funcional en minutos sobre CPU.
- Investigación en TTS de bajos recursos: la receta completa (código, notebook y curvas de entrenamiento) sirve como base para adaptar el modelo a otros idiomas con pocos datos.
- Localización de interfaces y avisos: generación de mensajes de voz pregrabados en telugu para aplicaciones móviles o sistemas de megafonía.
- Ajuste fino sobre dominios concretos: al estar entrenado desde cero y con código abierto, se puede reentrenar con un corpus específico (por ejemplo, voz masculina o dominio médico) partiendo de los pesos publicados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MOS, MCD, WER) en la información disponible. La model card únicamente reporta métricas internas de validación durante el entrenamiento:

| Metrica | Inicio (paso 500) | Mejor (paso) | Final (paso 30.000) |
|---|---|---|---|
| val/mel | 1,0566 | 0,8115 (29.000) | 0,8141 |
| val/stft | 2,0496 | 1,8728 (3.500) | 1,8931 |
| val/dur | 0,0415 | 0,0317 (30.000) | 0,0317 |
| val/f0 | 0,1490 | 0,1101 (29.000) | 0,1107 |
| val/f0_delta | 0,0264 | 0,0234 (27.500) | 0,0234 |
| val/vuv | 0,3493 | 0,2792 (19.000) | 0,2815 |
| val/energy | 0,4744 | 0,3432 (11.000) | 0,3441 |
| train/adv / fm / d | 0,00 / 0,00 / 0,30 | — | 0,5024 / 0,1246 / 0,3129 |

Estas métricas son de reconstrucción acústica interna y no son comparables con evaluaciones perceptuales de terceros.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB; el checkpoint pesa 18 MB y el modelo puede ejecutarse en CPU.
- GPU recomendadas: no requiere GPU. Entrenamiento realizado en una RTX 3060 (12 GB); para reentrenar se recomienda al menos 8-12 GB de VRAM.
- Cabe en cualquier GPU consumer e incluso en CPU sin aceleración.
- Opciones de despliegue: script de inferencia propio (`src/infer.py`), interfaz Gradio integrada y notebook de estudiante. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplicables a este tipo de modelo).
- Latencia y throughput: la model card afirma síntesis en tiempo real en CPU gracias al diseño no autorregresivo, pero no se publican cifras concretas de latencia ni de RTF.

## Comparativa con modelos similares

| Modelo | Parametros | Idioma | Contexto/entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Telugu Tiny-Voca | 4,49 M | Telugu | Texto | Apache-2.0 | Hugging Face + GitHub |
| n4ze3m/tiny-voca (inspiracion) | no disponible | Ingles (principalmente) | Texto | no disponible | GitHub |
| Modelos TTS multilingues grandes (p. ej. familia XTTS) | cientos de millones | Multiples | Texto | varía segun version | Hugging Face |

La comparación cuantitativa con alternativas no está disponible en la información proporcionada. La principal ventaja diferencial de Telugu Tiny-Voca es su tamaño (4,49 M de parámetros, 18 MB) frente a modelos multilingües de cientos de millones de parámetros, a costa de cubrir un único idioma.

## Limitaciones y advertencias

- Entrenado únicamente con voz femenina en telugu: no reproduce voces masculinas ni otros idiomas.
- Corpus de entrenamiento limitado (15,74 horas), lo que puede provocar menor robustez ante texto fuera de dominio, números, siglas o préstamos del inglés.
- Riesgo de prosodia incorrecta en frases largas o con puntuación ambigua, dado el modelado explícito de duración y F0.
- No se han publicado evaluaciones perceptuales (MOS) ni pruebas de inteligibilidad por parte de terceros.
- No dispone de control de estilo, emoción ni de hablante.
- Aunque la licencia es Apache-2.0 y permite uso comercial, el dataset de origen (AI4Bharat/Rasa) puede tener sus propias condiciones que conviene revisar antes de un despliegue en producción.
- El repositorio tiene un tamaño de 0,0 GB y muy pocas descargas (29), por lo que la comunidad y el soporte son mínimos.
- No apto para clonación de voz ni para suplantación de identidad; su uso debe limitarse a síntesis de voz genérica.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/JaiJaya/telugu-tiny-voca
- Repositorio GitHub: https://github.com/Jaya325/telugu-tiny-voca
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/JaiJaya/telugu-tiny-voca-demo
- Notebook didáctico: https://github.com/Jaya325/telugu-tiny-voca/blob/main/notebooks/Telugu_Tiny_Voca_TTS.ipynb
- Dataset AI4Bharat/Rasa: https://huggingface.co/datasets/ai4bharat/Rasa
- Proyecto de inspiración tiny-voca: https://github.com/n4ze3m/tiny-voca
