# LiquidAI/LFM3-1.7B-Base

## Resumen

LFM3-1.7B-Base es el checkpoint preentrenado de la familia LFM3 de Liquid AI, un modelo de lenguaje de 1.730 millones de parámetros (1,73B) disenado específicamente para despliegue en el borde (edge): teléfonos, portátiles y dispositivos con recursos limitados. Emplea una arquitectura tri-híbrida propietaria que combina convoluciones cortas con compuerta, atención de ventana deslizante y atención global en 24 capas, lo que reduce el coste computacional frente a un transformer denso equivalente.

El modelo se ha preentrenado sobre 22 billones (22T) de tokens, de los cuales los últimos 3,5T corresponden a datos de mid-training curados con trazas agénticas y llamadas a herramientas, y se extiende la ventana de contexto hasta 256K tokens. A 4 bits ocupa aproximadamente 1 GB de memoria, lo que lo hace viable en cualquier teléfono o portátil moderno.

Su relevancia actual radica en que es una base pensada para especialización: sirve como punto de partida para preentrenamiento continuado y post-entrenamiento propio (SFT, DPO, RLHF), y forma parte de un ecosistema más amplio (texto, visión, audio, omni y modelos de decisión). No es un modelo conversacional listo para usar; para eso existe el checkpoint instruct LFM3-1.7B.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Tri-híbrida: 24 capas (13 convoluciones cortas con compuerta, 5 atención de ventana deslizante, 6 atención global) |
| Parámetros totales | 1.728.801.536 (1,73B) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 256K tokens (entrada + salida) |
| Tipos de cuantización | 4 bits mencionado por el autor (aprox. 1 GB); no se detallan otros formatos en la información disponible |
| Idiomas soportados | en, ar, zh, fr, de, it, ja, ko, pt, es, vi, th, id, hi, ru, pl (17 idiomas) |
| Licencia | lfm1.0 (license: other) |
| Formato de pesos | safetensors (transformers, custom_code) |
| Vocabulario | 128.000 tokens |
| Tipo de checkpoint | Base preentrenado, solo texto |
| Tamaño del repo | 3,5 GB |

## Arquitectura y entrenamiento

LFM3-1.7B-Base abandona el transformer denso convencional en favor de una arquitectura tri-híbrida de 24 capas que intercala tres tipos de bloques: 13 capas de convolución corta con compuerta (gated short convolutions), 5 capas de atención de ventana deslizante y 6 capas de atención global. Esta mezcla busca combinar la eficiencia lineal de las convoluciones para el modelado local con la capacidad de recuperación de largo alcance de la atención global, reduciendo el coste de memoria y cómputo del mecanismo de atención en contextos largos. El vocabulario es de 128.000 tokens.

El preentrenamiento cubre 22 billones de tokens. Los últimos 3,5T tokens constituyen una fase de mid-training con datos curados que incluyen trazas agénticas y llamadas a herramientas, y es en esa fase donde se extiende la ventana de contexto hasta 256K tokens. La información disponible no detalla la composición exacta del dataset ni si se aplicaron técnicas de alineación como RLHF o DPO en este checkpoint base (por definición, un base no las incorpora). El modelo requiere `custom_code` en transformers, lo que implica que la arquitectura no es estándar y necesita confiar en código remoto del repositorio para cargarse.

## Capacidades

- Generación de texto autoregresiva como modelo base; no está afinado para seguir instrucciones ni para formato conversacional.
- Razonamiento y conocimiento factual derivados del preentrenamiento, sin alineación específica.
- Capacidad de continuación de texto, few-shot prompting y completado de plantillas.
- Exposición a trazas agénticas y llamadas a herramientas durante el mid-training, lo que facilita el post-entrenamiento para uso con tool calling.
- Soporte multilingüe en 17 idiomas: inglés, árabe, chino, francés, alemán, italiano, japonés, coreano, portugués, español, vietnamita, tailandés, indonesio, hindi, ruso y polaco.
- Ventana de contexto de 256K tokens, adecuada para tareas de recuperación y razonamiento sobre documentos largos.
- Punto de partida para preentrenamiento continuado y especialización por dominio.
- No incluye visión, audio ni modo thinking en este checkpoint (existen variantes separadas en la familia LFM3).

## Casos de uso

- Preentrenamiento continuado en dominio específico: al ser un base de 1,73B con 22T tokens de preentrenamiento, es un punto de partida económico para adaptar el modelo a jerga legal, médica o técnica mediante continued pre-training en una GPU única.
- Post-entrenamiento propio (SFT/DPO): permite construir un asistente especializado con datos propios, aprovechando la base agéntica del mid-training para tareas con llamadas a herramientas.
- Procesamiento de documentos largos en el dispositivo: con 256K tokens de contexto, puede resumir o extraer información de contratos, informes o expedientes completos sin dividir en fragmentos.
- Aplicaciones de escritura y autocompletado local: integrable en editores o IDE en portátil o teléfono, ya que a 4 bits ocupa aproximadamente 1 GB y cabe en memoria de dispositivo.
- Generación de datos sintéticos: útil como modelo generador para crear corpus de entrenamiento o aumentación de datos en pipelines de ML.
- Investigación en arquitecturas híbridas: su mezcla de convoluciones y atención lo convierte en un banco de pruebas para estudiar eficiencia y calidad en contextos largos.
- Clasificación y etiquetado de texto a gran escala: el bajo coste de inferencia permite procesar grandes volúmenes en local o en servidores modestos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 1 GB a 4 bits según el autor; en FP16/BF16 el peso ronda los 3,5 GB, por lo que la inferencia completa requiere en torno a 4-5 GB de memoria incluyendo overhead.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060 12 GB, RTX 4060, RTX 4090) puede ejecutarlo en precisión completa; a 4 bits cabe en iGPU y en memoria unificada de portátiles y teléfonos.
- Cabe en GPU consumer: sí, en todas las gamas actuales; también en dispositivos móviles a 4 bits.
- Opciones de despliegue: transformers con `custom_code` (requiere confiar en código remoto); no se confirma soporte de vLLM, llama.cpp, Ollama o TGI en la información disponible, y la arquitectura híbrida no estándar puede limitar la compatibilidad con estos motores.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Arquitectura | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LFM3-1.7B-Base | 1,73B | 256K | Tri-híbrida (conv + atención) | lfm1.0 | Hugging Face |
| Qwen2.5-1.5B | 1,5B | 32K | Transformer denso | Apache 2.0 | Hugging Face |
| SmolLM2-1.7B | 1,7B | 8K | Transformer denso | Apache 2.0 | Hugging Face |
| Gemma 2 2B | 2,6B | 8K | Transformer denso | Gemma License | Hugging Face |

La comparativa se limita a parámetros, contexto y licencia; no hay datos de benchmarks publicados para LFM3-1.7B-Base en la información disponible que permitan comparar rendimiento. Destaca frente a sus alternativas por la ventana de 256K tokens y por la arquitectura híbrida orientada a eficiencia en el borde, mientras que los competidores ofrecen licencias más permisivas (Apache 2.0) y ecosistemas de despliegue más maduros.

## Limitaciones y advertencias

- Al ser un checkpoint base, no sigue instrucciones de forma fiable ni mantiene formato conversacional; requiere post-entrenamiento para uso como asistente.
- Riesgo de alucinación y de generar contenido sesgado o incorrecto, sin mitigaciones de alineación aplicadas.
- La licencia lfm1.0 (license: other) impone restricciones que deben revisarse antes de uso comercial; no es una licencia permisiva tipo Apache 2.0.
- La arquitectura requiere `custom_code` en transformers, lo que implica ejecutar código del repositorio y puede complicar auditorías de seguridad y despliegues en entornos restringidos.
- Compatibilidad limitada con motores de inferencia estándar (vLLM, llama.cpp, TGI) no confirmada; la naturaleza híbrida puede requerir kernels específicos.
- El rendimiento multilingüe es desigual entre los 17 idiomas declarados; el inglés domina en la mayoría de corpus de preentrenamiento de este tipo.
- La ventana de 256K no garantiza recuperación perfecta en el extremo superior del contexto; el rendimiento efectivo en contextos muy largos no está documentado con benchmarks.
- No dispone de visión, audio ni modo thinking en este checkpoint.

## Enlaces

- Hugging Face: https://huggingface.co/LiquidAI/LFM3-1.7B-Base
- Checkpoint instruct: https://huggingface.co/LiquidAI/LFM3-1.7B
- Colección LFM3: https://huggingface.co/collections/LiquidAI/lfm3
- Blog de lanzamiento: https://www.liquid.ai/blog/lfm3
- Documentación: https://docs.liquid.ai/lfm/getting-started/welcome
- Playground: https://playground.liquid.ai/
- Consola/API: https://console.liquid.ai/dashboard
- Paper (arXiv): arxiv:2612.00514
