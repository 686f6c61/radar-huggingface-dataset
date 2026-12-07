# DeepNarra/Paham-Experimental

## Resumen

Paham-Experimental es un modelo de lenguaje experimental publicado por DeepNarra bajo licencia Apache 2.0. Se presenta como la pista de investigación "frontier" de la familia DeepNarra/Paham, con una arquitectura propietaria denominada H-MoE (mezcla de expertos jerárquica) de 4 capas y 92 subexpertos, un vocabulario BPE de 40.960 tokens y una ventana base de 512 posiciones que, mediante un extensor de posiciones, se amplía hasta 2.048 tokens. El núcleo de texto congelado se complementa con un "overlay" multimodal (visión y audio) de 75,11 millones de parámetros en F32.

El modelo resuelve, según su autor, el problema del olvido catastrófico en procesos de consolidación: separa la inferencia en producción (sesión "awake", pesos congelados) del entrenamiento de consolidación (sesión "sleep", que añade capas y extiende contexto sin tocar los pesos base). Emplea cuantización ternaria (TQ1_0) y técnicas tipo BitNet, y distribuye artefactos en safetensors y GGUF.

Es relevante ahora por su enfoque poco habitual de "pesos abiertos por etapas": publica el motor de la etapa 4 para que terceros amplíen el modelo sin reentrenar desde cero. No obstante, conviene tratarlo con cautela: la model card mezcla especificaciones contradictorias (758,8M en `config.json` frente a 951,7M reales en safetensors) y no incluye resultados de benchmarks estándar verificables.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer H-MoE (mezcla de expertos jerárquica), 4 capas base, 92 subexpertos; extensible a 6 capas en etapa 4 |
| Parametros totales | 951.701.100 (safetensors reales); la model card menciona 758,8M en `config.json` |
| Parametros activos | no disponible (92 subexpertos, sin dato de activación por token) |
| Longitud de contexto | 512 posiciones base; 2.048 con extensor de posiciones de etapa 4 |
| Tipos de cuantizacion | TQ1_0 (ternaria), FP16; núcleo ternario con 278 tensores protegidos en FP16 |
| Idiomas soportados | Inglés y multilingüe (sin lista cerrada de idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, GGUF, PyTorch (.pt) |
| Vocabulario | BPE de 40.960 tokens con tokens especiales multimodales (think, image, audio, video) |
| Overlay multimodal | 75.110.018 parámetros F32 (286,55 MB) en 270 tensores |
| Tamaño del repositorio | 4.017,1 GB |

## Arquitectura y entrenamiento

La arquitectura combina un núcleo de texto H-MoE con 4 capas y 92 subexpertos (3.631,04 MB en `paham_stage25_base.pt`) y un overlay multimodal de etapa 3 que integra un stem de visión ConvNeXt y un stem de audio basado en Mel/Conv2D, ambos sin dependencias de SigLIP ni Whisper. El entrenamiento se organiza en etapas: la etapa 2.5 aporta el núcleo preentrenado más SFT de chat; la etapa 3 añade el overlay omni (30.000 pasos completados en TPU v6e-1); la etapa 4 congela por completo las etapas 2.5 y 3 (drift verificado de 0,00e+00 hasta 512 posiciones) y entrena solo capas nuevas de razonamiento (de 4 a 6), el extensor de posiciones (512 a 2.048) y ajustes de router.

Los datasets declarados son FineWeb-Edu, Aya Collection, CodeFeedback-Filtered-Instruction y no_robots. La model card menciona QLoRA, "fast weights" con sidecars de rango 16 y 64, y cuantización ternaria BitNet-B158. La innovación destacable es el esquema "awake-sleep": estados recurrentes rápidos (menos de 5 MB) y sidecars de bajo rango se actualizan en inferencia sin mutar los pesos base, mientras la consolidación se persiste en un fichero separado (`stage4_open_overlay.safetensors`) protegido por comprobaciones de `global_step`.

## Capacidades

- Generación de texto conversacional y finalización de instrucciones (SFT de etapa 2).
- Razonamiento básico verificable en pruebas de sanidad (por ejemplo, "1 + 1 = 2").
- Codificación y matemáticas: el dataset de entrenamiento incluye CodeFeedback, pero no hay benchmarks publicados.
- Visión: stem ConvNeXt nativo con condicionamiento de imagen (CE de ~2,08 en sondas tempranas de captioning).
- Audio: transcripción de voz continua sin pesos de Whisper (CE = 0,9206, pérdida de destilación coseno = 0,1131).
- Tokens especiales para imagen, audio y vídeo en el tokenizador.
- Etiquetas think para modo de razonamiento (mencionadas en la model card y en el tokenizador).
- Multilingüe declarado, aunque el inglés es el idioma principal de entrenamiento.
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- No hay evidencia publicada de tool calling ni de razonamiento agéntico multietapa.

## Casos de uso

- Investigación sobre olvido catastrófico: el esquema de congelación bit-exacta de etapas 2.5 y 3 permite estudiar consolidación incremental sin reentrenar el núcleo, útil en laboratorios que experimentan con actualizaciones continuas.
- Despliegue en dispositivos de borde: el GGUF ternario de 292,50 MB (TQ1_0) cabe en entornos con memoria muy limitada, adecuado para prototipos de asistentes locales.
- Experimentación multimodal de bajo coste: los stems de visión y audio sin dependencias externas permiten montar demos de captioning o transcripción sin cargar modelos auxiliares grandes.
- Ampliación de contexto por terceros: el motor de etapa 4 (extensor de 512 a 2.048) sirve como plantilla para extender ventanas de contexto en modelos pequeños con presupuesto cero.
- Pruebas de cuantización ternaria: los artefactos TQ1_0 y FP16 del mismo modelo permiten comparar calidad y latencia entre precisión ternaria y media precisión en pipelines de evaluación.
- Docencia y divulgación: la separación clara en etapas (base, omni, open weights) facilita explicar arquitecturas MoE y estrategias de congelación en cursos de IA.
- Prototipado de chat conversacional ligero: el GGUF de SFT de etapa 2 (292,50 MB en TQ1_0) puede integrarse en Ollama o llama.cpp para demos de diálogo, siempre con expectativas de calidad moderadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. La model card solo reporta telemetría interna de entrenamiento: CE de audio de 0,9206, pérdida de destilación de audio de 0,1131, CE de visión de ~2,08 y sanidad textual correcta en "1 + 1 =". También declara una política de "cero puntuaciones falsas" en evaluación, sin cifras comparativas.

## Requisitos de hardware

- VRAM estimada: el GGUF ternario (292,50 MB) requiere menos de 1 GB; el FP16 (1.815,30 MB) ronda los 2-3 GB con overhead; el núcleo `.pt` (3.631,04 MB) más el overlay (286,55 MB) necesita aproximadamente 5-6 GB en FP32.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060 12 GB, RTX 4090) es suficiente; para el entrenamiento de etapa 4 el autor reporta ejecuciones en TPU v6e-1.
- Cabe en GPU consumer: sí, en la práctica totalidad de tarjetas con 4 GB o más, e incluso en CPU para el GGUF ternario.
- Opciones de despliegue: llama.cpp y Ollama para GGUF; vLLM o TGI para safetensors (compatibilidad no verificada); el runner `--xla-launch` del bundle de etapa 4 para multi-TPU.
- Latencia y throughput: la model card incluye una tabla de throughput por acelerador (perfil `FRONTIER_OMNIVERSAL_12BT`, batch global 32, longitud 512) que aparece truncada en la información disponible; no se pueden citar cifras concretas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| DeepNarra Paham-Experimental | 951,7M | 512 (2.048 con extensor) | Apache 2.0 | Hugging Face, GGUF y safetensors |
| Qwen2.5-0.5B | 494M | 32.768 | Apache 2.0 | Hugging Face, amplio ecosistema |
| SmolLM2-1.7B | 1.700M | 8.192 | Apache 2.0 | Hugging Face, GGUF |
| TinyLlama-1.1B | 1.100M | 2.048 | Apache 2.0 | Hugging Face, GGUF |

La comparación es orientativa: Paham-Experimental ofrece multimodalidad nativa y cuantización ternaria, pero su contexto base (512) es muy inferior al de alternativas del mismo rango de parámetros, y no hay benchmarks públicos que permitan comparar calidad.

## Limitaciones y advertencias

- Inconsistencia documental: `config.json` declara 758,8M de parámetros frente a los 951,701.100 reales de safetensors; la model card también cita "4 capas" y "92 expertos" sin detallar parámetros activos.
- Ausencia total de benchmarks estándar publicados; las métricas reportadas son de entrenamiento, no de evaluación comparativa.
- Ventana de contexto base muy corta (512 tokens), lo que limita conversaciones multi-turno y documentos largos incluso con el extensor a 2.048.
- Riesgo elevado de alucinación y de degradación en tareas complejas por el tamaño reducido y el carácter experimental del modelo.
- Idiomas: el inglés domina el entrenamiento; el soporte multilingüe no está cuantificado ni verificado.
- Capacidades multimodales en fase temprana (CE de visión ~2,08), no aptas para producción.
- Licencia Apache 2.0 permite uso comercial, pero el estado experimental y la falta de garantías desaconsejan su despliegue en producción sin evaluación propia.
- Repositorio de 4 TB con artefactos heterogéneos; conviene verificar checksums antes de usar los binarios.
- No hay evidencia de soporte de tool calling ni de flujos agénticos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/DeepNarra/Paham-Experimental
- Organización DeepNarra: https://huggingface.co/DeepNarra
- Licencia Apache 2.0: https://opensource.org/licenses/Apache-2.0
- Dataset FineWeb-Edu: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- Dataset Aya Collection: https://huggingface.co/datasets/CohereForAI/aya_collection
- Dataset CodeFeedback-Filtered-Instruction: https://huggingface.co/datasets/m-a-p/CodeFeedback-Filtered-Instruction
- Dataset no_robots: https://huggingface.co/datasets/HuggingFaceH4/no_robots
