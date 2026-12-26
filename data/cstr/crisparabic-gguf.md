# cstr/CrispArabic-GGUF

## Resumen

CrispArabic-GGUF es un conjunto de modelos experimentales en formato GGUF publicados por el usuario cstr para el módulo de procesamiento de lenguaje natural en árabe del runtime CrispEmbed. El modelo resuelve tres tareas de etiquetado superficial en árabe: etiquetado POS (POS tagging), etiquetado de entidades (con entidades de un solo token) y puntuación de dependencias (dependency scoring) mediante puntuaciones de adjunción biafines. Se utiliza con el pipeline `token-classification` y su arquitectura es `crisp_ar_v1`.

El aspecto clave que hay que entender antes de nada es que se trata de un artefacto de integración: los cabezales se han entrenado sobre 20 frases escritas a mano por el propio autor y se ofrecen como herramienta para probar el runtime nativo, la tubería de entrenamiento y la cuantización. El autor indica explícitamente que no se ha establecido precisión general, cobertura de dialectos ni idoneidad para producción, y que deben esperarse errores en texto nuevo.

El repositorio pesa 0,0 GB en el Hub y contiene 12 ficheros GGUF repartidos en tres anchos (32, 96 y 192) y cuatro precisiones (F32, F16, Q8_0 y Q4_K); el modelo de pesos más pequeno declara 239.808 parámetros en los metadatos del Hub. Los tres anchos comparten los mismos datos de entrenamiento y los tamaños mayores no tienen una ventaja de precisión demostrada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | crisp_ar_v1 (red de features léxicas hasheadas, prefijos, sufijos y tokens vecinos; capa oculta tanh; tres cabezales de etiquetas; puntuaciones de adjunción biafines) |
| Parametros totales | 239.808 declarados en metadatos del Hub (para el modelo de pesos más pequeno); no disponible por variante de ancho |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | F32, F16, Q8_0, Q4_K (Q4_0 en los cabezales estrechos de las variantes sm y lg por debajo del bloque de 256 elementos) |
| Idiomas soportados | árabe (ar) |
| Licencia | MIT |
| Formato de pesos | GGUF (ggml) |

Tamanos de fichero documentados:

| Variante | Bytes |
|---|---:|
| ar_core_sm-f32.gguf | 139.712 |
| ar_core_sm-f16.gguf | 70.176 |
| ar_core_sm-q8_0.gguf | 37.536 |
| ar_core_sm-q4_k.gguf | 20.128 |
| ar_core_md-f32.gguf | 443.072 |
| ar_core_md-f16.gguf | 221.984 |
| ar_core_md-q8_0.gguf | 118.304 |
| ar_core_md-q4_k.gguf | 72.032 |
| ar_core_lg-f32.gguf | 959.552 |
| ar_core_lg-f16.gguf | 480.416 |
| ar_core_lg-q8_0.gguf | 255.776 |
| ar_core_lg-q4_k.gguf | 135.968 |

## Arquitectura y entrenamiento

La arquitectura `crisp_ar_v1` no es un transformer ni un MoE: construye representaciones mediante features hasheadas de tipo léxico, prefijo, sufijo y token vecino, aplica una capa oculta con activación tanh, y sobre esa representación alimenta tres cabezales de etiquetado (POS, relación y entidad) más una matriz de puntuaciones de adjunción biafines. El decodificador construye un único árbol enraizado a partir de esas puntuaciones. Las entidades de este cabezal cubren un solo token.

El entrenamiento es deliberadamente mínimo: 20 frases escritas a mano por el autor, material original del proyecto, sin pesos de terceros utilizados para ajustar los cabezales. No se documentan número de tokens, composición del dataset, ni etapas de RLHF/DPO. Todo el entrenamiento se orienta a validar la integración del runtime y la tubería de cuantización, no a maximizar exactitud.

## Capacidades

- Etiquetado POS en árabe mediante el primer cabezal de etiquetas.
- Etiquetado de entidades nombradas con alcance de un solo token.
- Puntuación de dependencias y construcción de un árbol de dependencias enraizado único.
- Etiquetado de relaciones entre tokens.
- Integración con el runtime CrispEmbed mediante el módulo opcional de NLP árabe (variable de entorno `CRISPEMBED_ARABIC_NLP=1`).
- Ejecución en CPU con ggml portátil; las mediciones de precisión del autor se realizaron con un solo hilo de inferencia.
- No incluye Camel Morph, diacritizador Ichkil, NER XLM-R ni embeddings E5; cada recurso opcional tiene sus propios términos.
- No dispone de tool calling, modos de razonamiento ni visión.
- No hay soporte multilingüe: únicamente árabe.

## Casos de uso

- Validación de integración del runtime CrispEmbed: ejecutar `crisp-ar --model ar_core_sm-q8_0.gguf` con frases de prueba para comprobar que el módulo árabe opcional carga los cabezales y produce etiquetas POS, entidades y árbol de dependencias.
- Test de la tubería de cuantización: comparar las salidas de F32, F16, Q8_0 y Q4_K sobre el panel de 36 frases para detectar regresiones de decisión por cuantización; Q8_0 preserva todas las decisiones y Q4_K en sm cambia una etiqueta.
- Pruebas de regresión del decodificador de árbol: comprobar que la construcción del árbol enraizado único produce el mismo número de tokens coincidentes (171/171 en F32, F16 y Q8_0) y las mismas frases exactas (36/36).
- Benchmark de portabilidad en CPU: el fichero ar_core_sm-q4_k.gguf de 20.128 bytes permite medir latencia y overhead del runtime en máquinas sin GPU con un hilo de inferencia.
- Evaluación de errores diagnósticos: utilizar precision.json (matrices protegidas, tipos reales de tensor, diagnósticos de error y checksums) para identificar qué matrices degrada cada cuantización y ajustar las protecciones de capa.
- Experimentación académica con modelos de dependencias biafines muy reducidos: estudiar la viabilidad de features hasheadas de prefijo/sufijo para morfología árabe sobre una base controlada de 20 frases.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de referencia (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. Los únicos datos cuantitativos publicados son medidas de precisión de inferencia portable frente al modelo PyTorch sobre un panel de 36 frases (20 de entrenamiento y 16 adicionales):

| Fichero | Bytes | Cos mínima | Tokens coincidentes | Frases exactas |
|---|---:|---:|---:|---:|
| ar_core_sm-f32.gguf | 139.712 | 1,00000000 | 171/171 | 36/36 |
| ar_core_sm-f16.gguf | 70.176 | 1,00000000 | 171/171 | 36/36 |
| ar_core_sm-q8_0.gguf | 37.536 | 0,99998033 | 171/171 | 36/36 |
| ar_core_sm-q4_k.gguf | 20.128 | 0,99409515 | 170/171 | 35/36 |
| ar_core_md-f32.gguf | 443.072 | 1,00000000 | 171/171 | 36/36 |
| ar_core_md-f16.gguf | 221.984 | 0,99999994 | 171/171 | 36/36 |
| ar_core_md-q8_0.gguf | 118.304 | 0,99998218 | 171/171 | 36/36 |
| ar_core_md-q4_k.gguf | 72.032 | 0,99834889 | 171/171 | 36/36 |
| ar_core_lg-f32.gguf | 959.552 | 1,00000000 | 171/171 | 36/36 |
| ar_core_lg-f16.gguf | 480.416 | 1,00000000 | 171/171 | 36/36 |
| ar_core_lg-q8_0.gguf | 255.776 | 0,99999189 | 171/171 | 36/36 |
| ar_core_lg-q4_k.gguf | 135.968 | 0,99741954 | 171/171 | 36/36 |

Advertencia importante: la coincidencia compara la inferencia nativa con el modelo PyTorch, no con anotaciones humanas. Un token coincide si tienen el mismo POS, relación, índice de cabeza y etiqueta de entidad.

## Requisitos de hardware

- VRAM estimada para inferencia: prácticamente nula en GPU. El fichero más grande (ar_core_lg-f32.gguf) ocupa 959.552 bytes, menos de 1 MB, por lo que el modelo cabe en memoria de cualquier CPU.
- GPU recomendadas: no se necesita GPU; las mediciones del autor son sobre ggml CPU portátil con un hilo de inferencia.
- Cabe en cualquier GPU de consumo (RTX 4090, RTX 30xx/40xx, incluso integradas) e igualmente en CPU, Raspberry Pi o entornos embebidos.
- Opciones de despliegue: runtime CrispEmbed con módulo NLP árabe (rama local de desarrollo), lectura directa de GGUF mediante ggml; no hay integración documentada con vLLM, TGI, Ollama ni llama.cpp.
- Latencia y throughput estimados: no disponible en la información proporcionada; no se publican tiempos por frase.

## Comparativa con modelos similares

No se ha proporcionado información sobre modelos comparables (etiquetadores POS/NER/dependencias en árabe ni modelos con arquitectura `crisp_ar_v1`), por lo que la comparación se registra como no disponible. Además, los ficheros no contienen los modelos auxiliares que sí se compararían habitualmente en el ecosistema árabe (Camel Morph, diacritizador Ichkil, XLM-R NER, embeddings E5), que el autor menciona explícitamente como recursos separados con sus propios términos.

## Limitaciones y advertencias

- Entrenado con 20 frases escritas a mano; no hay precisión general demostrada, ni cobertura de dialectos, ni evaluación de idoneidad para producción.
- Se esperan errores sobre texto nuevo; el panel de validación (36 frases) no constituye una evaluación representativa.
- Las métricas de cuantización miden concordancia con el modelo PyTorch, no exactitud frente a anotaciones humanas; la alta coincidencia no implica calidad lingüística.
- Solo árabe; sin soporte multilingüe, sin detección de idioma y sin cobertura de registro coloquial o dialectal.
- Las entidades detectadas están limitadas a un único token; no se manejan entidades multitoken.
- Los tamaños mayores (md, lg) no tienen una ventaja de precisión demostrada; el autor recomienda empezar por ar_core_sm-q8_0.gguf.
- Q4_K en sm cambia una etiqueta en el ejemplo 22 (índice cero); en medium mantiene el cabezal de etiquetas en F16 y la matriz de arcos en Q8_0; los cabezales estrechos de sm y lg usan Q4_0 por estar por debajo del bloque de 256 elementos.
- Licencia MIT para los pesos y el código, con la coexistencia de términos separados para los recursos opcionales (Camel Morph, Ichkil, XLM-R NER, E5), que deben revisarse por separado.
- El módulo NLP árabe del runtime está en una rama de desarrollo local y puede no estar disponible en versiones publicadas.
- No hay datos sobre sesgos, seguridad, ni comportamiento frente a entradas adversarias.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cstr/CrispArabic-GGUF
- Fichero de métricas de precisión: precision.json (en el repositorio del modelo)
