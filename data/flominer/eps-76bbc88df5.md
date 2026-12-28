# FloMiner/eps-76bbc88df5

## Resumen

`eps-76bbc88df5` es un shard de pesos residuales para el modelo base Qwen3.6-35B-A3B, entrenado de forma independiente por el usuario FloMiner para la tarea de predicción de resultados financieros (earnings forecast) del denominado reto Connito. El repositorio no contiene un modelo completo: únicamente incluye los tensores del grupo de expertos 10 y el router residual, por lo que su uso exige cargar el modelo base de Qwen y la configuración de tarea correspondiente.

El entrenamiento se realizó con documentos públicos de empresas (company filings), según la model card. El paquete ocupa 0,3 GB, coherente con un conjunto parcial de expertos y router sobre una arquitectura Mixture-of-Experts de 35.000 millones de parámetros totales y 3.000 millones activos. Al tratarse de un modelo experimental de competición, no dispone de licencia propia declarada, ni de pipeline, idiomas o métricas publicadas.

Su relevancia es limitada fuera del contexto del reto: sirve como ejemplo de ajuste residual selectivo sobre un MoE de código abierto con licencia Apache 2.0 y muestra el patrón de distribución de expertos especializados en tareas financieras. Es, en cualquier caso, un artefacto dependiente de un modelo base que no se incluye.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (transformer) heredada del base Qwen3.6-35B-A3B; el repositorio solo aporta router residual y expertos del grupo 10 |
| Parametros totales | No disponible (3,5e10 en el base Qwen3.6-35B-A3B; el tamaño del shard es de 0,3 GB) |
| Parametros activos | No disponible (3e9 en el base) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | No disponible para los pesos residuales; el base Qwen3.6-35B-A3B se distribuye bajo Apache License 2.0 (incluida como BASE-LICENSE.txt) |
| Formato de pesos | Tensores de expertos y router residual; requiere el modelo base y la configuración de tarea (formato exacto no disponible) |

## Arquitectura y entrenamiento

El artefacto es un shard residual de un modelo Mixture-of-Experts: conserva los tensores del grupo de expertos 10 y el router residual, mientras que el resto de la red procede de Qwen3.6-35B-A3B. La inferencia solo puede ejecutarse combinando este shard con el checkpoint base y la configuración de tarea, de acuerdo con la model card. No se detalla la estrategia de congelado, el número de tokens de entrenamiento, la composición completa del dataset (más allá de documentos públicos de empresas) ni si se aplicaron etapas de ajuste fino supervisado o preferencias.

No se especifica si el entrenamiento utilizó técnicas como descodificación especulativa, atención lineal o cuantización durante el ajuste. La única innovación implícita es el ajuste residual por grupos de expertos para una tarea financiera concreta, lo que permite adaptar capacidades específicas sin reentrenar la totalidad del MoE.

## Capacidades

- Predicción de resultados financieros (earnings forecast) a partir de documentos públicos de empresas, tarea para la que fue entrenado.
- Funcionamiento como shard de un MoE: requiere el modelo base Qwen3.6-35B-A3B y la configuración de tarea para generar texto.
- Generación de texto y razonamiento: no documentada explícitamente como capacidad propia del shard; heredada del modelo base no disponible en este repositorio.
- Tool calling y function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible.
- Capacidades especiales (modo de razonamiento con etiquetas think, visión, audio): no disponible.

## Casos de uso

- Canalización interna de análisis financiero: el shard se cargaría junto al modelo base para generar estimaciones de resultados (earnings) sobre filings públicos, aprovechando el ajuste específico del grupo de expertos 10. Es adecuado solo si se dispone del checkpoint base y de la configuración de tarea.
- Investigación comparativa de ajuste de MoE: permite estudiar el efecto de entrenar únicamente tensores residuales y un grupo de expertos sobre un modelo base, midiendo degradación o mejora en tareas no financieras.
- Replicación del reto Connito: sirve para reproducir los resultados del participante FloMiner en la competición, siempre que se cumplan los requisitos de carga.
- Estudio de distribución de expertos: los 0,3 GB de tensores permiten inspeccionar la especialización del grupo 10 y analizar cómo el router residual desvía tráfico hacia esos expertos.
- Prototipo de extracción de datos para filings: si el modelo base se carga correctamente, se puede emplear en la extracción de cifras y comentarios de documentos bursátiles, aunque la model card advierte de que las predicciones pueden ser inexactas.
- Análisis académico de riesgos de modelos financieros: la ficha advierte explícitamente de posibles previsiones imprecisas, lo que lo hace útil como caso de estudio sobre alucinación en dominios numéricos.
- No se recomienda como servicio de producción de atención al cliente, generación de código, búsqueda aumentada ni otras tareas generalistas, dado que no hay pipeline, idiomas ni licencia declarados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El shard pesa 0,3 GB, pero el modelo base Qwen3.6-35B-A3B no está cuantificado en el repositorio y su tamaño exacto en memoria no consta. En el base, cargar 35.000 millones de parámetros en BF16 supondría aproximadamente 70 GB de VRAM, aunque esta cifra no está confirmada en la información proporcionada.
- GPU recomendadas: no disponible. Con el base cargado en BF16 se requeriría memoria de nivel A100 80 GB o H100 80 GB; no hay datos que confirmen cuantizaciones como 4 bits en una RTX 4090.
- Cabe en GPU de consumo: no disponible con la información suministrada; depende del base y de su cuantización, no documentada.
- Opciones de despliegue: no disponible. La model card solo indica que hace falta el modelo base y la configuración de tarea; no menciona vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| eps-76bbc88df5 | MoE; total y activos no disponibles | No disponible | No disponible | No disponible para los residuales; base Apache 2.0 | 0 descargas, 0 likes en Hugging Face; depende de Qwen3.6-35B-A3B |
| Qwen3.6-35B-A3B (base) | 35B totales, 3B activos | No disponible | No disponible | Apache 2.0 | Público en Hugging Face |
| Alternativas de la misma categoría (otros MoE de ~30B) | No disponible | No disponible | No disponible | No disponible | No disponible |

No se han identificado modelos comparables adicionales a partir de la información proporcionada. La única comparación directa es con el modelo base, del que este repositorio es una extensión residual: el shard no puede evaluarse de forma aislada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; el entrenamiento usa documentos públicos de empresas, lo que puede introducir sesgo de cobertura hacia emisores con más documentación disponible.
- Riesgo de alucinación: alto en tareas numéricas. La model card declara explícitamente que es un modelo experimental de competición y que puede producir previsiones inexactas.
- Limitaciones de contexto e idioma: no disponibles. No se declara longitud de contexto ni idiomas soportados.
- Restricciones de licencia: los pesos residuales no tienen licencia declarada. El base Qwen3.6-35B-A3B es Apache 2.0 y se incluye su licencia como BASE-LICENSE.txt, pero no está claro cómo afecta la ausencia de licencia a los tensores del shard para uso comercial.
- Dependencia del modelo base: el shard no funciona de forma autónoma; exige el checkpoint exacto de Qwen3.6-35B-A3B y la configuración de tarea. Sin ellos, la carga puede fallar.
- Repositorio sin tracción y sin metadatos: 0 descargas, 0 likes, pipeline no disponible, sin tags de idioma ni licencia, lo que complica la integración.
- Advertencia de uso: no debe emplearse como base para decisiones de inversión reales sin validación humana, dado el aviso del propio autor sobre inexactitudes.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/FloMiner/eps-76bbc88df5
- Modelo base Qwen3.6-35B-A3B (checkpoint concreto citado): https://huggingface.co/Qwen/Qwen3.6-35B-A3B/tree/995ad96eacd98c81ed38be0c5b274b04031597b0
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B/tree/995ad96eacd98c81ed38be0c5b274b04031597b0/BASE-LICENSE.txt
- Paper, blog o demo del shard: no disponible.
