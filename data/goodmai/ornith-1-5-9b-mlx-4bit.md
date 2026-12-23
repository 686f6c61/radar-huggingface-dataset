# goodmai/Ornith-1.5-9B-MLX-4bit

## Resumen
Ornith-1.5-9B es un modelo de lenguaje denso de 9.000 millones de parámetros desarrollado por Ornith AI, presentado como el miembro más ligero de la familia Ornith-1.5. Se construye sobre Ornith-1.0 (a su vez derivado de Qwen3.5 y Gemma4 con preentrenamiento continuado y postentrenamiento adicional) y amplía el bucle de auto-mejora del autor para optimizar conjuntamente la generación de tareas, la construcción de andamiajes (scaffolds) y los rollouts de solución mediante aprendizaje por refuerzo.

La ficha corresponde a una conversión comunitaria de 4 bits en formato MLX, publicada por el usuario `goodmai` para ejecución en Apple Silicon. El modelo está orientado a generación de texto y conversación, con un enfoque declarado en tareas de código y agentes (Terminal-Bench, SWE-bench). Su relevancia actual radica en que ofrece un modelo de 9B con resultados competitivos frente a alternativas de mayor tamaño en benchmarks de agentes de código, y en que la cuantización MLX de 4 bits facilita su despliegue local en equipos Mac.

No se dispone de información sobre la longitud de contexto, los datos de entrenamiento ni la licencia del modelo en la información proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Qwen3.5/Gemma4, según la model card) |
| Parametros totales | 9B (según nombre y descripción del modelo; recuento no verificado) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 4-bit (formato MLX); existe una variante Ornith-1.5-9B-Mobile cuantizada |
| Idiomas soportados | Inglés (en) |
| Licencia | No disponible |
| Formato de pesos | safetensors (MLX, 4-bit); tamaño del repo: 5,1 GB |

## Arquitectura y entrenamiento
La model card describe Ornith-1.5 como una extensión de Ornith-1.0, que se desarrolló sobre Qwen3.5 y Gemma4 con preentrenamiento continuado, mid-training y post-entrenamiento adicionales. La innovación principal declarada es la ampliación del bucle de auto-mejora: en lugar de depender de un conjunto fijo de tareas curadas por humanos y arneses diseñados manualmente, Ornith-1.5 genera continuamente nuevas tareas de entrenamiento, descubre estrategias eficaces para resolverlas y mejora la política mediante aprendizaje por refuerzo (RL). La model card remite a un blog del autor para detalles sobre el diseño de tareas, arneses y recompensas de rollout.

No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset, ni si se emplearon técnicas concretas como RLHF o DPO. Tampoco se detalla la arquitectura interna más allá de su carácter denso y su base en Qwen3.5/Gemma4.

## Capacidades
- Generación de texto y conversación en inglés.
- Razonamiento y resolución de tareas de código, con resultados publicados en benchmarks de agentes (Terminal-Bench 2.1, SWE-bench Verified).
- Uso en entornos de agentes de código: los benchmarks se evalúan con arneses como Terminus-2 y Claude Code, lo que indica soporte para flujos multi-paso y uso de herramientas en ese contexto.
- Ejecución local en Apple Silicon mediante MLX y la aplicación Basalt (macOS, Swift, sin Python).
- Variante móvil cuantizada (Ornith-1.5-9B-Mobile) para despliegue en dispositivos.
- No se mencionan capacidades de visión, audio ni modo de razonamiento explícito (etiquetas think) en la información disponible.

## Casos de uso
- Agentes de código en terminal: el modelo obtiene 46,2 en Terminal-Bench 2.1 con Terminus-2 y 47 con Claude Code, por lo que es adecuado para tareas de automatización de shell y edición de código en entornos de agente.
- Resolución de incidencias de software: con 47 puntos en Terminal-Bench y resultados en SWE-bench Verified, puede integrarse en pipelines que reciben un issue y generan un parche, siempre que se valide con tests.
- Asistente de programación local en Mac: la cuantización MLX de 4 bits (5,1 GB de repo) permite ejecutar el modelo en Apple Silicon sin GPU dedicada, útil para desarrollo offline.
- Despliegue en dispositivos móviles: la existencia de la variante Mobile cuantizada lo hace apto para asistentes embebidos en aplicaciones.
- Evaluación de estrategias de auto-mejora: investigadores pueden reproducir el bucle de generación de tareas y RL descrito en el blog del autor para estudiar auto-mejora de políticas.
- Chat conversacional en inglés: el pipeline declarado es text-generation con etiqueta conversational, adecuado para asistentes de texto en inglés.
- Prototipado de agentes multi-paso: su tamaño de 9B permite iterar rápidamente en local antes de escalar a modelos mayores.

## Benchmarks y rendimiento

| Benchmark | Ornith-1.5-9B | Ornith-1.0-9B | Qwen3.5-9B | Qwen3.6-35B-A3B | Gemma-4-31B |
|---|---|---|---|---|---|
| Terminal-Bench 2.1 (Terminus-2) | 46,2 | 43,1 | 21,3 | 52,5 | 42,1 |
| Terminal-Bench 2.1 (Claude Code) | 47 | 40,6 | 18,9 | 49,2 | - |
| SWE-bench Verified | No disponible (tabla truncada en la información) | No disponible | No disponible | No disponible | No disponible |

Los datos proceden de la tabla de la model card; el resto de filas de la tabla original no estaban disponibles en la información proporcionada.

## Requisitos de hardware
- VRAM estimada: el repo MLX 4-bit ocupa 5,1 GB, por lo que la inferencia en memoria unificada de Apple Silicon requiere aproximadamente 6-8 GB considerando overhead de contexto y runtime.
- GPU recomendadas: Apple Silicon (M-series) con memoria unificada suficiente; no se indica soporte CUDA en esta conversión MLX.
- Cabe en GPU de consumo: sí, en Mac con 8 GB o más de memoria unificada; no se indica compatibilidad con GPUs NVIDIA de consumo en esta variante.
- Opciones de despliegue: MLX, aplicación Basalt v0.11.0 (macOS 27+, Swift 6.4, sin Python) con `basalt serve --model goodmai/Ornith-1.5-9B-MLX-4bit --rest`; no se mencionan vLLM, llama.cpp, Ollama ni TGI para esta conversión.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Terminal-Bench 2.1 (Terminus-2) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ornith-1.5-9B (esta ficha, MLX 4-bit) | 9B denso | No disponible | 46,2 | No disponible | Hugging Face (goodmai) |
| Ornith-1.0-9B | 9B denso | No disponible | 43,1 | No disponible | No disponible en la información |
| Qwen3.5-9B | 9B | No disponible | 21,3 | No disponible | No disponible en la información |
| Qwen3.6-35B-A3B | 35B MoE (A3B) | No disponible | 52,5 | No disponible | No disponible en la información |
| Gemma-4-31B | 31B | No disponible | 42,1 | No disponible | No disponible en la información |

## Limitaciones y advertencias
- Licencia no disponible: no puede confirmarse el uso comercial; debe verificarse antes de producción.
- Solo inglés: la model card declara únicamente `en`; no hay soporte multilingüe documentado.
- Longitud de contexto desconocida: no se puede planificar el uso en conversaciones largas o documentos extensos sin verificarlo.
- Recuento de parámetros no verificado: el tamaño de 9B proviene del nombre y la descripción, no de un recuento confirmado.
- Conversión comunitaria: `goodmai/Ornith-1.5-9B-MLX-4bit` es una cuantización de terceros sobre `ornith-ai/Ornith-1.5-9B-MLX-4bit`; puede introducir degradación respecto al modelo original.
- Riesgo de alucinación: no se documentan tasas ni mitigaciones; como modelo de código y agentes, los parches generados deben validarse con tests.
- Benchmarks parciales: la tabla de la model card está truncada en la información disponible; no hay datos de SWE-bench Verified ni de otras categorías.
- Dependencia de ecosistema Apple: la variante MLX está orientada a Apple Silicon y Basalt; no se documenta despliegue en CUDA.
- Sesgos: no se proporciona información sobre sesgos conocidos.

## Enlaces
- Hugging Face: https://huggingface.co/goodmai/Ornith-1.5-9B-MLX-4bit
- Upstream source: https://huggingface.co/ornith-ai/Ornith-1.5-9B-MLX-4bit
- Blog de Ornith-1.5: https://ornith.ai/ornith_1_5.html
- Basalt (repositorio): https://github.com/goodmai/basalt/releases/tag/v0.11.0
- Basalt (web): https://bas-alt.vercel.app
- Demo Basalt: https://goodmai-run-with-basalt.static.hf.space/?model=goodmai%2FOrnith-1.5-9B-MLX-4bit&role=chat
