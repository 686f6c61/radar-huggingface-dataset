# Aleph-Alpha/Kolibri-1.1-GGUF

## Resumen

Kolibri-1.1-GGUF es la colección de cuantizaciones en formato GGUF del modelo Bienenelfe 1.1, un modelo de razonamiento de tipo mixture-of-experts (MoE) desarrollado por Aleph Alpha para alemán e inglés. Con 75.112.665.344 parámetros totales (~75,1 mil millones), el modelo está pensado para ejecutarse localmente mediante llama.cpp, y esta publicación facilita el despliegue en hardware de consumo o en servidores con VRAM limitada gracias a sus múltiples niveles de cuantización.

El modelo base, Bienenelfe 1.1, es la evolución de la familia Bienenelfe de Aleph Alpha, orientada a generación de texto conversacional y razonamiento en dos idiomas. La relevancia de esta ficha radica en que permite a desarrolladores europeos desplegar un modelo de gran tamaño con licencia Apache 2.0 y capacidades multilingües alemán-inglés sin depender de infraestructura en la nube.

La colección incluye cuantizaciones K-quant clásicas (Q8_0, Q6_K, Q5_K_M, Q4_K_M, Q4_0, Q3_K_M), una variante IQ4_XS y tres cuantizaciones GSQ-RCO de 2,25, 2,00 y 1,75 bits por peso. El repositorio ocupa 416,3 GB y acumula más de 86.000 descargas, lo que refleja un interés notable en la comunidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-experts (MoE) transformer, según model card del modelo base |
| Parametros totales | 75.112.665.344 (~75,1 mil millones) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M, Q4_0, IQ4_XS, Q3_K_M, GSQ-RCO 2.25 bpw, GSQ-RCO 2.00 bpw, GSQ-RCO 1.75 bpw |
| Idiomas soportados | Alemán (de), inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (para llama.cpp); el modelo base está en safetensors |

## Arquitectura y entrenamiento

Bienenelfe 1.1 es un modelo de arquitectura mixture-of-experts según la model card del modelo base, con 75,1 mil millones de parámetros totales. La información pública disponible no detalla el número de parámetros activos por token, el número de expertos, la composición del dataset de entrenamiento ni el volumen de tokens utilizados. Tampoco se especifican las técnicas de alineación aplicadas (RLHF, DPO u otras) en la información proporcionada.

La innovación destacable de esta publicación es el esfuerzo de cuantización: incluye técnicas K-quant estándar de llama.cpp y las nuevas GSQ-RCO (a 2,25, 2,00 y 1,75 bits por peso), que permiten reducir el modelo a tamaños muy inferiores manteniendo una degradación de calidad medida y documentada. La model card incluye gráficas y una tabla de calidad por cuantización frente al modelo original, con métricas "Overall (EN)" y "Overall (DE)". El modelo base obtiene 73,2 en Overall, y las cuantizaciones presentan desviaciones de entre −0,2 y −2,6 puntos según el nivel.

## Capacidades

- Generación de texto conversacional en alemán e inglés, según los tags del repositorio (conversational).
- Razonamiento de tipo mixture-of-experts, según la descripción del modelo base.
- Inferencia local mediante llama.cpp con soporte de servidor compatible con endpoints.
- Cuantizaciones optimizadas con imatrix, lo que mejora la fidelidad de los pesos cuantizados.
- Compatibilidad con despliegue en llama-server con parámetros de muestreo recomendados (temp 1.0, top-p 0.99, top-k 128).
- Soporte de tool calling, agentes o visión: no disponible en la información proporcionada.

## Casos de uso

- Asistencia conversacional en alemán e inglés: el modelo puede gestionar diálogos multi-turno en ambos idiomas, lo que lo hace adecuado para atención al cliente en empresas del mercado DACH que necesiten procesamiento local de datos.
- Despliegue en infraestructura propia con privacidad de datos: al ejecutarse vía llama.cpp con pesos GGUF, permite procesar información sensible sin enviarla a APIs externas, relevante para sectores regulados (sanidad, banca, administración pública).
- Prototipado e investigación en razonamiento MoE: investigadores pueden experimentar con un modelo de 75 mil millones de parámetros cuantizado en una sola GPU o en un servidor multi-GPU de gama media-alta.
- Generación de contenido bilingüe alemán-inglés: redacción de documentación técnica, correos o materiales corporativos que requieran alternar entre ambos idiomas con coherencia terminológica.
- Evaluación comparativa de cuantizaciones: la tabla de calidad por cuantización de la model card permite a equipos de ingeniería elegir el punto óptimo entre VRAM y fidelidad para su caso concreto.
- Servicios de inferencia autoalojados: integración en un llama-server compatible con endpoints HTTP para exponer el modelo como servicio interno en una organización.
- Filtrado y clasificación de texto en alemán: aprovechando el conocimiento del idioma para tareas de moderación, etiquetado o resumen de documentos.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) del modelo base. Sí incluye una tabla de degradación de calidad por cuantización respecto al modelo original, con métricas agregadas "Overall (EN)" y "Overall (DE)":

| Evaluación | Bienenelfe 1.1 | Q8_0 | Q6_K | Q5_K_M | Q4_K_M | Q4_0 | IQ4_XS | Q3_K_M | GSQ-RCO 2.25 | GSQ-RCO 2.00 | GSQ-RCO 1.75 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Overall | 73,2 | −0,3 | +0,3 | +0,1 | −0,7 | −0,2 | −0,4 | −1,2 | −2,6 | (truncado) | (truncado) |

Los datos de las columnas GSQ-RCO 2.00 y 1.75 bpw aparecen truncados en la información disponible. No se han publicado resultados de benchmarks estándar en la información disponible.

## Requisitos de hardware

- VRAM estimada: para 75,1 mil millones de parámetros, Q8_0 requiere aproximadamente 80 GB; Q6_K en torno a 62 GB; Q5_K_M unos 53 GB; Q4_K_M alrededor de 43 GB; Q3_K_M cerca de 32 GB; GSQ-RCO 1.75 bpw aproximadamente 16-17 GB. Estas cifras son estimaciones basadas en el número de parámetros y los bits por peso, no datos publicados.
- GPU recomendadas: H100 (80 GB) o A100 (80 GB) para Q8_0; A100 40 GB o dos RTX 4090 para Q4_K_M; RTX 4090 (24 GB) para GSQ-RCO 1.75 bpw o Q3_K_M con margen ajustado.
- Cabe en GPU de consumo: sí, en configuraciones de cuantización baja (GSQ-RCO 1.75 bpw o Q3_K_M) en RTX 4090, y en Q4_K_M mediante dos GPU de consumo.
- Opciones de despliegue: llama.cpp (llama-server) exclusivamente; la model card advierte de que no se recomienda ejecutar solo en CPU.
- Requisito crítico: llama.cpp no puede cargar Bienenelfe 1.1 hasta que se fusione el PR ggml-org/llama.cpp#32891; hasta entonces es necesario compilar desde esa rama.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Kolibri-1.1 (Bienenelfe 1.1) | 75,1 B (MoE) | no disponible | de, en | Apache 2.0 | GGUF, safetensors |
| Alternativas de 70 B open source | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento comparativo con otros modelos en la información proporcionada, por lo que no es posible establecer una comparativa cuantitativa fiable.

## Limitaciones y advertencias

- Idiomas limitados a alemán e inglés; el rendimiento en castellano u otros idiomas no está documentado y probablemente sea deficiente.
- No se han publicado datos sobre sesgos conocidos, riesgo de alucinación ni evaluaciones de seguridad en la información disponible.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar la model card del modelo base (Bienenelfe 1.1) por si incluye términos adicionales de uso aceptable.
- Dependencia de una versión no fusionada de llama.cpp (PR #32891): en producción esto implica mantener una compilación personalizada y asumir riesgo de cambios en la API.
- No se recomienda ejecución solo en CPU; el rendimiento sería inviable para uso interactivo.
- Las cuantizaciones de muy baja precisión (GSQ-RCO 1.75 bpw) degradan la calidad en varios puntos (hasta −2,6 en Overall), lo que puede afectar tareas de razonamiento complejo.
- No hay información sobre longitud de contexto, parámetros activos ni ventana efectiva, lo que dificulta dimensionar casos de uso con documentos largos.
- El repositorio pesa 416,3 GB; la descarga selectiva de una sola cuantización es imprescindible.

## Enlaces

- Repositorio GGUF: https://huggingface.co/Aleph-Alpha/Kolibri-1.1-GGUF
- Modelo base: https://huggingface.co/Aleph-Alpha/Bienenelfe-1.1
- Blog de Aleph Alpha sobre Bienenelfe 1.1: https://aleph-alpha.com/en/blog/bienenelfe-1-1/
- PR de llama.cpp requerido: https://github.com/ggml-org/llama.cpp/pull/32891
