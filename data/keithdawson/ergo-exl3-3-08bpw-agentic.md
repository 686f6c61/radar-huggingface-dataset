# keithdawson/Ergo-EXL3-3.08bpw-Agentic

## Resumen

Ergo-EXL3-3.08bpw-Agentic es una cuantización EXL3 (`mul1`) de 3,08 bits por peso (bpw) del modelo base `Amazon-FMR/Ergo-bf16`, un Mixture-of-Experts (MoE) de aproximadamente 1,1 billones de parámetros totales. La publica el usuario keithdawson como parte de su estudio de asignación de bits por capas ("Wave 7 Arm A"), y no es un modelo propio: es el resultado de aplicar una asignación selectiva de precisión sobre los pesos del modelo original entrenado por Amazon.

El problema que aborda es el coste de servir un MoE de ese tamaño en BF16 (unos 2,2 TB), reduciéndolo a aproximadamente 409,70 GiB en disco con 3,0405 bpw en el tráfico de expertos, a partir de un estudio de enrutamiento sobre 90 dominios (5,5 millones de tokens) y un mapa de sensibilidad de 28 capas en BF16 real. La asignación otorga el 50 % del presupuesto de bits a agentes e ingeniería de software, el 32 % a sistemas, hardware e ingeniería inversa, el 15 % a STEM y el 3 % a ocho idiomas protegidos, mientras que 18 idiomas y 34 materias de contraste quedan con peso cero.

Es relevante porque demuestra que se puede cuantizar un MoE de escala 1T a ~3 bpw manteniendo una divergencia mínima respecto al profesor BF16 exacto en la muestra de validación abierta (`v3/dev`): KL de 0,010709 global y 0,002529 en llamadas a herramientas. El repositorio contiene únicamente pesos cuantizados y metadatos, sin núcleos de servicio (serving cores).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) basada en transformer, cuantizada con EXL3 (`mul1`) |
| Parametros totales | No disponible de forma explícita; el modelo base se describe como ~1,1T |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible en la información proporcionada |
| Tipos de cuantizacion | EXL3 `mul1`: mosaicos tensor-core de 16×16, trellis `int16`, transformada Hadamard H128; capas densas, atención y expertos compartidos a 6 bits en L0–63; `lm_head` en BF16 exacto; embeddings en F32 |
| Idiomas soportados | Ocho idiomas protegidos en la asignación: alemán, ruso, chino, persa, japonés, francés, árabe y coreano. Otros 18 idiomas quedan a 0 % de peso |
| Licencia | amazon-ergo-open-weights (licencia "other" con Acceptable Use Policy en el Anexo A) |
| Formato de pesos | Pesos EXL3 cuantizados más `config.json`, `codec.json`, tokenizador, `quantization_report.json`, `recipe_widths.npz` y `scale_evidence-*.json`; no se incluyen núcleos de servicio |

Tamaño en disco: 383,1 GiB de expertos enrutados y ~409,70 GiB totales. Repo de Hugging Face: 0,0 GB en el momento de la consulta.

## Arquitectura y entrenamiento

El modelo base `Amazon-FMR/Ergo-bf16` es un MoE de escala ~1,1T con 64 capas simétricas (L0–63). La cuantización aplica un esquema EXL3 con codebook `mul1`, teselas de 16×16 para tensor cores, trellis de 16 bits y la transformada Hadamard H128, con densas, atención y expertos compartidos en 6 bits en las 64 capas, `lm_head` en BF16 exacto y embeddings en F32. La asignación de bits a expertos enrutados se diseña mediante una optimización sobre pesos por dominio: 50 % agentes/SWE, 32 % sistemas/hardware/ingeniería inversa, 15 % STEM y 3 % a los ocho idiomas protegidos, con 18 idiomas y 34 materias de contraste fijados a 0 %.

El proceso de construcción se ejecutó en una única RTX 4090 (24 GiB de VRAM, 47 GiB de RAM) transmitiendo 2,2 TB en BF16 a base de trozos de 2 capas, con activaciones F32 de 2×20 GiB mapeadas en memoria (654K tokens, `plain_rows=65,536`, ~19 h de tiempo de build). La referencia de calibración se apoya en un mapa de sensibilidad a nivel de capa sobre BF16 real y en un estudio de enrutamiento de 90 dominios con 5,5 millones de tokens. No se mencionan detalles sobre datos de preentrenamiento, RLHF o DPO del modelo base en la información disponible.

## Capacidades

- Generación de texto y razonamiento multi-paso.
- Llamadas a herramientas (tool calling) y uso en entornos agénticos: la métrica de tool calls sobre 18.715 tokens muestra KL de 0,002529, la más baja de la familia.
- Ingeniería de software y tareas agenticas (agentes, SWE): es el dominio con mayor asignación de bits (50 %).
- Sistemas, hardware e ingeniería inversa (32 % del presupuesto).
- STEM y matemáticas (15 % del presupuesto).
- Capacidades multilingües en ocho idiomas protegidos (alemán, ruso, chino, persa, japonés, francés, árabe y coreano); el resto de idiomas queda fuera del presupuesto de bits.
- Manejo de posiciones hasta al menos 16K: el panel de evaluación incluye el tramo 8–16K con KL de 0,004169 (mejor que Hawk 3.08v2 y Hawk-Match).
- No se documentan capacidades de visión, audio ni modo de pensamiento explícito.

## Casos de uso

- Asistencia de código en producción: el modelo puede generar y revisar parches con tool calling, integrándose en pipelines de CI/CD como paso de análisis o propuesta de corrección. La asignación del 50 % a SWE y el KL de 0,002529 en tool calls lo hacen apto para tareas estructurales.
- Agentes que ejecutan secuencias de herramientas: el tramo 8–16K con KL de 0,004169 y la baja divergencia en los tokens de llamada permiten mantener conversaciones multi-paso con invocación de funciones en un MoE cuantizado a 3 bpw.
- Ingeniería inversa y análisis de hardware: el 32 % del presupuesto de bits se dedica a este dominio; se puede usar para analizar firmware, binarios o trazas de sistemas.
- Razonamiento STEM en laboratorio: problemas de matemáticas, física o química con cadenas de razonamiento largas, aprovechando los 15 % de bits reservados y la evaluación en el segmento de razonamiento (KL 0,007132).
- Servicio multilingüe en ocho idiomas: alemán, ruso, chino, persa, japonés, francés, árabe y coreano están específicamente protegidos (KL 0,045255 en el panel multilingüe).
- Inferencia de bajo coste en GPU de consumo: el formato EXL3 `mul1` puede descargarse en una única RTX 4090 con 24 GiB si el modelo cabe en el presupuesto de memoria tras la cuantización, útil para prototipos y desarrollo local.
- Evaluación comparativa de cuantización: el repositorio incluye informe de cuantización, `recipe_widths.npz` y evidencias de escala, por lo que sirve como referencia reproducible para estudios de asignación de bits.

## Benchmarks y rendimiento

Resultados sobre el panel abierto `v3/dev` (89 familias, 66.306 tokens de asistente) frente al profesor BF16 exacto de Amazon. Formato: KL / desacuerdo de top-1 (más bajo es mejor). No se han ejecutado conjuntos cerrados (sealed).

| Segmento | Familias | Tokens | Arm A (`mul1`, este repo) | Arm B (`CPTC-E2M5`) | Hawk-Match (`Arm C`) | Hawk 3.08v2 |
|---|---:|---:|---:|---:|---:|---:|
| Todos los tokens de asistente | 89 | 66.306 | 0,010709 / 0,026272 | 0,011030 / 0,025458 | 0,011595 / 0,027268 | 0,010867 / 0,026257 |
| Inglés (91,7 %) | 70 | 60.825 | 0,007596 / 0,022145 | 0,007514 / 0,021340 | 0,008228 / 0,023198 | 0,007621 / 0,021899 |
| Agentes objetivo | 10 | 38.668 | 0,004598 / 0,016215 | 0,004643 / 0,015439 | 0,005087 / 0,017353 | 0,004856 / 0,016241 |
| Llamadas a herramientas | 10 | 18.715 | 0,002529 / 0,005236 | 0,002711 / 0,004702 | 0,002889 / 0,004969 | 0,002883 / 0,005664 |
| Razonamiento | 7 | 11.769 | 0,007132 / 0,026850 | 0,006882 / 0,025151 | 0,007761 / 0,030249 | 0,007086 / 0,027190 |
| Posiciones 8–16K | 7 | 14.671 | 0,004169 / 0,016222 | 0,004447 / 0,015814 | 0,004810 / 0,016836 | 0,004772 / 0,015677 |
| Multilingüe (8,3 %) | 19 | 5.481 | 0,045255 / 0,072067 | 0,050041 / 0,071155 | 0,048964 / 0,072432 | 0,046890 / 0,074621 |

Comparaciones publicadas: frente a Hawk-Match (`mul1`), Arm A reduce el KL un 7,64 % global, 7,68 % en inglés, 9,62 % en agentes, 12,46 % en llamadas a herramientas y 13,33 % en 8–16K, superando la brecha de calibración de +6,71 % que separaba a Hawk-Match de Hawk 3.08v2 con anchuras idénticas. Frente a Arm B (`CPTC-E2M5`), Arm A es preferible en compatibilidad estándar `mul1` y en multilingüe OOD; Arm B gana en inglés, razonamiento y desacuerdo top-1 global si se dispone de un núcleo de servicio CPTC LUT.

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estándar en la información disponible.

## Requisitos de hardware

- El repositorio publica 383,1 GiB de expertos enrutados y ~409,70 GiB totales en disco; no cabe en GPUs de consumo ni en una única GPU de centro de datos sin sharding o descarga en disco.
- La cuantización EXL3 está orientada a GPUs con tensor cores: H100, A100, H20, L40S o similares, con reparto entre múltiples tarjetas.
- En una RTX 4090 (24 GiB) solo cabe si se segmenta por capas/expertos con streaming desde disco; el autor usó una RTX 4090 con 24 GiB de VRAM y 47 GiB de RAM solo para construir la cuantización, no para servir el modelo completo.
- Formatos de despliegue: EXL3 `mul1` se referencia contra `exllamav3` (commit b1adc573) y `hyperflare-inference` (rama `ergo-tiered-exl3`); no se incluyen núcleos de servicio.
- Latencia y throughput: no disponibles.
- Decodificador Python de referencia disponible para verificación offline; no apto para producción por su lentitud.

## Comparativa con modelos similares

| Modelo | Tamaño / cuantización | Contexto | Calidad (KL vs profesor, tokens de asistente) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ergo-EXL3-3.08bpw-Agentic (Arm A) | ~1,1T, EXL3 `mul1` 3,08 bpw (~409,70 GiB) | No disponible (evaluado hasta 16K) | 0,010709 | amazon-ergo-open-weights | Hugging Face, pesos cuantizados |
| Ergo-EXL3-CPTC-E2M5-3.08bpw-Agentic (Arm B) | ~1,1T, EXL3 CPTC-E2M5 3,08 bpw | No disponible | 0,011030 | amazon-ergo-open-weights | Hugging Face, require núcleo CPTC LUT |
| Hawk-Match (Arm C) | ~1,1T, EXL3 `mul1` 3,08 bpw | No disponible | 0,011595 | No disponible | No disponible en esta ficha |
| Hawk 3.08v2 | ~1,1T, EXL3 3,08 bpw | No disponible | 0,010867 | No disponible | No disponible en esta ficha |
| Amazon-FMR/Ergo-bf16 (profesor) | ~1,1T, BF16 (~2,2 TB) | No disponible | 0,000000 (referencia) | amazon-ergo-open-weights | Hugging Face |

## Limitaciones y advertencias

- Solo incluye pesos: el repositorio no trae núcleos de servicio (serving cores); es necesario usar exllamav3, hyperflare-inference o un decodificador propio.
- Asignación de bits agresiva: el 0 % de presupuesto para 18 idiomas y 34 materias de contraste implica una degradación sustancial en esas áreas (el KL multilingüe es casi seis veces el global).
- El panel de evaluación es abierto (`v3/dev`) y no se han ejecutado conjuntos cerrados, por lo que puede haber sobreajuste del estudio a ese dominio.
- No se documentan sesgos conocidos ni evaluaciones de seguridad del modelo base.
- Riesgo de alucinación: propio de un MoE de gran escala; la cuantización a 3 bpw puede amplificar la divergencia en dominios fuera del presupuesto.
- La licencia no es permisiva: es "other" bajo Amazon Ergo Open-Weights, incluyendo un Acceptable Use Policy; cualquier uso comercial debe revisarse en detalle.
- El tamaño del repo en Hugging Face aparece como 0,0 GB en la consulta, lo que no refleja los ~409,70 GiB en disco mencionados en la tarjeta del modelo; verificar el estado real de las descargas antes de planificar el despliegue.
- No se especifica la longitud de contexto oficial del modelo base ni del cuantizado; las métricas llegan hasta 16K.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/keithdawson/Ergo-EXL3-3.08bpw-Agentic
- Atlas interactivo de expertos y capas: https://keithdawson.github.io/ergo-tiered-exl3-study/
- Código, resultados y asignador: https://github.com/keithdawson/ergo-tiered-exl3-study
- Informe completo Wave 7: https://github.com/keithdawson/ergo-tiered-exl3-study/blob/main/docs/WAVE7_RESULTS.md
- Variante complementaria CPTC E2M5: https://huggingface.co/keithdawson/Ergo-EXL3-CPTC-E2M5-3.08bpw-Agentic
- Núcleo de inferencia (rama ergo-tiered-exl3): https://github.com/keithdawson/hyperflare-inference/tree/ergo-tiered-exl3
- Codificador offline, verificador y decodificador Python de referencia: https://github.com/keithdawson/ergo-tiered-exl3-study/tree/main/wave7
- Modelo base: https://huggingface.co/Amazon-FMR/Ergo-bf16
