# koelony/Qwen3-ASR-1.7B-Cantonese-HK-GGUF

## Resumen

Qwen3-ASR-1.7B-Cantonese-HK-GGUF es una cuantizacion en formato GGUF del modelo de reconocimiento automatico del habla koelony/Qwen3-ASR-1.7B-Cantonese-HK, un ajuste fino de Qwen3-ASR-1.7B orientado especificamente a cantonés coloquial de Hong Kong (yue-HK) con alternancia de codigo con ingles. Lo publica el desarrollador independiente koelony y resuelve un problema concreto: el modelo base de Qwen tiende a producir caracteres en chino simplificado o vocabulario cantonés de influencia continental, mientras que este ajuste genera caracteres tradicionales de Hong Kong y vocabulario coloquial autentico, manteniendo las palabras en ingles sin traducir.

El modelo tiene 1.720.574.976 parametros (1,7B) y se distribuye en cinco ficheros GGUF con cuantizaciones Q4_K_M, Q6_K, Q6_K_H, Q8_0 y un proyector multimodal mmproj-Q8_0 necesario para el codificador de audio. Esta pensado para ejecutarse en llama.cpp (llama-server) y en Munia, lo que permite desplegarlo en hardware modesto sin GPU de datacenter.

Su relevancia actual radica en la version v2.1, que incorpora sesgo de vocabulario contextual (hotwords) mediante prompt, con una tasa de correccion del 50% en entidades de Hong Kong y sin copia espuria de distractores, ademas de mejoras en cinco de los seis conjuntos de prueba estandar de cantonés. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal para ASR (Qwen3-ASR) con codificador de audio y decodificador de lenguaje |
| Parametros totales | 1.720.574.976 (1,7B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 4096 tokens (valor usado en el ejemplo de llama-server; no se especifica maximo arquitectonico) |
| Tipos de cuantizacion | Q4_K_M, Q6_K, Q6_K_H, Q8_0, mmproj-Q8_0 (codificador de audio) |
| Idiomas soportados | yue (cantonés), zh (chino), en (ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (pesos originales BF16 en safetensors en el repo base) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino supervisado del Qwen3-ASR-1.7B original, que combina un codificador de audio con un decodificador de lenguaje de tipo transformer. El entrenamiento se ha orientado a cantonés coloquial de Hong Kong y a la alternancia de codigo cantonés-ingles, con el objetivo de corregir los sesgos del modelo base hacia chino simplificado y vocabulario continental. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO.

La innovacion tecnica destacable de la version v2.1 es el sesgo de vocabulario contextual (context/hotword vocabulary biasing) alineado con el parametro prompt de la API OpenAI /v1/audio/transcriptions, que permite inyectar glossaries de dominio para mejorar el reconocimiento de entidades. La publicacion incluye ademas una cuantizacion protegida Q6_K_H que mantiene token_embd y attn_v en Q8_0 y la salida en F16, eliminando la mayoria de los bucles de repeticion inducidos por cuantizacion agresiva con un coste de unos 90 MiB adicionales.

## Capacidades

- Reconocimiento automatico del habla en cantonés de Hong Kong (yue-HK) con salida nativa en caracteres tradicionales.
- Alternancia de codigo cantonés-ingles: mantiene las palabras en ingles en ingles en lugar de transliterarlas.
- Vocabulario coloquial autentico de Hong Kong (係, 喺, 嘅, 咗, 㗎, entre otros).
- Sesgo de vocabulario contextual y hotwords mediante prompt para mejorar el reconocimiento de entidades y terminos de dominio.
- Soporte de API compatible con OpenAI /v1/audio/transcriptions en llama-server.
- Capacidad multilingue limitada a yue, zh y en.
- No se documentan en la informacion disponible capacidades de tool calling, agentes, vision, audio generativo ni modo thinking.

## Casos de uso

- Subtitulado de contenido audiovisual en cantonés de Hong Kong: el modelo transcribe audio coloquial con caracteres tradicionales y vocabulario local, adecuado para series, podcasts y videos de creadores hongkoneses.
- Transcripcion de reuniones con alternancia de codigo: en entornos empresariales de Hong Kong donde se mezcla cantonés e ingles, el modelo mantiene los terminos tecnicos en ingles sin transliterar, reduciendo la necesidad de post-edicion.
- Sesgo de vocabulario para dominios especializados: mediante el parametro prompt se pueden inyectar glossaries de nombres de entidades, productos o jerga sectorial, con una tasa de correccion del 50% y sin copia espuria de distractores segun la model card.
- Despliegue en hardware de consumo: las cuantizaciones Q4_K_M (1,1 GB) y Q6_K_H (1,5 GB) permiten ejecutar el modelo en portatiles y equipos sin GPU dedicada a traves de llama.cpp.
- Transcripcion de actas legislativas y documentos oficiales: el modelo se ha evaluado en el conjunto LegCo (Consejo Legislativo de Hong Kong) con un CER del 7,16%, lo que lo hace util para transcripcion de sesiones parlamentarias.
- Investigacion en ASR de variedades del chino: sirve como referencia para estudiar el comportamiento de modelos Qwen3-ASR ajustados a dialectos, con puntos de comparacion frente a whisper-large-v3 en seis conjuntos de prueba.
- Integracion en pipelines de accesibilidad: transcripcion en tiempo real de conversaciones para personas con discapacidad auditiva en contextos de Hong Kong, gracias al soporte de llama-server con API compatible con OpenAI.

## Benchmarks y rendimiento

Tasa de error de caracteres (CER), decodificacion greedy, BF16 con transformers:

| Conjunto de prueba | Qwen3-ASR-1.7B original | v1 | v2 | v2.1 (esta version) | whisper-large-v3 |
|---|---:|---:|---:|---:|---:|
| FLEURS (yue_hant_hk) | 4,20% | 4,00% | 3,95% | 3,89% | 20,97% |
| Common Voice yue | 5,46% | 3,80% | 3,86% | 3,94% | 36,44% |
| Common Voice 23 zh-HK | 7,65% | 5,18% | 5,09% | 5,02% | 41,76% |
| MDCC | 4,25% | 2,53% | 2,49% | 2,47% | 34,52% |
| LegCo (Consejo Legislativo de HK) | 7,22% | 7,17% | 7,16% | 7,16% | 32,15% |
| MCE (alternancia cantonés-ingles) | 11,74% | 5,61% | 5,62% | 5,52% | 24,00% |

Rendimiento de cuantizaciones GGUF en llama-server (Vulkan):

| Modelo / cuantizacion | T1 Pooled (1.292) L1_PURE_NEUTRAL | Delta vs v2.1 Q6_K | Delta vs v2.1 BF16 | gold_core_400 | T3 (200) oratype_v2 | t3_real (118) oratype_v2 |
|---|---:|---:|---:|---:|---:|---:|
| v2.1 PyTorch BF16 (referencia) | 12,33% | -0,65 pt | ref | 11,64% | 1,00% | 5,08% |
| v2.1 GGUF Q6_K (legacy) | 12,98% | ref | +0,65 pt | 12,69% | 0,00% | 4,24% |
| v2.1 GGUF Q6_K_H (recomendado) | 12,52% | -0,46 pt | +0,19 pt | 11,64% | 0,50% | 4,24% |

Sesgo de hotwords en entidades de Hong Kong (entity_probe_v1, 220 enunciados, 271 menciones, 20 distractores por enunciado): tasa de correccion del 50,00% (recall del 89,67% al 94,83%), tasa de rotura del 0,00% y 0,00% (0/4.400) de copia espuria de distractores.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,1 GB con Q4_K_M, 1,4 GB con Q6_K, 1,5 GB con Q6_K_H y 1,8 GB con Q8_0, mas unos 356 MB del proyector mmproj-Q8_0.
- GPU recomendadas: cualquier GPU con al menos 2-3 GB de VRAM libre, incluidas GTX 1650, RTX 3060, RTX 4090, A100 o H100; el modelo es tan pequeno que no requiere GPU de datacenter.
- Cabe en GPU de consumo: si, en practicamente todas las GPU consumer modernas, e incluso en CPU mediante llama.cpp.
- Opciones de despliegue: llama.cpp (llama-server) con soporte de API compatible con OpenAI, y Munia. No se documentan en la informacion disponible integraciones con vLLM, TGI u Ollama.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | CER medio en pruebas de cantonés | Licencia | Formato |
|---|---|---|---|---|---|
| Qwen3-ASR-1.7B-Cantonese-HK-GGUF (v2.1) | 1,7B | 4096 tokens | 3,89% - 7,16% (mejor en 5 de 6) | Apache 2.0 | GGUF |
| Qwen3-ASR-1.7B original | 1,7B | no disponible | 4,20% - 11,74% | no disponible | safetensors |
| whisper-large-v3 | no disponible | no disponible | 20,97% - 41,76% | no disponible | no disponible |

Frente al Qwen3-ASR-1.7B original, el ajuste mejora el CER en FLEURS, Common Voice, Common Voice 23, MDCC y MCE, con una mejora especialmente marcada en alternancia de codigo (11,74% a 5,52%). Frente a whisper-large-v3, la diferencia es de un orden de magnitud en todos los conjuntos evaluados. No se dispone de datos de otros modelos ASR especificos de cantonés en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo esta especializado en cantonés de Hong Kong; su rendimiento en mandarin u otras variedades del chino no esta documentado y podria degradarse.
- Riesgo de bucles de repeticion con cuantizaciones agresivas: la model card documenta que Q6_K estandar provoca ocasionalmente repeticiones en habla real (12,98% MER frente a 12,33% en BF16); se recomienda Q6_K_H o Q8_0.
- El sesgo de hotwords tiene una tasa de correccion del 50%, no del 100%; no garantiza el reconocimiento de todas las entidades inyectadas.
- El contexto de 4096 tokens limita la duracion de audio procesable por peticion; no se especifica el maximo exacto en la informacion disponible.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen3-ASR tiene su propia licencia que conviene verificar antes de produccion.
- No se documentan sesgos especificos ni evaluaciones de robustez frente a ruido, acentos no hongkoneses o audio de baja calidad.
- El autor es un desarrollador independiente; no hay garantias de mantenimiento a largo plazo ni de soporte empresarial.
- El repo pesa 19,4 GB en total por incluir todas las cuantizaciones y revisiones historicas; conviene descargar solo el fichero necesario.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/koelony/Qwen3-ASR-1.7B-Cantonese-HK-GGUF
- Modelo base BF16: https://huggingface.co/koelony/Qwen3-ASR-1.7B-Cantonese-HK
- Demo en vivo: https://demo.koelony.com
- Pagina del proyecto: https://koelony.com/asr/
- Repositorio GitHub: https://github.com/koelony/qwen3-asr-cantonese-hk
- Revision v2: https://huggingface.co/koelony/Qwen3-ASR-1.7B-Cantonese-HK-GGUF/tree/b1c3dc91
- Revision v1: https://huggingface.co/koelony/Qwen3-ASR-1.7B-Cantonese-HK-GGUF/tree/1afe540def044173f7412dc72584f803b92bfa96
