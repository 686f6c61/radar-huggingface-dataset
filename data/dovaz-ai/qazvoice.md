# dovaz-ai/QazVoice

## Resumen

QazVoice es una familia de modelos de lenguaje pequenos (SLM) orientados a traduccion y procesamiento trilingue kazajo (kk), ruso (ru) e ingles (en), distribuida por Dovaz AI con el ID `dovaz-ai/QazVoice` en Hugging Face. El foco principal es la traduccion entre kazajo y ruso —el par de mayor volumen en el ambito legal, administrativo y gubernamental de Kazajistan— y el tratamiento de code-switching `KK-RU` de Almaty, donde los hablantes mezclan raices rusas con sufijos aglutinantes kazajos.

La familia se organiza en tres niveles: `QazVoice-4B-Pro` (2,25 GB en Q4_K_M, licencia comercial privada), `QazVoice-4B-Edge` (1,85 GB en Q3_K_M, para moviles de 6-8 GB de RAM) y `QazVoice-1.7B-Lite` (1,03 GB, peso comunitario abierto bajo CC-BY-NC-4.0). Su propuesta diferencial es la ejecucion 100% offline en smartphones de 4-8 GB de RAM y servidores air-gapped, con una latencia de turno de voz de extremo a extremo declarada por debajo de 265 ms.

El modelo se distribuye en formato GGUF para llama.cpp y declara soporte de tres idiomas con vocabulario ampliado (99.520 tokens en los 4B, 89.376 en el 1.7B) para absorber morfologia kazaja y code-switching. La ficha publica en `dovaz-ai/QazVoice` describe la suite completa, pero los pesos de las variantes 4B no son de descarga publica: solo el 1.7B-Lite esta disponible abiertamente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (SLM), no se detalla variante concreta |
| Parametros totales | 4B (Pro y Edge) / 1.7B (Lite) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M + Layer-1 Q8_0 (4B-Pro y 1.7B-Lite); Q3_K_M + Layer-1 Q8_0 (4B-Edge) |
| Idiomas soportados | kazajo (kk), ruso (ru), ingles (en); code-switching KK-RU |
| Licencia | dovaz-open-core-and-commercial (4B en tier privado/comercial); CC-BY-NC-4.0 para QazVoice-1.7B-Lite-GGUF |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

La model card describe una familia de SLM trilingues con arquitectura transformer y un vocabulario deliberadamente amplio para el dominio: 99.520 tokens en las variantes 4B y 89.376 en la 1.7B. Ese vocabulario esta pensado para cubrir la morfologia aglutinante del kazajo y las formas hibridas del habla de Almaty, donde aparecen compuestos verbo-ligeros con `ету`, `жасау` y `болу` junto a raices rusas. Las cuantizaciones emplean una estrategia mixta: `Q4_K_M` o `Q3_K_M` para el cuerpo del modelo y `Q8_0` para la capa 1, lo que sugiere que el autor prioriza preservar la calidad de las representaciones de entrada/salida a costa de un ligero aumento de huella.

No se proporcionan en la informacion disponible detalles sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF/DPO ni innovaciones como decodificacion especulativa o atencion lineal. El autor afirma explicitamente un `0.0%` de fuga de benchmarks (benchmark leakage) en las evaluaciones presentadas, es decir, que los conjuntos de test declarados (`almaty_mixed_ood_test`, `ISSAI KazParC` held-out y `FLORES-101 devtest`) no habrian sido vistos durante el entrenamiento. Esa afirmacion no viene acompanada de metodologia verificable en la model card.

## Capacidades

- Traduccion kazajo-ruso-ingles en seis direcciones, con resultados declarados en `ISSAI KazParC` y `FLORES-101`.
- Traduccion de code-switching `KK-RU` de Almaty hacia kazajo formal, ingles y ruso, y traduccion inversa hacia `Almaty KK-RU`.
- Ejecucion 100% offline en llama.cpp y en dispositivos moviles mediante `mmap`.
- Integracion en un pipeline de voz de extremo a extremo (latencia declarada de turno de voz inferior a 265 ms en 4B-Pro y 251,4 ms en 4B-Edge).
- Soporte de quantizacion mixta capa 1 en `Q8_0` para preservar calidad con baja huella de memoria.
- Capacidades multilingues limitadas a kk, ru y en; no se declaran otros idiomas.
- Tool calling / function calling: no disponible.
- Modo de razonamiento o "thinking mode": no disponible.
- Vision y audio nativo: no disponible (la etiqueta `qazvoice` y `translation` apunta a un uso orientado a traduccion, no multimodal).

## Casos de uso

- Traduccion legal y administrativa offline en kioscos eGov: el modelo `4B-Pro` esta pensado para despliegues air-gapped en entornos gubernamentales y juridicos, donde el kazajo formal y el ruso conviven en la documentacion y no se permite salida a Internet.
- Atencion al ciudadano en banca y fintech: la licencia comercial y el tier privado 4B permiten integrar la traduccion kk/ru/en en flujos de atencion al cliente con datos confidenciales que no pueden enviarse a APIs en la nube.
- Traduccion de voz a voz en smartphones de gama media: `4B-Edge` (1,85 GB, ~2,35 GB de RAM con mmap) y `1.7B-Lite` (1,03 GB, ~1,45 GB de RAM) caben en dispositivos de 4-8 GB para una app de traduccion sin conexion, como la referenciada `com.qazvoice.translate`.
- Normalizacion de habla mixta KK-RU a kazajo literario: transcripciones de audio de hablantes urbanos de Almaty pueden pasarse por el modelo para obtener kazajo formal antes de publicar, archivar o entrenar otros sistemas.
- Traduccion en entornos sin conectividad: operaciones de campo, mineria, transporte ferroviario o zonas rurales donde no hay cobertura y la traduccion kk-ru es necesaria para comunicacion operativa.
- Evaluacion de calidad de traduccion automatica: el modelo puede actuar como referencia local para comparar sistemas en pares de baja disponibilidad de datos, gracias a su rendimiento declarado frente a `issai/tilmash` y Google Translate en `RU -> KK` y en code-switching.
- Prototipado en Raspberry Pi 5 y CPUs: el tier `1.7B-Lite` esta explicitamente orientado a Raspberry Pi 5 y CPUs, util para pruebas de concepto sin GPU.

## Benchmarks y rendimiento

Los resultados declarados por el autor comparan la suite con `issai/tilmash` (Nazarbayev University) y Google Translate online. Se reproduce en `chrF2` con BLEU entre parentesis.

### Code-switching de Almaty (`almaty_mixed_ood_test`)

| Direccion | 4B-Pro | 4B-Edge | 1.7B-Lite | Google Translate online |
|---|---|---|---|---|
| KK-RU -> kazajo formal | 70,9 (44,6) | 69,6 (42,5) | 53,2 (20,5) | 49,9 (15,3) |
| KK-RU -> ingles | 79,2 (57,9) | 75,5 (51,0) | 68,4 (44,5) | 75,8 (49,6) |
| KK-RU -> ruso | 75,7 (43,4) | 74,1 (39,9) | 61,5 (29,7) | 74,8 (40,8) |
| EN -> Almaty KK-RU | 47,8 (15,9) | 47,6 (17,6) | 33,7 (3,9) | 40,4 (7,0) |
| RU -> Almaty KK-RU | 49,2 (14,2) | 48,8 (12,2) | 33,9 (4,3) | 41,8 (6,8) |

### ISSAI KazParC, split de test held-out

| Direccion | 4B-Pro | 4B-Edge | 1.7B-Lite | issai/tilmash | Google Translate online |
|---|---|---|---|---|---|
| RU -> KK | 65,0 (30,4) | 61,0 (18,7) | 43,0 (9,0) | 62,0 | 63,7 (33,7) |
| RU -> EN | 66,4 (47,3) | 66,2 (47,8) | 64,1 (37,1) | 70,0 | 75,7 (57,0) |
| EN -> RU | 63,2 (39,4) | 64,2 (41,3) | 56,8 (26,3) | 68,0 | 75,4 (50,7) |
| KK -> EN | 61,6 (36,5) | no disponible en la informacion disponible | no disponible | no disponible | no disponible |

El autor tambien declara superar a `issai/tilmash` en 4 de las 6 direcciones de `FLORES-101 devtest` (RU -> EN, EN -> RU, RU -> KK y KK -> RU), pero no incluye la tabla con los valores en la informacion disponible. No hay resultados de benchmarks generales tipo MMLU, HumanEval o GSM8K: el modelo se posiciona como traductor, no como modelo de proposito general.

## Requisitos de hardware

- Huella en disco de pesos: 2,25 GB (`4B-Pro`), 1,85 GB (`4B-Edge`) y 1,03 GB (`1.7B-Lite`).
- RAM con `mmap` en movil: ~2,85 GB (`4B-Pro`), ~2,35 GB (`4B-Edge`), ~1,45 GB (`1.7B-Lite`).
- GPU de referencia en las mediciones del autor: RTX 4060 Ti, con 75,2 tok/s y 263,9 ms de extremo a extremo para `4B-Pro`; 78,5 tok/s y 251,4 ms para `4B-Edge`; 170,4 tok/s y 167,2 ms para `1.7B-Lite`.
- Cabe en GPU de consumo: si, con los tres niveles en RTX 4060 Ti y tarjetas equivalentes de 8 GB; el `1.7B-Lite` cabe tambien en Raspberry Pi 5 y CPUs de gama media.
- Opciones de despliegue: llama.cpp como runtime declarado (formato GGUF). No se detalla compatibilidad con vLLM, Ollama o TGI, aunque al ser GGUF puede usarse con los runners que soportan ese formato.
- Latencia de turno de voz: inferior a 265 ms en extremo a extremo segun el autor, con el matiz de que no se especifican la duracion del audio ni el componente STT/TTS del pipeline.
- Throughput estimado: 75-78 tok/s en 4B con RTX 4060 Ti y 170 tok/s en 1.7B; no se han publicado cifras para A100, H100 ni para despliegue solo en CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento declarado (RU -> KK, KazParC) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| QazVoice-4B-Pro | 4B | no disponible | 65,0 chrF2 / 30,4 BLEU | dovaz-open-core-and-commercial | Privada, bajo licencia B2B |
| QazVoice-4B-Edge | 4B | no disponible | 61,0 chrF2 / 18,7 BLEU | dovaz-open-core-and-commercial | App y SDK B2B |
| QazVoice-1.7B-Lite | 1.7B | no disponible | 43,0 chrF2 / 9,0 BLEU | CC-BY-NC-4.0 | Publica en Hugging Face |
| issai/tilmash | no disponible | no disponible | 62,0 chrF2 | no disponible | Cloud, Nazarbayev University |
| Google Translate | no aplica (servicio) | no aplica | 63,7 chrF2 / 33,7 BLEU | propietaria | Online |

La comparacion relevante es de rendimiento en `RU -> KK` y en code-switching, no de parametros, porque `issai/tilmash` y Google Translate no publican su tamano. QazVoice-4B-Pro lidera en `RU -> KK` y en las cinco direcciones de code-switching de Almaty; Google Translate mantiene ventaja en `RU -> EN` y `EN -> RU` segun los propios datos del autor. No hay datos de contexto ni de arquitectura de los competidores en la informacion disponible.

## Limitaciones y advertencias

- Los pesos de `4B-Pro` y `4B-Edge` no son de descarga publica en este repositorio: el acceso requiere contactar con el proveedor (`support.dovazai@gmail.com`) y negociar una licencia comercial. Solo `QazVoice-1.7B-Lite-GGUF` esta abierto.
- La licencia `CC-BY-NC-4.0` del tier comunitario prohibe el uso comercial. Cualquier despliegue en produccion con animo de lucro requiere la licencia comercial del tier privado.
- La model card afirma `0.0%` de fuga de benchmarks, pero no documenta metodologia ni procedencia del entrenamiento, por lo que la afirmacion no es verificable de forma independiente.
- No se publica el contexto maximo ni la arquitectura exacta, datos criticos para evaluar el modelo en documentos largos o en produccion.
- El modelo esta orientado a traduccion kk/ru/en; no se declaran capacidades de razonamiento general, codigo, matematicas, tool calling ni agentes.
- El rendimiento cae drasticamente en el tier 1.7B en `RU -> KK` (43,0 chrF2 frente a 65,0 del 4B-Pro), lo que limita su uso en documentos legales o administrativos.
- En las direcciones generativas hacia `Almaty KK-RU`, todos los modelos tienen cifras bajas (chrF2 en torno a 48-49), incluso el 4B-Pro: la generacion de habla mixta sigue siendo el punto debil de la familia.
- Riesgo de alucinacion y sesgo: no se han publicado evaluaciones de sesgo para kazajo, ruso o ingles, ni estudios de fidelidad en traduccion de entidades nombradas; en entornos legales o financieros deberia aplicarse revision humana.
- Los resultados de latencia (`<265 ms`) se refieren a un pipeline de voz completo en hardware no especificado; no deben extrapolarse a moviles de 4 GB sin medir en el dispositivo final.
- Los enlaces de la model card incluyen emojis; la ficha los ha omitido, pero el contenido del tier 4B no es accesible sin acuerdo previo.

## Enlaces

- Repositorio principal: https://huggingface.co/dovaz-ai/QazVoice
- Tier comunitario 1.7B-Lite (CC-BY-NC-4.0): https://huggingface.co/dovaz-ai/QazVoice-1.7B-Lite-GGUF
- Contacto de licencias comerciales: support.dovazai@gmail.com
- App Android referenciada: com.qazvoice.translate (no se proporciona URL directa)
- Otros enlaces (papers, blogs, repos, demos): no disponible en la informacion proporcionada.
