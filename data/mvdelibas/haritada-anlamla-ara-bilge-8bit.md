# mvdelibas/haritada-anlamla-ara-bilge-8bit

## Resumen

Haritada Anlamla Ara · Bilge 8 bit (WebGPU) es una derivación cuantizada a 8 bits del modelo de embeddings de frases BILGEM-AI/Bilge-embedding-1B, publicada por el usuario mvdelibas. Su propósito es ejecutar búsqueda semántica en el navegador mediante WebGPU, codificando consultas de la aplicación "Haritada anlamla ara" (búsqueda con sentido sobre un mapa de quejas o incidencias). El modelo base fue desarrollado por BİLGEM-AI (TÜBİTAK) y está orientado al idioma turco.

La relevancia de esta ficha radica en que muestra un patrón de despliegue en cliente: pesos int8 dispuestos por capas en archivos binarios (`k00.bin` … `k15.bin`) más una tabla de vocabulario separada (`gomme.bin`), de modo que el navegador descarga únicamente las filas necesarias mediante HTTP Range. El repositorio ocupa 1,3 GB y no es una versión oficial de TÜBİTAK BİLGEM: es un trabajo derivado, no aprobado ni verificado por el organismo.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer encoder con atención bidireccional (modelo de embeddings de frases) |
| Parámetros totales | 1B (según el modelo base BILGEM-AI/Bilge-embedding-1B) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | Máximo 64 tokens en el motor incluido; textos más largos se truncan |
| Tipos de cuantización | int8 simétrico por fila en capas lineales y tabla de vocabulario, con escala float32 por fila; RMSNorm en float32 |
| Idiomas soportados | Turco (tr) |
| Licencia | bilge-community-1.0 (TÜBİTAK Bilge Community License Agreement 1.0) |
| Formato de pesos | Binarios por capa (`k00.bin` … `k15.bin`), vocabulario en `gomme.bin`, metadatos y frecuencias RoPE en `genel.bin`; tokenizador sin modificar |

## Arquitectura y entrenamiento

El modelo base es un encoder transformer de 1.000 millones de parámetros con atención bidireccional, diseñado para producir representaciones de frases mediante pooling promedio (incluida la instrucción o prefijo). La derivación no reentrena pesos: aplica cuantización simétrica int8 por fila a las matrices lineales y a las filas de la tabla de vocabulario, mantiene las normas RMSNorm en float32 y precalcula las frecuencias RoPE de estilo llama3, que se almacenan en `genel.bin`.

Los pesos se reorganizan en 16 archivos por capa para permitir carga selectiva y descarga parcial por rangos HTTP. El tokenizador original no se modifica y los prefijos de instrucción del modelo base (`bilge.json` → `onek`) deben aplicarse tal cual. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO en el modelo base.

## Capacidades

- Generación de embeddings de frases en turco para búsqueda semántica y recuperación de información.
- Codificación de consultas cortas (hasta 64 tokens) en el motor de navegador incluido.
- Similitud semántica entre consultas y documentos, con umbralización para detectar elementos fuera del mapa.
- Agrupación y detección de pares de quejas o incidencias equivalentes.
- Ejecución en cliente mediante WebGPU, sin servidor de inferencia.
- Descarga parcial de pesos por HTTP Range para reducir el tráfico inicial.
- No dispone de tool calling, modo de razonamiento, visión ni audio.

## Casos de uso

- Búsqueda semántica en el navegador sobre un catálogo de incidencias del mapa: el modelo codifica la consulta del usuario y la compara con los vectores precalculados de cada capa o elemento, con latencia de aproximadamente 1,6 segundos por búsqueda en una GPU Intel integrada.
- Clasificación de la primera capa relevante: con un 85 % de acierto en primera posición y un 94,2 % en el top 3 en el conjunto de prueba ciego de la aplicación, sirve para enrutar consultas hacia la capa correcta del mapa.
- Filtrado de consultas fuera de alcance: el modelo separa con un 88,3 % de acierto las consultas que no corresponden a ningún elemento del mapa, lo que permite mostrar un mensaje de "sin resultados" en lugar de un falso positivo.
- Detección de duplicados de quejas: agrupa pares de quejas equivalentes con un 80 % de captura (77,5 % en la versión int8) y un 17,5 % de fusiones incorrectas, útil para consolidar incidencias repetidas antes de asignarlas.
- Asistente de búsqueda en aplicaciones cívicas o municipales sin backend de IA: al ejecutarse en WebGPU, evita enviar consultas a un servidor y reduce costes de infraestructura.
- Prototipado de recuperación semántica multilingüe restringida al turco: permite validar pipelines de embeddings en local antes de migrar a un servicio gestionado.

## Benchmarks y rendimiento

Evaluación sobre el conjunto de prueba ciego de la aplicación, con el mismo código para el modelo original en fp32 y esta versión en 8 bits:

| Medición | Original (fp32) | Este repositorio (8 bits) |
|---|---|---|
| Capa correcta en primera posición | 85,0 % | 85,0 % |
| Capa correcta en el top 3 | 95,0 % | 94,2 % |
| Separación de lo que no está en el mapa | 88,3 % | 88,3 % |
| Tema en primera posición | 90,0 % | 90,0 % |
| Tema en el top 3 | 98,2 % | 98,2 % |
| Captura de pares de quejas iguales | 80,0 % | 77,5 % |
| Fusión incorrecta (menor es mejor) | 17,5 % | 17,5 % |

Verificación de equivalencia numérica: el motor de navegador con los pesos int8 se comparó con los vectores producidos por PyTorch en 20 ejemplos, obteniendo una similitud coseno de 1,000000 y ninguna diferencia de tokens. No se han publicado resultados de benchmarks estándar (MMLU, MTEB u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada: alrededor de 1 GB para los pesos int8; el repositorio completo ocupa 1,3 GB.
- GPU recomendadas: cualquier GPU con soporte WebGPU; el autor reporta funcionamiento en una GPU Intel integrada.
- Cabe en GPU de consumo: sí, al estar cuantizado a 8 bits y orientado a WebGPU.
- Opciones de despliegue: motor propio del navegador con WebGPU y carga por HTTP Range; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia: aproximadamente 1,6 segundos por búsqueda en una GPU Intel integrada, según el autor.
- Throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mvdelibas/haritada-anlamla-ara-bilge-8bit | 1B | 64 tokens (motor incluido) | tr | bilge-community-1.0 | Hugging Face, 0 descargas |
| BILGEM-AI/Bilge-embedding-1B | 1B | no disponible | tr | bilge-community-1.0 (según el modelo base) | Hugging Face |
| Otros modelos de embeddings multilingües | no disponible | no disponible | varios | no disponible | no disponible |

La comparación se limita al modelo base, del que esta ficha es una derivación cuantizada; no se dispone de datos de benchmarks de terceros para establecer comparaciones cuantitativas con alternativas de la misma categoría.

## Limitaciones y advertencias

- El motor incluido trunca cualquier texto por encima de 64 tokens, lo que limita consultas y documentos largos.
- La cuantización int8 introduce pérdida de precisión: la captura de pares de quejas baja del 80,0 % al 77,5 % en el conjunto de prueba del autor.
- Los resultados de la tabla proceden únicamente del conjunto de prueba de esta aplicación y no son extrapolables a otros dominios.
- El modelo usa atención bidireccional y pooling promedio con instrucción; es obligatorio aplicar los prefijos del modelo base (`bilge.json` → `onek`) para obtener representaciones correctas.
- El modelo está orientado exclusivamente al turco; no se ha validado su comportamiento en castellano ni en otros idiomas.
- No es una versión oficial de TÜBİTAK ni de TÜBİTAK BİLGEM, y no ha sido aprobada, probada ni verificada por dichos organismos.
- La licencia bilge-community-1.0 impone condiciones de nombre y marca recogidas en `TRADEMARK.md` y `NOTICE`; debe revisarse antes de cualquier uso comercial.
- Riesgo de alucinación y sesgos: no disponible en la información proporcionada.
- El repositorio registra 0 descargas y 0 likes, por lo que no existe validación comunitaria del artefacto.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/mvdelibas/haritada-anlamla-ara-bilge-8bit
- Modelo base: https://huggingface.co/BILGEM-AI/Bilge-embedding-1B
- Licencia Bilge: https://bilge.gov.tr/license
