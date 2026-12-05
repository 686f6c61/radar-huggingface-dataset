# HarleyCooper/about-me

## Resumen

`HarleyCooper/about-me` es un repositorio de Hugging Face publicado por el autor Christian Harley Cooper, un profesional de derivados y gestión de riesgos que documenta recetas abiertas de post-entrenamiento (SFT, GRPO y RLVR) y sistemas de "inteligencia soberana canadiense". El repositorio no contiene un modelo de lenguaje entrenado en el sentido convencional, sino una tarjeta de presentación (model card) que actúa como índice de su ecosistema: 39 modelos, 18 datasets y archivos de trazas, y 25 Spaces en Hugging Face, además de repositorios en GitHub y registros de experimentos en Weights & Biases.

El pipeline declarado es `reinforcement-learning` y las etiquetas apuntan a técnicas de post-entrenamiento con recompensas verificables (RLVR) y GRPO, junto con "token-level trajectory forensics" y "anti-Goodharting rubrics". No se especifican arquitectura, número de parámetros, longitud de contexto ni idiomas soportados, y el repositorio registra cero descargas y cero likes en el momento de la consulta.

Por tanto, esta ficha debe interpretarse como la documentación de un artefacto de investigación y presentación, no de un modelo listo para inferencia. Su relevancia es limitada para desarrolladores que buscan un modelo desplegable, y mayor para quienes siguen recetas de post-entrenamiento con RL y quieran localizar los repositorios asociados del autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el repositorio no declara arquitectura de modelo) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se declara que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible (el repositorio no contiene pesos declarados) |

## Arquitectura y entrenamiento

La model card no describe ninguna arquitectura de red neuronal. El pipeline indicado es `reinforcement-learning` y las etiquetas mencionan GRPO (Group Relative Policy Optimization), RLVR (RL con recompensas verificables), SFT y post-entrenamiento. El autor se presenta como practicante de "token-level trajectory forensics" y de "anti-Goodharting rubrics", es decir, metodologías para auditar trayectorias de tokens y evitar que las recompensas verificables se exploten de forma espuria durante el entrenamiento por refuerzo.

No se aportan datos sobre número de tokens de entrenamiento, composición del dataset, uso de RLHF/DPO ni innovaciones técnicas concretas (decodificación especulativa, atención lineal, etc.). La información disponible se limita a enlaces a repositorios externos (GitHub, W&B) donde, según la tarjeta, se alojan los compiladores, harnesses y ledgers de ejecución, pero cuyo contenido no forma parte de la información proporcionada.

## Capacidades

- No se declaran capacidades de generación de texto, razonamiento, código, matemáticas o visión para este repositorio.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se declaran capacidades multilingües.
- No se declara modo de pensamiento (thinking), visión ni audio.
- La única capacidad documentada es la de servir como índice o tarjeta de presentación del ecosistema del autor (modelos, datasets, Spaces, repositorios y registros de experimentos).

## Casos de uso

- Localización de recetas de post-entrenamiento: la tarjeta enlaza a un brief de post-entrenamiento (`TRILLIUM_POST_TRAINING_BRIEF.md`) que puede servir como punto de partida para estudiar flujos SFT y GRPO/RLVR, aunque el contenido no está incluido en la información disponible.
- Auditoría de trayectorias de tokens: el autor menciona "token-level trajectory forensics"; quien investigue este tipo de análisis puede usar los repositorios enlazados como referencia metodológica, no como modelo ejecutable.
- Diseño de rúbricas anti-Goodharting: útil para equipos que entrenan con recompensas verificables y quieren evitar que el modelo explote atajos en la función de recompensa.
- Catálogo de artefactos de investigación: el atlas de 39 modelos, 18 datasets y 25 Spaces permite navegar el ecosistema del autor para localizar checkpoints o trazas concretas.
- Reproducción de experimentos: los ledgers de Weights & Biases enlazados pueden servir para contrastar configuraciones de entrenamiento, siempre que el acceso sea público.
- Referencia para formación: el material puede usarse en cursos o seminarios sobre RL aplicado a LLM, citando el repositorio como índice y no como modelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (no se declara ningún modelo con pesos).
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue (vLLM, llama.cpp, Ollama, TGI): no disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. Este repositorio no es un modelo de lenguaje desplegable, por lo que no existe una comparación directa con modelos de la misma categoría en términos de parámetros, contexto o rendimiento.

## Limitaciones y advertencias

- El repositorio no contiene pesos ni artefactos de inferencia; no puede desplegarse como modelo.
- La model card es fundamentalmente una presentación personal y un índice de enlaces externos; la información técnica sobre los modelos referenciados no está incluida.
- Cero descargas y cero likes en el momento de la consulta, lo que indica ausencia de validación por parte de la comunidad.
- No se declaran idiomas soportados, sesgos conocidos ni riesgos de alucinación porque no hay modelo subyacente descrito.
- La licencia Apache 2.0 se aplica al repositorio, pero no queda claro qué licencia cubre los modelos, datasets y Spaces enlazados; conviene verificarla en cada destino antes de uso comercial.
- Las afirmaciones sobre "inteligencia soberana canadiense" y su despliegue en el ecosistema Anthropic no están respaldadas por artefactos verificables en la información proporcionada.
- No debe citarse este repositorio como evidencia de resultados de entrenamiento sin consultar los ledgers y repositorios externos.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/HarleyCooper/about-me
- Perfil del autor en Hugging Face: https://huggingface.co/HarleyCooper
- Repositorios en GitHub: https://github.com/HarleyCoops
- Registros de experimentos en Weights & Biases: https://wandb.ai/christian-cooper-us
- Brief de post-entrenamiento (TRILLIUM): https://github.com/HarleyCoops/Dakota1890/blob/main/docs/TRILLIUM_POST_TRAINING_BRIEF.md
