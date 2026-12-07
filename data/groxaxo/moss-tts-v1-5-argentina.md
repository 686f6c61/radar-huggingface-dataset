# groxaxo/MOSS-TTS-v1.5-Argentina

## Resumen

MOSS-TTS-v1.5-Argentina es un adaptador LoRA de bajo rango sobre el modelo de síntesis de voz OpenMOSS-Team/MOSS-TTS-v1.5, desarrollado por el usuario groxaxo. Su objetivo es especializar el modelo base en castellano rioplatense (es-AR), un dialecto con características fonéticas y prosódicas propias (yeísmo rehilado, voseo, entonación marcada) que los modelos multilingües genéricos suelen reproducir con acento neutro o peninsular. El adaptador se distribuye como pesos PEFT independientes (113 MB) que se cargan sobre el modelo base sin redistribuir sus pesos originales.

Técnicamente se trata de un LoRA con r=16 y alpha=32 aplicado exclusivamente a las proyecciones MLP del modelo de lenguaje (`gate_proj`, `up_proj`, `down_proj`), lo que supone 108 proyecciones adaptadas. El entrenamiento se realizó en dos fases curriculares: primero con el split femenino del corpus argentino y después con el masculino, reanudando desde el checkpoint de la primera época femenina. La relevancia actual radica en la escasez de adaptadores TTS específicos para variantes dialectales del español con recetas de entrenamiento reproducibles y trazabilidad de procedencia verificada por SHA-256.

El adaptador hereda la arquitectura completa del modelo base MOSS-TTS v1.5, incluyendo su tokenizador de audio MOSS-Audio-Tokenizer con 32 cabezas VQ, y se publica bajo licencia Apache-2.0. No se redistribuye audio del corpus de entrenamiento, y los derivados normalizados del dataset se declaran bajo CC BY-SA 4.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer TTS autorregresivo MOSS-TTS v1.5 con codec de audio VQ de 32 cabezas |
| Parametros totales | No disponible (el adaptador contiene 113.276.616 bytes; el modelo base no se especifica) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible en este repositorio; existe un derivado MLX cuantizado en groxaxo/MOSS-TTS-v1.5-Argentina-MLX-Quantizations |
| Idiomas soportados | Espanol (es), con especializacion en espanol argentino (es-AR) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adapter_model.safetensors, 113 MB) + adapter_config.json + finetune_args.json |
| Rango LoRA | r=16, alpha=32, dropout=0.05, bias=none |
| Modulos objetivo | gate_proj, up_proj, down_proj (108 proyecciones MLP) |
| Framework | Hugging Face Transformers + PEFT 0.21.0, modulo moss_tts_delay |
| Modelo base | OpenMOSS-Team/MOSS-TTS-v1.5 (revision cdd3b911b1585e3f2dbc7775ef10f9926f58850a) |
| Codec de audio | OpenMOSS-Team/MOSS-Audio-Tokenizer |

## Arquitectura y entrenamiento

El adaptador modifica únicamente las proyecciones MLP del modelo de lenguaje del TTS base, dejando intactos los mecanismos de atención y el codec de audio. Esta elección concentra la adaptación en la capa de transformación semántica hacia tokens acústicos, preservando la capacidad de síntesis general del modelo original. El LoRA emplea rango 16, alpha 32 y dropout 0.05, con 108 proyecciones adaptadas en total.

El entrenamiento se estructuró en dos fases: una primera sobre el split femenino del corpus ylacombe/google-argentinian-spanish hasta la época 1, y una segunda reanudando desde ese checkpoint sobre el split masculino (1.678 muestras preparadas) durante 3 épocas adicionales. Se usó AdamW (β1=0.9, β2=0.95, ε=1e-8), learning rate 2e-6 con schedule coseno y warmup ratio 0.03, batch global 8 (per-device 1 × grad-accum 8), 210 pasos de optimizador por época, precisión bf16, gradient checkpointing y semilla 42. La función de pérdida emplea pesos por canal de 1 para texto y 32 distribuidos uniformemente entre las 32 cabezas VQ (peso efectivo 1.0 por canal). Los argumentos resueltos se conservan en `finetune_args.json` y la procedencia se verificó por SHA-256 el 2026-12-07, además de una verificación de merge contra el estudiante cuantizado (coeficiente delta mediano 0.99899, delta absoluto máximo 0.03174).

## Capacidades

- Síntesis de voz (text-to-speech) en castellano argentino con prosodia y fonética dialectal específicas.
- Clonación de voz zero-shot mediante condicionamiento con un clip de referencia es-AR corto.
- Generación condicionada por referencia para preservar timbre y estilo del hablante de referencia.
- Soporte de pares texto-habla simples y pares condicionados por referencia (el adaptador se entrenó con ambos).
- Integración con el pipeline estándar de inferencia de MOSS-TTS v1.5 (inference_utils.py).
- Compatibilidad con el ecosistema PEFT/Hugging Face para carga y mezcla del adaptador.
- Capacidades multilingües limitadas al español; el modelo base puede tener otras, pero el adaptador está especializado en es-AR.
- No se documentan capacidades de tool calling, agentes, visión ni audio de entrada.

## Casos de uso

- Audiolibros y narración en castellano rioplatense: el adaptador produce prosodia argentina natural, adecuada para locución de contenido largo donde un acento neutro resultaría artificial para la audiencia objetivo.
- Doblaje y localización de contenido para Argentina: permite generar voces con acento local sin contratar locutores, usando clonación de referencia para mantener coherencia de timbre entre segmentos.
- Asistentes de voz para el mercado argentino: integrado en pipelines de TTS, ofrece respuestas habladas con pronunciación y entonación nativas, mejorando la percepción de cercanía del usuario.
- Accesibilidad y lectores de pantalla regionalizados: convierte texto a voz con variante dialectal correcta para usuarios argentinos que prefieren su acento local.
- Generación de voces sintéticas para videojuegos o medios interactivos ambientados en Argentina: la clonación de referencia permite crear personajes con timbres consistentes y acento auténtico.
- Investigación en adaptación dialectal de TTS: la receta reproducible (finetune_args.json, repositorio GitHub companion) sirve como base para adaptar el modelo a otras variantes del español o a otros idiomas.
- Prototipado de productos de voz con presupuesto limitado: al ser un adaptador de 113 MB sobre un base Apache-2.0, el coste de almacenamiento y despliegue es bajo comparado con un fine-tuning completo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona que el derivado cuantizado MLX (groxaxo/MOSS-TTS-v1.5-Argentina-MLX-Quantizations) incluye resultados de benchmark, pero no se proporcionan cifras en este repositorio.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; depende del tamaño del modelo base MOSS-TTS v1.5, que no se especifica.
- GPU recomendadas: no disponible; el adaptador se entrenó en bf16 con gradient checkpointing, lo que sugiere GPUs con soporte bf16 (A100, H100, RTX 30xx/40xx).
- ¿Cabe en GPU de consumo? No disponible sin conocer el tamaño del modelo base. Existe un derivado MLX cuantizado orientado a Apple Silicon.
- Opciones de despliegue: carga vía PEFT + Transformers con el módulo moss_tts_delay; el derivado MLX sugiere despliegue en Apple Silicon mediante MLX. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Idioma | Licencia | Parametros | Contexto | Disponibilidad |
|---|---|---|---|---|---|---|
| groxaxo/MOSS-TTS-v1.5-Argentina | LoRA sobre TTS | es-AR | Apache-2.0 | Adaptador 113 MB | No disponible | Hugging Face |
| OpenMOSS-Team/MOSS-TTS-v1.5 | TTS base | Multilingue | Apache-2.0 | No disponible | No disponible | Hugging Face |
| groxaxo/MOSS-TTS-v1.5-Argentina-MLX-Quantizations | Derivado cuantizado MLX | es-AR | No disponible | No disponible | No disponible | Hugging Face |

No se dispone de datos de benchmarks comparativos que permitan contrastar rendimiento con alternativas como XTTS-v2, Bark o F5-TTS en variante es-AR.

## Limitaciones y advertencias

- El adaptador solo modifica las proyecciones MLP; la calidad final depende enteramente del modelo base MOSS-TTS v1.5, cuyas limitaciones se heredan.
- El entrenamiento se realizó con un único corpus (ylacombe/google-argentinian-spanish) y en dos fases de género; puede presentar sesgos de prosodia o timbre hacia las voces del corpus.
- Riesgo de alucinación acústica o artefactos en textos fuera de distribución o con puntuación atípica, inherente a los TTS autorregresivos.
- La clonación de voz plantea riesgos éticos y legales (suplantación, deepfakes); se debe usar con consentimiento y cumplimiento normativo.
- Aunque la licencia del adaptador es Apache-2.0, los datos de entrenamiento derivados se declaran CC BY-SA 4.0, lo que puede imponer obligaciones de atribución y compartir-igual en obras derivadas del dataset.
- El repositorio no redistribuye audio del corpus ni pesos del modelo base; el usuario debe descargar el base por separado.
- No se documentan límites de longitud de texto, latencia ni throughput; conviene validar en producción.
- Los argumentos de la fase 1 (femenina) no se conservaron, lo que limita la reproducibilidad exacta de esa etapa.

## Enlaces

- Adaptador en Hugging Face: https://huggingface.co/groxaxo/MOSS-TTS-v1.5-Argentina
- Modelo base: https://huggingface.co/OpenMOSS-Team/MOSS-TTS-v1.5
- Codec de audio: https://huggingface.co/OpenMOSS-Team/MOSS-Audio-Tokenizer
- Derivado MLX cuantizado: https://huggingface.co/groxaxo/MOSS-TTS-v1.5-Argentina-MLX-Quantizations
- Repositorio de código de fine-tuning: https://github.com/OpenMOSS/MOSS-TTS
- Receta de reproducción: https://github.com/groxaxo/moss-tts-argentina-finetuning
- Dataset original: https://huggingface.co/datasets/ylacombe/google-argentinian-spanish
- Derivado normalizado (boundary): https://huggingface.co/datasets/groxaxo/google-latam-spanish-boundary-normalized
- Derivado normalizado (uniform VAD): https://huggingface.co/datasets/groxaxo/google-latam-spanish-uniform-vad
- README de fine-tuning de OpenMOSS: https://github.com/OpenMOSS/MOSS-TTS/tree/main/moss_tts_delay/finetuning
