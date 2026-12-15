# alisharjeell/silent-whisper-v2

## Resumen

Silent Whisper 2 (v2.0.0) es un paquete de modelos cuantizados en INT8 y formato ONNX para lectura labial y reconocimiento de habla silenciosa o susurrada en ingles, publicado por el autor alisharjeell bajo el paraguas del proyecto Kespora. No es un modelo unico, sino un bundle de inferencia en CPU que combina un encoder visual Conformer de 12 capas con cabeza CTC de 5.049 tokens, un decoder Transformer de atencion de 6 capas, un encoder/decoder acustico Faint-Whisper-Tiny de 39M de parametros y un modelo de lenguaje local SmolLM2-360M en INT8 para rescoring contextual y fusion audio-visual.

El problema que resuelve es la dictacion silenciosa o en susurro muy debil en Windows, sin enviar audio ni video a la nube: el pipeline procesa fotogramas de la webcam para leer los labios y, opcionalmente, una senal acustica de baja energia filtrada con un HPF a 180 Hz y DSP de fricativas entre 1,5 y 6,5 kHz. La relevancia actual esta en que todo el stack corre en CPU con cuantizacion INT8, con un tamano total de unos 708 MB y verificacion SHA-256, lo que lo hace desplegable en portatiles sin GPU dedicada.

El contexto de este modelo es limitado en comparacion con LLM generalistas: no es un modelo conversacional, sino un sistema de reconocimiento de voz visual y acustica orientado a una aplicacion de escritorio concreta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida: Conformer visual (12 capas) + CTC head (5.049 tokens) + decoder Transformer de atencion (6 capas) + Faint-Whisper-Tiny acustico (39M) + SmolLM2-360M para rescoring |
| Parametros totales | No disponible de forma agregada; componentes: Faint-Whisper-Tiny 39M, SmolLM2-360M, encoder visual y decoder de atencion sin cifra explicita |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (no es un modelo de contexto largo; opera por ventanas de fotogramas y clips) |
| Tipos de cuantizacion | INT8 per-channel (cabezas FP32) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | MIT |
| Formato de pesos | ONNX (INT8) + tokenizers JSON (SentencePiece visual, BPE Whisper y SmolLM2) |

## Arquitectura y entrenamiento

El componente visual es un encoder Conformer de 12 capas afinado para lectura labial, con una cabeza CTC de 5.049 tokens sobre un vocabulario SentencePiece visual. El decoder es un Transformer de atencion de 6 capas que aplica puntuacion de prefijos CTC en haz segun el metodo de Watanabe, lo que permite refinar hipotesis sin salir del modo streaming. El modulo acustico Faint-Whisper-Tiny (39M) esta afinado para capturar susurros debiles tras un filtro paso alto a 180 Hz y realce de fricativas en la banda 1,5-6,5 kHz. El sistema integra ademas SmolLM2-360M en INT8 como modelo de lenguaje para rescoring contextual y fusion audio-visual.

No se dispone de datos sobre el numero de tokens de entrenamiento, composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. El autor reporta mejoras respecto a la version 1 (v1.0.1) en LRS3 y en pruebas con webcam real, lo que indica un ciclo de afinado iterativo sobre datos propios y de referencia.

## Capacidades

- Reconocimiento de habla silenciosa a partir de video de webcam (lectura labial) en ingles.
- Reconocimiento de susurro debil combinado con senal acustica filtrada (modo Faint Whisper).
- Fusion audio-visual para mejorar la precision cuando hay una fuente de audio muy tenue.
- Decodificacion CTC con rescoring por prefijos en haz (Watanabe).
- Rescoring contextual con SmolLM2-360M integrado en el bundle.
- Inferencia 100% local en CPU con ONNX Runtime e INT8.
- No soporta tool calling, function calling ni razonamiento multi-paso: no es un modelo de proposito general.
- No dispone de modo thinking ni capacidades de vision general (solo lectura labial).
- No soporta otros idiomas distintos del ingles.

## Casos de uso

- Dictado silencioso en entornos ruidosos o donde hablar en voz alta no es posible (bibliotecas, oficinas abiertas, transporte): el encoder visual Conformer procesa fotogramas de webcam y produce texto sin requerir microfono.
- Accesibilidad para personas con discapacidad vocal o afonia: el pipeline de lectura labial permite transcribir el habla articulada sin emision sonora, con el modulo Faint Whisper como refuerzo cuando hay susurro residual.
- Comunicacion en entornos con requisitos de privacidad: al ejecutarse integramente en CPU con ONNX Runtime y sin llamadas a red, el bundle es adecuado para entornos sanitarios, legales o industriales donde no se permite enviar audio ni video a la nube.
- Dictado en portatiles sin GPU: con ~708 MB totales y cuantizacion INT8, el sistema cabe en memoria de un portatil convencional y evita la dependencia de CUDA.
- Aplicaciones de escritorio Windows con integracion nativa: el proyecto publica instalador para Windows (v2.0.0), lo que facilita su uso como componente de dictado en herramientas de productividad.
- Investigacion en reconocimiento visual de habla: los ficheros ONNX y los tokenizers permiten reproducir los benchmarks LRS3 y evaluar variantes del pipeline en entornos academicos.
- Transcripcion de videos de conferencias o TED donde el audio es deficiente pero el plano facial es claro: el modelo esta afinado sobre LRS3 (TED) y reporta 11,23% WER en el split de desarrollo no visto.

## Benchmarks y rendimiento

Resultados publicados por el autor en la model card (CPU local, INT8):

| Benchmark | Silent Whisper 1 (v1.0.1) | Silent Whisper 2 (v2.0.0) | Mejora |
|---|---:|---:|---:|
| LRS3 Unseen Dev (TED) | 19,28% WER | 11,23% WER | -8,05 pp |
| LRS3 Held-Out Test (561 clips) | 29,45% (176 exactos) | 27,19% (233 exactos) | -2,26 pp |
| Webcam real silenciosa, hablante `p3` (80 clips sin voz) | 54,49% (7/80 exactos) | 44,94% (21/80 exactos) | -9,55 pp |
| Webcam de portatil, frases no vistas (silencio puro) | ~60%+ WER | 39,30% WER | -21+ pp |
| Webcam de portatil, frases no vistas (Faint Whisper Boost) | No disponible | 25,74% WER (51,2% exactos) | Nuevo motor audio-visual |
| Susurro debil con ruido (`-22 dB`, 4 dB SNR) | 66,92% (tiny.en stock) | 41,15% WER | -25,77 pp |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible; el modelo no es de proposito general y no aplica ese tipo de evaluacion.

## Requisitos de hardware

- VRAM estimada para inferencia: 0 GB en GPU; el bundle esta disenado para CPU con ONNX Runtime e INT8.
- Memoria RAM estimada: no disponible de forma explicita; el peso total de los ficheros es de unos 708 MB, por lo que se recomienda al menos 2-4 GB de RAM libre para cargar todos los componentes.
- GPU recomendadas: no aplica; el modelo se distribuye como bundle CPU. No se documenta soporte CUDA/TensorRT.
- Cabe en consumer GPU: si, aunque no es el objetivo; podria ejecutarse en cualquier GPU moderna si se compila con un backend ONNX compatible, pero el autor no lo documenta.
- Opciones de despliegue: ONNX Runtime (libreria declarada), integracion en la aplicacion de escritorio Windows del proyecto; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no son adecuados para este tipo de pipeline.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; el autor describe el sistema como "real-time" en la aplicacion de escritorio, sin cifras concretas.

## Comparativa con modelos similares

| Modelo | Enfoque | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Silent Whisper 2 (v2.0.0) | Lectura labial + susurro + fusion audio-visual | Bundle ~708 MB (Faint-Whisper-Tiny 39M + SmolLM2-360M + Conformer visual + decoder) | No disponible | 11,23% WER LRS3 Dev; 25,74% WER webcam con Faint Whisper | MIT | Hugging Face + instalador Windows |
| Whisper tiny.en (OpenAI) | ASR acustico | ~39M | 30 s por ventana (arquitectura Whisper) | Referencia en la propia model card: 66,92% WER en susurro `-22 dB` | MIT | Hugging Face, multiples backends |
| SmolLM2-360M (HuggingFaceTB) | LLM de texto | 360M | 8.192 tokens (segun documentacion publica del modelo) | No comparable en tarea; se usa aqui solo como rescoring | Apache 2.0 | Hugging Face |
| Modelos de lectura labial tipo AV-HuBERT / Auto-AVSR | Reconocimiento visual de habla | No disponible en la informacion | No disponible | No disponible en la informacion | Variable | Repositorios de investigacion |

La comparativa con modelos de lectura labial puros no se puede cerrar con cifras porque la informacion disponible no incluye sus resultados bajo el mismo protocolo. Frente a Whisper tiny.en, el bundle reporta una mejora de 25,77 puntos porcentuales de WER en susurro debil con ruido.

## Limitaciones y advertencias

- Solo ingles: no hay soporte multilingue, por lo que no es adecuado para dictado en castellano ni en otros idiomas.
- Dependencia de la calidad de la webcam y de la iluminacion: los benchmarks con webcam real muestran WER superiores al 25-45%, muy por encima de los resultados en LRS3.
- Riesgo de alucinacion y errores de sustitucion en palabras poco frecuentes, nombres propios y vocabulario tecnico, especialmente en modo silencioso puro.
- El modulo SmolLM2-360M de rescoring puede introducir correcciones erroneas si el contexto es ambiguo; conviene validar en produccion.
- La licencia MIT permite uso comercial, pero el bundle depende de otros componentes (Whisper, SmolLM2) cuyas licencias deben respetarse por separado (MIT y Apache 2.0 respectivamente, segun la documentacion publica de esos modelos).
- No es un modelo de proposito general: no ofrece tool calling, agentes, vision general ni razonamiento; no debe evaluarse con benchmarks de LLM.
- El repo tiene 0 descargas y 1 like en el momento de la consulta, lo que indica una adopcion muy temprana y poca validacion externa.
- La fecha de creacion del repo (2026-12-15) y la ausencia de pipeline declarado en Hugging Face sugieren que la integracion con `transformers` no esta soportada; el consumo debe hacerse via ONNX Runtime.
- No se documentan sesgos demograficos del modelo visual; al entrenarse sobre LRS3 (TED) y datos propios, puede degradarse con hablantes fuera de esa distribucion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alisharjeell/silent-whisper-v2
- Repositorio GitHub del proyecto: https://github.com/AliSharjeell/SilentWhisper
- Instalador Windows v2.0.0: https://github.com/AliSharjeell/SilentWhisper/releases/tag/v2.0.0
- Sitio web del proyecto: https://kespora.co
- No se han encontrado papers, blogs ni demos adicionales en la informacion proporcionada.
