# imonetizeitbd/cyber-criminal-4b-gguf

## Resumen

Cyber-Criminal 4B GGUF es un ajuste fino del modelo Qwen3-4B de Alibaba, publicado por el desarrollador Monir Hasan (marca Monir iMonetizeIt) bajo una licencia personalizada con aprobación manual. Según la model card, el modelo está optimizado para tres tareas concretas: análisis de ciberseguridad, procesamiento de texto de documentos y llamadas a herramientas con salida JSON estructurada. Se distribuye exclusivamente en formato GGUF con cuantización Q4_K_M, lo que lo orienta a despliegues locales con Ollama y llama.cpp más que a inferencia en servidor con pesos completa.

El modelo hereda la arquitectura Qwen3-4B, con 4.022.468.096 parámetros declarados en los metadatos del Hub y un tamaño de repositorio de 2,5 GB. Los idiomas cubiertos son inglés y bengalí (`en`, `bn`), coherente con el origen del autor. La relevancia actual es limitada pero identificable: ofrece una alternativa empaquetada para flujos de automatización documental y análisis de seguridad en entornos sin GPU de gama alta, dentro del ecosistema Ollama.

Conviene señalar desde el inicio que la ficha se construye casi por completo con los metadatos del Hub y la model card, que es breve y no documenta el proceso de entrenamiento. No hay benchmarks publicados, no hay datos del dataset de ajuste y el acceso exige rellenar un formulario con datos de identidad y justificación de uso. El nombre comercial no debe interpretarse como descripción funcional del modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivado de Qwen3-4B (detalles del ajuste no disponibles) |
| Parametros totales | 4.022.468.096 (4,02B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (GGUF) |
| Idiomas soportados | ingles (en), bengali (bn) |
| Licencia | monir-imonetizeit-custom-license (licencia `other`, acceso por aprobacion manual) |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-4B, un transformer decoder-only de 4.022.468.096 parámetros. Los metadatos del Hub lo etiquetan como cuantización (`base_model:quantized:Qwen/Qwen3-4B`), y el autor indica en la model card que se trata de un ajuste fino personalizado con cuantización GGUF Q4_K_M. No se detalla si el ajuste se realizó sobre pesos completos antes de cuantizar ni qué técnica se aplicó (SFT, LoRA, DPO, RLHF).

Los datos de entrenamiento no están disponibles: no consta número de tokens, composición del dataset, ni si hubo fases de alineamiento con retroalimentación humana. Tampoco se documentan innovaciones técnicas propias. Las únicas capacidades declaradas por el autor son el análisis de ciberseguridad, el procesamiento de texto de documentos y el tool calling con JSON estructurado; no hay evidencia publicada que respalde esos objetivos con evaluaciones.

La model card sí llegó a mencionar la existencia de etiquetas think en el contexto de Qwen3, pero no se confirma si el ajuste las conserva ni cómo se comportan en el modelo resultante.

## Capacidades

- Generación de texto conversacional en inglés y bengalí.
- Procesamiento de texto de documentos según declaración del autor (no se especifica si admite entrada multimodal; el pipeline figura como no disponible).
- Llamadas a herramientas y function calling con salida JSON estructurada.
- Análisis orientado a ciberseguridad, según la model card.
- Integración prevista con Ollama y llama.cpp por el formato GGUF.
- Compatibilidad con endpoints según los tags del Hub (`endpoints_compatible`).
- No consta soporte de visión, audio, ni modo de razonamiento extendido verificado.

## Casos de uso

- Clasificación y resumen de informes de seguridad: el modelo puede extraer entidades y resumir textos técnicos si el ajuste así lo permite, pero al no existir benchmarks de ciberseguridad publicados, debe validarse con un conjunto propio antes de llevarlo a producción.
- Automatización documental en inglés y bengalí: extracción de campos estructurados y normalización de textos en los dos idiomas declarados, útil en back-office de organizaciones que operan en Bengalí.
- Asistente de consultas locales con Ollama: despliegue en estación de trabajo para consultas privadas donde no se quiere enviar documentos a una API externa; el GGUF Q4_K_M de ~2,5 GB cabe en CPU con RAM moderada.
- Validación sintáctica de JSON para pipelines de extracción: el autor declara salida JSON para tool calling, por lo que puede usarse como generador de llamadas estructuradas en un orquestador, siempre con parseo defensivo.
- Base para prototipos de agentes en entornos de investigación: al limitarse a dos idiomas y 4B parámetros, es adecuado para pruebas de concepto de flujos multi-herramienta en un objeto sin coste de API, previa aprobación de acceso.
- Generación de borradores de documentación técnica en inglés para revisiones internas, integrándolo mediante llama.cpp o la librería `ollama` con llamadas HTTP locales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

Ni la model card ni los metadatos del Hub incluyen cifras de MMLU, HumanEval, GSM8K, MT-Bench ni evaluaciones de ciberseguridad o tool calling. Cualquier comparación numérica con Qwen3-4B u otros modelos de 4B sería inventada y no debe realizarse.

## Requisitos de hardware

- VRAM estimada para inferencia con Q4_K_M: aproximadamente 2,5-3,5 GB, dado el tamaño físico del repositorio (2,5 GB) más overhead de contexto y KV cache.
- GPU consumer compatibles: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4090; cualquier GPU con 4-6 GB de VRAM libre puede cargar la cuantización Q4_K_M.
- También ejecutable en CPU con llama.cpp u Ollama usando RAM del sistema (recomendada RAM total ≥ 8 GB).
- No se recomienda ni se justifica el uso de A100/H100: a 4B parámetros y cuantización Q4 la ganancia sería marginal frente al coste.
- Opciones de despliegue: Ollama, llama.cpp, y servidores compatibles con GGUF. vLLM y TGI soportan GGUF de forma limitada y no están verificados para este repositorio.
- Latencia y throughput: no disponibles (no hay mediciones publicadas).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Cyber-Criminal 4B GGUF | 4,02B | no disponible | monir-imonetizeit-custom-license (aprobación manual) | Ajuste GGUF Q4_K_M de Qwen3-4B, solo en y bn |
| Qwen/Qwen3-4B | ~4B | no disponible en esta ficha | Apache 2.0 (según el modelo base) | Modelo original, acceso abierto y documentado |
| Llama 3.2 3B | ~3B | 128k según la familia | Llama Community License | Alternativa de tamaño similar, amplio soporte de herramientas |
| Phi-4-mini / familia Phi | 3,8B (según variante) | variable | MIT o licencia de investigación | Opciones de 3-4B con buen soporte de tool calling |

La comparativa se limita a disponibilidad, tamaño y licencia, porque no hay benchmarks publicados de Cyber-Criminal 4B. En ese plano, la licencia personalizada con aprobación manual es el principal diferencial desfavorable frente a los modelos open weights listados.

## Limitaciones y advertencias

- Licencia personalizada con aprobación manual: el autor exige nombre completo, organización, web o portafolio y justificación de uso, y aprueba cada solicitud a mano. No está claro si se concede uso comercial ni en qué condiciones.
- El nombre comercial ("Cyber-Criminal") no describe la funcionalidad, y puede generar confusión sobre el propósito del modelo.
- Sin benchmarks ni ficha técnica de entrenamiento: no se puede verificar el rendimiento en ciberseguridad, tool calling ni procesamiento documental.
- Contexto no documentado: si el ajuste modifica el comportamiento respecto a Qwen3-4B, no hay indicación de la ventana efectiva que se puede usar con seguridad.
- Solo dos idiomas (inglés y bengalí): no se debe asumir calidad en castellano ni en otros idiomas.
- Riesgo de alucinación y de JSON mal formado en tool calling, no mitigado con documentación de validaciones ni de dataset de ajuste.
- Ciberseguridad como dominio sensible: usar sobre datos de clientes puede tener implicaciones regulatorias; conviene revisar con el equipo legal antes de cualquier despliegue.
- El repo tiene 0 descargas y 0 likes en el momento de redactar la ficha, y la model card es muy breve: madurez operativa baja.

## Enlaces

- Hugging Face: https://huggingface.co/imonetizeitbd/cyber-criminal-4b-gguf
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
- Perfil del autor en Hugging Face: https://huggingface.co/imonetizeitbd
- Web del autor: https://monirimonetizeit.com
