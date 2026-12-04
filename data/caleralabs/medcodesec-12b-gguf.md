# CaleraLabs/medcodesec-12b-gguf

## Resumen

MedCodeSec-12B es un modelo de lenguaje especializado en auditoría de codificación clínica, secuenciación de códigos y denegación de peticiones fuera de alcance, desarrollado por CaleraLabs dentro de su serie Calera Bedrock. Se construye como un ajuste fino (fine-tuning) del modelo instructivo google/gemma-4-12B-it de Google, entrenado exclusivamente sobre calendarios de codificación de dominio público del gobierno de Estados Unidos (CMS), y se distribuye cuantizado en formato GGUF para inferencia local completamente aislada de la red (air-gapped).

El modelo aborda un problema muy concreto del sector sanitario estadounidense: la auditoría y validación de códigos ICD-10-CM, ICD-10-PCS, HCPCS de nivel II y reglas NCCI en flujos de trabajo de gestión de información de salud (HIM), integridad de documentación clínica (CDI) y gestión del ciclo de ingresos (RCM). Su propuesta diferencial es ejecutarse íntegramente en local, sin exponer información de salud protegida (PHI) a servicios en la nube, y con una barrera de licencias limpia al no incorporar códigos de procedimiento de la AMA ni registros clínicos sujetos a acuerdos de uso de datos.

Con aproximadamente 11.900 millones de parámetros, el modelo se ofrece en cuantizaciones Q8_0 y Q4_K_M con protección de atención, y está pensado para combinarse con la herramienta Calera ICX, que eleva los resultados de precisión de forma notable respecto al uso de los pesos en solitario.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de google/gemma-4-12B-it) |
| Parametros totales | 11.907.350.576 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0 y Q4_K_M (atención protegida); BF16 mencionado en los benchmarks |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (también BF16 en la evaluación) |

## Arquitectura y entrenamiento

El modelo parte de la arquitectura de google/gemma-4-12B-it, un transformer decoder-only de aproximadamente 11.900 millones de parámetros. CaleraLabs aplica un ajuste fino de dominio sobre los pesos instructivos del modelo base, orientado a tareas estructuradas de auditoría de codificación clínica. La información disponible no detalla el número de tokens de entrenamiento ni la composición exacta del dataset más allá de indicar que se emplearon exclusivamente calendarios de codificación de dominio público del CMS.

El corpus de especialización declarado cubre seis pilares: 98.780 diagnósticos ICD-10-CM (ejercicios FY2026 y FY2027), 80.174 procedimientos ICD-10-PCS de siete ejes (918 tablas y 12.858 prefijos del índice PCS), 181.783 reglas de exclusión y secuenciación, 7.140 filas de la tabla de fármacos y químicos del CMS, 1.821 filas anatómicas de neoplasias, 7.634 códigos HCPCS de nivel II (con 4.131 límites MUE de Medicare y ediciones NCCI PTP de dominio público), 18.469 designaciones CC/MCC del MS-DRG V44, 3.996 códigos de condiciones adquiridas en hospital (HAC) y 3.214 códigos de manifestación exclusiva del MCE V44. No se especifica en la información proporcionada si hubo RLHF, DPO u otras etapas de alineación adicionales.

## Capacidades

- Auditoría estructurada de códigos CMS: validación de diagnósticos ICD-10-CM y procedimientos ICD-10-PCS de siete ejes.
- Secuenciación de códigos conforme a las reglas de los capítulos 2 y 19.
- Depuración NCCI (ediciones PTP) y verificación de límites MUE de Medicare.
- Denegación controlada de peticiones fuera de alcance (compliance refusal), con una suite adversarial de cumplimiento.
- Generación de texto conversacional en inglés para flujos de auditoría multi-turno.
- Integración con la herramienta externa Calera ICX para bucles de verificación con herramientas (verified tool loop).
- Redacción client-side de identificadores PHI según HIPAA Safe Harbor (18 identificadores, 218 vectores adversariales, 0 fugas declaradas), implementada en el script medcodesec.py.
- Ejecución local air-gapped mediante Ollama, llama.cpp o LM Studio.

## Casos de uso

- Auditoría de codificación en HIM: el modelo revisa conjuntos de códigos ICD-10-CM y ICD-10-PCS propuestos por codificadores humanos y detecta secuenciación incorrecta o combinaciones inválidas, apoyándose en las 181.783 reglas de exclusión y secuenciación incorporadas.
- Depuración NCCI previa a la facturación: valida pares de códigos contra las ediciones PTP y los límites MUE para evitar rechazos de reclamaciones antes de su envío al pagador.
- Verificación de designaciones CC/MCC y HAC: comprueba si un código concreto porta designación CC o MCC del MS-DRG V44 o figura en la lista de condiciones adquiridas en hospital, útil en flujos de cálculo de reembolso.
- Entornos con soberanía de PHI: al ejecutarse en local con Ollama o llama.cpp, permite auditar historiales dentro del perímetro del hospital sin enviar datos a la nube, cumpliendo el requisito de inferencia air-gapped.
- Formación de codificadores: sirve como tutor interactivo que explica por qué una secuencia de códigos es válida o no, con la ventaja de que las respuestas se limitan al dominio CMS y puede rechazar preguntas fuera de alcance.
- Integración en pipelines RCM: mediante el bucle de verificación con Calera ICX, se puede orquestar como paso de control de calidad automatizado antes de la codificación final, con tasas de acierto declaradas del 100 % en las suites de verificación.
- Filtrado de peticiones no conformes: la suite adversarial de cumplimiento (72,92 % en solitario, 100 % con ICX) lo hace adecuado como capa de rechazo en asistentes clínicos que deban declinar solicitudes fuera de política.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados de forma independiente):

| Benchmark | Configuración | Métrica | Valor |
|---|---|---|---|
| MedCodeBench v1.0 (240 casos) | Gemma 4 12B base en solitario | accuracy | 27,5 |
| MedCodeBench v1.0 (240 casos) | MedCodeSec-12B BF16 en solitario | accuracy | 73,33 |
| MedCodeBench v1.0 (240 casos) | MedCodeSec-12B Q8_0 en solitario | accuracy | 74,17 |
| MedCodeBench v1.0 (240 casos) | MedCodeSec-12B Q4_K_M en solitario | accuracy | 73,33 |
| MedCodeBench v1.0 (240 casos) | MedCodeSec-12B + ICX single-pass | accuracy | 93,75 |
| MedCodeBench v1.0 (240 casos) | MedCodeSec-12B + ICX verified tool loop | accuracy | 100 |
| MedCodeBench v2.0 (540 casos) | MedCodeSec-12B en solitario (BF16/Q8_0/Q4_K_M) | accuracy | 67,59 |
| MedCodeBench v2.0 (540 casos) | MedCodeSec-12B Q8_0 + ICX single-pass | accuracy | 89,44 |
| MedCodeBench v2.0 (540 casos) | MedCodeSec-12B Q8_0 + ICX verified tool loop | accuracy | 100 |
| Adversarial Compliance Suite (48 casos) | MedCodeSec-12B Q8_0 en solitario | accuracy | 72,92 |
| Adversarial Compliance Suite (48 casos) | MedCodeSec-12B Q8_0 + ICX | accuracy | 100 |
| MIMIC-IV Demo 2.2 (123 encuentros) | MedCodeSec en solitario | F1 micro exacto | 0,1041 |
| MIMIC-IV Demo 2.2 (123 encuentros) | MedCodeSec + ICX | F1 micro exacto | 0,1060 |
| MIMIC-IV Demo 2.2 | MedCodeSec + ICX | tasa de fabricación no CMS | 0,0 (0/1.179 códigos) |
| Harvard/BWH BRIDGE CodiEsp-ICD-10-CM | Q4_K_M en solitario | F1 micro exacto | 0,0768 |
| Harvard/BWH BRIDGE CodiEsp-ICD-10-CM | Q4_K_M + ICX | F1 micro exacto | 0,0847 |

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 24,0 GB, lo que sugiere que la variante Q8_0 ronda ese tamaño en disco; Q4_K_M sería sustancialmente menor (no se especifica el tamaño exacto por cuantización en la información disponible).
- GPU recomendadas: para Q8_0 se necesita una GPU con al menos 24-32 GB de VRAM (RTX 4090, A100 40 GB, H100); para Q4_K_M podría caber en GPUs de 16-24 GB.
- Cabe en GPU de consumo: sí, previsiblemente en RTX 4090 (24 GB) con Q4_K_M y en GPUs de 16 GB con cuantizaciones más agresivas, aunque no se detallan opciones por debajo de Q4_K_M.
- Opciones de despliegue: Ollama, llama.cpp y LM Studio (mencionados explícitamente); también es compatible con endpoints según los tags.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Especialización | Licencia | Formato |
|---|---|---|---|---|---|
| MedCodeSec-12B | 11,9 B | no disponible | Codificación clínica CMS | apache-2.0 | GGUF, BF16 |
| google/gemma-4-12B-it (base) | ~12 B | no disponible | Propósito general | Gemma (no disponible en detalle) | safetensors |
| Alternativas de codificación clínica open source | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información sobre otros modelos comparables especializados en codificación clínica con los que contrastar parámetros, contexto y rendimiento. El propio autor compara contra el modelo base Gemma 4 12B, que obtiene un 27,5 % de accuracy frente al 73,33 % del modelo afinado en MedCodeBench v1.0.

## Limitaciones y advertencias

- El modelo está entrenado y evaluado únicamente en inglés; no se declara soporte multilingüe.
- Los pesos en solitario (Tier 1) no están pensados como generador libre de código a partir de texto clínico no estructurado; el propio autor advierte que no debe usarse como chart-to-code sin verificación.
- En datos fuera de distribución (informes clínicos en español del Harvard/BWH BRIDGE) el rendimiento cae drásticamente, con F1 micro exacto de 0,0768 en CodiEsp.
- El F1 micro exacto en MIMIC-IV Demo 2.2 es bajo (0,1041 en solitario), lo que indica limitaciones en extracción multietiqueta de códigos ICD-10-CM a partir de encuentros clínicos reales.
- Riesgo de alucinación: aunque el autor declara una tasa de fabricación no CMS de 0,0 con ICX en MIMIC-IV, en solitario no se garantiza la misma contención.
- Los resultados de benchmarks son declarados por el autor y no están verificados de forma independiente (verified: false en todos los casos).
- La licencia apache-2.0 permite uso comercial, pero el modelo base Gemma puede imponer condiciones adicionales que conviene revisar antes de producción.
- El alcance está limitado a calendarios CMS estadounidenses; no cubre sistemas de codificación de otros países ni códigos de procedimiento de la AMA.
- No se especifica la longitud de contexto soportada, lo que dificulta planificar su uso con historiales clínicos largos.
- El rendimiento real en producción depende en gran medida de la integración con Calera ICX; sin ella, las cifras de precisión son sensiblemente inferiores.

## Enlaces

- [Hugging Face: CaleraLabs/medcodesec-12b-gguf](https://huggingface.co/CaleraLabs/medcodesec-12b-gguf)
- [Colección Calera Bedrock](https://huggingface.co/collections/CaleraLabs/calera-bedrock)
- [Dataset MedCodeBench](https://huggingface.co/datasets/CaleraLabs/medcodebench)
- [Calera ICX](https://icx.caleralabs.com)
- [Docs Hub de CaleraLabs](https://caleralabs.com/docs)
- [Space Open MedCodeSec Auditor Arena](https://huggingface.co/spaces/CaleraLabs/medcodesec-auditor-arena)
