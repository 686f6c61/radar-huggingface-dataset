# AjayInduri/Llama-AccessSentinel-8B

## Resumen

AccessSentinel-8B es un ajuste fino supervisado (QLoRA) del checkpoint Foundation-Sec-1.1-8B-Instruct de Cisco Foundation AI, orientado a revisiones de seguridad de autorización en aplicaciones empresariales. El modelo se presenta como una herramienta para detectar fallos de control de acceso a nivel de objeto y de función (BOLA y BFLA en la terminología OWASP), privilegios excesivos, riesgos de acceso entre inquilinos y conflictos de políticas, devolviendo hallazgos estructurados en JSON con evidencia y pasos de remediación.

El autor, AjayInduri, lo publica como un checkpoint de 8.030.326.784 parámetros en precisión bfloat16 y safetensors repartidos en cuatro shards, con un tamaño de repositorio de 16,1 GB. Hereda la arquitectura Llama 3.1 8B y la ventana de contexto del modelo base, si bien la model card no explicita el valor numérico de esa ventana.

Es relevante porque aplica un modelo de seguridad ya especializado (Foundation-Sec de Cisco) a un dominio concreto y muy demandado en entornos enterprise: la revisión de lógica de autorización, un área donde los analizadores estáticos tradicionales tienen dificultades. No obstante, el propio autor lo describe como un modelo "planificado", sin descargas ni validación pública en el momento de la consulta, y su salida es estrictamente advisory.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Llama 3.1 8B (transformer decoder-only) |
| Parametros totales | 8.030.326.784 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | heredada del modelo base; valor numérico no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en bfloat16; no se listan GGUF ni otras variantes) |
| Idiomas soportados | en (inglés) |
| Licencia | Llama 3.1 Community License (license_name: llama3.1); cambios de Cisco sobre el base bajo Apache 2.0 |
| Formato de pesos | safetensors (4 shards), bfloat16 |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only con la arquitectura Llama 3.1 de 8B parámetros, partiendo de Foundation-Sec-1.1-8B-Instruct, el checkpoint de seguridad de Cisco Foundation AI construido sobre Llama 3.1. Sobre ese checkpoint se aplica un ajuste fino supervisado con QLoRA utilizando el dataset AccessSentinel-Instruct, según describe la model card. No se especifican el número de tokens de entrenamiento, la composición exacta del dataset, ni si hubo etapas de RLHF o DPO posteriores al SFT.

La innovación principal no es arquitectónica sino de dominio: el modelo se entrena para producir hallazgos estructurados en JSON con evidencia y remediación en lugar de texto libre, lo que facilita su integración en pipelines de revisión automatizada. La model card no documenta técnicas adicionales como decodificación especulativa, atención lineal o modos de razonamiento explícitos.

## Capacidades

- Análisis de autorización a nivel de objeto (BOLA): identificación de endpoints o recursos accesibles sin comprobación de propiedad.
- Análisis de autorización a nivel de función (BFLA): detección de funciones o rutas expuestas a roles sin permiso.
- Detección de privilegios excesivos y de violaciones de separación de deberes (separation of duties).
- Identificación de riesgos de acceso entre inquilinos en arquitecturas multi-tenant.
- Detección de conflictos entre políticas de autorización.
- Salida estructurada en JSON con hallazgos, evidencia y pasos de remediación.
- Generación de texto y conversación multirretorno (pipeline text-generation, tags conversational).
- Soporte de tool calling: no disponible en la información proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: limitadas al inglés.
- Capacidades de visión o audio: no disponibles.
- Modo thinking explícito: no disponible.

## Casos de uso

- Revisión de código de autorización en pull requests: el modelo puede analizar fragmentos de controladores y middleware para señalar comprobaciones de propiedad ausentes antes de fusionar cambios, dado su entrenamiento específico en patrones BOLA/BFLA.
- Auditoría de APIs REST y GraphQL: se le pueden pasar especificaciones OpenAPI o esquemas y obtener un JSON de hallazgos con los endpoints que no validan el tenant o el propietario del recurso.
- Revisión de políticas de IAM: análisis de definiciones de roles y políticas (por ejemplo, JSON de políticas cloud) para detectar privilegios excesivos y violaciones de separación de deberes.
- Evaluación de riesgos multi-tenant: revisión de consultas y filtros de base de datos para identificar accesos que no restringen por identificador de inquilino.
- Triaje en programas de bug bounty: clasificación y priorización de informes de autorización, generando evidencia estructurada para el equipo de seguridad.
- Formación y concienciación: generación de ejemplos comentados de fallos de autorización para materiales de formación de desarrolladores.
- Integración en pipelines CI/CD de seguridad: al devolver JSON, puede encadenarse con herramientas de SAST/DAST para enriquecer hallazgos, siempre con revisión humana antes de aplicar cambios.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 16 GB solo para pesos, más overhead de activaciones y caché KV; en la práctica, 20-24 GB como mínimo para contexto moderado.
- VRAM estimada en cuantización de 8 bits: alrededor de 8-9 GB; en 4 bits, alrededor de 5-6 GB (estimaciones a partir del tamaño de parámetros, no confirmadas por el autor).
- GPU recomendadas: A100 40/80 GB, H100 para despliegues de alta concurrencia; L40S o A10G para servicio moderado.
- GPU de consumo: cabe en RTX 4090 (24 GB) en bfloat16 con contexto limitado, y en RTX 3090/4080 en cuantización de 8 o 4 bits.
- Opciones de despliegue: transformers (soporte nativo según la model card), text-generation-inference (tag endpoints_compatible), y previsiblemente vLLM, llama.cpp u Ollama tras conversión a GGUF, aunque el autor no publica artefactos de cuantización.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Especialización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AccessSentinel-8B | 8B | heredado del base (no disponible) | Autorización y control de acceso | Llama 3.1 Community | Repo HF, 0 descargas |
| Foundation-Sec-1.1-8B-Instruct | 8B | no disponible | Seguridad general (Cisco) | Llama 3.1 + Apache 2.0 | Público en HF |
| Llama 3.1 8B Instruct | 8B | 128K | Propósito general | Llama 3.1 Community | Ampliamente disponible |
| WhiteRabbitNeo / modelos de seguridad similares | 7-13B | variable | Seguridad ofensiva/defensiva | variable | Públicos en HF |

La comparación con Foundation-Sec es la más directa: AccessSentinel añade especialización en autorización mediante SFT, pero carece de la validación y el soporte de un proveedor establecido. Frente a Llama 3.1 8B Instruct, ofrece dominio específico a costa de generalidad y de un único idioma.

## Limitaciones y advertencias

- Modelo en estado "planificado" según su propia model card: sin descargas ni likes, sin evidencia pública de evaluación.
- No se han publicado benchmarks; no hay datos que respalden la calidad de sus hallazgos frente a alternativas.
- Salida advisory: no debe usarse como mecanismo de enforcement de acceso ni aplicarse automáticamente sus remediaciones.
- Riesgo de alucinación en la identificación de vulnerabilidades: puede reportar hallazgos inexistentes o pasar por alto fallos reales.
- Solo inglés: no soporta castellano ni otros idiomas.
- Licencia Llama 3.1 Community: restricciones de uso comercial y obligación de cumplir la Acceptable Use Policy de Meta; los cambios de Cisco sobre el base están bajo Apache 2.0, pero la combinación requiere revisión legal.
- Recomendación del autor de desplegar con salvaguardas adicionales (por ejemplo, LlamaGuard) y supervisión humana.
- Uso previsto limitado a sistemas sobre los que se tenga autorización explícita.
- Sin datos sobre sesgos, robustez frente a prompt injection o comportamiento en contextos largos.

## Enlaces

- Hugging Face: https://huggingface.co/AjayInduri/Llama-AccessSentinel-8B
- Modelo base: https://huggingface.co/fdtn-ai/Foundation-Sec-1.1-8B-Instruct
- Licencia Llama 3.1: https://github.com/meta-llama/llama-models/blob/main/models/llama3_1/LICENSE
- Política de uso aceptable de Llama 3.1: https://llama.meta.com/llama3_1/use-policy
