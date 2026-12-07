# ItsnotAilabs/AlphaFold-Embed-8M

## Resumen

AlphaFold-Embed-8M es un modelo compacto de representación de secuencias de proteínas desarrollado por ItsnotAilabs (la model card menciona también MedinaMemorySystems) mediante ajuste fino del modelo base ESM-2 de 8 millones de parámetros (`facebook/esm2_t6_8M_UR50D`). Su propósito es predecir propiedades estructurales directamente a partir de la secuencia primaria de aminoácidos: confianza estructural por residuo (pLDDT), detección de fronteras de dominios y puntuación de desorden intrínseco, sin necesidad de generar coordenadas 3D completas.

El modelo se apoya en la arquitectura ESM-2 (transformer encoder de 6 capas, 20 cabezas de atención y dimensión oculta de 320), a la que se añade una cabeza personalizada de predicción de contactos adaptada a regresión de pLDDT. Con 21.445.201 parámetros reales según safetensors y una ventana de 1024 residuos, está pensado para escenarios donde el coste computacional de un predictor estructural completo (como AlphaFold2) es prohibitivo: cribado masivo de secuencias, anotación funcional a gran escala o búsqueda de homología estructural compatible con Foldseek.

Su relevancia actual radica en la combinación de tamaño mínimo (inferencia en CPU en decenas de milisegundos), licencia Apache 2.0 permisiva para uso comercial y un pipeline de extracción de características estándar en `transformers`. No obstante, las métricas publicadas son estimaciones no verificadas del autor y el modelo no sustituye a predictores estructurales de alta fidelidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder ESM-2 con cabeza de predicción de contactos adaptada a regresión pLDDT |
| Parametros totales | 21.445.201 (según safetensors); la model card declara 8M |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 1024 residuos (tokens) |
| Tipos de cuantizacion | FP32, FP16, INT8, GGUF/Q4_K_M |
| Idiomas soportados | en (inglés; la entrada real son secuencias de aminoácidos) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors; la model card menciona compatibilidad PyTorch/ONNX |
| Capas | 6 |
| Cabezas de atención | 20 |
| Dimensión oculta | 320 |
| Embeddings posicionales | Aprendidos |
| Modelo base | facebook/esm2_t6_8M_UR50D |
| Pipeline | feature-extraction |
| Tamaño del repositorio | 0.1 GB |

## Arquitectura y entrenamiento

El modelo parte de ESM-2, un transformer encoder bidireccional especializado en secuencias de proteínas. La variante utilizada tiene 6 capas, 20 cabezas de atención, dimensión oculta de 320 y embeddings posicionales aprendidos, con un máximo de 1024 tokens de entrada. Sobre esta base se incorpora una cabeza de predicción de contactos adaptada para regresión de pLDDT por residuo, lo que permite obtener una estimación de confianza estructural sin decoder ni generación de coordenadas.

El ajuste fino emplea los datasets UniRef50, AlphaFold DB y DisProt, según declara el autor. UniRef50 aporta diversidad de secuencias, AlphaFold DB proporciona las etiquetas de pLDDT y fronteras de dominios, y DisProt las anotaciones de desorden intrínseco. La model card no detalla el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas de RLHF o DPO (poco habituales en modelos de representación biológica). Tampoco se documenta ninguna innovación de decodificación especulativa ni atención lineal; la eficiencia proviene del reducido tamaño del modelo.

## Capacidades

- Extracción de embeddings por residuo y por secuencia para proteínas en formato de aminoácidos estándar.
- Predicción de pLDDT por residuo (regresión) sin generar estructura 3D.
- Detección de fronteras de dominios proteicos (token classification).
- Puntuación de desorden intrínseco por residuo.
- Resolución de identificadores UniProt según la model card.
- Generación de embeddings de homología estructural compatibles con Foldseek.
- Integración con `transformers` y Biopython para pipelines bioinformáticos.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: es un modelo de extracción de características, no un modelo generativo conversacional.
- Capacidad multilingüe no aplicable; la entrada es una cadena de aminoácidos.

## Casos de uso

- Cribado masivo de proteomas: procesar decenas de miles de secuencias en CPU para priorizar candidatos por pLDDT estimado antes de lanzar predicciones estructurales completas con AlphaFold2 o ESMFold, gracias a su latencia de 15 ms por secuencia en FP32.
- Anotación de dominios a escala: detectar fronteras de dominios en secuencias nuevas con un F1 declarado de 0.78, útil para pipelines de anotación funcional automática en bases de datos genómicas.
- Priorización de regiones desordenadas: puntuar el desorden intrínseco (AUC 0.91 en DisProt) para seleccionar dianas en estudios de proteínas intrínsecamente desordenadas o para descartar regiones en cristalografía.
- Búsqueda de homología estructural: generar embeddings compatibles con Foldseek para recuperar estructuras similares sin disponer de coordenadas 3D, acelerando búsquedas en repositorios como PDB o AlphaFold DB.
- Filtrado previo en diseño de proteínas: descartar diseños generados con baja confianza estructural estimada antes de validación experimental, reduciendo costes de síntesis y ensayo.
- Enriquecimiento de bases de datos: precalcular embeddings por residuo para millones de secuencias y servirlos en un servicio de búsqueda semántica de proteínas o en un sistema de recomendación de dianas.
- Docencia y prototipado: ejecutar el modelo en portátil sin GPU (INT8, ~8 MB, 8 ms por secuencia) para demostrar conceptos de representación proteica en cursos de bioinformática.

## Benchmarks y rendimiento

Datos declarados por el autor en la model card; las métricas figuran como no verificadas (`verified: false`).

| Tarea / benchmark | Métrica | Resultado |
|---|---|---|
| Predicción de pLDDT (AlphaFold DB) | MAE | 5.2 |
| Detección de fronteras de dominios (AlphaFold DB) | F1 | 0.78 |
| Puntuación de desorden intrínseco (DisProt) | AUC | 0.91 |
| CASP15 GDT-TS | Correlación de Pearson | 0.83 |
| pLDDT empírico | MAE | 24.9567 |
| Throughput de procesamiento de secuencias | seq/s | 5.01 |

Nota: la model card presenta estos valores como estimados y existe una discrepancia interna entre el MAE de pLDDT de 5.2 y el MAE empírico de 24.9567, que conviene tener en cuenta antes de usar las cifras en producción. No se han publicado comparaciones con modelos alternativos en la información disponible.

## Requisitos de hardware

- VRAM estimada: ~32 MB en FP32, ~16 MB en FP16, ~8 MB en INT8 y ~5 MB en GGUF/Q4_K_M.
- Cabe en cualquier GPU consumer, incluida una GTX 1050 o una iGPU moderna; también funciona en CPU.
- GPU recomendadas: no requiere GPU dedicada; una T4 es suficiente (3 ms por secuencia en FP16). Para lotes grandes, cualquier GPU con más de 4 GB de VRAM es adecuada.
- Opciones de despliegue: `transformers` (PyTorch), exportación a ONNX según la model card, y llama.cpp/Ollama para el formato GGUF mencionado (aunque la disponibilidad real del GGUF no está confirmada en el repositorio).
- Latencia declarada: 15 ms/seq en CPU FP32, 5 ms/seq en T4 FP32, 6 ms/seq en CPU con Q4_K_M.
- Throughput declarado: 5.01 secuencias por segundo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea principal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AlphaFold-Embed-8M | 21,4M (declara 8M) | 1024 residuos | Embeddings + pLDDT + dominios + desorden | Apache 2.0 | Hugging Face |
| facebook/esm2_t6_8M_UR50D | 8M | 1024 residuos | Embeddings de proteínas | MIT | Hugging Face |
| facebook/esm2_t12_35M_UR50D | 35M | 1024 residuos | Embeddings de proteínas | MIT | Hugging Face |
| ESMFold | ~690M | ~1024 residuos | Predicción de estructura 3D | MIT | Hugging Face / código |

La ventaja diferencial frente a los ESM-2 originales es la cabeza específica para pLDDT, dominios y desorden; frente a ESMFold, el coste computacional es órdenes de magnitud menor a cambio de no producir coordenadas 3D. No se dispone de comparativas de rendimiento publicadas frente a estas alternativas.

## Limitaciones y advertencias

- Las métricas de la model card están marcadas como no verificadas y presentan inconsistencias internas (MAE de pLDDT 5.2 frente a MAE empírico 24.9567).
- El modelo no genera coordenadas 3D; sus predicciones estructurales son indirectas y deben validarse experimentalmente.
- Longitud máxima de 1024 residuos; las proteínas más largas requieren truncamiento o procesamiento en fragmentos solapados, lo que puede distorsionar predicciones en los extremos.
- Las predicciones de desorden en péptidos de menos de 20 aminoácidos pueden ser menos fiables, según la propia model card.
- Posibles sesgos derivados de UniRef50 y AlphaFold DB, con sobrerrepresentación de proteínas bien caracterizadas y sesgo hacia organismos modelo.
- Riesgo de alucinación estructural: el modelo puede asignar alta confianza a regiones sin estructura experimental conocida.
- Aviso de bioseguridad: el autor recomienda seguir directrices institucionales al predecir estructuras de organismos patógenos.
- Licencia Apache 2.0 permite uso comercial, pero no hay garantías de exactitud ni soporte del autor.
- El repositorio tiene muy poca tracción (53 descargas, 0 likes) y la model card mezcla identificadores de autor (`ItsnotAilabs` en el ID, `MedinaMemorySystems` en el README), lo que aconseja verificar la procedencia antes de adoptarlo en producción.

## Enlaces

- Hugging Face: https://huggingface.co/ItsnotAilabs/AlphaFold-Embed-8M
- Modelo base: https://huggingface.co/facebook/esm2_t6_8M_UR50D
- Paper ESM-2 / ESMFold (Lin et al., 2022): https://www.biorxiv.org/content/10.1101/2022.07.20.500902v1
- AlphaFold DB: https://alphafold.ebi.ac.uk/
- UniRef50: https://www.uniprot.org/help/uniref
- DisProt: https://disprot.org/
- Foldseek: https://github.com/steineggerlab/foldseek
- Transformers: https://huggingface.co/docs/transformers
