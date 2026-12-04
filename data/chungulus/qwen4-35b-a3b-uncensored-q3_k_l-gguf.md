# Chungulus/Qwen4-35B-A3B-Uncensored-Q3_K_L-GGUF

## Resumen

Qwen4-35B-A3B-Uncensored-Q3_K_L-GGUF es una cuantización en formato GGUF del modelo OpenUncensored/Qwen4-35B-A3B-Uncensored, publicada por el usuario Chungulus. Se trata de una versión "uncensored" (sin los alineamientos de rechazo habituales) de un modelo de la familia Qwen4 con arquitectura de mezcla de expertos (MoE), orientada a generación de texto e imagen-a-texto. La cuantización Q3_K_L reduce el peso en disco hasta unos 30,8 GB, lo que permite ejecutarla en hardware de consumo con suficiente memoria, a costa de cierta pérdida de precisión respecto a los pesos originales.

El modelo base declara 35B de parámetros totales con aproximadamente 3B activos por token (de ahí el sufijo A3B), lo que lo sitúa en la categoría de MoE eficientes: alto conocimiento almacenado pero coste de inferencia bajo por token. La ficha del repositorio indica que la cuantización se generó directamente con llama.cpp y que conserva el embedding n-gram original de Qwen4 en un fichero separado (fichero PLE) para permitir su colocación independiente en disco. Incluye además un proyector multimodal (mmproj) en F16 para entrada de imágenes.

Es relevante ahora porque combina tres tendencias: modelos MoE de gran tamaño con activación reducida, cuantizaciones GGUF listas para llama.cpp y variantes sin censura para investigación. No obstante, el repositorio presenta cero descargas y un único "like" en el momento de la consulta, y la información técnica publicada por el autor es mínima: no hay datos de entrenamiento, benchmarks ni idiomas declarados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) tipo transformer, según nomenclatura Qwen4; detalles no disponibles |
| Parametros totales | 20.480.458.752 (dato real de safetensors del modelo base); la etiqueta del nombre indica 35B, discrepancia no aclarada por el autor |
| Parametros activos | Aproximadamente 3B por token (según sufijo A3B); cifra exacta no disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q3_K_L (este repo); el modelo base admite otras cuantizaciones GGUF no listadas aquí |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (3 shards) + fichero PLE separado (Q4_0) + mmproj F16 para visión |

## Arquitectura y entrenamiento

La información disponible confirma que el modelo base es un MoE de la familia Qwen4 con 35B de parámetros nominales y unos 3B activos, e incluye un componente de embedding n-gram propio de Qwen4 que el cuantizador ha extraído a un fichero independiente (ple-...-Q4_0.gguf). Este detalle sugiere que el modelo base incorpora algún mecanismo de embedding n-gram (posiblemente para recuperación o decodificación asistida), aunque el autor no documenta su función exacta.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, el uso de RLHF/DPO ni las técnicas de alineación aplicadas. La variante "Uncensored" del modelo base implica, por convención en la comunidad, la eliminación o reducción de los mecanismos de rechazo, pero no hay documentación técnica que detalle el proceso. La cuantización Q3_K_L se generó con llama.cpp (commit 59b7165) y el autor afirma haber verificado codificaciones de tensores, estructura de ficheros y digests SHA-256.

## Capacidades

- Generación de texto en modo conversacional y de razonamiento (el ejemplo de la model card usa `--reasoning off`, lo que indica que existe un modo de razonamiento activable).
- Entrada de imagen (pipeline image-text-to-text) mediante el proyector mmproj en F16, con soporte de `--image` en llama-cli.
- Capacidad multilingüe: no documentada; los idiomas no están declarados.
- Tool calling / function calling: no documentado en la información disponible.
- Soporte de agentes y razonamiento multi-paso: no documentado; la presencia de un modo de razonamiento sugiere capacidad, pero sin confirmación.
- Variante sin censura: menor probabilidad de rechazos ante peticiones sensibles, orientada a investigación.
- Embedding n-gram propio de Qwen4 conservado en fichero separado.

## Casos de uso

- Investigación sobre alineación y censura: comparar el comportamiento del modelo "uncensored" frente a la versión alineada de Qwen4 en tareas de evaluación de seguridad, midiendo tasas de rechazo y contenido generado.
- Despliegue local en estación de trabajo: con ~30,8 GB en disco y cuantización Q3_K_L, puede ejecutarse en llama.cpp sobre equipos con 32-48 GB de RAM/VRAM unificada, útil para prototipos sin conexión.
- Análisis de imágenes con descripción textual: usar el mmproj F16 para tareas de captioning, extracción de información de capturas o clasificación visual básica en entornos locales.
- Generación de texto creativo sin filtros: redacción de ficción, guiones o contenido editorial donde los rechazos del modelo alineado resultan limitantes, siempre con revisión humana.
- Evaluación de cuantizaciones: estudiar la degradación de calidad de Q3_K_L frente a Q4/Q5/Q8 en un MoE de 35B con 3B activos, útil para decidir el compromiso tamaño/calidad en producción.
- Experimentación con embeddings n-gram: aprovechar el fichero PLE separado para investigar el impacto del componente n-gram en tareas de recuperación o generación asistida.
- Base para fine-tuning ligero: aunque el formato GGUF no es ideal para entrenamiento, sirve como referencia de comportamiento antes de adaptar los pesos originales en safetensors.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada: ~30,8 GB para los pesos Q3_K_L, más el fichero PLE (Q4_0) y el mmproj F16; presupuesto realista de 34-40 GB de memoria total si se carga visión.
- GPU recomendadas: A100 40/80 GB, H100, RTX A6000 48 GB; en consumer, RTX 4090 24 GB no basta para cargar todo en VRAM, pero puede funcionar con offloading parcial a RAM del sistema.
- Cabe en consumer GPU: solo con memoria unificada (Apple Silicon con 48-64 GB, AMD Strix Halo con 64-128 GB) o mediante offloading CPU+GPU en llama.cpp.
- Opciones de despliegue: llama.cpp (llama-cli, llama-server), Ollama (importando el GGUF), y potencialmente otros runners compatibles con GGUF; vLLM y TGI no soportan GGUF de forma nativa sin conversión.
- Latencia y throughput: no disponibles; al ser MoE con ~3B activos, se espera un throughput por token bajo comparado con modelos densos del mismo tamaño total, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored (Q3_K_L, este repo) | 35B nominales / ~3B activos | No disponible | Apache 2.0 | GGUF | Cuantización de comunidad, sin benchmarks |
| Qwen4-35B-A3B (base, si existe versión oficial) | 35B / ~3B activos | No disponible | Apache 2.0 (según Qwen) | Safetensors/GGUF | Modelo original alineado; referencia de comparación |
| Modelos MoE de ~30-40B con ~3B activos de otras familias (p. ej. variantes tipo Mixtral/DeepSeek) | ~30-40B / ~3B activos | 32K-128K típicamente | Variables | Safetensors/GGUF | Comparación cualitativa; datos concretos no disponibles |

No se dispone de datos verificables de benchmarks ni de especificaciones del modelo base oficial que permitan una comparación numérica rigurosa.

## Limitaciones y advertencias

- Discrepancia entre el nombre (35B) y el recuento real de safetensors (20,48B): conviene verificar la arquitectura real antes de dimensionar hardware.
- Modelo "uncensored": mayor riesgo de generar contenido dañino, sesgado o inexacto; requiere filtros externos y revisión humana en producción.
- Riesgo de alucinación elevado por falta de documentación sobre entrenamiento y alineación.
- Idiomas no declarados; el rendimiento multilingüe es incierto.
- Contexto máximo no documentado; no asumir ventanas largas sin pruebas.
- Cuantización Q3_K_L: pérdida de calidad notable frente a Q4/Q5/Q8, especialmente en razonamiento y código.
- Repositorio con 0 descargas y 1 like: sin validación comunitaria; los digests SHA-256 los aporta el propio autor, no un tercero.
- Licencia Apache 2.0 permite uso comercial, pero la responsabilidad legal sobre el contenido generado por una variante sin censura recae en el desplegador.
- El pipeline declarado es image-text-to-text, pero la calidad de visión del mmproj F16 no está evaluada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Chungulus/Qwen4-35B-A3B-Uncensored-Q3_K_L-GGUF
- Modelo base: https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored
- Revisión concreta del modelo base usada: https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored/tree/5b438b32b6332ddaafd8ce9a61ff52c86c2dfcff
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Commit de llama.cpp usado: https://github.com/ggml-org/llama.cpp/tree/59b716523f1ba73be12a9f0f51eb4c072b7fa523
