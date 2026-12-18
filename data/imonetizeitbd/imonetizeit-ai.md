# imonetizeitbd/iMonetizeIt-AI

## Resumen

iMonetizeIt-AI es un adaptador LoRA (PEFT) publicado por el usuario imonetizeitbd, construido sobre el modelo base `imonetizeitbd/ai-manager`, que a su vez deriva de Gemma-3-4B-IT. Su propósito declarado es actuar como gestor de afiliación para operaciones de marketing de afiliación: analisis de calidad de trafico, deteccion de fraude, cumplimiento normativo y respuestas en ingles, bengali y "Banglish" (mezcla romanizada de bengali e ingles).

El modelo se distribuye como pesos de adaptador en formato safetensors bajo la libreria peft, con tags que indican entrenamiento mediante TRL. El repositorio ocupa 8,6 GB, un tamano considerable para un adaptador LoRA, lo que sugiere que puede incluir artefactos adicionales o pesos del modelo base empaquetados junto al adaptador; el recuento de parametros no esta verificado y no debe inferirse de ese tamano.

Es relevante ahora porque cubre un nicho muy concreto (marketing de afiliacion y compliance antifraude) con soporte bilingue ingles-bengali, un caso poco frecuente en el ecosistema open source. No obstante, la ausencia de licencia explicita, benchmarks y documentacion tecnica detallada limita seriamente su evaluacion y su uso en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre Gemma-3-4B-IT (transformer decoder-only, segun modelo base) |
| Parametros totales | No disponible (recuento sin verificar) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada del modelo base Gemma-3-4B-IT: 128K tokens, segun documentacion publica de Gemma 3) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (en), bengali (bn) y "Banglish" |
| Licencia | No disponible (el autor indica "All rights reserved" y remite a la licencia del modelo base) |
| Formato de pesos | Safetensors (adaptador PEFT/LoRA) |
| Libreria | PEFT |
| Tamano del repositorio | 8,6 GB |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA entrenado con TRL sobre `imonetizeitbd/ai-manager`, derivado de Gemma-3-4B-IT. Gemma 3 es una familia de transformers decoder-only de Google con atencion por ventanas deslizantes y contexto largo; el adaptador anade matrices de bajo rango a capas seleccionadas del modelo base para especializarlo en tareas de afiliacion.

No se proporciona informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, el rango de LoRA, las capas adaptadas ni si se aplicaron tecnicas como DPO o RLHF. Tampoco se documentan innovaciones tecnicas especificas del adaptador. Los tags (`lora`, `peft`, `trl`, `affiliate-marketing`, `fraud-detection`, `compliance`) son la unica indicacion del dominio de entrenamiento.

## Capacidades

- Generacion de texto en ingles y bengali, con soporte declarado de "Banglish" (bengali romanizado).
- Analisis de calidad de trafico y deteccion de fraude en el contexto de marketing de afiliacion.
- Evaluacion de cumplimiento (compliance) para operaciones de afiliacion.
- Respuestas orientadas a gestion de afiliados y operaciones comerciales.
- Hereda las capacidades generales del modelo base Gemma-3-4B-IT (razonamiento, codigo, matematicas), aunque no se documenta el grado de retencion tras el ajuste.
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Modo "thinking", vision o audio: no disponible.

## Casos de uso

- Revision de solicitudes de afiliados: el modelo puede analizar descripciones de trafico y senales de riesgo para clasificar solicitudes como aptas o sospechosas, aprovechando su especializacion en deteccion de fraude.
- Screening de fraude en trafico: analisis de patrones textuales (referrers, descripciones de campanas) para flagrar indicios de fraude antes de aprobar pagos.
- Atencion a afiliados en bengali e ingles: gestion de consultas de afiliados en Bangladesh y mercados angloparlantes, con respuestas en Banglish cuando el usuario lo requiera.
- Generacion de material de cumplimiento: redaccion de avisos, politicas y respuestas a auditorias en el dominio de afiliacion, partiendo de plantillas proporcionadas por el operador.
- Asistente interno para gestores de afiliacion: apoyo en la redaccion de correos, resumenes de campanas y respuestas a incidencias, integrado en un flujo interno.
- Clasificacion y etiquetado de tickets: categorizacion de incidencias de afiliados por tipo (fraude, pago, compliance) para enrutarlas al equipo adecuado.
- Soporte multilingue de primer nivel: respuestas iniciales en bengali para usuarios locales, con escalado a humano cuando el caso lo requiera.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma verificada. Como referencia orientativa del modelo base Gemma-3-4B-IT (no confirmada para este adaptador): aproximadamente 8-9 GB en FP16/BF16 y 2,5-3,5 GB en cuantizacion de 4 bits.
- GPU recomendadas: no disponible. Por el tamano del modelo base, cabria esperar ejecucion en GPUs consumer de gama media-alta (RTX 3060 12 GB, RTX 4070, RTX 4090) con cuantizacion, y en A100/H100 para despliegue en servidor; estos datos no estan confirmados por el autor.
- Cabe en GPU consumer: probablemente si, con cuantizacion, segun el modelo base; no confirmado.
- Opciones de despliegue: el adaptador es PEFT sobre Gemma-3-4B-IT; seria desplegable con vLLM, TGI o llama.cpp tras fusionar el adaptador con el modelo base y convertir a GGUF, pero no se documenta ningun procedimiento.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No se dispone de benchmarks ni de documentacion tecnica suficiente para comparar este adaptador con alternativas. Como referencia de categoria (modelos base de ~4B parametros con soporte multilingue), se listan alternativas conocidas, aunque la comparacion de rendimiento no es posible:

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| iMonetizeIt-AI (LoRA sobre Gemma-3-4B-IT) | No disponible (base ~4B) | No disponible (base 128K) | No disponible | Adaptador de nicho, sin benchmarks |
| Gemma-3-4B-IT | ~4B | 128K | Gemma Terms of Use | Modelo base generalista de Google |
| Qwen2.5-3B-Instruct | ~3B | 32K | Apache 2.0 (segun version) | Multilingue, con benchmarks publicos |
| Llama-3.2-3B-Instruct | ~3B | 128K | Llama 3.2 Community License | Multilingue, con benchmarks publicos |

La comparacion de rendimiento con estos modelos no esta disponible.

## Limitaciones y advertencias

- Licencia no disponible: el autor declara "All rights reserved" y remite a la licencia del modelo base (Gemma Terms of Use), lo que impide confirmar si el uso comercial del adaptador esta permitido.
- Ausencia total de benchmarks: no hay evidencia publicada de calidad, precision en deteccion de fraude ni retencion de capacidades generales tras el ajuste LoRA.
- Riesgo de alucinacion: al ser un modelo de ~4B especializado en un dominio sensible (fraude y compliance), las respuestas deben validarse con reglas deterministas y supervision humana antes de tomar decisiones.
- Sesgos conocidos: no documentados; el entrenamiento en un nicho comercial concreto puede introducir sesgos hacia los criterios del operador.
- Cobertura linguistica limitada a ingles y bengali; el soporte de "Banglish" no esta cuantificado.
- El repositorio de 8,6 GB para un adaptador LoRA es inusualmente grande; conviene verificar que artefactos contiene antes de descargarlo o desplegarlo.
- Sin pipeline declarado ni documentacion de despliegue: la integracion en produccion requiere trabajo adicional de fusion del adaptador con el modelo base.
- El modelo esta orientado a un caso de uso comercial concreto; no se recomienda su uso como asistente general sin evaluacion previa.

## Enlaces

- Hugging Face: https://huggingface.co/imonetizeitbd/iMonetizeIt-AI
- Modelo base referenciado en la model card: `imonetizeitbd/ai-manager` (no se proporciona URL directa)
- Web personal del autor: https://monirimonetizeit.com/
- Web de la empresa: https://imonetizeit.com/
