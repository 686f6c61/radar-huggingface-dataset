# CobuildX-AI/cbx-bfs-esg-topic-classifier-68M

## Resumen

cbx-bfs-esg-topic-classifier-68M es un clasificador de temas ESG (ambientales, sociales y de gobernanza) en inglés desarrollado por CobuildX-AI. Se trata de un encoder Ettin de 68 millones de parámetros (fine-tuning de jhu-clsp/ettin-encoder-68m) con tres cabezas de clasificación que, dado un pasaje de texto —un párrafo de un informe anual, una declaración proxy, una nota de prensa regulatoria o una nota de crédito— devuelve tres salidas: el conjunto de temas ESG que el pasaje trata de forma sustantiva (hasta 15 temas posibles, o ninguno), el tema principal y la orientación del texto (adverso, positivo, neutro o mixto).

El modelo resuelve un problema concreto del análisis financiero y de sostenibilidad: clasificar automáticamente grandes volúmenes de documentos corporativos y regulatorios en categorías ESG con granularidad fina, distinguiendo entre menciones superficiales y contenido sustantivo. Su relevancia actual radica en que ofrece un rendimiento competitivo (micro F1 de 0,852 en empresas no vistas y comunicados regulatorios de 2025-2026) con un coste computacional muy bajo, ejecutándose en CPU o GPU consumer, y con licencia Apache-2.0 que permite uso comercial sin restricciones.

El modelo base es un encoder de la familia ModernBERT (Ettin), con una ventana de contexto de 512 tokens, entrenado sobre 12.030 pasajes en inglés de fuentes regulatorias y financieras reales (SEC EDGAR, DOJ, SEC, Federal Reserve, FDIC, GOV.UK, Comisión Europea) complementados con pasajes generados para temas con pocos ejemplos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder Ettin) con tres cabezas de clasificación |
| Parametros totales | 68.162.595 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantizacion | no disponible (el modelo se distribuye en safetensors; al ser un encoder de 68M es viable en fp32, fp16 y bf16) |
| Idiomas soportados | inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |
| Pipeline | text-classification (multi-label) |
| Modelo base | jhu-clsp/ettin-encoder-68m |
| Tamano del repo | 0,3 GB |
| Descargas | 87 |
| Fecha de creacion | 2026-11-18 |
| Fecha de actualizacion | 2026-12-08 |

## Arquitectura y entrenamiento

El modelo es un encoder Ettin de 68M de parámetros (familia ModernBERT) al que se han añadido tres cabezas de clasificación: una cabeza multi-label para los 15 temas ESG, una cabeza para el tema principal y una cabeza para la orientación (adverse, positive, neutral, mixed). El modelo se inicializa en `meta` y asigna los pesos del checkpoint en CPU antes de moverlo al dispositivo seleccionado, según la documentación del paquete `cbx_esg`.

El entrenamiento se realizó sobre 12.030 pasajes en inglés de 2019-2026: 10.870 pasajes reales procedentes de filings SEC EDGAR (10-K, 20-F y proxy) de unas 1.200 empresas, comunicados del Departamento de Justicia de EE. UU., SEC, Junta de la Reserva Federal y FDIC, GOV.UK y la Comisión Europea, más 1.160 pasajes generados con nombres inventados para temas con pocos ejemplos y negativos difíciles. Los nombres de agencias y tribunales se enmascararon en la mitad de los pasajes de entrenamiento; enmascararlos en los conjuntos de test cambia el micro F1 en 0,002. El umbral por defecto (0,48) se ajustó en validación para maximizar el micro F1. No se menciona en la información disponible el uso de RLHF ni DPO.

## Capacidades

- Clasificación multi-label de 15 temas ESG: E01 (emisiones y clima), E02 (energía y transición), E03 (agua), E04 (contaminación y residuos), E05 (naturaleza y uso del suelo), S01 (derechos y condiciones laborales), S02 (salud y seguridad laboral), S03 (protección del cliente y trato justo), S04 (seguridad y calidad de producto), S05 (privacidad y ciberseguridad), S06 (impacto comunitario y acceso), G01 (consejo y responsabilidad ejecutiva), G02 (ética y anticorrupción), G03 (integridad y transparencia del reporting), G04 (finanzas e inversión responsable).
- Identificación del tema principal (`N00` cuando no hay tema).
- Clasificación de orientación del pasaje: `adverse` (daño, violaciones, alegaciones, sanciones), `positive` (medidas o resultados concretos), `neutral` (descripción de políticas, riesgos o regulación) o `mixed`.
- Distinción entre mención superficial y contenido sustantivo: un tema solo cuenta cuando el pasaje dice algo sustantivo sobre él.
- Procesamiento por lotes: `classify` acepta una lista de pasajes.
- Ajuste del umbral de decisión (`threshold=`) para intercambiar recall por precisión.
- Detección de truncamiento: marca `"truncated": True` cuando el texto supera los 512 tokens.
- No dispone de tool calling, capacidades de agente, razonamiento multi-paso, visión, audio ni modo thinking.

## Casos de uso

- Clasificación de informes anuales y filings SEC: el modelo puede procesar párrafos de 10-K, 20-F y proxy statements para extraer qué temas ESG se tratan de forma sustantiva, con micro F1 de 0,852 en empresas no vistas, lo que permite automatizar el screening de carteras y la construcción de índices de sostenibilidad.
- Monitorización regulatoria: los comunicados de agencias (DOJ, SEC, Federal Reserve, FDIC, GOV.UK, Comisión Europea) pueden clasificarse automáticamente por tema y orientación, detectando eventos adversos (sanciones, alegaciones) frente a medidas positivas. El modelo alcanza un 0,935 de precisión de orientación en el conjunto de test principal.
- Análisis de riesgo de crédito: en notas de crédito, el modelo identifica temas sociales y de gobernanza (S02, G02, G03) que pueden señalar riesgos operativos o de compliance, con F1 de 0,886 en salud y seguridad laboral y 0,828 en ética y anticorrupción.
- Detección de greenwashing: el tema G03 (integridad y transparencia del reporting) cubre específicamente greenwashing, reexpresiones y debilidades materiales, con F1 de 0,769; el modelo puede usarse para señalar pasajes sospechosos en informes de sostenibilidad.
- Pipeline de análisis de documentos a gran escala: al ser un encoder de 68M ejecutable en CPU, puede desplegarse en procesos batch sobre miles de documentos sin GPU, con un coste por inferencia muy bajo y latencia de milisegundos por pasaje.
- Enriquecimiento de bases de datos financieras: integrado en un ETL, el modelo etiqueta pasajes con temas, tema principal y orientación, alimentando dashboards de ESG y sistemas de alerta temprana sobre eventos adversos.
- Investigación académica en finanzas sostenibles: el modelo y su esquema de 15 temas con orientación permiten construir datasets etiquetados de forma consistente para estudios sobre divulgación ESG y respuesta del mercado.

## Benchmarks y rendimiento

Resultados de evaluación publicados en la model card. El micro F1 y macro F1 corresponden a los temas; "false alarm" es la proporción de pasajes sin tema a los que se asigna alguno; "primary acc." y "orientation acc." son la precisión del tema principal y de la orientación. Se incluye TF-IDF + regresión logística entrenado con los mismos datos como referencia.

| Conjunto de test | Micro F1 | Macro F1 | False alarm | Primary acc. | Orientation acc. | TF-IDF micro F1 |
|---|---:|---:|---:|---:|---:|---:|
| Empresas no vistas y comunicados regulatorios 2025-2026 (1.761 pasajes) | 0,852 | 0,842 | 0,070 | 0,875 | 0,935 | 0,810 |
| Dos reguladores nunca vistos en entrenamiento: autoridad de competencia del Reino Unido y agencia de seguridad de producto de EE. UU. (363) | 0,878 | 0,694 | 0,333 | 0,849 | 0,884 | 0,619 |
| Texto de reglas del Federal Register de EE. UU., género ausente del entrenamiento (439) | 0,693 | 0,637 | 0,193 | 0,720 | 0,970 | 0,705 |

F1 por tema en el conjunto de test principal (empresas no vistas y comunicados 2025-2026):

| Codigo | Tema | Test F1 |
|---|---|---:|
| E01 | Emisiones y clima | 0,833 |
| E02 | Energía y transición | 0,840 |
| E03 | Agua | 0,831 |
| E04 | Contaminación y residuos | 0,896 |
| E05 | Naturaleza y uso del suelo | 0,920 |
| S01 | Derechos y condiciones laborales | 0,800 |
| S02 | Salud y seguridad laboral | 0,886 |
| S03 | Protección del cliente y trato justo | 0,810 |
| S04 | Seguridad y calidad de producto | 0,920 |
| S05 | Privacidad y ciberseguridad | 0,877 |
| S06 | Impacto comunitario y acceso | 0,841 |
| G01 | Consejo y responsabilidad ejecutiva | 0,867 |
| G02 | Ética y anticorrupción | 0,828 |
| G03 | Integridad y transparencia del reporting | 0,769 |
| G04 | Finanzas e inversión responsable | 0,714 |

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 (68M parámetros × 4 bytes ≈ 272 MB de pesos más activaciones), aproximadamente 150 MB en fp16/bf16. Cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: no requiere GPU; funciona en CPU. Para lotes grandes, cualquier GPU consumer (RTX 3060, RTX 4090) o profesional (A100, H100) acelera el proceso, pero no es necesario.
- Cabe en GPU consumer: sí, en todas, incluidas iGPU y GPUs de portátil con poca VRAM.
- Opciones de despliegue: el paquete `cbx_esg` (con la clase `ESGClassifier`) es la vía documentada; al ser un modelo de `transformers` con pipeline `text-classification`, también es compatible con Text Embeddings Inference (etiqueta `text-embeddings-inference` y `endpoints_compatible` en el Hub). No se mencionan soporte para vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput estimados: no disponibles. Al ser un encoder de 68M con contexto de 512 tokens, la inferencia por pasaje es del orden de milisegundos en CPU y sub-milisegundo en GPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. La model card incluye como referencia un clasificador TF-IDF + regresión logística entrenado con los mismos datos (micro F1 de 0,810 frente a 0,852 del modelo en el test principal, y 0,619 frente a 0,878 en reguladores no vistos), lo que muestra la ventaja del encoder sobre una línea base clásica. No se han encontrado en la información disponible otros clasificadores ESG comparables con los que contrastar parámetros, contexto, licencia y rendimiento.

## Limitaciones y advertencias

- Solo inglés: el modelo está entrenado y evaluado exclusivamente en inglés; no se garantiza su rendimiento en otros idiomas.
- Contexto limitado a 512 tokens: los textos más largos se truncan y el modelo marca `"truncated": True`; es necesario dividir documentos largos en párrafos.
- Formato de entrada restringido: entrenado con prosa de 75-250 palabras; tablas, figuras, encabezados y listas de números quedan fuera de su dominio de entrenamiento.
- Riesgo de falsos positivos en dominios no vistos: la tasa de falsa alarma sube al 0,333 en reguladores nunca vistos en entrenamiento y al 0,193 en texto de reglas del Federal Register, frente al 0,070 en el test principal.
- Caída de rendimiento en géneros ausentes: el micro F1 baja a 0,693 en texto de reglas del Federal Register, un género no presente en el entrenamiento.
- Temas con menor rendimiento: G04 (finanzas e inversión responsable, F1 0,714) y G03 (integridad y transparencia, F1 0,769) son los temas más débiles; G04 es especialmente relevante para banca y gestión de activos.
- Umbral ajustado para micro F1: el umbral por defecto (0,48) prioriza el micro F1; en aplicaciones donde la precisión sea crítica conviene ajustarlo con `threshold=`.
- Sin datos sobre sesgos: la model card no documenta análisis de sesgos demográficos, geográficos o sectoriales.
- Riesgo de alucinación bajo: al ser un clasificador extractivo (no generativo), no genera texto; el riesgo se limita a etiquetas incorrectas.
- Licencia Apache-2.0: permite uso comercial, modificación y redistribución con atribución y aviso de cambios; no impone restricciones de uso comercial.
- La model card incluye una sección "Intended use and disclaimer" que el autor recomienda leer antes de usar el modelo; su contenido no está disponible en la información proporcionada.
- Paquete `cbx_esg` en versión v0.2: la carga por defecto del checkpoint es desde el directorio del módulo; conviene verificar la ruta en entornos de producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/CobuildX-AI/cbx-bfs-esg-topic-classifier-68M
- Modelo base: https://huggingface.co/jhu-clsp/ettin-encoder-68m
- No se han encontrado en la información disponible otros enlaces a papers, blogs, repositorios o demos.
