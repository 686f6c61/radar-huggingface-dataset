# ehsan0007/Sym2CWE-E5

## Resumen
Sym2CWE-E5 es un modelo de embeddings de frases de 768 dimensiones entrenado para emparejar sintomas de seguridad en ingles con descripciones de debilidades CWE (Common Weakness Enumeration). Lo desarrolla ehsan0007 (Shamim Ehsan y colaboradores, segun la firmas del articulo) y se presenta como el componente de ajuste fino del trabajo "Sym2CWE: Validation-Guided Hierarchical Contrastive Fine-Tuning for Symptom-to-Weakness Retrieval".

Parte de `intfloat/e5-base`, un transformer tipo BERT con 109.482.240 parametros, y se exporta en formato sentence-transformers, lo que permite usarlo directamente para recuperacion semantica y similitud de frases. La relevancia actual radica en que convierte la clasificacion manual de sintomas de vulnerabilidad en CWE en un problema de recuperacion vectorial: dado un sintoma en lenguaje natural devuelve los CWE mas probables como sugerencias ordenadas.

El autor advierte explicitamente de que los resultados deben tratarse como sugerencias de recuperacion que requieren revision humana, y que no se reclama ninguna puntuacion sobre el benchmark CVE limpiado enlazado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer BERT (base_model: intfloat/e5-base) |
| Parametros totales | 109.482.240 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 256 tokens segun el uso guardado; el evaluador historico usaba una ruta de recuperacion de 512 tokens |
| Tipos de cuantizacion | no disponible (pesos en bfloat16/float16 propios de safetensors; soporte de cuantizacion segun la libreria de despliegue) |
| Idiomas soportados | en |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Dimensiones del embedding | 768 |
| Pooling | mean pooling con normalizacion |
| Libreria | sentence-transformers |
| Tamano del repo | 0,4 GB |

## Arquitectura y entrenamiento
Arquitectura de encoder transformer BERT heredada de `intfloat/e5-base`, de 109,5 millones de parametros, con una cabeza de embedding de 768 dimensiones y pooling por media con normalizacion L2. No hay componentes MoE, SSM ni hibridos; la innovacion no esta en la arquitectura sino en el procedimiento de ajuste fino contrastivo.

El entrenamiento se realizo con MultipleNegativesRankingLoss durante cuatro epocas, batch de 16 por dispositivo, acumulacion de gradientes de 2, learning rate de 2e-5, warmup ratio de 0,1 y precision FP16. El conjunto de entrenamiento combina 2.294 pares CWE adyacentes dirigidos y 2.300 positivos adicionales seleccionados por similitud (distancias medidas entre 6 y 10), lo que da un total de 4.594 ejemplos. El procedimiento se describe como ajuste fino contrastivo jerarquico guiado por validacion. La evaluacion historica de la ejecucion 2300 registro 1.061 aciertos en el top 50 sobre 1.824 consultas originales (58,17%), seleccionadas mediante ese mismo conjunto de validacion. No se registro un hash historico de pesos junto a las predicciones.

## Capacidades
- Generacion de embeddings de texto en ingles con dimension 768 para recuperacion densa y similitud semantica.
- Recuperacion de descripciones de CWE a partir de sintomas de ciberseguridad expresados en lenguaje natural.
- Prefijos de tarea al estilo E5: "query:" para consultas y "passage:" para documentos.
- Normalizacion de embeddings para usar producto escalar como similitud coseno.
- Integracion en pipelines de sentence-transformers y en motores de text-embeddings-inference (etiqueta endpoints_compatible).
- No incluye tool calling, modo de razonamiento, vision, audio ni capacidades de generacion de texto.

## Casos de uso
- Clasificacion asistida de sintomas de vulnerabilidad: dada una descripcion libre de un sintoma (por ejemplo, una observacion de analisis estatico o un informe de un tester), el modelo genera el embedding de la consulta y devuelve los CWE mas proximos ordenados por similitud coseno, para que un analista revise y confirme la asignacion.
- Enriquecimiento de informes de vulnerabilidad: en un pipeline de triaje de CVEs, se incrustan las descripciones de CWE como pasajes una sola vez y se consulta con el sintoma; el top 50 (donde el autor valido un 58,17% de aciertos sobre 1.824 consultas) alimenta un ranking intermedio antes de la revision manual.
- Deduplicacion y agrupacion de informes duplicados: los embeddings de sintomas permiten agrupar tickets o hallazgos de seguridad semanticamente equivalentes aunque no compartan literalidad.
- Busqueda semantica sobre bases de conocimiento de debilidades: indice vectorial sobre descripciones CWE para que equipos de desarrollo consulten debilidades conocidas con lenguaje propio.
- Automatizacion de etiquetado en herramientas SAST/DAST: como etapa de recuperacion previa a un revisor humano en pipelines CI/CD, reduciendo el abanico de CWE candidatos antes de asignar severidad.
- Generacion de conjuntos de datos de entrenamiento: los vecinos recuperados (positivos medidos a distancia 6-10) pueden servir como fuente de pares positivos para otros clasificadores de debilidades, respetando la licencia del dataset.

## Benchmarks y rendimiento
No figura en la informacion disponible una tabla de benchmarks estandar (MMLU, HumanEval, GSM8K u otros). El unico dato de rendimiento publicado es la evaluacion interna de recuperacion: 1.061 aciertos en top 50 sobre 1.824 consultas originales (58,17%) en la ejecucion 2300, con seleccion guiada por el propio conjunto de validacion. El autor no reclama ninguna puntuacion sobre el benchmark CVE limpiado enlazado.

## Requisitos de hardware
- VRAM estimada: inferior a 1 GB en FP16 para los 109,5 millones de parametros (aproximadamente 0,22 GB de pesos mas activaciones y el almacenamiento del indice). El repositorio ocupa 0,4 GB en disco.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM libre es suficiente; en la practica funciona en CPU, en portatiles y en GPU de consumo como RTX 3060, RTX 4090 o superiores.
- Cabe sin problema en GPU de consumo: si, dado el tamano de encoder BERT-base.
- Opciones de despliegue: sentence-transformers, text-embeddings-inference (etiqueta endpoints_compatible), y conversiones a ONNX o llama.cpp/GGUF mediante herramientas de la comunidad (no suministradas en el repositorio).
- Latencia y throughput: no disponible en la informacion proporcionada; por el tamano del modelo se espera una latencia del orden de milisegundos por codificacion en GPU moderna, pero no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Sym2CWE-E5 | 109.482.240 | 256 tokens (evaluador historico 512) | Sintomas a CWE en ingles | no disponible | Hugging Face, 0 descargas, 0 likes |
| intfloat/e5-base (base) | 109,5 M aprox. | 512 tokens | Embeddings genericos multilingues/generalistas | MIT segun el modelo base (no confirmado en la ficha) | Ampliamente usada |
| Sentence-transformers all-MiniLM-L6-v2 | 22,7 M | 256-512 tokens | Embeddings generalistas rapidos | Apache 2.0 | Ampliamente usada |

La comparativa cuantitativa de rendimiento frente a los alternativos no esta disponible, ya que no se han publicado resultados del modelo en benchmarks publicos. La diferencia practica con e5-base es el ajuste contrastivo aplicado sobre pares CWE y la convencion de prefijos "query:"/"passage:".

## Limitaciones y advertencias
- Sesgos conocidos: no hay un analisis de sesgos publicado; al entrenarse solo con pares CWE en ingles puede favorecer expresiones y taxonomias alineadas con esas descripciones.
- Riesgo de alucinacion: el modelo no genera texto, pero el ranking puede devolver CWE incorrectos con alta similitud; el autor recomienda tratar los resultados como sugerencias sujetas a revision humana.
- Limitaciones de contexto e idioma: solo ingles, con una ventana efectiva de 256 tokens en el uso guardado (el evaluador historico usaba 512); textos largos se truncan.
- Restricciones de licencia: la licencia no esta disponible en la informacion proporcionada, por lo que no puede asumirse permiso de uso comercial sin consultar al autor o al repositorio.
- Caveat para produccion: la seleccion y la puntuacion de 58,17% se calcularon sobre el mismo conjunto de validacion utilizado para seleccionar la ejecucion; no se registro hash de pesos junto a las predicciones y no hay puntuacion reportada sobre el benchmark CVE limpiado. El ejemplo de codigo de la model card no se ha probado contra el indice del evaluador historico (que usa 512 tokens), lo que puede afectar la consistencia con las cifras reportadas.
- El modelo no ha sido validado en entornos de produccion ni tiene descargas ni likes registrados en Hugging Face.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/ehsan0007/Sym2CWE-E5
- Articulo y repositorio GitHub: https://github.com/shm0007/Sym2CWE
- Dataset Sym2CWE: https://huggingface.co/datasets/ehsan0007/Sym2CWE
- Modelo base: https://huggingface.co/intfloat/e5-base
