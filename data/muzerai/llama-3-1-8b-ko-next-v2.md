# muzerai/Llama-3.1-8B-Ko-Next-V2

## Resumen

Llama-3.1-8B-Ko-Next-V2 es un experimento de investigación publicado por el desarrollador independiente muzerai (JAYCALL) que parte del modelo sh2orc/Llama-3.1-Korean-8B-Instruct, una adaptación al coreano de Llama 3.1 8B. Sobre ese modelo base congelado se añade un módulo de memoria N-gram de aproximadamente 26,65 millones de parámetros que se inserta tras el primer bloque del transformer. El objetivo declarado es evaluar si un pequeño módulo de memoria condicional mejora la respuesta a preguntas financieras en coreano sin reentrenar el modelo completo.

El modelo no es un fine-tuning convencional ni un adaptador LoRA: el autor lo describe como una variante de PEFT en sentido amplio, en la que solo se entrenan dos tablas de embeddings, una proyección y una puerta escalar. El paquete de despliegue pesa unos 53,3 MB en BF16 y requiere descargar el modelo base original (unos 16 GB). La implementación está hecha para Apple Silicon con MLX y no existe todavía un port a CUDA.

Es relevante ahora porque explora una línea de investigación activa —la incorporación de memorias N-gram con hash en transformers congelados, en la estela de trabajos como N-Grammer o Engram— y porque el propio autor advierte que no se ha confirmado mejora alguna en la precisión financiera. Se trata, por tanto, de una pieza experimental para estudiar arquitecturas de memoria condicional, no de un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Llama 3.1 8B (transformer denso, 32 capas) congelado + módulo de memoria N-gram con hash insertado tras el primer bloque |
| Parametros totales | ~8B en el modelo base + 26.652.673 parámetros en el módulo de memoria |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible (heredada del modelo base Llama 3.1, sin confirmar en la model card) |
| Tipos de cuantizacion | BF16 para los pesos desplegados; cálculo de memoria en FP32; no se documentan otras cuantizaciones |
| Idiomas soportados | Coreano (entrenamiento y evaluación principal) e inglés (sin verificar) |
| Licencia | Llama 3.1 Community License |
| Formato de pesos | safetensors (memory.safetensors, ~53,3 MB en BF16) + código de ejecución propio; requiere el modelo base en BF16 |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de tipo Llama 3.1 con 8.000 millones de parámetros y 32 capas, adaptado al coreano por sh2orc y fijado en la revisión `05774d31bb13cde306f3282e9592b7da90e026a2`. Sobre él se congela la totalidad de los pesos y se entrena únicamente un módulo de memoria que consulta combinaciones de 2 y 3 tokens del input mediante hashing. La señal de memoria se combina con el estado oculto tras el primer bloque según la fórmula `h_new = h + sigmoid(Linear_gate(h)) * Linear_projection(memory)`, donde la puerta decide cuánto contribuye la memoria basándose solo en el contexto.

Los datos de entrenamiento citados son los conjuntos KRX-Data/Won-Instruct y maywell/ko_wikidata_QA, orientados a instrucciones financieras y conocimiento general en coreano. No se especifica el número de tokens de entrenamiento ni si hubo fases de RLHF o DPO. La innovación técnica principal es la incorporación de una memoria de consulta por hash de bajo coste (0,33 % de parámetros adicionales respecto al modelo nominal de 8B) sin modificar los pesos originales, lo que permite estudiar el efecto de memorias modulares por dominio. El autor señala diferencias explícitas con Engram (DeepSeek) y Qwen3.8-Flash-Next: V2 usa un único hash sobre los IDs de tokens originales y una puerta que solo observa el contexto, mientras que Engram emplea normalización de tokens, múltiples hashes por N-gram y una puerta que compara contexto y memoria consultada.

## Capacidades

- Generación de texto en coreano, con foco declarado en preguntas y respuestas de dominio financiero.
- Consulta de memoria N-gram sobre patrones de 2 y 3 tokens para reforzar secuencias cortas frecuentes.
- Razonamiento y conocimiento general heredados del modelo base Llama 3.1 Korean 8B Instruct.
- Soporte de conversación multi-turno en la medida en que lo permita el modelo base (no verificado en esta variante).
- Capacidad multilingüe limitada: coreano como idioma principal, inglés sin evaluar.
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Investigación sobre memorias condicionales en LLM: sirve como banco de pruebas para medir el efecto de módulos N-gram con hash sobre un transformer congelado, comparando respuestas con y sin la memoria activa.
- Experimentación académica en PEFT: permite estudiar variantes de ajuste eficiente de parámetros que no son LoRA, con un módulo de solo 26,65 M de parámetros y 53,3 MB de pesos.
- Evaluación de adaptación de dominio financiero en coreano: útil para reproducir y analizar si los conjuntos Won-Instruct y ko_wikidata_QA aportan mejoras medibles en preguntas sobre tipos de interés, bonos o duración.
- Prototipado en Apple Silicon: al estar implementado en MLX, encaja en flujos de desarrollo local en equipos M1/M2/M3 con suficiente memoria unificada para cargar el modelo base de 16 GB.
- Estudio de arquitecturas modulares de memoria: la idea de sustituir memorias por dominio (finanzas, legal, médico) es un concepto de investigación que el autor plantea como trabajo futuro, no implementado.
- Docencia y divulgación técnica: ejemplo práctico de cómo insertar y entrenar un módulo auxiliar en un transformer congelado sin tocar los pesos originales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explícitamente que no se ha confirmado mejora en la precisión de respuestas financieras y que la evaluación de seguridad y fiabilidad es insuficiente.

## Requisitos de hardware

- VRAM/memoria unificada: el modelo base en BF16 ocupa unos 16 GB, a los que hay que sumar la caché KV y las activaciones; el módulo de memoria añade solo 53,3 MB.
- GPU recomendadas: no hay soporte CUDA implementado; el entorno validado es Apple Silicon con MLX (equipo de desarrollo: M1 Max de 64 GB).
- GPU de consumo: en teoría un equipo con 24 GB o más de memoria unificada podría cargar el modelo base, pero no está verificado por el autor.
- Opciones de despliegue: exclusivamente el script `infer.py` incluido en el repositorio, con MLX; no es compatible con `mlx_lm.generate` estándar, `transformers` AutoModel, vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Llama-3.1-8B-Ko-Next-V2 | ~8B + 26,65 M de memoria | no disponible | Llama congelado + memoria N-gram con hash (MLX) | Llama 3.1 Community | Hugging Face, solo MLX |
| sh2orc/Llama-3.1-Korean-8B-Instruct | ~8B | no disponible | Fine-tuning coreano de Llama 3.1 8B | Llama 3.1 Community | Hugging Face, transformers |
| Engram (DeepSeek, 2026) | no disponible | no disponible | Memoria N-gram con hash multiconsulta y puerta contexto-memoria | no disponible | Demo en GitHub |
| Qwen3.8-Flash-Next | 125B MoE (~6B activos) + 51B de embeddings N-gram | no disponible | MoE con bigram/trigram embeddings, Gated DeltaNet y atención dispersa | no disponible | Hugging Face |

## Limitaciones y advertencias

- Modelo explícitamente experimental: el autor desaconseja su uso en productos o servicios comerciales.
- No se ha demostrado mejora en la precisión financiera; el propio autor lo indica.
- No es compatible con `transformers`, `peft` estándar, vLLM, llama.cpp, Ollama ni TGI; requiere el código propio y MLX.
- Sin soporte CUDA: no se puede ejecutar en GPU NVIDIA sin un port a PyTorch/CUDA que el autor no ha completado.
- La memoria no es un almacén de hechos verificado ni un sistema de recuperación documental; es una tabla de vectores entrenada que puede reforzar patrones incorrectos.
- La puerta de memoria solo observa el contexto y no compara con la memoria consultada, lo que limita su capacidad de filtrar información irrelevante.
- Idiomas: entrenado y evaluado en coreano; el rendimiento en inglés no está verificado.
- Riesgo de alucinación heredado del modelo base, sin evaluaciones de seguridad publicadas.
- Licencia Llama 3.1 Community: impone restricciones de uso (por ejemplo, umbral de 700 millones de usuarios mensuales para licencia adicional) y obligaciones de atribución.
- El repositorio ocupa solo 0,1 GB porque no incluye el modelo base; es necesario descargar 16 GB adicionales en la primera ejecución.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/muzerai/Llama-3.1-8B-Ko-Next-V2
- Modelo base: https://huggingface.co/sh2orc/Llama-3.1-Korean-8B-Instruct
- Perfil del autor: https://huggingface.co/muzerai
- Paper N-Grammer (2022): https://arxiv.org/abs/2207.06366
- Paper Engram (DeepSeek, 2026): https://arxiv.org/html/2601.07372v1#S2
- Demo oficial de Engram: https://github.com/deepseek-ai/Engram
- Qwen3.8-Flash-Next: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
