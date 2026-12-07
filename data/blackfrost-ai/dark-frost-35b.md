# Blackfrost-AI/Dark-Frost-35B

## Resumen

Dark-Frost-35B es un modelo de lenguaje multimodal de tipo image-text-to-text desarrollado por Blackfrost-AI, construido como un fine-tuning (denominado "ple-tuned" por el autor) sobre el modelo base Qwen/Qwen4-35B-A3B. Está orientado a tareas de ciberseguridad, investigación de fuentes abiertas (OSINT), inteligencia de amenazas, red team y razonamiento de alta profundidad, según los tags publicados en su repositorio de Hugging Face. El modelo se distribuye con licencia Apache 2.0 y pesos en formato safetensors, aunque el acceso está restringido y requiere aceptar condiciones en la plataforma.

A pesar de la nomenclatura "35B" del identificador, el recuento real de parámetros almacenados en los ficheros safetensors asciende a 56.823.261.843 parámetros (unos 56,8 mil millones). Se trata de una arquitectura MoE (Mixture of Experts) heredada del modelo base Qwen4, con etiqueta de contexto extendido de hasta 1 millón de tokens según los tags, y capacidades declaradas de razonamiento en modo "xhigh" y entrada de imagen junto con texto.

La relevancia de este modelo radica en su especialización vertical: no es un modelo generalista, sino un ajuste fino enfocado a dominios de seguridad ofensiva y defensiva, con soporte declarado para inglés y con un pipeline multimodal. No obstante, la ausencia de descargas y de documentación técnica detallada en la información disponible limita seriamente su evaluación objetiva.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts) basada en Qwen4 (tag `qwen4_moe`); transformer multimodal image-text-to-text |
| Parametros totales | 56.823.261.843 (~56,8 B, dato real de safetensors) |
| Parametros activos | no disponible (el modelo base se denomina A3B, lo que sugiere ~3 B activos, pero no se confirma en la informacion proporcionada) |
| Longitud de contexto | 1.000.000 tokens (tag `1m-context`; no verificado en model card) |
| Tipos de cuantizacion | bf16 en los pesos publicados; no se detallan otras cuantizaciones |
| Idiomas soportados | inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura de mezcla de expertos (MoE) derivada de Qwen4, con pipeline multimodal de entrada imagen-texto a texto. El tag `qwen4_moe` y el nombre del modelo base (Qwen/Qwen4-35B-A3B) apuntan a un diseño con un subconjunto de parámetros activos por token, aunque la información disponible no detalla el número exacto de expertos, el ratio de activación ni la configuración de la capa de atención. Los tags indican soporte de contexto de 1 millón de tokens y un modo de razonamiento etiquetado como "xhigh", lo que sugiere una variante de esfuerzo de razonamiento extendido, aunque no se documenta el mecanismo concreto.

En cuanto al entrenamiento, la información disponible no especifica el volumen de tokens, la composición del dataset, ni si se aplicaron fases de RLHF, DPO o ajuste supervisado. El autor describe el proceso como "ple-tuned", término no estándar que no se aclara en la documentación. No se confirma ninguna innovación técnica adicional (decodificación especulativa, atención lineal, etc.) más allá de lo heredado del modelo base.

## Capacidades

- Generación de texto y razonamiento avanzado, con un modo de razonamiento declarado de alta intensidad ("xhigh").
- Procesamiento multimodal de entrada: imagen y texto (pipeline image-text-to-text).
- Especialización en ciberseguridad: análisis de amenazas, inteligencia de amenazas y tareas de red team.
- Investigación de fuentes abiertas (OSINT) e investigación de tipo investigativo.
- Capacidades de razonamiento multi-paso orientadas a agentes, según los tags del repositorio.
- Soporte declarado únicamente de inglés.
- No se confirma soporte de tool calling ni function calling en la información disponible.
- No se confirma soporte de audio ni otras modalidades distintas de imagen y texto.

## Casos de uso

- Análisis de inteligencia de amenazas: el modelo puede procesar informes y capturas (imágenes) junto con texto para extraer indicadores de compromiso y resumir campañas, aprovechando su especialización declarada en threat intelligence.
- Investigación OSINT: permite correlacionar información de fuentes abiertas en inglés y razonar sobre ella en varios pasos, adecuado para equipos de investigación que necesitan síntesis de datos dispersos.
- Soporte a red team: puede asistir en la redacción de hipótesis de ataque, revisión de configuraciones y generación de documentación técnica ofensiva dentro de entornos controlados y autorizados.
- Análisis de documentos técnicos largos: con un contexto declarado de 1 millón de tokens, resulta apto para procesar manuales, informes o repositorios extensos en una sola pasada.
- Asistencia a analistas SOC: puede resumir alertas y correlacionar eventos descritos en texto e imágenes de paneles, siempre con supervisión humana dada la propensión a alucinaciones.
- Investigación académica en seguridad: útil como base para experimentos de razonamiento especializado, aunque la falta de benchmarks publicados obliga a una validación propia antes de cualquier uso.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con ~56,8 B de parámetros en bf16, se requieren aproximadamente 114 GB solo para los pesos, más overhead de activaciones y caché KV; en cuantización de 8 bits bajaría a ~57 GB y en 4 bits a ~29 GB, aunque no se ofrecen cuantizaciones oficiales.
- GPU recomendadas: para bf16 se necesitan múltiples A100 80 GB o H100 80 GB; una sola GPU de 80 GB no basta para los pesos completos en precisión nativa.
- En GPU de consumo: no cabe en tarjetas de 24 GB (RTX 4090) en bf16; requeriría cuantización agresiva no publicada, por lo que no se recomienda.
- Opciones de despliegue: al ser un modelo de transformers con safetensors, es compatible con vLLM y TGI en teoría, pero no se documenta compatibilidad verificada con llama.cpp, Ollama ni otras herramientas.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Acceso | Especializacion |
|---|---|---|---|---|---|
| Dark-Frost-35B | ~56,8 B (MoE) | 1 M (declarado) | Apache 2.0 | Restringido (gated) | Ciberseguridad, OSINT, red team |
| Qwen/Qwen4-35B-A3B (base) | ~35 B (MoE, A3B) | no disponible | no disponible | no disponible | Generalista multimodal |
| Alternativas de seguridad especializadas | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información suficiente para comparar con modelos de terceros de la misma categoría; la única referencia fiable es el modelo base Qwen4, del que hereda arquitectura y capacidades generales.

## Limitaciones y advertencias

- Acceso restringido: requiere aceptar condiciones en Hugging Face, lo que puede limitar su uso en pipelines automatizados y en entornos corporativos.
- Cero descargas y cero likes en el momento de la consulta: no hay evidencia de validación por parte de la comunidad.
- Ausencia total de benchmarks publicados: no hay forma objetiva de verificar las capacidades declaradas.
- Documentación técnica muy escasa: no se detallan datos de entrenamiento, composición del dataset ni proceso de alineación, lo que impide evaluar sesgos.
- Riesgo de alucinación elevado en un modelo especializado en seguridad sin validación externa; cualquier salida debe verificarse por un analista humano.
- Soporte únicamente de inglés: no apto para producción en castellano u otros idiomas.
- La especialización en red team y OSINT conlleva riesgos de uso dual; se recomienda restringir su despliegue a entornos autorizados y con supervisión.
- Aunque la licencia es Apache 2.0, el acceso gated puede imponer condiciones adicionales de uso que conviene revisar antes de un despliegue comercial.
- El término "ple-tuned" no está definido y no permite reproducir ni auditar el proceso de ajuste.

## Enlaces

- Hugging Face: https://huggingface.co/Blackfrost-AI/Dark-Frost-35B
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B (referenciado en los tags; no verificado)
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la informacion proporcionada.
