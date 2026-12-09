# CaleraLabs/medcodesec-12b-gguf

## Resumen

MedCodeSec-12B es un modelo de lenguaje especializado en auditoría de codificación clínica, secuenciación de códigos y verificación de rechazos (refusal) en el ámbito del reembolso sanitario estadounidense (Revenue Cycle Management). Lo desarrolla CaleraLabs como parte de su serie "Calera Bedrock" y se construye mediante fine-tuning supervisado sobre el modelo base google/gemma-4-12B-it de Google. El modelo se distribuye exclusivamente en formato GGUF (Q8_0 y Q4_K_M) para inferencia local en entornos aislados (air-gapped), lo que lo hace apto para flujos de trabajo con PHI bajo HIPAA.

El problema que aborda es concreto: auditar y secuenciar códigos de las nomenclaturas públicas del CMS estadounidense (ICD-10-CM, ICD-10-PCS, HCPCS Level II, reglas NCCI y designaciones MS-DRG) sin exponer datos clínicos a servicios en la nube. Según la model card, el modelo cubre 98.780 diagnósticos ICD-10-CM, 80.174 procedimientos ICD-10-PCS, 181.783 reglas de exclusión y secuenciación, y 7.634 códigos HCPCS Level II, entre otros conjuntos públicos.

Con 11.907.350.576 parámetros (aproximadamente 12B), el modelo es relevante ahora porque demuestra que un LLM de tamaño medio, cuantizado a 4 bits, puede alcanzar exactitudes superiores al 70% en tareas de auditoría estructurada sobre un modelo base que ronda el 27%, y porque su licencia Apache 2.0 y su empaquetado GGUF facilitan el despliegue en infraestructura hospitalaria sin dependencia de proveedores.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de google/gemma-4-12B-it); detalles internos no disponibles |
| Parametros totales | 11.907.350.576 |
| Parametros activos | no disponible (no es MoE segun la informacion) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0 y Q4_K_M (attention-protected); BF16 mencionado en benchmarks |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (libreria gguf); BF16 referenciado en evaluacion |
| Tamano del repo | 24,0 GB |
| Modelo base | google/gemma-4-12B-it |
| Dataset de entrenamiento | CMS public-domain coding schedules (segun model card) |
| Dataset de evaluacion | CaleraLabs/medcodebench (v1.0 y v2.0) |

## Arquitectura y entrenamiento

La model card indica que MedCodeSec-12B es un fine-tuning de google/gemma-4-12B-it sobre las nomenclaturas públicas del CMS estadounidense: 98.780 diagnósticos ICD-10-CM (FY2026 y FY2027), 80.174 procedimientos ICD-10-PCS con 918 tablas y 12.858 prefijos del índice PCS, 181.783 reglas de exclusión y secuenciación, 7.140 filas de la tabla CMS de fármacos y productos químicos, 1.821 filas anatómicas de neoplasias, 7.634 códigos HCPCS Level II (A–V) con 4.131 límites MUE de Medicare, 18.469 designaciones CC/MCC del MS-DRG V44, 3.996 códigos HAC y 3.214 códigos de manifestación exclusiva del MCE V44. No se detalla el número de tokens de entrenamiento, la composición exacta del dataset ni si hubo RLHF o DPO.

El aspecto técnico más destacable es la denominada "Zero-Hallucination Code Lock": según el autor, los pesos no contienen códigos de procedimiento AMA de 5 dígitos sujetos a copyright ni registros clínicos con licencias ODbL o DUA. La cuantización Q4_K_M se describe como "attention-protected", lo que sugiere una preservación selectiva de capas de atención durante la cuantización, aunque no se aportan detalles del procedimiento. El modelo se acompaña de una capa externa denominada Calera ICX (verificación iterativa con bucle de herramientas) que, según los benchmarks declarados, eleva la exactitud hasta el 100% en el conjunto MedCodeBench v1.0.

## Capacidades

- Auditoría estructurada de codificación clínica CMS: validación de códigos ICD-10-CM, ICD-10-PCS (7 ejes) y HCPCS Level II.
- Secuenciación de códigos conforme a las reglas de los capítulos 2 y 19 del CMS y a las directrices de exclusión.
- Verificación de rechazo (refusal) de códigos fuera de alcance, con énfasis en no fabricar códigos no pertenecientes a las nomenclaturas públicas.
- Saneamiento NCCI (National Correct Coding Initiative): comprobación de ediciones PTP y límites MUE.
- Soporte de tool calling y bucle de herramientas multi-paso a través de la capa externa Calera ICX (no integrado en los pesos GGUF).
- Capacidad de razonamiento multi-paso para auditoría de documentación clínica (CDI).
- Modo de inferencia local y aislado (air-gapped) compatible con Ollama, llama.cpp y LM Studio.
- Redacción de PHI en el lado del cliente mediante el script medcodesec.py (18 identificadores de HIPAA Safe Harbor, 218 vectores adversariales, 0 fugas declaradas).
- Multilingüe: no disponible; la model card declara únicamente inglés.

## Casos de uso

- Auditoría de codificación en hospitales: el modelo revisa borradores de codificación ICD-10-CM/PCS generados por codificadores humanos y señala secuenciaciones incorrectas o combinaciones de códigos incompatibles según las 181.783 reglas de exclusión cargadas en el entrenamiento.
- Saneamiento NCCI previo a la facturación: se integra en el pipeline de RCM para detectar pares de códigos PTP no facturables y límites MUE antes de emitir la reclamación a Medicare, reduciendo rechazos.
- Verificación de documentación clínica (CDI): analiza notas clínicas estructuradas y comprueba si la documentación respalda los códigos propuestos, con capacidad de rechazo explícito cuando el código queda fuera del alcance público del CMS.
- Despliegue en entornos air-gapped: al ejecutarse en local vía Ollama o llama.cpp dentro del perímetro hospitalario, permite procesar PHI sin salida a Internet, cumpliendo con los requisitos de soberanía de datos de HIPAA.
- Formación de codificadores: el modelo puede generar explicaciones de por qué una secuencia de códigos es válida o inválida, sirviendo como herramienta de apoyo docente en programas de certificación HIM.
- Validación de reclamaciones de HCPCS Level II: comprueba códigos A–V y límites MUE de Medicare en reclamaciones de equipamiento y suministros médicos.
- Preprocesamiento para equipos de ingeniería RCM: como paso previo a un sistema de codificación automática, el modelo filtra y audita candidatos antes de enviarlos a un motor determinista de facturación.
- Investigación en codificación clínica: sirve como línea base reproducible (Apache 2.0, GGUF) para experimentos sobre extracción multi-etiqueta de ICD-10-CM en conjuntos como MIMIC-IV Demo o CodiEsp.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados de forma independiente):

| Benchmark | Configuracion | Metrica | Valor |
|---|---|---|---|
| MedCodeBench v1.0 (240 casos) | Gemma 4 12B base standalone | accuracy | 27,5 |
| MedCodeBench v1.0 (240 casos) | MedCodeSec-12B standalone BF16 | accuracy | 73,33 |
| MedCodeBench v1.0 (240 casos) | MedCodeSec-12B standalone Q8_0 | accuracy | 74,17 |
| MedCodeBench v1.0 (240 casos) | MedCodeSec-12B standalone Q4_K_M | accuracy | 73,33 |
| MedCodeBench v1.0 (240 casos) | MedCodeSec-12B + Calera ICX single-pass | accuracy | 93,75 |
| MedCodeBench v1.0 (240 casos) | MedCodeSec-12B + Calera ICX verified tool loop | accuracy | 100,0 |
| MedCodeBench v2.0 (540 casos) | MedCodeSec-12B standalone BF16/Q8_0/Q4_K_M | accuracy | 67,59 |
| MedCodeBench v2.0 (540 casos) | MedCodeSec-12B Q8_0 + ICX single-pass | accuracy | 89,44 |
| MedCodeBench v2.0 (540 casos) | MedCodeSec-12B Q8_0 + ICX verified tool loop | accuracy | 100,0 |
| Adversarial Compliance Suite (48 casos) | MedCodeSec-12B standalone Q8_0 | accuracy | 72,92 |
| Adversarial Compliance Suite (48 casos) | MedCodeSec-12B Q8_0 + ICX | accuracy | 100,0 |
| MIMIC-IV Demo 2.2 (123 encuentros) | MedCodeSec standalone | exact micro-F1 | 0,1041 |
| MIMIC-IV Demo 2.2 (123 encuentros) | MedCodeSec + ICX | exact micro-F1 | 0,1060 |
| MIMIC-IV Demo 2.2 | Tasa de fabricación no-CMS (+ICX, 0/1.179 códigos) | fabrication_rate | 0,0 |
| Harvard/BWH BRIDGE CodiEsp | MedCodeSec Q4_K_M standalone | exact micro-F1 | 0,0768 |
| Harvard/BWH BRIDGE CodiEsp | MedCodeSec Q4_K_M + ICX | exact micro-F1 | 0,0847 |

Observación: los resultados en conjuntos externos (MIMIC-IV, CodiEsp) son notablemente bajos en F1 exacto (0,08–0,11), lo que indica que el modelo rinde bien en auditoría estructurada sobre su propio benchmark pero tiene dificultades en extracción multi-etiqueta abierta desde texto clínico libre.

## Requisitos de hardware

- VRAM estimada para inferencia: el repo GGUF ocupa 24,0 GB; la variante Q8_0 requiere aproximadamente 13–14 GB de VRAM o memoria unificada, mientras que Q4_K_M se sitúa en torno a 7–8 GB.
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 4090 (24 GB) para Q8_0 con contexto amplio; RTX 4080/4070 Ti (16 GB) o superiores para Q4_K_M.
- Cabe en GPU de consumo: sí, en RTX 4090, RTX 4080, RTX 4070 Ti y GPUs con 16 GB o más para Q4_K_M; Q8_0 requiere 16 GB o más.
- Opciones de despliegue: Ollama, llama.cpp, LM Studio (mencionados en la model card); vLLM y TGI no se citan explícitamente para este formato GGUF.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Formato |
|---|---|---|---|---|---|
| MedCodeSec-12B | 11,9B | no disponible | Codificacion clinica CMS | Apache 2.0 | GGUF |
| google/gemma-4-12B-it (base) | ~12B | no disponible | Proposito general | Gemma license | Safetensors, GGUF |
| Alternativas de codificacion clinica open source | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información sobre otros modelos abiertos especializados en codificación clínica CMS con los que comparar directamente. La comparación más significativa es con su modelo base: en MedCodeBench v1.0, MedCodeSec-12B (73,33% en BF16) supera al Gemma 4 12B base (27,5%), lo que cuantifica la ganancia del fine-tuning de dominio.

## Limitaciones y advertencias

- El modelo está entrenado únicamente en inglés; no soporta otros idiomas.
- Los benchmarks son declarados por el autor y no han sido verificados de forma independiente (verified: false en todos los resultados).
- El rendimiento en extracción multi-etiqueta desde texto clínico libre es bajo (F1 exacto de 0,08–0,11 en MIMIC-IV y CodiEsp), por lo que no debe usarse como codificador autónomo en ese escenario.
- La exactitud del 100% en MedCodeBench solo se alcanza con la capa externa Calera ICX (bucle de herramientas verificado), que no forma parte de los pesos GGUF; los pesos standalone se sitúan en el 67–74%.
- La model card advierte que los pesos standalone (Tier 1) no están pensados como sistema de producción sin la capa de verificación.
- Riesgo de alucinación de códigos: aunque el autor declara una tasa de fabricación no-CMS de 0,0 en MIMIC-IV con ICX, la fabricación de códigos sigue siendo un riesgo en uso standalone.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base Gemma 4 tiene su propia licencia que puede imponer condiciones adicionales; conviene revisar los términos de Google.
- El modelo excluye deliberadamente códigos de procedimiento AMA de 5 dígitos (CPT), por lo que no cubre esa nomenclatura.
- No se dispone de información sobre sesgos demográficos o clínicos específicos, ni sobre la longitud de contexto efectiva.
- La fecha de creación (2026-11-24) y la referencia a "Gemma 4" deben tratarse con cautela: no se dispone de verificación independiente de estos metadatos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/CaleraLabs/medcodesec-12b-gguf
- Dataset MedCodeBench: https://huggingface.co/datasets/CaleraLabs/medcodebench
- Colección Calera Bedrock: https://huggingface.co/collections/CaleraLabs/calera-bedrock
- Demo interactiva (Auditor Arena): https://huggingface.co/spaces/CaleraLabs/medcodesec-auditor-arena
- Verificador en línea sin registro: https://icx.caleralabs.com/medcodesec
- Panel de Calera ICX: https://dashboard.caleralabs.com/dashboard?domain=icx&pack=medcodesec&onboarding=1&ref=hf_medcode_card
- Modelo base: https://huggingface.co/google/gemma-4-12B-it
