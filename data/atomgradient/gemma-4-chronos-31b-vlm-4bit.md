# AtomGradient/Gemma-4-Chronos-31B-VLM-4bit

## Resumen

Gemma-4-Chronos-31B-VLM-4bit es un paquete de pesos en formato safetensors, cuantizado a 4 bits, publicado por el usuario AtomGradient. Se trata de una adaptación de google/gemma-4-31B-it (en su variante 4-bit de MLX) orientada a un marco de aprendizaje continuo denominado Chronos, en su versión v0.6.16. El modelo es multimodal (VLM): conserva íntegros los pesos de la torre de visión (`vision_tower.*`) y del proyector visual (`embed_vision.*`), e incorpora dos puentes de "role-manifold" firmados, uno para texto (`chronos_coupling.v9rk`) y otro para visión (`chronos_coupling_vision.v9rk`).

El problema que aborda es el de dotar a un VLM de capacidad de memoria persistente y aprendizaje continuo en dispositivo ("on-device" y "continual-learning" figuran entre sus etiquetas), mediante la API `ChronosBrain`, que permite almacenar recuerdos y formular preguntas sobre ellos. El repositorio ocupa 18,5 GB y se distribuye bajo licencia Apache-2.0, con atribución a los pesos originales de Google y a la cuantización de mlx-community.

La relevancia de esta ficha es limitada pero informativa: se trata de un paquete de comunidad con 0 descargas y 0 "likes" en el momento de la consulta, sin model card de benchmarks ni pipeline declarado, por lo que debe evaluarse con cautela antes de cualquier uso en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (VLM derivado de google/gemma-4-31B-it; detalles de la arquitectura base no figuran en la información proporcionada) |
| Parametros totales | no disponible (el nombre del repositorio indica 31B, pero el recuento de parámetros no está verificado) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit (cuantización MLX heredada de mlx-community/gemma-4-31b-it-4bit) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (repo de 18,5 GB) |

## Arquitectura y entrenamiento

La información disponible no describe la arquitectura interna del modelo base. Se sabe que es un modelo de visión y lenguaje (VLM) y que procede de google/gemma-4-31B-it, adaptado desde la cuantización 4-bit de MLX de mlx-community. El paquete conserva la torre de visión (`vision_tower.*`) y el proyector visual (`embed_vision.*`) completos, lo que confirma que las capacidades visuales del modelo original se mantienen en la versión cuantizada.

La innovación técnica declarada por el autor es la integración con Chronos v0.6.16 mediante dos puentes de "role-manifold" firmados: uno de texto con identificador `0x1c9 (VSP1)` y otro de visión con `flags=25`. No se proporcionan datos sobre el número de tokens de entrenamiento, la composición del dataset, ni si hubo fases de RLHF o DPO. Tampoco se detallan técnicas como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto y razonamiento conversacional, heredados del modelo base Gemma-4-31B-it.
- Comprensión de imágenes: el paquete retiene la torre de visión y el proyector visual, por lo que mantiene capacidades VLM.
- Memoria persistente y aprendizaje continuo mediante la API `ChronosBrain` (`remember`, `ask`), con un directorio de estado (`state_dir`) para la cognición del agente.
- Integración con dos puentes de "role-manifold" firmados (texto y visión) para el marco Chronos v0.6.16.
- Ejecución en dispositivo ("on-device") según las etiquetas del autor.
- Soporte de tool calling, agentes multi-paso, capacidades multilingües específicas y modo de razonamiento extendido: no disponible en la información proporcionada.

## Casos de uso

- Asistente con memoria persistente en dispositivo: usando `ChronosBrain.open` con un `state_dir` local, el modelo puede almacenar hechos (por ejemplo, "el puerto de lanzamiento de Project Helios se movió al 8443") y recuperarlos en preguntas posteriores, lo que resulta adecuado para agentes personales que deben recordar contexto entre sesiones.
- Análisis de documentos e imágenes con contexto acumulado: al conservar la torre de visión, el modelo puede procesar imágenes y mantener un historial de recuerdos sobre ellas, útil en flujos de revisión de capturas o documentación técnica.
- Prototipado de agentes de aprendizaje continuo: investigadores que quieran experimentar con el marco Chronos v0.6.16 pueden cargar este paquete como cerebro (`ChronosBrain`) y evaluar cómo evoluciona la memoria del agente con el uso.
- Asistencia técnica local con privacidad: al ejecutarse en dispositivo con pesos 4-bit, es adecuado para entornos donde los datos no deben salir de la máquina, como soporte interno sobre configuración de sistemas.
- Evaluación comparativa de cuantizaciones 4-bit: sirve como referencia para medir la pérdida de calidad de la cuantización MLX 4-bit frente al modelo original en tareas de visión y lenguaje.
- Base para experimentos de acoplamiento texto-visión: los dos puentes de "role-manifold" permiten estudiar cómo se comporta el modelo cuando se le aplican restricciones de rol en modalidades separadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma verificada. El repositorio ocupa 18,5 GB en disco, lo que da una cota inferior aproximada del espacio de pesos en memoria; no debe inferirse el tamaño del modelo a partir del recuento de parámetros sin verificar.
- GPU recomendadas: no disponible en la información proporcionada.
- Compatibilidad con GPU de consumo: no disponible; la cuantización es de tipo MLX, orientada al ecosistema Apple Silicon, aunque no se confirma en la model card.
- Opciones de despliegue: el autor indica `chronos-learn` y `chronos-infer` (paquetes de Python) y la descarga mediante `hf download`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Gemma-4-Chronos-31B-VLM-4bit | 31B (según nombre, no verificado) | no disponible | Apache-2.0 | 0 descargas, 0 likes | Adaptación Chronos con memoria continua |
| google/gemma-4-31B-it | no disponible | no disponible | no disponible | Modelo base referenciado | Origen del que deriva el paquete |
| mlx-community/gemma-4-31b-it-4bit | no disponible | no disponible | no disponible | Cuantización MLX referenciada | Fuente de la cuantización 4-bit |

No se dispone de datos de rendimiento ni de contexto para establecer una comparación cuantitativa con alternativas de la misma categoría.

## Limitaciones y advertencias

- Repositorio de comunidad con 0 descargas y 0 "likes": no hay evidencia de validación por parte de terceros.
- No se han publicado benchmarks; el rendimiento real del modelo y de la cuantización 4-bit es desconocido.
- El recuento de parámetros no está verificado; no debe asumirse el tamaño de 31B a partir del nombre del repositorio.
- La longitud de contexto y los idiomas soportados no están documentados.
- El uso depende de paquetes específicos (`chronos-learn`, `chronos-infer`) y de la versión Chronos v0.6.16; la compatibilidad con otras herramientas de inferencia no está garantizada.
- Riesgo de alucinación y sesgos: no disponible en la información proporcionada; deben evaluarse empíricamente antes de usar en producción.
- La licencia Apache-2.0 permite uso comercial, pero el paquete incluye archivos de atribución (`NOTICE.md`, `LICENSE-weights.txt`) que deben respetarse.
- Los puentes de "role-manifold" firmados son específicos del marco Chronos; su comportamiento fuera de ese entorno no está documentado.

## Enlaces

- Hugging Face: https://huggingface.co/AtomGradient/Gemma-4-Chronos-31B-VLM-4bit
- Modelo base referenciado: https://huggingface.co/google/gemma-4-31B-it
- Cuantización MLX referenciada: https://huggingface.co/mlx-community/gemma-4-31b-it-4bit
