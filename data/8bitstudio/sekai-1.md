# 8BitStudio/Sekai-1

## Resumen
Sekai-1 es un modelo de lenguaje pequeno (SLM) de 95,6 millones de parametros desarrollado por 8BitStudio y entrenado desde cero en una unica GPU RTX 5060 Ti. Emplea una arquitectura decoder-only al estilo Qwen3 con atencion de consulta agrupada (GQA), MLP SwiGLU, RMSNorm, RoPE y embeddings atados, junto con un tokenizador BPE propio de 24.576 tokens que divide los numeros en digitos individuales. Su ventana de contexto es de 2.048 tokens.

El modelo se preentreno con 58,5B tokens de datos web, educativos, matematicos, de codigo y conversacionales, usando los optimizadores Muon y AdamW con un esquema de tasa de aprendizaje warmup-stable-decay. Posteriormente recibio un ajuste fino supervisado (SFT) de unos 400M tokens orientado a instrucciones, chat cotidiano, resumen, reescritura y codigo.

Su relevancia radica en que demuestra que es posible entrenar un modelo competitivo en la categoria sub-100M con hardware de consumo: segun el autor, ocupa el segundo puesto en la Open-SLM-Leaderboard por detras de KLM-1.5. Es un modelo pensado para experimentacion, despliegue en CPU y entornos con recursos muy limitados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only estilo Qwen3 (GQA, SwiGLU, RMSNorm, RoPE, embeddings atados) |
| Parametros totales | 95.581.504 (~95,6M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2.048 tokens |
| Tipos de cuantizacion | no disponible (pesos en safetensors; el autor indica que cabe en CPU) |
| Idiomas soportados | ingles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento
Sekai-1 es un transformer decoder-only con 23 capas, tamano oculto de 576 y atencion de consulta agrupada con 9 cabezas de consulta y 3 cabezas clave-valor. Incorpora MLP SwiGLU, normalizacion RMSNorm, codificacion posicional RoPE y embeddings atados entre entrada y salida. El tokenizador es un BPE propio de 24.576 tokens entrenado sobre la mezcla de datos del modelo, con la particularidad de separar los numeros en digitos individuales.

El preentrenamiento consumio 58,5B tokens procedentes de corpus web, educativos, matematicos, de codigo y conversacionales (entre ellos climbmix-400b-shuffle, smollm-corpus, finemath, cosmopedia, dolma3, OpenMathInstruct-2, smoltalk, ultrachat_200k, tulu-3-sft-mixture y commitpackft). Se optimizo con Muon y AdamW bajo un esquema warmup-stable-decay, reservando los ultimos ~12B tokens a una fase de decaimiento con una mezcla de mayor calidad. El ajuste fino SFT uso unos 400M tokens de instrucciones, chat, resumen, reescritura y codigo, sin chain-of-thought y con los rechazos filtrados del conjunto de datos.

## Capacidades
- Generacion de texto conversacional en ingles con formato ChatML.
- Seguimiento de instrucciones basicas, respuestas cortas y largas, resumen y reescritura.
- Generacion y correccion de codigo a nivel basico.
- Aritmetica sencilla (el tokenizador divide numeros en digitos, lo que ayuda en operaciones simples).
- Ajuste de identidad: el modelo reconoce ser Sekai-1.
- No soporta tool calling, function calling ni razonamiento multi-paso de forma fiable.
- No dispone de modo thinking, vision ni audio.
- Capacidad multilingue limitada al ingles.

## Casos de uso
- Prototipado rapido de chatbots: el modelo cabe en CPU y permite validar pipelines conversacionales con formato ChatML antes de migrar a modelos mayores.
- Experimentacion educativa en entrenamiento de LLM: su arquitectura compacta y su receta documentada (Muon + AdamW, WSD) sirven como caso de estudio reproducible en una sola GPU de consumo.
- Generacion de texto en dispositivos edge: con 95,6M de parametros y pesos en safetensors, puede ejecutarse en portatiles o entornos sin GPU para tareas de autocompletado o resumen breve.
- Asistentes de codigo muy ligeros: puede generar fragmentos cortos y corregir errores sintacticos simples en entornos de desarrollo con recursos restringidos.
- Filtrado y clasificacion de texto: su bajo coste de inferencia lo hace util para tareas de etiquetado o reescritura masiva en lotes pequenos.
- Demostraciones de investigacion sobre tokenizacion numerica: el tokenizador que separa digitos permite estudiar el efecto de la tokenizacion en tareas aritmeticas.
- Base para ajuste fino especifico: al estar bajo licencia Apache 2.0 y ser pequeno, es adecuado como punto de partida para SFT en dominios concretos con presupuesto reducido.

## Benchmarks y rendimiento
No se han publicado resultados numericos de benchmarks en la informacion disponible. El autor indica que el modelo ocupa el segundo puesto en la categoria sub-100M de la Open-SLM-Leaderboard (instantanea del 7 de noviembre de 2026), por detras de KLM-1.5, con evaluaciones zero-shot medidas localmente en las mismas tareas del leaderboard.

## Requisitos de hardware
- VRAM estimada para inferencia: inferior a 1 GB en precision completa (los pesos ocupan ~0,4 GB en el repositorio), y aun menos con cuantizacion.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; el autor lo entreno en una RTX 5060 Ti y senala que puede ejecutarse en CPU.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con al menos 1 GB de VRAM, y tambien en CPU.
- Opciones de despliegue: transformers (libreria principal), text-generation-inference (tag en el Hub) y endpoints compatibles; no se documentan recetas para llama.cpp, Ollama ni vLLM.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Sekai-1 | 95,6M | 2.048 | 2.º en Open-SLM-Leaderboard sub-100M | Apache 2.0 | Hugging Face |
| KLM-1.5 | no disponible | no disponible | 1.º en Open-SLM-Leaderboard sub-100M | no disponible | Hugging Face |
| SmolLM2-135M | 135M | no disponible | no disponible | no disponible | Hugging Face |

## Limitaciones y advertencias
- Comete errores factuales con frecuencia y pierde el hilo en conversaciones largas.
- Es debil en razonamiento multi-paso y en matematicas mas alla de aritmetica simple.
- No tiene ajuste de seguridad ni comportamiento de rechazo: no debe usarse en escenarios que requieran filtrado de contenido.
- Solo entiende ingles.
- La ventana de contexto de 2.048 tokens limita tareas que requieran documentos extensos.
- Aunque la licencia Apache 2.0 permite uso comercial, la ausencia de safety tuning implica que cualquier despliegue en produccion debe anadir capas de moderacion propias.
- Los datos de benchmarks son escasos y proceden de mediciones del propio autor.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/8BitStudio/Sekai-1
- Open-SLM-Leaderboard: https://huggingface.co/spaces/AxiomicLabs/Open_SLM_Leaderboard
- KLM-1.5 (modelo comparable): https://huggingface.co/MinimaLabs/KLM-1.5
