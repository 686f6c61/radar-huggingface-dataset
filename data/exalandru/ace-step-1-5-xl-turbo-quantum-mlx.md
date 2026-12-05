# exalandru/ACE-Step-1.5-XL-Turbo-Quantum-MLX

## Resumen

ACE-Step 1.5 XL Turbo Quantum MLX es una conversión no oficial del modelo de generación de música ACE-Step 1.5, adaptada para ejecutarse en Apple Silicon mediante la librería MLX. El modelo original lo desarrollan ACE Studio y StepFun, y esta versión la publica el usuario exalandru como parte de su proyecto Quantum Suite. El repositorio empaqueta todos los componentes necesarios para la síntesis de audio a partir de texto: el DiT XL Turbo (variante destilada que opera en 8 pasos de difusión sin classifier-free guidance), un modelo de lenguaje planificador de 4B, el codificador de condiciones, el codificador de texto Qwen3-Embedding-0.6B, el VAE y el latent de silencio.

La relevancia de esta ficha radica en que permite ejecutar un pipeline completo de text-to-music en hardware de consumo de Apple con un presupuesto de memoria unificado de 16 GB, algo que las versiones en PyTorch del modelo difícilmente permiten. Se ofrecen tres precisiones (8, 6 y 4 bits) que reducen el peso total descargable entre 11,86 GB y 7,65 GB, incluyendo las partes compartidas.

No se trata de un lanzamiento oficial de ACE-Step: los pesos han sido convertidos y cuantizados por un tercero, y el consumo está pensado exclusivamente para la aplicación Quantum Music Composer, no como reemplazo directo del código o los pesos en PyTorch.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline de difusión (DiT XL Turbo) + modelo de lenguaje planificador 4B + codificador de condiciones + codificador de texto Qwen3-Embedding-0.6B + VAE |
| Parametros totales | No disponible (desglose: DiT XL Turbo, planner 4B, condition encoder, text encoder 0.6B, VAE) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 8 bits (q8), 6 bits (q6), 4 bits (q4) |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | MLX (safetensors cuantizados + manifiesto `quantum-model.json`), más `silence_latent` en fp32 |

## Arquitectura y entrenamiento

El modelo sigue un diseño de difusión para generación de audio musical. El componente principal es un DiT (Diffusion Transformer) en variante XL Turbo, destilada para funcionar en solo 8 pasos de difusión y sin classifier-free guidance, lo que reduce el coste computacional de inferencia. A este se le suma un modelo de lenguaje planificador de 4B que interpreta la petición textual y estructura la generación, un codificador de condiciones, un codificador de texto Qwen3-Embedding-0.6B (Apache 2.0) para la representación semántica del prompt, un VAE para la decodificación al dominio de audio y un latent de silencio en fp32.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron etapas de RLHF o DPO en el modelo original. La model card de esta conversión tampoco detalla innovaciones técnicas adicionales más allá de la destilación del DiT y el esquema de cuantización MLX en tres precisiones. Los pesos proceden de los repositorios oficiales ACE-Music/acestep-v15-xl-turbo, ACE-Music/Ace-Step1.5 y ACE-Music/acestep-5Hz-lm-4B, con hashes SHA-256 verificables incluidos en la model card.

## Capacidades

- Generación de música a partir de descripciones textuales (text-to-music / text-to-audio).
- Control de la generación mediante un modelo planificador de 4B que interpreta y estructura la petición.
- Codificación semántica del prompt con Qwen3-Embedding-0.6B para condicionar la síntesis.
- Inferencia en 8 pasos de difusión sin classifier-free guidance gracias a la destilación Turbo.
- Ejecución nativa en Apple Silicon mediante MLX, con tres niveles de cuantización (8, 6 y 4 bits).
- Integración con Quantum Music Composer a través de su almacén de modelos compartido.
- No se documentan capacidades de tool calling, agentes, visión, audio de entrada ni modo thinking.

## Casos de uso

- Composición musical asistida en local: un músico puede generar bocetos de canciones a partir de descripciones textuales en su Mac con 16 GB de memoria unificada, sin depender de servicios en la nube.
- Prototipado rápido de bandas sonoras: estudios pequeños pueden iterar sobre ideas musicales para vídeo o juegos usando la variante q4 (7,65 GB de descarga) en equipos de gama media Apple.
- Investigación en generación musical: el repositorio permite estudiar el comportamiento de un DiT destilado y cuantizado en MLX, comparando las tres precisiones (q8, q6, q4) sobre el mismo pipeline.
- Educación y demos: al caber en 16 GB de memoria unificada, es viable montar demostraciones en portátiles Apple durante talleres o clases sobre modelos generativos de audio.
- Pruebas de integración con Quantum Suite: desarrolladores que construyan sobre Quantum Music Composer pueden validar el flujo completo de instalación, carga y generación con estos pesos.
- Evaluación comparativa de cuantizaciones: el repositorio incluye manifiestos con tamaños y hashes por variante, lo que facilita medir el impacto de 8, 6 y 4 bits en la calidad del audio generado.
- Generación de música de fondo para contenido: creadores pueden producir pistas instrumentales bajo licencia MIT para vídeos o pódcasts, siempre que respeten las condiciones de la licencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Memoria unificada recomendada: 16 GB para las tres variantes (q8, q6 y q4) según la model card.
- Descarga total por variante (incluyendo partes compartidas): 11,86 GB (q8), 9,76 GB (q6) y 7,65 GB (q4).
- Componentes compartidos descargados una sola vez: codificador de texto (1,21 GB), VAE (0,17 GB) y latent de silencio (3,8 MB).
- Tamaño del DiT por variante: 4,71 GB (q8), 3,69 GB (q6) y 2,67 GB (q4).
- Tamaño del planner + condition encoder por variante: 5,78 GB (q8), 4,69 GB (q6) y 3,61 GB (q4).
- Hardware objetivo: Apple Silicon con MLX; no se documenta soporte para GPU NVIDIA, AMD ni CPU convencional.
- Cabe en equipos Apple de consumo con 16 GB de memoria unificada (por ejemplo, MacBook Air o Mac mini con chip M-series); no se especifican modelos concretos de chip.
- Opciones de despliegue: exclusivamente mediante Quantum Music Composer (Quantum Suite); no es compatible como drop-in con PyTorch, llama.cpp, Ollama, vLLM ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ACE-Step 1.5 XL Turbo Quantum MLX (este) | Text-to-music, MLX cuantizado | DiT XL Turbo + planner 4B + encoders | No disponible | MIT | Hugging Face (conversión no oficial) |
| ACE-Music/acestep-v15-xl-turbo | Text-to-music, PyTorch original | DiT XL Turbo | No disponible | MIT | Hugging Face (oficial) |
| ACE-Music/Ace-Step1.5 | Pipeline completo original | No disponible | No disponible | MIT | Hugging Face (oficial) |
| ACE-Music/acestep-5Hz-lm-4B | Modelo de lenguaje planificador | 4B | No disponible | MIT | Hugging Face (oficial) |

La comparación se limita a los repositorios upstream del mismo proyecto, ya que no se dispone de datos de benchmarks ni de especificaciones de modelos competidores en la información proporcionada.

## Limitaciones y advertencias

- Conversión no oficial: los pesos han sido cuantizados y empaquetados por un tercero (exalandru), no por ACE Studio ni StepFun; la calidad puede diferir del original.
- Uso restringido a Quantum Music Composer: no funciona como reemplazo directo en PyTorch ni en el código de ACE-Step; para esos flujos debe usarse el repositorio original.
- Sin datos de benchmarks: no hay métricas publicadas de calidad musical, fidelidad al prompt ni comparación entre las cuantizaciones q8, q6 y q4.
- La cuantización a 4 y 6 bits puede degradar la calidad del audio generado frente a 8 bits o al modelo original en bf16; no se documenta el impacto real.
- Sin información sobre sesgos: no se detalla la composición del dataset de entrenamiento ni posibles sesgos en estilos, géneros o culturas musicales.
- Riesgo de alucinación musical: como modelo generativo, puede producir resultados incoherentes o alejados del prompt, especialmente en descripciones ambiguas.
- Idiomas soportados no documentados: se desconoce si los prompts textuales funcionan igual en castellano que en inglés.
- Contexto máximo no disponible: se desconoce la longitud máxima de prompt admitida.
- Licencia MIT: permite uso comercial, pero deben conservarse los avisos de copyright; el codificador de texto Qwen3-Embedding-0.6B está bajo Apache 2.0 y el repositorio incluye el archivo LICENSE-Apache-2.0 correspondiente.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de validación por parte de la comunidad.
- Longitud de contexto, latencia y throughput no documentados, lo que dificulta planificar despliegues en producción.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/exalandru/ACE-Step-1.5-XL-Turbo-Quantum-MLX
- Modelo base DiT: https://huggingface.co/ACE-Music/acestep-v15-xl-turbo
- Pipeline ACE-Step 1.5: https://huggingface.co/ACE-Music/Ace-Step1.5
- Planner 5Hz 4B: https://huggingface.co/ACE-Music/acestep-5Hz-lm-4B
- Codificador de texto Qwen3-Embedding-0.6B: https://huggingface.co/Qwen/Qwen3-Embedding-0.6B
- Repositorio del conversor Quantum Music Composer: https://github.com/exalandru/Quantum-Music-Composer
- Repositorio oficial de ACE-Step 1.5: https://github.com/ace-step/ACE-Step-1.5
