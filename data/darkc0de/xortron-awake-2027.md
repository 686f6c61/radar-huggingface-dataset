# darkc0de/XORTRON-AWAKE-2027

## Resumen
XORTRON-AWAKE-2027 es un modelo multimodal de tipo imagen-texto-a-texto publicado por el usuario darkc0de en Hugging Face el 1 de enero de 2027. Se trata de un ajuste fino (finetune) de darkc0de/Muse-Glimmer-1.5-30B-uncensored, etiquetado con la arquitectura muse_glimmer y con 29.776.626.688 parametros (aproximadamente 30B) en pesos completos. El repositorio ocupa 59,6 GB y esta pensado para tareas de generacion de texto y conversacion en ingles.

El modelo forma parte del proyecto "XORTRON Criminal Computing", una iniciativa de investigacion declarada por el autor centrada en seguridad y alineacion de IA, orientada a estudiar el potencial de sistemas avanzados para facilitar actividades delictivas y conductas de alto riesgo. Por ese motivo, la model card impone un acuerdo de acceso restringido con certificacion de elegibilidad (profesionales legales, investigadores de seguridad y alineacion, fuerzas de seguridad, periodistas, etc.) y prohibe el uso para facilitar actividad delictiva real.

Es relevante ahora porque representa un caso atipico de modelo abierto de 30B con capacidades multimodales, modo de razonamiento configurable (reasoning_effort) y acceso restringido por licencia de investigacion, lo que plantea preguntas sobre la distribucion de pesos de modelos "uncensored" y sobre las salvaguardas aplicadas en modelos de doble uso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | muse_glimmer (transformer multimodal, detalle interno no disponible) |
| Parametros totales | 29.776.626.688 (aproximadamente 30B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (compatible con Unsloth) |
| Idiomas soportados | ingles (en) |
| Licencia | no disponible (acceso sujeto a acuerdo de uso restringido del autor) |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento
El modelo se basa en la arquitectura muse_glimmer, orientada a tareas image-text-to-text (entrada combinada de imagen y texto, salida de texto), con 29,78B parametros y pesos en safetensors. Es un finetune del modelo darkc0de/Muse-Glimmer-1.5-30B-uncensored, por lo que hereda su base arquitectonica y capacidad multimodal. La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron fases de RLHF, DPO o similar en el ajuste.

La model card si documenta parametros de muestreo recomendados (temperature=1.0, top_p=0.95, top_k=64) y un parametro de razonamiento configurable con valor por defecto "medium" (reasoning_effort). Tambien aparece la etiqueta unsloth, lo que sugiere que el ajuste se realizo o se empaqueto con herramientas de Unsloth, aunque no se especifica el metodo (LoRA, QLoRA u otro) ni el volumen de datos usados en el finetune.

## Capacidades
- Generacion de texto conversacional en ingles, con muestreo configurable.
- Procesamiento multimodal de entrada imagen-texto-a-texto (pipeline image-text-to-text).
- Modo de razonamiento configurable mediante reasoning_effort (valor por defecto "medium").
- Compatible con text-generation-inference y con el stack de transformers.
- Compatible con endpoints del Hub (tag endpoints_compatible).
- Compatibilidad indicada con Unsloth para ajuste o cuantizacion.
- No se documentan capacidades especificas de tool calling, agentes, codigo, matematicas ni audio en la informacion disponible.

## Casos de uso
- Investigacion en seguridad y alineacion de IA: el modelo esta disenado por el autor para estudiar como sistemas avanzados pueden facilitar conductas de alto riesgo, bajo un acuerdo de acceso restringido.
- Red teaming y evaluacion de modelos "uncensored": permite a equipos de seguridad comparar el comportamiento de un finetune sin censura frente a su modelo base Muse-Glimmer.
- Analisis de politicas de doble uso: investigadores legales o de politicas pueden examinar como un modelo de 30B multimodal se comporta en escenarios de riesgo, amparados por la certificacion de elegibilidad de la model card.
- Evaluacion de sistemas multimodales en entornos controlados: el pipeline image-text-to-text permite probar respuestas sobre imagenes en laboratorios aislados con supervisión.
- Docencia universitaria sobre riesgos de IA: uso demostrativo en cursos de seguridad de IA con fines academicos, conforme a los fines autorizados del acuerdo.
- Estudio de distribucion de pesos de modelos abiertos: analisis tecnico de un modelo de casi 60 GB de pesos para entender costes de publicacion y replicacion.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- El repositorio completo en safetensors ocupa 59,6 GB, lo que sugiere pesos en precision 16 bits (FP16/BF16) para los aproximadamente 29,8B parametros.
- Para inferencia FP16 se estima una necesidad de VRAM de al menos 60 GB solo para pesos, mas memoria para KV cache y activaciones; cifra exacta no disponible.
- En cuantizacion de 8 bits se estima alrededor de 30 GB; en 4 bits alrededor de 16-18 GB (estimaciones, no documentadas por el autor).
- GPU recomendadas para FP16: A100 80GB, H100 80GB, H200 o configuraciones multi-GPU. No se documentan pruebas en GPU consumer.
- En cuantizacion 4 bits podria caber en una RTX 4090 (24 GB) con margen limitado; no verificado por el autor.
- Opciones de despliegue indicadas: transformers y text-generation-inference; la etiqueta Unsloth sugiere soporte de cuantizacion y ajuste. No se indica compatibilidad explicita con llama.cpp, Ollama o vLLM.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| XORTRON-AWAKE-2027 | aprox. 29,78B | no disponible | no disponible (acceso restringido) | Hugging Face, uso restringido |
| Muse-Glimmer-1.5-30B-uncensored (modelo base) | aprox. 30B | no disponible | no disponible | Hugging Face |
| Otros modelos muse_glimmer | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento comparativo entre XORTRON-AWAKE-2027 y sus alternativas.

## Limitaciones y advertencias
- Modelo experimental de investigacion: la model card advierte que puede generar informacion inexacta, incompleta, engañosa, ofensiva, peligrosa o ilegal.
- Sesgos conocidos: no documentados en la informacion disponible; por su naturaleza "uncensored" es previsible una menor aplicacion de filtros de seguridad.
- Riesgo de alucinacion: presente, como en cualquier modelo de lenguaje; la model card recomienda validar las salidas.
- Idioma: soporta unicamente ingles (en).
- Restricciones de licencia: el acceso esta sujeto a un acuerdo de uso restringido; se exige certificacion de elegibilidad (profesionales legales, investigadores de seguridad, gobierno, periodistas, etc.) y se prohibe el uso para facilitar actividad delictiva real. La licencia no esta especificada de forma estandar.
- Caveats para produccion: no se recomienda uso en produccion abierta; el modelo no debe tratarse como fuente de asesoramiento legal ni operativo autorizado.
- No se dispone de datos de contexto maximo, cuantizacion soportada oficialmente ni benchmarks, lo que dificulta su evaluacion tecnica objetiva.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/darkc0de/XORTRON-AWAKE-2027
- Perfil del autor: https://huggingface.co/darkc0de
- Demo/chat en Hugging Face Spaces: https://darkc0de-chat.hf.space/
- Repositorio del Space: https://huggingface.co/spaces/darkc0de/chat/tree/main
- Sitio del proyecto: https://xortron.ai
- Trend Micro Research, Malicious Uses and Abuses of Artificial Intelligence: https://documents.trendmicro.com/assets/white_papers/wp-malicious-uses-and-abuses-of-artificial-intelligence.pdf
- TRM Labs, The Rise of AI-Enabled Crime: https://www.trmlabs.com/resources/blog/the-rise-of-ai-enabled-crime-exploring-the-evolution-risks-and-responses-to-ai-powered-criminal-enterprises
- American Military University, AI-Enabled Crime: https://www.amu.apus.edu/area-of-study/criminal-justice/resources/ai-enabled-crime/
- United States Congress, Hearing Record (119th Congress): https://www.congress.gov/119/chrg/CHRG-119hhrg61182/CHRG-119hhrg61182.pdf
- KELA AI Cybercrime Report Q4 2026: https://www.kelacyber.com/resources/research/ai-cybercrime-report-q4-2026/
- CrowdStrike 2026 Global Threat Report: https://go.crowdstrike.com/2026-global-threat-report.html
