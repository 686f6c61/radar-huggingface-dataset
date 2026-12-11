# bottles1/RYoung-2507-V3-4.306B-MoE-GGUF

## Resumen

RYoung-2507-V3-4.306B-MoE-GGUF es una cuantizacion GGUF de un derivado del modelo Qwen3-4B-Instruct-2507, publicado por el usuario bottles1 en Hugging Face. El modelo parte de richardyoung/Qwen3-4B-Instruct-2507-heretic, una variante "heretic" del Qwen3-4B-Instruct-2507 de Alibaba, y le anade expertos auto-injertados para convertirlo en una arquitectura de mezcla de expertos (MoE) con aproximadamente 4.306 millones de parametros totales. El resultado se distribuye en formato GGUF cuantizado Q4_K_M, pensado para ejecucion local.

La propuesta del autor es un experimento de "additive MoE": se mantiene una FFN compartida siempre activa y se anaden expertos enrutados sobre el modelo donante, sin incorporar pesos de GLM. El selector de ejecucion nativo es `glm4moe`. El repositorio es pequeno (2,7 GB), no tiene descargas ni likes registrados en el momento de la consulta y se publico en diciembre de 2026.

Por su naturaleza de derivado experimental y por la ausencia de documentacion tecnica detallada, benchmarks o especificaciones de entrenamiento, debe tratarse como un modelo de evaluacion y no como una opcion de produccion sin validacion previa. La licencia declarada es Apache 2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE) aditiva, derivada de Qwen3-4B; FFN compartida siempre activa mas expertos enrutados |
| Parametros totales | 4.305.952.400 (aprox. 4,306 B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (GGUF) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo se construye sobre richardyoung/Qwen3-4B-Instruct-2507-heretic (revision del codigo fuente `5bb85238e7541e45168ceb6ea6100e7f2245c6d3`), que a su vez deriva de Qwen3-4B-Instruct-2507. Sobre esa base, el autor aplica un esquema de MoE "aditiva": conserva una FFN compartida que permanece siempre activa y anade expertos enrutados auto-injertados. El identificador `glm4moe` actua como selector de ejecucion nativo para esa combinacion de FFN compartida y expertos. El autor indica explicitamente que no se usaron pesos donantes de GLM.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF/DPO ni el proceso exacto de injerto de expertos. La model card senala que todos los valores originales del modelo fuente se preservan en el maestro antes de la cuantizacion con perdida Q4_K_M, e incluye una plantilla oficial de Ollama de Qwen en modo no-thinking. El autor advierte que el comportamiento de RAM local y de roleplay requiere pruebas.

## Capacidades

- Generacion de texto conversacional, heredada del modelo base Qwen3-4B-Instruct-2507.
- Modo no-thinking: la plantilla de Ollama incluida corresponde a la variante oficial de Qwen sin etiquetas think.
- Razonamiento y respuesta a instrucciones, segun las capacidades del donante Qwen3-4B-Instruct-2507.
- Soporte de tool calling / function calling: no confirmado para este derivado concreto (el modelo base Qwen3 lo soporta, pero no hay validacion en este repositorio).
- Capacidades de agente y razonamiento multi-paso: no confirmadas para este derivado.
- Capacidades multilingues: no disponibles (no se declaran idiomas en la ficha).
- Comportamiento orientado a roleplay: mencionado por el autor como aspecto a probar, sin garantias.

## Casos de uso

- Evaluacion de tecnicas MoE aditivas: util para investigadores que quieran estudiar como se comporta un injerto de expertos sobre un modelo denso de 4B en tareas de generacion, comparando con el donante original.
- Pruebas de inferencia local en GGUF: al ocupar 2,7 GB en Q4_K_M, permite experimentar con despliegue en maquinas de recursos limitados mediante llama.cpp u Ollama.
- Experimentacion con roleplay y personajes: el autor indica que el modelo esta orientado en parte a este uso, aunque requiere validacion manual de calidad y coherencia.
- Prototipado de chatbots conversacionales: la plantilla de Ollama no-thinking facilita montar un endpoint conversacional basico para demos internas.
- Comparacion de derivados "heretic": sirve como punto de comparacion frente al modelo base richardyoung/Qwen3-4B-Instruct-2507-heretic para medir el efecto del injerto de expertos.
- Banco de pruebas de cuantizacion: permite evaluar la perdida de calidad introducida por Q4_K_M respecto al maestro sin cuantizar, si se dispone de ambos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,7 GB para los pesos Q4_K_M, mas overhead de contexto y cache KV (dependiente de la longitud de contexto, no documentada).
- GPU recomendadas: cualquier GPU consumer con 6-8 GB de VRAM o mas (RTX 3060, RTX 4060, RTX 4070, RTX 4090) deberia poder cargar el modelo en Q4_K_M; tambien cabe en CPU con RAM suficiente.
- Cabe en GPU consumer: si, en la mayoria de GPU con 6 GB o mas en Q4_K_M.
- Opciones de despliegue: llama.cpp, Ollama (plantilla incluida por el autor), y otros runners compatibles con GGUF. vLLM y TGI no soportan GGUF de forma nativa general, por lo que no se recomiendan sin conversion.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| RYoung-2507-V3-4.306B-MoE-GGUF | 4,306 B (MoE aditiva) | no disponible | GGUF Q4_K_M | Apache 2.0 | Derivado experimental, sin benchmarks |
| richardyoung/Qwen3-4B-Instruct-2507-heretic | 4 B (aprox.) | no disponible | safetensors (presumible) | segun donante | Modelo base directo del que deriva |
| Qwen3-4B-Instruct-2507 (Alibaba) | 4 B | no disponible en esta ficha | safetensors, GGUF | Apache 2.0 | Modelo denso original, con benchmarks publicos por Alibaba |

## Limitaciones y advertencias

- Modelo experimental sin benchmarks publicados: no hay evidencia cuantitativa de calidad frente al donante ni frente a Qwen3-4B-Instruct-2507.
- Repositorio sin descargas ni likes: no hay senales de validacion por parte de la comunidad.
- La cuantizacion Q4_K_M es con perdida; el autor indica que los valores originales se preservan solo en el maestro, por lo que puede haber degradacion respecto al modelo sin cuantizar.
- No se declaran idiomas soportados: el rendimiento multilingue es incierto.
- No se documenta la longitud de contexto efectiva del derivado.
- El comportamiento de roleplay y el consumo de RAM local requieren pruebas segun el propio autor.
- Riesgo de alucinacion y sesgos: no evaluados para este derivado; hereda los del modelo base y del proceso "heretic".
- Licencia Apache 2.0 declarada, pero el autor remite a los terminos de acceso y atribucion del donante original; conviene verificar compatibilidad antes de uso comercial.
- Al ser un injerto MoE no estandar, la compatibilidad con herramientas de inferencia puede ser limitada fuera de los runners que reconozcan el selector `glm4moe`.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/bottles1/RYoung-2507-V3-4.306B-MoE-GGUF
- Modelo base (donante): https://huggingface.co/richardyoung/Qwen3-4B-Instruct-2507-heretic
- Qwen3-4B-Instruct-2507 (origen): no disponible en la informacion proporcionada
- Paper, blog o repositorio adicional: no disponible
