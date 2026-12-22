# mowly-ai/mowly-veil

## Resumen

Mowly Veil (Portuguese) v1 es un clasificador de tokens de 14,5 MB en cuantización de 4 bits, desarrollado por Mowly (mowly.ai) bajo el nombre de trabajo smowly-pii, que detecta datos personales en decisiones judiciales en portugués. Se basa en mMiniLMv2-L6-H384, un transformer de 6 capas y dimensión oculta 384 destilado de XLM-R Large, y está pensado para ejecutarse en el propio navegador mediante transformers.js, de modo que un documento pueda pseudonimizarse sin salir del equipo del usuario.

El modelo etiqueta 14 tipos de entidad con esquema BIOES (persona, organización, dirección, correo, teléfono, fecha de nacimiento/muerte/matrimonio, número de identificación, número fiscal, datos financieros, tarjeta de crédito, identificador legal, matrícula, licencia profesional y URL) y se entrenó exclusivamente con documentos sintéticos. En un conjunto de prueba congelado de 150 decisiones reales de Portugal y Macau deja sin enmascarar el 0,88 % de los caracteres de datos personales, frente al 10,65 % de Microsoft Presidio y el 11,83 % de GLiNER multi PII v1.

Su relevancia actual radica en la combinación de tamaño mínimo (14,5 MB en ONNX q4), ejecución local sin envío de datos a terceros y un enfoque de entrenamiento con datos sintéticos que evita exponer información personal real durante el desarrollo, un requisito habitual en flujos sujetos al RGPD.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer encoder (mMiniLMv2-L6-H384, destilado de XLM-R Large); 6 capas, dimensión oculta 384 |
| Parámetros totales | No disponible (el repositorio ocupa 0,1 GB; el modelo exportado en q4 pesa 14,5 MB y en precisión completa 91,5 MB) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 tokens; las entradas más largas deben dividirse en ventanas |
| Tipos de cuantización | 4 bits (onnx/model_q4.onnx, 14,5 MB) y precisión completa (onnx/model.onnx, 91,5 MB); el modelo q4 coincide con el de precisión completa en el 99,84 % de los tokens |
| Idiomas soportados | Portugués (pt) únicamente |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (exportado desde transformers.js); vocabulario podado de 250.002 a 31.178 piezas |

## Arquitectura y entrenamiento

El modelo es un encoder transformer de 6 capas con dimensión oculta 384, obtenido por destilación de XLM-R Large (mMiniLMv2-L6-H384). Sobre esa base se realiza una clasificación de tokens con etiquetas BIOES para 14 tipos de entidad. La etiqueta `MEDICAL` existe en el mapa de etiquetas por compatibilidad, pero no se entrenó en esta versión.

El entrenamiento se hizo solo con datos sintéticos: 23.102 documentos legales en portugués (15.250 de Portugal y 7.852 de Macau). Un modelo de lenguaje generó cada documento con tokens de hueco en lugar de datos personales, y un programa rellenó esos huecos con valores generados (dígitos de control válidos para NIF, NIPC, tarjeta de ciudadano, tarjeta de residente de Macau e IBAN), registrando los desplazamientos exactos. Se añadió aumentación no basada en modelo con texto inocuo que el modelo no debe enmascarar. El ajuste fino fue de 1 época, tasa de aprendizaje 8e-5, tamaño de lote 16 y 3 semillas, con selección únicamente sobre validación.

## Capacidades

- Detección de datos personales en texto legal en portugués mediante etiquetado BIOES de 14 tipos de entidad.
- Entidades cubiertas: PERSON, ORGANIZATION, ADDRESS, EMAIL, PHONE, DATE (nacimiento, muerte, matrimonio), ID_NUMBER, FISCAL_NUMBER, FINANCIAL, CREDIT_CARD_NUMBER, LEGAL_ID (números de caso y registro), LICENCE_PLATE, PROFESSIONAL_LICENCE y URL.
- Pseudonimización y anonimización de documentos antes de compartirlos o enviarlos a servicios externos.
- Ejecución local en navegador o Node con transformers.js, y en Python con onnxruntime.
- No cubre datos de salud ni lesiones (la etiqueta `MEDICAL` no se entrenó).
- No soporta otros idiomas distintos del portugués.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni multimodalidad.

## Casos de uso

- Pseudonimización de decisiones judiciales en el propio dispositivo: el modelo procesa el texto en ventanas de 512 tokens y permite enmascarar nombres, NIF, direcciones y números de caso antes de compartir el documento, sin enviar datos a un servidor externo.
- Cumplimiento del RGPD en flujos documentales: al ejecutarse en el navegador con transformers.js, se puede integrar en formularios o visores web para anonimizar texto legal antes de almacenarlo o remitirlo a terceros.
- Preprocesado para entrenamiento o análisis de corpus legales: se usa para eliminar datos personales de colecciones de sentencias antes de construir conjuntos de datos o realizar estudios estadísticos.
- Revisión previa a la publicación de resoluciones: como paso automático en pipelines de publicación de documentos judiciales, con revisión humana posterior en documentos sensibles.
- Integración en herramientas de escritorio o extensiones de navegador: el tamaño de 14,5 MB en q4 permite incluirlo en aplicaciones cliente sin dependencias de GPU.
- Filtrado de datos en pipelines de Python con onnxruntime: se carga el modelo y el tokenizador desde el repositorio y se aplica sobre lotes de documentos para marcar entidades antes de un proceso downstream.
- Detección de identificadores fiscales y bancarios (NIF, NIPC, IBAN, tarjeta de crédito) en documentos financieros o administrativos en portugués, aprovechando que el entrenamiento usó dígitos de control válidos.

## Benchmarks y rendimiento

Conjunto de prueba congelado de 150 decisiones recientes (100 de Portugal, DGSI; 50 de Macau, en portugués), nunca usado durante el desarrollo. Tasas a nivel de carácter sobre datos de las partes; intervalos bootstrap del 95 % sobre decisiones.

| Sistema | Datos personales sin enmascarar | Otro texto enmascarado |
|---|---|---|
| Mowly Veil (este modelo, 4 bits) | 0,88 % [0,25–1,62] | 0,88 % [0,69–1,07] |
| Microsoft Presidio (spaCy pt_core_news_lg) | 10,65 % | 8,83 % |
| spaCy pt_core_news_lg | 11,06 % | 7,53 % |
| GLiNER multi PII v1 | 11,83 % | 4,46 % |
| newmean | 13,14 % | 3,49 % |

Pruebas secundarias (fallo / exceso): test_v4 (150 decisiones) 3,07 % / 1,01 %; test_v3 (148) 2,41 % / 0,83 %. En test_v4 la diferencia de tasa de fallo frente a GLiNER y Presidio no es estadísticamente significativa, pero sí lo es su enmascaramiento excesivo. Recuperación de entidades en el mismo conjunto: 99,8 % (1.031 de 1.033). La salida completa, por fuente y en dos conjuntos de prueba secundarios, está en `benchmark.txt` del repositorio.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 14,5 MB en q4 y 91,5 MB en precisión completa, el modelo cabe en CPU y en memoria de cualquier dispositivo.
- GPU recomendadas: no se especifican; el diseño está orientado a ejecución en navegador y CPU mediante ONNX.
- Cabe en GPU de consumo: sí, por tamaño; no se documentan requisitos concretos.
- Opciones de despliegue: transformers.js en navegador o Node (con `dtype: "q4"`) y onnxruntime en Python.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Enfoque | Datos personales sin enmascarar | Otro texto enmascarado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mowly Veil (4 bits) | Clasificador de tokens ONNX, 14,5 MB, portugués | 0,88 % | 0,88 % | Apache 2.0 | Hugging Face (transformers.js) |
| Microsoft Presidio (spaCy pt_core_news_lg) | Pipeline de anonimización con spaCy | 10,65 % | 8,83 % | No disponible | No disponible |
| spaCy pt_core_news_lg | Modelo NER de spaCy en portugués | 11,06 % | 7,53 % | No disponible | No disponible |
| GLiNER multi PII v1 | Modelo NER zero-shot multilingüe | 11,83 % | 4,46 % | No disponible | No disponible |

## Limitaciones y advertencias

- No detecta datos de salud ni lesiones: la etiqueta `MEDICAL` está en el mapa pero no se entrenó; los datos de salud quedan fuera del alcance de la v1.
- Solo cubre portugués; otros idiomas están planificados para versiones futuras.
- Las entradas de más de 512 tokens deben dividirse en ventanas, lo que puede afectar a entidades que crucen el límite.
- En documentos sensibles se recomienda revisión humana de la salida antes de compartirla.
- El modelo se entrenó solo con documentos sintéticos; el rendimiento en dominios distintos del legal portugués no está documentado.
- En test_v4 la diferencia de tasa de fallo frente a GLiNER y Presidio no es estadísticamente significativa, aunque el enmascaramiento excesivo sí lo es.
- La revisión por profesionales legales del conjunto de evaluación está en curso según la model card.
- No se documentan sesgos específicos ni riesgos de alucinación (es un clasificador de tokens, no un generador).

## Enlaces

- Hugging Face: https://huggingface.co/mowly-ai/mowly-veil
- White paper (portugués, PDF): https://huggingface.co/mowly-ai/mowly-veil/resolve/main/mowly-veil-white-paper-pt.pdf
- White paper (inglés, PDF): https://huggingface.co/mowly-ai/mowly-veil/resolve/main/mowly-veil-white-paper-en.pdf
- Página de investigación: https://www.mowly.ai/research/mowly-veil
- Documentación de transformers.js: https://huggingface.co/docs/transformers.js
- Modelo base: https://huggingface.co/nreimers/mMiniLMv2-L6-H384-distilled-from-XLMR-Large
