# divinetribe/MiMo-V2.6-9B-MLX-bf16

## Resumen

MiMo-V2.6-9B-MLX-bf16 es una conversión a formato MLX en precisión completa (bf16) del modelo XiaomiMiMo/MiMo-V2.6-Distill-Qwen-9B, publicada por el usuario divinetribe. Se trata de un modelo multimodal de tipo image-text-to-text de 9.409.813.744 parámetros (aproximadamente 9,4B), construido por el equipo MiMo de Xiaomi mediante ajuste supervisado (SFT) de Qwen3.5-9B sobre datos generados por MiMo que cubren programación, tareas de agente generales, programación visual y ciberseguridad. La conversión mantiene intacta la torre de visión, de modo que el modelo puede tanto leer imágenes como escribir código.

El interés de esta ficha concreta reside en que es la build de máxima calidad para Apple Silicon: sin cuantización, con los pesos originales en bf16, 760 tensores repartidos en cuatro shards y un tamaño de repositorio de 18,8 GB. El autor publica además variantes de 8 bits (para máquinas de 16 GB) y de 4 bits (para máquinas de 8 GB), lo que permite ajustar el consumo de memoria según el hardware disponible.

El modelo base se distribuye bajo licencia MIT, lo que facilita su uso comercial y su integración en herramientas locales. Su relevancia actual radica en que combina capacidades de agente de código (con 61,1 en SWE-bench Verified según el informe técnico de MiMo-V2.6) con entrada visual, todo ejecutable de forma local en hardware Apple mediante la librería mlx-vlm.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (torre de visión qwen3_5_vision + decodificador de texto qwen3_5_text) |
| Parametros totales | 9.409.813.744 (aproximadamente 9,4B) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | bf16 en este repositorio; el autor publica variantes de 8 bits y 4 bits en repositorios separados |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (MLX, bf16, 760 tensores en cuatro shards) |

## Arquitectura y entrenamiento

La arquitectura es Qwen3_5ForConditionalGeneration, que combina una torre de visión denominada qwen3_5_vision con un decodificador de texto qwen3_5_text. El modelo parte de Qwen3.5-9B del equipo Qwen (Alibaba) y fue ajustado mediante supervisión (SFT) por el equipo MiMo de Xiaomi sobre datos generados por MiMo que abarcan programación, tareas de agente generales, programación visual y ciberseguridad. El informe técnico asociado se titula "MiMo-V2.6: Scaling Reinforcement Learning Towards Self-Improvement" (Xiaomi MiMo Team, 2026).

Esta ficha corresponde únicamente a la conversión a MLX en bf16 realizada por divinetribe, que preserva la torre de visión completa y no aplica cuantización alguna. No se dispone de información sobre el número de tokens de entrenamiento, la composición detallada del dataset ni sobre si se emplearon técnicas de RLHF o DPO en el checkpoint base.

## Capacidades

- Generación de texto y razonamiento en modo conversacional.
- Generación de código y tareas de programación agéntica, incluyendo la resolución de incidencias reales de repositorios.
- Comprensión de imágenes (image-text-to-text): lectura de figuras, conteo de elementos, descripción de escenas y control de calidad visual.
- Programación visual: lectura de capturas de pantalla para convertirlas en código.
- Generación de texto alternativo (alt-text) para imágenes de producto e interfaces.
- Soporte de tareas de agente y razonamiento multi-paso (etiquetado como agentic en el repositorio).
- Capacidades de ciberseguridad según los datos de entrenamiento declarados.
- Ejecución local en Apple Silicon mediante mlx-vlm, con soporte de modo solo texto (num_images=0).
- No se especifica en la información disponible si el modelo soporta tool calling o function calling de forma nativa.

## Casos de uso

- Control de calidad de pose en aplicaciones de movimiento: el modelo puede recibir un fotograma con un avatar superpuesto y determinar si la figura humana dibujada es anatómicamente correcta, contando extremidades y detectando artefactos como piernas cruzadas o miembros extra. El ejemplo documentado en la model card muestra exactamente este uso.
- Generación de alt-text accesible: a partir de imágenes de producto o de interfaces de usuario, el modelo produce descripciones textuales que pueden insertarse automáticamente en atributos alt de páginas web.
- Conversión de capturas de pantalla a código: el modelo lee una captura de interfaz y genera el código correspondiente, lo que resulta útil en flujos de prototipado rápido o de reconstrucción de UI.
- Agente de programación local: con 61,1 en SWE-bench Verified, el modelo puede resolver incidencias de GitHub en entornos donde no se permite enviar código a servicios en la nube, ejecutándose íntegramente en un Mac con Apple Silicon.
- Asistente de desarrollo integrado en Claude Code Local: el autor lo incluye como uno de los modelos disponibles en su servidor local compatible con la API de Anthropic, de modo que puede usarse como agente de código en local.
- Análisis de documentos con imágenes: al combinar visión y texto, el modelo puede extraer información de diagramas, gráficos o capturas y responder preguntas sobre ellos en conversaciones multi-turno.
- Tareas de ciberseguridad asistida: dado que los datos de entrenamiento incluyen ciberseguridad, el modelo puede emplearse para revisión de código con posibles vulnerabilidades o para explicar hallazgos de análisis estático.

## Benchmarks y rendimiento

| Benchmark | MiMo-V2.6-Distill-Qwen-9B (SFT) | Qwen3.5-9B (base) |
|---|---|---|
| SWE-bench Verified (avg@3) | 61,1 | 60,0 |

El único benchmark público citado en la model card es SWE-bench Verified, un conjunto validado por humanos de incidencias reales de GitHub con tests ocultos. Las demás métricas del informe técnico de MiMo-V2.6 (MiMo Code, MiMo Visual Coding, etc.) corresponden a conjuntos de evaluación internos de los autores y no a leaderboards externos.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: el repositorio ocupa 18,8 GB, por lo que se necesita memoria unificada o VRAM de al menos ese orden para cargar los pesos completos.
- Variante de 8 bits: aproximadamente la mitad del tamaño, pensada para máquinas de 16 GB de memoria unificada.
- Variante de 4 bits: la más pequeña, pensada para máquinas de 8 GB de memoria unificada.
- GPU recomendadas: hardware Apple Silicon con memoria unificada suficiente (la build bf16 requiere un equipo de gama alta con al menos 24-32 GB para operar con comodidad; las variantes cuantizadas amplían la compatibilidad a equipos de 16 GB y 8 GB).
- Compatibilidad con GPU NVIDIA: no disponible en esta conversión, que está orientada a MLX y Apple Silicon.
- Opciones de despliegue: mlx-vlm (librería declarada en el repositorio), con integración en el servidor local Claude Code Local del autor.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | SWE-bench Verified | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MiMo-V2.6-9B-MLX-bf16 (esta ficha) | 9,4B | No disponible | 61,1 (avg@3, checkpoint SFT) | MIT | Hugging Face, formato MLX bf16 |
| XiaomiMiMo/MiMo-V2.6-Distill-Qwen-9B | 9,4B | No disponible | 61,1 (avg@3) | MIT | Hugging Face, checkpoint original |
| Qwen/Qwen3.5-9B | 9B | No disponible | 60,0 | No disponible en la información proporcionada | Hugging Face, modelo base |

La comparativa se limita a los tres modelos mencionados en la información disponible. No se dispone de datos de contexto ni de otros benchmarks para establecer una comparación más amplia.

## Limitaciones y advertencias

- La model card reconoce que el modelo cometió un error en el ejemplo de control de calidad de pose: colocó los brazos bajos en lugar de en guardia alta, por lo que la lectura visual es genuina pero imperfecta.
- No se dispone de información sobre sesgos conocidos del modelo.
- Riesgo de alucinación: no se documenta de forma específica, aunque es inherente a los modelos de lenguaje de este tamaño.
- La longitud de contexto no está disponible, lo que impide evaluar su idoneidad para tareas que requieran ventanas muy largas.
- Los idiomas soportados no están documentados; no se puede asumir un multilingüismo amplio sin verificación.
- La licencia MIT permite uso comercial, pero conviene revisar las condiciones del modelo base Qwen3.5-9B, cuya licencia no se detalla en la información proporcionada.
- Esta build está orientada exclusivamente a Apple Silicon mediante MLX; no es directamente desplegable en GPUs NVIDIA ni en entornos CUDA sin conversión adicional.
- Los benchmarks distintos de SWE-bench Verified proceden de evaluaciones internas de los autores y no deben tratarse como resultados de leaderboards externos.
- El tamaño del repositorio (18,8 GB) y la ausencia de cuantización implican requisitos de memoria elevados para la build bf16.

## Enlaces

- Repositorio de esta conversión: https://huggingface.co/divinetribe/MiMo-V2.6-9B-MLX-bf16
- Variante de 8 bits: https://huggingface.co/divinetribe/MiMo-V2.6-9B-MLX-8bit
- Variante de 4 bits: https://huggingface.co/divinetribe/MiMo-V2.6-9B-MLX-4bit
- Modelo base original: https://huggingface.co/XiaomiMiMo/MiMo-V2.6-Distill-Qwen-9B
- Organización Xiaomi MiMo: https://huggingface.co/XiaomiMiMo
- Modelo Qwen3.5-9B: https://huggingface.co/Qwen/Qwen3.5-9B
- Librería mlx-vlm: https://github.com/Blaizzy/mlx-vlm
- Proyecto Claude Code Local: https://github.com/nicedreamzapp/claude-code-local
- Perfil del autor en Hugging Face: https://huggingface.co/divinetribe
- Perfil del autor en GitHub: https://github.com/nicedreamzapp
- Leaderboard Agent-12: https://nicedreamzapp.github.io/agent12/
- SWE-bench: https://www.swebench.com/
