# exalandru/ACE-Step-1.5-XL-SFT-Quantum-MLX

## Resumen

ACE-Step 1.5 XL SFT — Quantum MLX es una conversión cuantizada para Apple silicon del modelo de generación musical ACE-Step 1.5, desarrollado originalmente por ACE Studio y StepFun. La conversión ha sido publicada por el usuario exalandru en Hugging Face y empaqueta la variante XL SFT (supervisada) del DiT de ACE-Step 1.5 junto con todos los componentes necesarios para ejecutar el sistema completo: el modelo de lenguaje planificador de 4B a 5 Hz, el codificador de condiciones, el codificador de texto Qwen3-Embedding-0.6B, el VAE y el latent de silencio.

El problema que resuelve es la ejecución de ACE-Step 1.5 en ordenadores Mac con arquitectura Apple silicon y memoria unificada, sin depender de PyTorch ni del código oficial de ACE-Step. Se ofrecen tres precisiones de cuantización (8, 6 y 4 bits), con descargas totales que van desde 7,65 GB hasta 11,86 GB y una memoria unificada recomendada de 16 GB. Cabe destacar que no se trata de una versión oficial: los pesos se convierten desde los repositorios ACE-Music y el formato de manifiesto es propio de la suite Quantum Music Composer.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DiT (diffusion transformer) + LM planificador de 4B a 5 Hz + condition encoder + VAE |
| Parametros totales | no disponible (tamanos en disco: DiT 4,71 GB en 8 bits; LM 4B; resto de componentes en `common/`) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8 bits, 6 bits y 4 bits (MLX) |
| Idiomas soportados | no disponible (el codificador de texto es Qwen3-Embedding-0.6B) |
| Licencia | MIT (el codificador de texto Qwen3-Embedding-0.6B es Apache-2.0) |
| Formato de pesos | safetensors cuantizados en formato MLX, con manifiesto `quantum-model.json` |

## Arquitectura y entrenamiento

El sistema se compone de varios módulos. El núcleo generativo es un DiT (diffusion transformer) en su variante XL SFT, que se ejecuta con classifier-free guidance a 50 pasos por defecto. Este DiT trabaja en el espacio latente producido por un VAE, y se condiciona mediante un codificador de condiciones y un codificador de texto basado en Qwen3-Embedding-0.6B. Un modelo de lenguaje de 4B (el "5Hz planner") actúa como planificador, presumiblemente generando representaciones condicionales a baja frecuencia para guiar la difusión. Los detalles internos de cada módulo no se describen en la model card.

La variante SFT indica que el DiT base fue sometido a fine-tuning supervisado. No se dispone de datos sobre el número de tokens o muestras de entrenamiento, la composición del dataset ni el uso de RLHF o DPO; esa información pertenece a los modelos originales de ACE-Music y no está incluida en la model card de este repositorio. La innovación práctica principal de esta ficha no es arquitectónica sino de despliegue: la conversión a MLX con tres niveles de cuantización y manifiestos con SHA-256 para verificar la procedencia de cada fichero.

## Capacidades

- Generación de música a partir de texto (text-to-music / text-to-audio), mediante el pipeline de ACE-Step 1.5.
- Planificación musical mediante un modelo de lenguaje de 4B que opera a 5 Hz.
- Codificación semántica de prompts mediante Qwen3-Embedding-0.6B.
- Ejecución nativa en Apple silicon gracias al formato MLX, con memoria unificada.
- Selección de precisión (8, 6 o 4 bits) según la memoria disponible.
- Verificación de integridad de pesos mediante SHA-256 en los manifiestos `quantum-model.json`.
- No soporta tool calling, agentes ni capacidades de chat: es un modelo de generación de audio, no un LLM de propósito general.
- No está pensado para cargarse directamente con PyTorch o el código oficial de ACE-Step; el consumo se realiza a través de Quantum Music Composer.

## Casos de uso

- Composición musical asistida en Mac: generación de pistas completas a partir de descripciones en lenguaje natural, aprovechando el planificador de 4B y el DiT SFT para obtener resultados de mayor calidad que la variante Turbo.
- Prototipado rápido de ideas musicales: con la variante q4 (7,65 GB de descarga) un desarrollador puede iterar prompts musicales en un portátil con 16 GB de memoria unificada sin depender de la nube.
- Producción de música de fondo para vídeo o podcasts: el modelo puede generar bandas sonoras instrumentales a medida descritas por texto, evitando licencias de música de librería.
- Integración en aplicaciones macOS de creación musical: al ser pesos MLX con manifiestos, una app nativa puede descargarlos, verificarlos y cargarlos en memoria unificada de forma determinista.
- Comparación de precisión y calidad: disponer de las tres cuantizaciones (8, 6 y 4 bits) permite evaluar el compromiso entre calidad de audio y consumo de memoria en hardware real.
- Entornos sin GPU dedicada: usuarios con Mac sin GPU discreta pueden ejecutar un sistema de generación musical de gran tamano gracias a la memoria unificada de Apple silicon.
- Educación e investigación en modelos de difusión de audio: la estructura modular (DiT, VAE, planificador, codificadores) facilita el estudio de pipelines de generación musical completos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Memoria unificada recomendada: 16 GB para las tres variantes.
- Descarga total por variante (incluyendo componentes compartidos):
  - q8: 11,86 GB (DiT 4,71 GB + planificador y condition encoder 5,78 GB)
  - q6: 9,76 GB (DiT 3,69 GB + planificador y condition encoder 4,69 GB)
  - q4: 7,65 GB (DiT 2,67 GB + planificador y condition encoder 3,61 GB)
- Componentes compartidos (se descargan una sola vez): codificador de texto Qwen3-Embedding-0.6B (1,21 GB, bf16), VAE (0,17 GB, bf16) y latent de silencio (3,8 MB, fp32).
- Hardware objetivo: Mac con Apple silicon (chips M) con al menos 16 GB de memoria unificada. No hay datos sobre compatibilidad o rendimiento en GPUs NVIDIA.
- Despliegue: los pesos se instalan y cargan mediante Quantum Music Composer (parte de la Quantum Suite), que gestiona un almacén de modelos compartido. No son compatibles de forma directa con vLLM, llama.cpp, Ollama ni TGI; para inferencia con PyTorch hay que usar los repositorios originales de ACE-Music.
- Latencia y throughput: no disponible. La variante SFT se ejecuta con classifier-free guidance a 50 pasos por defecto, lo que implica más cómputo por muestra que variantes destiladas tipo Turbo.

## Comparativa con modelos similares

| Modelo | Tipo | Cuantizacion / tamano | Licencia | Disponibilidad / notas |
|---|---|---|---|---|
| ACE-Step 1.5 XL SFT — Quantum MLX (este) | text-to-music (DiT + LM 4B) | 8/6/4 bits MLX, 7,65–11,86 GB | MIT | Solo para Apple silicon vía Quantum Music Composer |
| ACE-Music/acestep-v15-xl-sft (original) | text-to-music (DiT XL SFT) | pesos bf16 sin cuantizar | MIT | Uso con PyTorch y código oficial de ACE-Step |
| ACE-Step-1.5-XL-Turbo-Quantum-MLX (hermano) | text-to-music (variante Turbo) | MLX cuantizado | MIT | Comparte planificador, text encoder, VAE y latent; Turbo es más rápida, SFT de mayor calidad |

Otras alternativas del mismo tamano o tarea: no disponible.

## Limitaciones y advertencias

- No es una versión oficial de ACE-Step: es una conversión de terceros (exalandru), con el riesgo de errores de conversión o desincronización que ello conlleva.
- Los pesos solo funcionan con Quantum Music Composer (Quantum Suite); no son un reemplazo directo de PyTorch ni del código oficial de ACE-Step.
- Solo está pensado para Apple silicon con memoria unificada; no hay soporte documentado para CUDA u otras plataformas.
- La variante SFT requiere 50 pasos de classifier-free guidance por defecto, lo que aumenta el tiempo de generación frente a variantes destiladas.
- La cuantización a 4 y 6 bits puede degradar la calidad del audio generado respecto a los pesos en bf16; no hay mediciones publicadas de esa degradación.
- No se documenta el rendimiento, la latencia ni la calidad de generación en la model card; no hay benchmarks publicados.
- Información de entrenamiento (dataset, tokens, alineamiento) no disponible en este repositorio; hay que remitirse a los modelos originales de ACE-Music.
- Sobre sesgos, riesgo de alucinación o restricciones de uso comercial adicionales: no disponible en la informacion proporcionada (la licencia MIT del modelo base, no obstante, permite uso comercial).
- El repositorio tiene 0 descargas y 0 likes en el momento de la ficha, lo que sugiere muy poco uso comunitario y escaso diagnóstico de posibles problemas.

## Enlaces

- Repositorio del modelo: https://huggingface.co/exalandru/ACE-Step-1.5-XL-SFT-Quantum-MLX
- GitHub de ACE-Step 1.5: https://github.com/ace-step/ACE-Step-1.5
- Modelo original XL SFT: https://huggingface.co/ACE-Music/acestep-v15-xl-sft
- Repositorio Ace-Step1.5 (VAE y text encoder): https://huggingface.co/ACE-Music/Ace-Step1.5
- Planificador 5Hz LM 4B: https://huggingface.co/ACE-Music/acestep-5Hz-lm-4B
- Text encoder original: https://huggingface.co/Qwen/Qwen3-Embedding-0.6B
- Conversor Quantum Music Composer: https://github.com/exalandru/Quantum-Music-Composer
- Repositorio hermano (variante Turbo): https://huggingface.co/exalandru/ACE-Step-1.5-XL-Turbo-Quantum-MLX
