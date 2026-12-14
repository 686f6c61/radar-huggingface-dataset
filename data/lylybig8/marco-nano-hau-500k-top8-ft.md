# lylybig8/Marco-Nano-hau-500k-top8-ft

## Resumen

Marco-Nano-hau-500k-top8-ft es un checkpoint de ajuste fino (fine-tuning) publicado por el usuario lylybig8 en Hugging Face. Se trata de un modelo de arquitectura Mixture-of-Experts (MoE) construido sobre el modelo base lylybig8/Marco-Nano-Base, del que hereda la configuración de tipo `qwen3_moe` según las etiquetas del repositorio. El sufijo "top8" sugiere una configuración de enrutamiento con 8 expertos activos, aunque el autor no documenta los detalles en la model card.

La relevancia de esta publicación es limitada y fundamentalmente de archivo: el repositorio se presenta como un volcado de ficheros auditados del directorio fuente del modelo, incluyendo pesos finales, checkpoints intermedios retenidos y estados de optimizador/entrenador. No se trata de un lanzamiento con documentación técnica, benchmarks ni guía de uso, sino de una preservación de artefactos de entrenamiento.

La model card no aporta información sobre tamaño de parámetros, longitud de contexto, datos de entrenamiento, licencia ni idiomas, más allá de la etiqueta genérica "multilingual". Cualquier evaluación de sus capacidades queda por tanto pendiente de inspección directa de los pesos y la configuración, algo que el propio autor no facilita en la documentación publicada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (tag `qwen3_moe`); detalles no disponibles |
| Parametros totales | no disponible (el recuento sin verificar no debe usarse para inferir tamaño) |
| Parametros activos | no disponible (la etiqueta "top8" sugiere 8 expertos activos, sin confirmar) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors sin cuantizar publicados) |
| Idiomas soportados | etiqueta "multilingual"; lista concreta no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (repo de 330,7 GB, incluye checkpoints y estados de entrenamiento) |

## Arquitectura y entrenamiento

La arquitectura es de tipo Mixture-of-Experts, según la etiqueta `qwen3_moe` del repositorio, lo que la emparenta con la familia Qwen3 MoE. El nombre "top8" apunta a una selección de 8 expertos por token en la capa de enrutamiento, pero el autor no publica la configuración del modelo (número total de expertos, dimensión oculta, número de capas ni cabezas de atención). El modelo deriva de lylybig8/Marco-Nano-Base mediante un proceso de ajuste fino cuyo dataset, número de tokens y metodología (SFT, RLHF, DPO) no se documentan.

El repositorio contiene, además de los pesos finales, checkpoints intermedios retenidos y estados de optimizador y entrenador. El autor advierte explícitamente que los directorios de checkpoint sin ficheros de pesos se conservan tal cual y no deben asumirse reanudables. También se conservan las model cards originales y los atributos Git en `original_metadata/`, y se indica que las configuraciones de adaptadores pueden retener rutas de servidor originales, por lo que debe cargarse explícitamente el repositorio Base público correspondiente al usar dichos adaptadores.

## Capacidades

- Generación de texto y modelado de lenguaje: capacidades esperables en un modelo de la familia Qwen3 MoE, aunque no verificadas ni documentadas por el autor.
- Multilingüismo: la única evidencia es la etiqueta "multilingual"; no se detalla la cobertura de idiomas.
- Razonamiento y código: no disponible en la documentación publicada.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades especiales (modo thinking, visión, audio): no disponible.

## Casos de uso

- Investigación sobre enrutamiento MoE: el repositorio incluye estados de entrenador y checkpoints intermedios, lo que permite estudiar la evolución del enrutamiento de expertos durante el ajuste fino, siempre que los checkpoints sean íntegros.
- Reproducción de experimentos de fine-tuning: los estados de optimizador conservados facilitan, en principio, analizar la dinámica de entrenamiento, aunque el autor advierte que no deben asumirse reanudables.
- Auditoría de artefactos de entrenamiento: el fichero UPLOAD_MANIFEST.json y el índice del repositorio histórico permiten trazar el origen de cada fichero, útil para trabajos de procedencia y reproducibilidad.
- Base para ajustes posteriores: al derivar de Marco-Nano-Base, puede servir como punto de partida para fine-tunes adicionales una vez verificada la integridad de los pesos y la licencia.
- Experimentación con despliegue MoE: para equipos que quieran probar infraestructuras de servicio (vLLM, SGLang) con arquitecturas `qwen3_moe`, previa conversión y validación de los pesos.
- Docencia y análisis de arquitecturas MoE: el tamaño del repositorio (330,7 GB) y la presencia de múltiples checkpoints lo hacen útil como material de estudio de la estructura interna de un entrenamiento MoE, no como modelo listo para producción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El tamaño del repositorio (330,7 GB) incluye pesos, checkpoints y estados de entrenamiento, por lo que no debe usarse para estimar el tamaño del modelo ni la VRAM necesaria.
- GPU recomendadas: no disponible; dependerá del número real de parámetros, que el autor no documenta.
- Compatibilidad con GPU de consumo: no determinable sin conocer el tamaño del modelo.
- Opciones de despliegue: no documentadas por el autor. La etiqueta `qwen3_moe` sugiere compatibilidad potencial con motores que soporten esa arquitectura (vLLM, SGLang), previa verificación de la configuración.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Marco-Nano-hau-500k-top8-ft | no disponible | no disponible | no disponible | Hugging Face (0 descargas) |
| Qwen3 MoE (referencia de arquitectura) | no disponible en la informacion proporcionada | no disponible | no disponible | no disponible |
| Marco-Nano-Base (modelo base) | no disponible | no disponible | no disponible | Hugging Face |

No se dispone de datos suficientes para una comparativa cuantitativa con alternativas de la misma categoría.

## Limitaciones y advertencias

- Documentación prácticamente inexistente: la model card no describe el modelo, solo el proceso de volcado de ficheros.
- Licencia no especificada: no puede utilizarse en producción ni en contextos comerciales sin aclarar previamente los términos legales.
- Tamaño real del modelo desconocido: el recuento de parámetros no está verificado y el tamaño del repositorio no es indicativo del tamaño de los pesos.
- Checkpoints posiblemente no reanudables: el autor advierte que los directorios sin ficheros de pesos se conservan tal cual.
- Rutas de servidor en configuraciones de adaptadores: pueden romper la carga automática; es necesario cargar explícitamente el repositorio Base.
- Sin benchmarks ni evaluación de sesgos: no hay evidencia de calidad, alucinación ni comportamiento multilingüe real.
- Cero descargas y cero likes: no hay señal de validación por parte de la comunidad.
- Fecha de creación futura (2026-12-14): metadato anómalo que conviene verificar antes de confiar en el repositorio.

## Enlaces

- Repositorio del modelo: https://huggingface.co/lylybig8/Marco-Nano-hau-500k-top8-ft
- Modelo base: https://huggingface.co/lylybig8/Marco-Nano-Base
- Índice del repositorio histórico: https://huggingface.co/lylybig8/Multilingual-MoE-historical-files
