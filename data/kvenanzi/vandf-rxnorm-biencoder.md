# kvenanzi/vandf-rxnorm-biencoder

## Resumen

vandf-rxnorm-biencoder es un modelo de embeddings de frases (bi-encoder) desarrollado por kvenanzi, cuyo propósito es mapear cadenas de fármacos del VA National Drug File (VANDF) al concepto de fármaco clínico de RxNorm correspondiente, es decir, a nivel de ingrediente, concentración y forma farmacéutica (SCD o SBD). A diferencia de herramientas publicadas como RxMap, que normalizan solo hasta el nivel de ingrediente (IN/MIN), este modelo apunta al fármaco clínico completo, donde un error en la concentración o en la forma de dosificación constituye una respuesta incorrecta.

El modelo parte de cambridgeltl/SapBERT-from-PubMedBERT-fulltext, un encoder BERT afinado para terminología biomédica, y se ajusta con MultipleNegativesRankingLoss sobre 9.287 pares (cadena VA, nombre RxNorm) más negativos duros del mismo ingrediente pero distinta concentración o forma. Incorpora además un normalizador determinista de concentraciones previo a la codificación y una capa de calibración logística (Platt) que convierte la similitud coseno en una probabilidad de acierto, permitiendo auto-aceptar los casos seguros y derivar el resto a revisión humana.

Con 109.482.240 parámetros y un repositorio de 0,4 GB, es un modelo compacto y desplegable en CPU, pensado para pipelines de normalización de medicamentos en entornos clínicos y farmacéuticos. Su relevancia actual radica en que ofrece una calibración explícita y unos umbrales de abstención medidos, algo poco habitual en modelos de entity linking, y en que publica un análisis de error y un barrido de ablaciones detallado junto con el modelo.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer bi-encoder (BERT), basado en SapBERT-from-PubMedBERT-fulltext |
| Parámetros totales | 109.482.240 |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (librería sentence-transformers) |

## Arquitectura y entrenamiento

El modelo es un bi-encoder basado en SapBERT, a su vez derivado de PubMedBERT, que codifica tanto la consulta (cadena VANDF preprocesada) como los candidatos (nombres SCD/SBD activos de RxNorm) en un espacio vectorial común; la recuperación se hace por similitud coseno top-k sobre un pool de 27.287 nombres. El ajuste fino emplea MultipleNegativesRankingLoss sobre 9.287 pares (cadena VA, nombre RxNorm) enriquecidos con negativos duros emparejados por ingrediente pero con concentración o forma farmacéutica distinta.

Una innovación destacable es el preprocesamiento determinista previo a la codificación: la cadena VA se pasa a minúsculas, se le quita la puntuación y se le añade la concentración en estilo RxNorm mediante reglas (por ejemplo, `0.125MG/5ML` se convierte en `0.025 mg/ml`, y `0.25%` en `2.5 mg/ml`, con `mg/mg` para geles y pomadas). El autor señala explícitamente que un modelo de embeddings no puede hacer esta aritmética, pero una expresión regular sí. Sobre la similitud coseno se aplica una capa logística (Platt) que toma como entradas el coseno, el margen entre top-1 y top-2 y un softmax con temperatura, y produce P(correcto); esta capa se ajusta únicamente sobre validación.

El barrido de ablaciones de 18 ejecuciones (3 encoders × 3 estrategias de negativos × normalizador activado/desactivado) mostró efectos aproximadamente aditivos: el preentrenamiento de dominio (SapBERT frente a encoders generales) aporta +8,6 puntos de acc@1 en validación, el normalizador de concentración +4,8 y los negativos duros emparejados por ingrediente +3. El efecto de los negativos duros se reejecutó sobre las seis particiones por ingrediente (18 ejecuciones), superando a los negativos solo in-batch en todas ellas, con una media de +1,6 puntos de acc@1 en test (IC 95%: 0,8–2,4).

## Capacidades

- Generación de embeddings de frases para similitud semántica y recuperación (retrieval) sobre terminología farmacéutica en inglés.
- Normalización de cadenas de fármacos VANDF al fármaco clínico RxNorm completo (SCD/SBD), incluyendo ingrediente, concentración y forma farmacéutica.
- Preprocesamiento determinista de concentraciones: conversión de formatos como `0.125MG/5ML`, porcentajes y relaciones `mg/mg` al estilo RxNorm.
- Calibración de confianza: salida de una probabilidad P(correcto) mediante capa Platt sobre coseno, margen top-1/top-2 y softmax con temperatura.
- Abstención con umbral configurable (por defecto 0,92, elegido en validación para 99% de precisión), que permite auto-aceptar casos seguros y derivar el resto a revisión.
- Recuperación de alternativas: devuelve los siguientes cuatro candidatos como tuplas (rxcui, nombre, coseno).
- Búsqueda sobre un pool de 27.287 nombres SCD/SBD activos de RxNorm (versión 2026-09-08).
- No soporta tool calling, agentes, visión, audio ni modo de razonamiento; es un encoder de recuperación, no un modelo generativo.
- Capacidad multilingüe limitada al inglés.

## Casos de uso

- Normalización de catálogos de farmacia hospitalaria: el modelo mapea las cadenas del VANDF a los conceptos SCD/SBD de RxNorm con una confianza calibrada, de modo que el sistema puede auto-aceptar aproximadamente el 79% de las cadenas que tienen correspondencia con una precisión del 98,8% y enviar el resto a revisión farmacéutica.
- Conciliación de medicación en historia clínica electrónica: al integrarse en un pipeline de ingesta, convierte listados de medicamentos en formato VA a identificadores RXCUI estándar, lo que facilita la interoperabilidad entre sistemas que usan vocabularios distintos.
- Deduplicación y enriquecimiento de bases de datos de fármacos: la recuperación top-k con alternativas permite agrupar entradas que representan el mismo fármaco clínico y detectar duplicados con distinta notación de concentración o forma.
- Farmacovigilancia y análisis de seguridad: la normalización fiable a nivel de ingrediente, concentración y forma permite agregar notificaciones de eventos adversos por concepto RxNorm en lugar de por cadena libre, reduciendo falsos agrupamientos.
- Facturación y reclamaciones farmacéuticas: el mapeo determinista de concentraciones y la calibración permiten clasificar automáticamente las líneas de medicamento con alta precisión y marcar para revisión manual solo los casos ambiguos.
- Investigación clínica y estudios observacionales: la recuperación sobre los 27.287 SCD/SBD activos permite armonizar cohortes de pacientes definidas con vocabularios VA con estándares RxNorm, requisito habitual en estudios multicéntricos.
- Sistemas de soporte a la decisión clínica: al devolver el RXCUI y la confianza, el modelo puede alimentar comprobaciones de interacciones y dosis basadas en conceptos normalizados, bloqueando la automatización cuando la confianza cae por debajo del umbral.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados) sobre la partición de test de kvenanzi/vandf-rxnorm-pairs: 1.848 cadenas VA cuyos ingredientes nunca aparecen en entrenamiento, con un pool de candidatos de los 27.287 SCD/SBD activos de RxNorm 2026-09-08.

| Método | acc@1 | recall@5 | ingrediente | concentración | forma farmacéutica |
|---|---|---|---|---|---|
| Coincidencia exacta de cadena | 0,000 | 0,000 | – | – | – |
| TF-IDF de 3–5-gramas de caracteres | 0,509 | 0,820 | 0,978 | 0,617 | 0,698 |
| MiniLM-L6 ajustado | 0,836 | 0,967 | 0,983 | 0,884 | 0,935 |
| + normalizador de concentración | 0,886 | 0,975 | 0,982 | 0,941 | 0,943 |
| SapBERT + normalizador (este modelo) | 0,931 | 0,984 | 0,983 | 0,961 | 0,972 |

Validación: acc@1 0,883 y recall@5 0,961. El autor advierte que el 0,931 corresponde a una única partición por ingrediente; al redibujar la partición cinco veces más y reentrenar con la misma receta, el acc@1 en test es 0,907 ± 0,019 (rango 0,874–0,931), y la validación cruzada de siete pliegues por ingrediente da un acc@1 out-of-fold agrupado de 0,894 (Wilson 95%: 0,889–0,899, n = 12.227). La semilla de entrenamiento aporta una desviación típica de aproximadamente 0,0045.

Resultados de abstención, con umbrales elegidos en validación y medidos en test:

| Población | Señal | Auto-aceptados | Precisión de los aceptados |
|---|---|---|---|
| Cadenas VA con SCD/SBD | softmax | 79,0% | 0,988 |
| + fármacos reales sin SCD/SBD (packs, solo ingrediente) | Platt (por defecto) | 46,0% | 0,982 |

El objetivo en validación era 99% de precisión; en test se alcanza 98,2–98,8%. En validación cruzada de la misma receta, un umbral del 99% ajustado sobre las predicciones out-of-fold agrupadas (unas 11.000 cadenas) logró 98,6–99,8% en cada pliegue retenido, lo que sugiere que la diferencia se debe a elegir el umbral sobre una única partición de validación de unas 2.300 cadenas.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precisión completa (109,5 millones de parámetros en BERT base); el autor indica una descarga de aproximadamente 450 MB para el conjunto completo del repositorio.
- GPU recomendadas: cualquier GPU con al menos 2 GB de memoria es suficiente; no requiere A100 ni H100. Una RTX 4090 o una T4 resultan holgadas.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer moderna e incluso en CPU. El cuello de botella es el cálculo de similitud sobre los 27.287 candidatos, no el encoder.
- Opciones de despliegue: sentence-transformers (librería nativa), Text Embeddings Inference (el tag `text-embeddings-inference` está presente), y el paquete propio `rxnorm-vandf` instalable desde `git+https://github.com/kvenanzi/rxnorm`, que carga el encoder, `train_config.json`, `calibration.json` y `candidates.parquet` desde el repositorio.
- Latencia y throughput estimados: no disponibles.
- Nota: los pesos deben acompañarse de los ficheros auxiliares del repositorio (configuración de preprocesamiento, calibración y pool de candidatos) para reproducir el comportamiento descrito; el encoder por sí solo no incluye el normalizador ni la calibración.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| vandf-rxnorm-biencoder | Bi-encoder BERT (SapBERT) | 109,5 M | no disponible | VANDF → fármaco clínico RxNorm (SCD/SBD) con calibración | apache-2.0 | Hugging Face |
| SapBERT-from-PubMedBERT-fulltext | Bi-encoder BERT | no disponible | no disponible | Similitud de entidades biomédicas genérica | no disponible | Hugging Face |
| MiniLM-L6 ajustado (línea base del autor) | Bi-encoder MiniLM | no disponible | no disponible | VANDF → RxNorm, sin normalizador ni calibración | no disponible | Uso interno en el estudio |
| RxMap | Herramienta de normalización | no aplica | no aplica | Normalización a nivel de ingrediente (IN/MIN) | no disponible | Herramienta publicada |

La comparación cuantitativa disponible se limita a las líneas base del propio estudio: frente a TF-IDF (acc@1 0,509) y a MiniLM-L6 ajustado (0,836), este modelo alcanza 0,931 en la partición publicada. No se dispone de comparación directa con RxMap en las mismas condiciones, ya que opera a un nivel de granularidad distinto (ingrediente frente a fármaco clínico completo).

## Limitaciones y advertencias

- El acc@1 de 0,931 corresponde a la partición más favorable de seis; la estimación robusta es una banda de aproximadamente 0,907 ± 0,019, con 0,894 en validación cruzada de siete pliegues. No debe citarse el 0,931 como rendimiento esperado.
- La precisión de los casos auto-aceptados en test (98,2–98,8%) queda por debajo del objetivo del 99% fijado en validación; el autor atribuye la diferencia al tamaño reducido de la partición de validación.
- El modelo está entrenado y evaluado únicamente en inglés y sobre terminología VANDF/RxNorm estadounidenses; no se ha validado con otros vocabularios ni con textos en otros idiomas.
- Los errores en concentración o forma farmacéutica producen respuestas incorrectas aunque el ingrediente sea correcto; el ejemplo de la model card (hyoscyamine con 0,125 MG/ML en lugar de 0,025 MG/ML) ilustra este modo de fallo.
- Las cadenas que no corresponden a ningún fármaco (por ejemplo, dispositivos como catéteres) pueden recibir un candidato sin sentido; la calibración debe usarse para derivarlas a revisión y no como validación semántica.
- El normalizador de concentraciones es determinista y basado en reglas; formatos no contemplados pueden procesarse de forma incorrecta.
- Los resultados de benchmarks están declarados por el autor y no han sido verificados de forma independiente (`verified: false`).
- Licencia apache-2.0: permite uso comercial, pero el modelo no incorpora garantías clínicas; cualquier uso en producción sanitaria requiere validación local y supervisión profesional.
- El repositorio tiene 24 descargas y 1 like en el momento de la consulta, lo que indica una adopción muy limitada y escasa validación externa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kvenanzi/vandf-rxnorm-biencoder
- Artículo técnico del autor (método, hipótesis, barrido y análisis de errores): https://withinnoise.dev/blog/posts/vandf-rxnorm-biencoder/
- Repositorio de código e inferencia: https://github.com/kvenanzi/rxnorm
- Panel de experimentos en Weights & Biases: https://wandb.ai/within-noise/rxnorm-vandf
- Modelo base SapBERT: https://huggingface.co/cambridgeltl/SapBERT-from-PubMedBERT-fulltext
- Dataset de pares VANDF-RxNorm: https://huggingface.co/datasets/kvenanzi/vandf-rxnorm-pairs
- Paper de SapBERT (arXiv:1705.00652, referencia citada en los tags): https://arxiv.org/abs/1705.00652
- Paper de Sentence-BERT (arXiv:1706.04599, referencia citada en los tags): https://arxiv.org/abs/1706.04599
