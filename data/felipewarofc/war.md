# FelipeWarOFC/WAR

## Resumen

W.A.R. (Modular Multi-Receptor LLM & Safety Architecture) es un modelo de lenguaje open source desarrollado por FelipeWarOFC, un investigador independiente brasileño, construido desde cero en PyTorch puro. El proyecto no es un LLM monolítico convencional, sino un ecosistema modular de verificación compuesto por tres tipos de componentes: un Promoter (codificador transformer bidireccional de ~229M parámetros), hasta cinco Receptores (decodificadores GPT de ~457M parámetros cada uno) y un Judge (verificador bidireccional de alucinaciones de ~407M parámetros).

El pipeline base tri-modular suma aproximadamente 1.090 millones de parámetros (1 Promoter + 1 Receptor + 1 Judge), mientras que la configuración completa con cinco Receptores especializados alcanza cerca de 2.920 millones de parámetros mediante intercambio dinámico de memoria entre CPU y dispositivo. El modelo aborda dos problemas críticos de los modelos fundacionales actuales: las inyecciones de prompt adversariales y las alucinaciones factuales, tratándolos a nivel arquitectónico en lugar de mediante envoltorios de API externos.

La relevancia del proyecto radica en su enfoque de seguridad integrada: el Promoter filtra la entrada antes de la generación, y el Judge verifica la respuesta candidata antes de entregarla al usuario. Está entrenado sobre FineWeb para preentrenamiento, deepset/prompt-injections para detección de ataques y pminervini/HaluEval para verificación factual. La licencia es MIT y los idiomas declarados son inglés y portugués.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline modular: Promoter (transformer encoder bidireccional) + N Receptores (decoder GPT) + Judge (transformer bidireccional verificador) |
| Parametros totales | ~1.09B (config. base, 1 Promoter + 1 Receptor + 1 Judge); ~2.92B (config. completa, 1 Promoter + 5 Receptores + 1 Judge) |
| Parametros activos | No aplica (no es MoE); Promoter ~229M, cada Receptor ~457M, Judge ~407M |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en BF16 segun la model card) |
| Idiomas soportados | Ingles y portugues |
| Licencia | MIT |
| Formato de pesos | PyTorch (library_name: pytorch); no se especifica safetensors ni GGUF |

## Arquitectura y entrenamiento

El sistema se organiza en tres etapas secuenciales. Primero, el Promoter es un transformer encoder bidireccional (is_causal=False) con masked mean pooling que inspecciona el contexto completo del prompt y clasifica la entrada como segura o ataque, entrenado sobre deepset/prompt-injections con etiquetas binarias (1.0 = seguro, 0.0 = ataque). Si la entrada se considera segura (P >= 0.5) y se enruta, uno de los Receptores — decodificadores GPT de ~457M parámetros — genera una respuesta candidata; los Receptores se intercambian dinámicamente entre CPU y dispositivo para permitir la escala a cinco dominios especializados sin mantener todos los pesos en memoria de acelerador.

Finalmente, el Judge es un verificador bidireccional de alucinaciones de ~407M parámetros, inicializado en caliente a partir de los embeddings del Receptor preentrenado y sus primeros 20 bloques, que evalúa el par (pregunta, respuesta candidata) sobre pminervini/HaluEval. Solo si la respuesta se clasifica como factual (P >= 0.5) se entrega como salida final verificada. El preentrenamiento usa HuggingFaceFW/fineweb. La model card menciona innovaciones técnicas como SwiGLU, RMSNorm, precisión BF16, torch.compile y entrenamiento en TPU en la nube y CUDA, aunque no se detallan el número de tokens de entrenamiento ni la composición exacta del dataset más allá de los tres conjuntos citados. No se documenta el uso de RLHF o DPO.

## Capacidades

- Generación de texto autoregresiva mediante los Receptores tipo GPT.
- Detección de inyecciones de prompt adversariales a nivel de arquitectura (Promoter).
- Verificación de factualidad y detección de alucinaciones sobre respuestas candidatas (Judge).
- Enrutamiento condicional: la generación solo se activa si la entrada supera el filtro de seguridad.
- Soporte multilingüe limitado a inglés y portugués.
- Capacidad de escalado modular mediante cinco Receptores especializados por dominio con intercambio dinámico de memoria.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Filtrado de seguridad en pipelines de entrada: el Promoter puede desplegarse como primera capa para clasificar prompts de usuario y bloquear intentos de inyección antes de que lleguen al modelo generador, usando el checkpoint entrenado sobre deepset/prompt-injections.
- Verificación factual de respuestas en producción: el Judge permite añadir una etapa de control de calidad que evalúa pares pregunta-respuesta y descarta salidas con baja probabilidad de factualidad, útil en asistentes documentales o de atención al cliente.
- Asistentes conversacionales en portugués e inglés: los Receptores generan respuestas en ambos idiomas, adecuado para mercados lusófonos donde escasean modelos nativos con licencia permisiva.
- Investigación en arquitecturas modulares de seguridad: el diseño Promoter-Receptor-Judge sirve como banco de pruebas reproducible para estudiar la separación entre generación y verificación en modelos fundacionales.
- Sistemas de moderación de contenido en foros y plataformas: el Promoter bidireccional puede reutilizarse como clasificador de riesgo de prompts en tiempo real.
- Prototipado educativo y de bajo presupuesto: al construirse desde cero en PyTorch con licencia MIT y componentes de tamaño moderado, es viable para experimentación académica en hardware limitado.
- Despliegue con intercambio CPU-GPU: la arquitectura de swap dinámico permite servir varios Receptores especializados en un único acelerador de memoria reducida.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial. Como referencia orientativa, la configuración base de ~1.09B parámetros en BF16 requeriría aproximadamente 2,2 GB solo para pesos, más memoria para activaciones y caché KV; la configuración completa de ~2.92B en BF16 rondaría 5,8 GB de pesos, aunque el intercambio dinámico CPU-dispositivo reduce el pico de VRAM a costa de latencia.
- GPU recomendadas: no especificadas por el autor; por tamaño, una RTX 4090 (24 GB) o A100/H100 son holgadas para la configuración base y adecuadas para la completa con swap.
- Cabe en GPU de consumo: previsiblemente sí en GPUs con 8-16 GB para la configuración base en BF16, aunque el dato no está confirmado por el autor.
- Opciones de despliegue: PyTorch nativo con torch.compile; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, y al no publicarse pesos en GGUF la cuantización estándar no está disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| W.A.R. (FelipeWarOFC) | ~1.09B base / ~2.92B completo | No disponible | Modular con verificación de seguridad integrada | MIT | Hugging Face, PyTorch |
| Llama 3.2 1B (Meta) | 1.2B | 128K | Transformer denso monolítico | Llama 3.2 Community | Hugging Face, amplio ecosistema |
| Qwen2.5 1.5B (Alibaba) | 1.5B | 32K | Transformer denso monolítico | Apache 2.0 | Hugging Face, GGUF, vLLM |
| Gemma 2 2B (Google) | 2.6B | 8K | Transformer denso monolítico | Gemma Terms | Hugging Face, Ollama |

La comparación directa es limitada: W.A.R. no es un modelo monolítico sino un pipeline de verificación, y no publica benchmarks que permitan contrastar calidad de generación con estos modelos de tamaño similar. Su ventaja diferencial es la seguridad integrada y la licencia MIT; su desventaja es la ausencia de ecosistema de despliegue y de métricas públicas.

## Limitaciones y advertencias

- Ausencia total de benchmarks publicados: no hay evidencia cuantitativa de calidad de generación, razonamiento o código frente a modelos establecidos.
- Cero descargas y un solo like en Hugging Face en el momento de la consulta: proyecto muy incipiente, sin validación comunitaria.
- El pipeline de seguridad depende de umbrales fijos (P >= 0.5) que pueden generar falsos positivos o negativos; no se documenta calibración.
- Idiomas limitados a inglés y portugués; el rendimiento en castellano no está evaluado.
- No se especifica la longitud de contexto soportada, lo que impide planificar despliegues con prompts largos.
- No hay pesos en GGUF ni soporte documentado para vLLM, llama.cpp u Ollama, lo que complica el despliegue en producción.
- La arquitectura de intercambio CPU-dispositivo introduce latencia adicional no cuantificada.
- Riesgo de alucinación inherente a los Receptores; el Judge mitiga pero no elimina el problema, y su propia fiabilidad no está medida.
- Licencia MIT permite uso comercial, pero la falta de garantías y de documentación técnica detallada desaconseja su uso en producción crítica sin evaluación previa.
- El autor es un investigador independiente menor de edad según la model card; el soporte y mantenimiento a largo plazo no están garantizados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/FelipeWarOFC/WAR
- Dataset de preentrenamiento: https://huggingface.co/datasets/HuggingFaceFW/fineweb
- Dataset de detección de inyecciones: https://huggingface.co/datasets/deepset/prompt-injections
- Dataset de alucinaciones: https://huggingface.co/datasets/pminervini/HaluEval
- Licencia MIT: https://opensource.org/licenses/MIT
- PyTorch: https://pytorch.org/
