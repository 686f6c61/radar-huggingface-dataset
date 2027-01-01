# lanshi/variant-case-dora

## Resumen
variant-case-dora es un modelo de clasificación de texto biomédico desarrollado por el usuario lanshi sobre el encoder PubMedBERT (NeuML/pubmedbert-base-embeddings, 768 dimensiones). Implementa dos cabezas independientes que comparten una misma representación documental: `case`, que determina si un texto es un informe o serie de casos clínicos, y `variant`, que determina si el texto reporta una variante genética real (patogénica o positiva). Resuelve el problema de cribado documental a escala en literatura biomédica de PubMed, donde separar estudios de casos y variantes genéticas del resto de tipologías (cohortes, revisiones, métodos, registros, solo resúmenes) requiere un filtrado automático fiable.

El modelo emplea adaptadores DoRA sobre las proyecciones `query` y `value` del encoder congelado, con solo 617.478 parámetros entrenables (0,56 % del total). El pipeline procesa fragmentos de 480 tokens (hasta 12, conservando los dos primeros y distribuyendo el resto de forma equiespaciada) y construye una característica de 1536 dimensiones mediante la concatenación de la media normalizada de todos los fragmentos y la media normalizada de los dos primeros. La versión actual (v8 con ajuste fino en etapa 2 solo de variantes) se promovió el 29 de diciembre de 2026.

Su relevancia reciente estriba en que combina un rendimiento alto en cribado (AP de 0,98-0,99 en `case`, 0,91-0,92 en `variant` sobre holdouts congelados) con un huella de parámetros muy reducida y umbrales calibrados por idioma publicados en archivos de configuración de despliegue para inglés y chino.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder tipo Transformer (PubMedBERT) con adaptadores DoRA sobre `query`/`value` y dos cabezas de clasificación independientes |
| Parametros totales | 110.099.718 (617.478 entrenables, 0,56 %) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Fragmentos de 480 tokens; hasta 12 fragmentos por documento (los dos primeros completos, el resto equiespaciados) |
| Tipos de cuantizacion | No disponible (el repo distribuye `model.safetensors` en precisión de entrenamiento) |
| Idiomas soportados | Incluye cinco idiomas en tags (en, zh, ja, ko, es); configuración y umbrales calibrados para inglés y chino |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (librería pytorch) |

## Arquitectura y entrenamiento
El encoder base `NeuML/pubmedbert-base-embeddings` (768 dimensiones) permanece congelado y sobre él se aplican adaptadores DoRA en las proyecciones `query` y `value`. Cada documento se divide en fragmentos de 480 tokens (máximo 12; se conservan los dos primeros completos y el resto se sueltan de forma equiespaciada a lo largo del texto). Las representaciones por fragmento se combinan en una característica de 1536 dimensiones: `L2(mean_all) ‖ L2(mean_first_2)`, concatenación de la media normalizada de todos los fragmentos con la media normalizada de los dos primeros. Sobre esa característica actúan las cabezas `case` y `variant`, que se publican con una cabeza auxiliar `relevance` eliminada (recortada del checkpoint de entrenamiento de tres tareas; las puntuaciones de `case` y `variant` no cambian). La calibración de temperatura se fija en 0,45 para ambas cabezas en `config.json`.

El entrenamiento de la versión v8 combina una cohorte de 5.982 documentos (v8train = v7 + 500 documentos difíciles/frontera de v3 learn activo). La etapa 2 parte del checkpoint v8 de dos cabezas y solo ajusta las 3.538 filas etiquetadas con variante durante 2 épocas con learning rate 5e-5 y las etiquetas `case` enmascaradas. La comparación etapa 2 frente a v8 tierfocal muestra mejoras pequeñas pero consistentes en variante (OOF AP 0,9374 → 0,9386; gold_v5 AP 0,9059 → 0,9211) y estabilidad en `case` (variación ≤ 0,004). Se probaron alternativas de entrenamiento (reponderación OOF, currículum, top-k MIL, DoRA completo, co-educación de dos redes) y ninguna superó al checkpoint tierfocal. La fusión con BioLink-large, BioLink-base y MedCPT no produjo ganancia significativa en AP de variante.

## Capacidades
- Clasificación binaria de documentos biomédicos en dos ejes independientes: informe/serie de casos (`case`) y presencia de variante genética real (`variant`).
- Cribado a escala de literatura PubMed: distingue informes de casos de cohortes, estudios de cribado, revisiones, métodos, validación y registros.
- Manejo de documentos largos mediante fragmentación en hasta 12 bloques de 480 tokens y agregación de representaciones.
- Detección de variantes positivas (patogénicas) frente a falsos positivos como nombres de genes, paneles o pruebas negativas.
- Soporte multiidioma: inglés con umbrales publicados (0,6014/0,45 o 0,3522 según configuración) y chino con umbrales propios (0,5435/0,5719); también se etiquetan japonés, coreano y español.
- Umbrales de despliegue y política de revisión manual configurables (`config.deploy.json`, `config.deploy_zh.json`, `review_margin` = 0,01).
- Calibración de temperatura específica por cabeza para puntuaciones comparables.

## Casos de uso
- Cribado de PubMed a gran escala: procesar lotes de documentos y filtrar solo los que contienen informes de casos o variantes genéticas, usando los umbrales calibrados (p. ej. `case` 0,6014 / `variant` 0,3522 en inglés) para mantener recall combinado ≥ 0,90.
- Construcción de corpus clínicos: separar automáticamente estudios de casos y series de casos del resto de tipologías para entrenar o evaluar modelos biomédicos.
- Vigilancia de variantes genéticas: detectar en publicaciones si se reporta una variante real (no solo nombres de genes o paneles) y enrutar los positivos a revisión manual.
- Filtrado previo a anotación humana: reducir la cola de documentos que llegan a anotadores usando la puntuación de la cabeza `variant` y una banda de revisión (`review_margin` 0,01).
- Clasificación de resúmenes y documentos largos en pipelines documentales: aprovechar la fragmentación de 12 bloques × 480 tokens para documentos que exceden el contexto típico de PubMedBERT.
- Procesamiento de literatura en chino: aplicar los umbrales específicos (`case` 0,5435 / `variant` 0,5719) en flujos de cribado en ese idioma.
- Integración en servidores de inferencia: al ser un encoder de 110 M parámetros con solo DoRA entrenables, es viable en CPU/GPU modestas para lotes de documentos (no se publican cifras de throughput).

## Benchmarks y rendimiento

Resultados sobre holdouts congelados (`gold_v3`, `gold_v4_v2` y `gold_v5`) con tres semillas y métricas de precisión/recall/F1 a los umbrales desplegados:

| Conjunto | Cabeza | n (positivos) | AP / AUC (3 semillas) | P/R/F1 (seed 42) |
|---|---|---|---|---|
| gold_v3 | case | 200 (41) | 0,9606 ± 0,0047 / 0,9878 | 0,939 / 0,756 / 0,838 @ 0,6014 |
| gold_v3 | variant | 190 (107) | 0,8719 ± 0,0057 / 0,8788 | 0,835 / 0,804 / 0,819 @ 0,45 |
| gold_v4_v2 | case | 399 (223) | 0,9899 ± 0,0012 / 0,9880 | 0,946 / 0,937 / 0,941 @ 0,6014 |
| gold_v4_v2 | variant | 400 (95) | 0,9126 ± 0,0034 / 0,9612 | 0,730 / 0,884 / 0,800 @ 0,45 |
| gold_v5 | case | 199 (111) | 0,9794 ± 0,0058 / 0,9839 | 0,982 / 0,955 / 0,968 @ 0,6014 |
| gold_v5 | variant | 199 (43) | 0,9211 ± 0,0054 / 0,9611 | 0,760 / 0,884 / 0,817 @ 0,45 |

Evaluación en chino (seed 42):

| Conjunto | Cabeza | n (positivos) | AP / AUC | P/R/F1 @ umbral |
|---|---|---|---|---|
| zh random OA | case | 60 (3) | 1,000 / 1,000 | 1,000 / 0,667 / 0,800 @ 0,5435 |
| zh random OA | variant | 59 (2) | 0,667 / 0,965 | 0,333 / 0,500 / 0,400 @ 0,5719 |
| zh case-targeted | case | 59 (59) | una sola clase | 1,000 / 0,881 / 0,937 @ 0,5435 |
| zh case-targeted | variant | 59 (47) | 0,983 / 0,936 | 0,956 / 0,915 / 0,935 @ 0,5719 |

Calibración en muestra de 891 documentos combinados: P/R/F1 = 0,715 / 0,905 / 0,799 con la regla conjunta (case 0,6014 y variant 0,3522). En la muestra de calibración (n=293/298): `case` AP 0,9978/AUC 0,9973, P 0,9755/R 0,9876/F1 0,9815; `variant` AP 0,8594/AUC 0,9435, P 0,6040/R 0,8658/F1 0,7121.

Comparación interna de la etapa 2 frente a v8 tierfocal (5-fold × 3 semillas): OOF variant AP 0,9374 → 0,9386; AUC 0,9508 → 0,9530; gold_v4_v2 0,9103 → 0,9126; gold_v5 0,9059 → 0,9211; gold_v3 0,8758 → 0,8719; `case` estable dentro de ±0,004. No se publican comparaciones contra otros modelos de la misma tarea en la información disponible.

## Requisitos de hardware
- VRAM estimada para inferencia en precisión de entrenamiento (fp32): alrededor de 0,5 GB para pesos (repo de 2,2 GB por artefactos adicionales) más memoria de activaciones por documento (hasta 12 fragmentos de 480 tokens). No se publican cifras de VRAM medidas.
- GPU recomendadas: no disponible; con 110 M parámetros es compatible con GPU consumer como RTX 3090/4090 y con GPUs de centro de datos (A100, H100) sin requisito de memoria alto.
- Cabe en GPU consumer: sí, por tamaño de modelo (no se especifican modelos concretos en la documentación).
- Opciones de despliegue: el repo incluye `load_model.py` autocontenido; al ser un modelo PyTorch con safetensors encaja en servidores de inferencia de clasificación, aunque no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI (no es un modelo generativo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento en tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| lanshi/variant-case-dora | 110 M (617 k entrenables) | 12 × 480 tokens por documento | AP 0,91-0,99 en holdouts ingleses; 0,67-0,98 en chino | Apache-2.0 | Hugging Face |
| NeuML/pubmedbert-base-embeddings | Encoder PubMedBERT de 110 M (no disponible) | No disponible | No disponible | No disponible | Hugging Face (modelo base) |
| BioLink-large / BioLink-base | No disponible | No disponible | No significativa al fusionar en AP de variante | No disponible | No disponible |
| MedCPT | No disponible | No disponible | No significativa al fusionar en AP de variante | No disponible | No disponible |

La información disponible solo documenta que la fusión con BioLink-large, BioLink-base y MedCPT no aportó ninguna ganancia significativa en AP de variante, por lo que no hay métricas comparativas directas de esos modelos en la misma tarea.

## Limitaciones y advertencias
- Alcance del recuento de parámetros sin verificar según la ficha de Hugging Face; no se debe inferir tamaño de pesos ni VRAM a partir de él.
- Los umbrales dependen de la población; hay que recalibrarlos para la tasa de positivos del objetivo (los umbrales ingleses se optimizaron sobre 891 documentos etiquetados y puede haber deriva al cambiar el dominio).
- La evaluación en chino tiene muy pocos positivos en la muestra aleatoria (3 casos y 2 variantes), por lo que las métricas de precisión/recall son inestables.
- El conjunto suplementario enriquecido en variantes (100 documentos, 50 positivos) es más difícil y no se debe agrupar con muestras aleatorias al reportar resultados.
- Riesgo de falsos positivos en `variant`: precisión 0,73-0,76 a los umbrales desplegados en holdouts, con confusión entre nombres de genes, paneles o pruebas negativas y variantes reales. Hay una banda de revisión manual (`review_margin` 0,01).
- Solo se publican umbrales de despliegue para inglés y chino; aunque se etiquetan ja, ko y es, no hay umbrales ni evaluación para esos idiomas.
- Las métricas de relevancia no se incluyen en el artefacto de producción de dos cabezas.
- Licencia Apache-2.0, sin restricciones de uso comercial documentadas por el autor, aunque se recomienda verificar los términos del modelo base.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/lanshi/variant-case-dora
- Modelo base: https://huggingface.co/NeuML/pubmedbert-base-embeddings
- No se dispone de enlaces a paper, blog, repositorio de código o demo adicionales en la información proporcionada.
