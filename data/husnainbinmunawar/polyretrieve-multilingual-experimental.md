# husnainbinmunawar/polyretrieve-multilingual-experimental

## Resumen

PolyRetrieve Multilingual Experimental es un modelo de recuperación de información (retrieval) desarrollado por el usuario husnainbinmunawar dentro de su Research & Experimentation Lab. No es un modelo generativo de lenguaje: implementa una puerta compartida ("shared gate") que aprende una métrica diagonal común sobre características de n-gramas de caracteres en 512 dimensiones, inicializada en la línea base léxica normalizada. Su propósito es ordenar pares consulta/documento en escenarios multilingües, concretamente en árabe, alemán y roman urdu.

El modelo se presenta como el "flagship recomendado" del proyecto, sustituyendo a un checkpoint anterior de doble proyección. El entrenamiento emplea pares reales consulta/positivo/negativo duro derivados de texto de origen que no se redistribuye, y el autor lo describe explícitamente como un artefacto de investigación acotado, no como un sistema de búsqueda listo para producción.

La relevancia de esta ficha es limitada pero clara: se trata de un experimento pequeño (512 parámetros totales según safetensors), con 75 descargas y sin likes, cuya model card declara un estado científico de "NEEDS_IMPROVEMENT" y reconoce que la recuperación léxica sigue siendo superior en roman urdu. Es útil como referencia metodológica sobre metric learning multilingüe, no como componente listo para desplegar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Shared gate retriever; métrica diagonal aprendida sobre features de n-gramas de caracteres (512 dimensiones) |
| Parametros totales | 512 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Árabe, alemán y roman urdu (según la model card) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura no es un transformer generativo sino un retriever basado en metric learning. El modelo aprende una única métrica diagonal compartida sobre características de n-gramas de caracteres de 512 dimensiones, con inicialización en la línea base léxica normalizada. Esta formulación sustituye al checkpoint anterior de doble proyección separada, que asignaba proyecciones distintas por idioma. El resultado es un espacio de similitud común donde se comparan consultas y documentos.

El entrenamiento utiliza pares reales consulta/positivo/negativo duro en árabe, alemán y roman urdu, construidos a partir de features derivadas sometidas a revisión legal. El texto fuente no se redistribuye. La model card no especifica el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas de alineación como RLHF o DPO; estos datos figuran como no disponibles. El autor indica que los resultados held-out se publican en `evaluation.json`, con Recall@1 y Recall@5 por idioma frente a la línea base léxica y al modelo de proyección separada.

## Capacidades

- Recuperación de información multilingüe: ordena pares consulta/documento en árabe, alemán y roman urdu mediante una métrica compartida.
- Metric learning con negativos duros: entrenado para discriminar positivos frente a negativos difíciles, no para generar texto.
- Evaluación comparativa frente a línea base léxica y a un checkpoint anterior de doble proyección.
- Capacidad de servir como componente de ranking en pipelines de búsqueda o deduplicación.
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni comportamiento agéntico.
- No dispone de modo de pensamiento, visión ni audio.
- Capacidades multilingües limitadas a los tres idiomas declarados; no se documentan otros.

## Casos de uso

- Búsqueda léxica multilingüe en catálogos pequeños: el modelo puede reordenar candidatos recuperados por un índice léxico en árabe, alemán o roman urdu, aprovechando su métrica diagonal sobre n-gramas de caracteres para mejorar el ranking en dominios con vocabulario variable.
- Deduplicación de registros en datasets multilingües: al proyectar consultas y documentos en un espacio común de 512 dimensiones, permite detectar pares casi idénticos en corpus que mezclan los tres idiomas soportados.
- Investigación en metric learning: sirve como referencia reproducible para comparar una puerta compartida frente a proyecciones separadas por idioma, con evaluación held-out publicada.
- Prototipado de sistemas de recuperación de bajo coste: con 512 parámetros, la inferencia es prácticamente instantánea y puede ejecutarse en CPU, lo que facilita experimentos rápidos antes de escalar a modelos mayores.
- Evaluación de robustez ante cambio de dominio: el artefacto de evaluación adversarial del proyecto permite estudiar cómo se degrada la recuperación cuando la distribución de consultas cambia.
- Docencia y divulgación: como ejemplo acotado de pipeline completo (features, entrenamiento con negativos duros, baseline léxica y evaluación por idioma) para cursos de recuperación de información.

## Benchmarks y rendimiento

No se han publicado resultados numéricos de benchmarks en la información disponible. La model card remite a `evaluation.json` para Recall@1 y Recall@5 por idioma, pero no incluye las cifras en el texto proporcionado. El autor declara que la puerta aprendida mejora el resultado macro de recuperación frente al modelo de proyección anterior, mientras que la recuperación léxica sigue siendo más fuerte en roman urdu y se conserva como línea base honesta. El estado de la matriz científica del proyecto figura como "NEEDS_IMPROVEMENT".

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB; con 512 parámetros y un repo de 0,0 GB, el modelo cabe holgadamente en cualquier GPU consumer e incluso en CPU.
- GPU recomendadas: ninguna en particular; cualquier GPU moderna (RTX 3060 o superior, A100, H100) es sobredimensionada para este artefacto.
- Cabe en GPU consumer: sí, en todas, y también en entornos sin GPU.
- Opciones de despliegue: no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI; al ser un retriever de features y no un modelo generativo, requeriría un wrapper propio que aplique la transformación de n-gramas y la métrica diagonal.
- Latencia y throughput estimados: no disponibles; por el tamaño del artefacto, la latencia vendrá dominada por el cálculo de features de n-gramas, no por el modelo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PolyRetrieve Multilingual Experimental | 512 | No disponible | Retrieval multilingüe (árabe, alemán, roman urdu) | CC-BY-4.0 | Hugging Face, 75 descargas |
| Checkpoint anterior de doble proyección (mismo proyecto) | No disponible | No disponible | Retrieval multilingüe | No disponible | Referenciado en la model card, no enlazado |
| Línea base léxica normalizada | No aplica (sin parámetros aprendidos) | No disponible | Retrieval léxico | No aplica | Definida en la evaluación del proyecto |

No se dispone de datos suficientes para comparar con retrievers multilingües de referencia del ecosistema (por ejemplo, modelos de la familia BGE-M3 o E5), ya que la información proporcionada no incluye sus métricas ni una comparación directa.

## Limitaciones y advertencias

- Artefacto de investigación acotado: el propio autor lo describe como un experimento limitado, no como un sistema de búsqueda listo para producción ni una evaluación MTEB completa.
- Rendimiento inferior a la línea base léxica en roman urdu, según reconoce la model card.
- Estado científico declarado como "NEEDS_IMPROVEMENT" en la matriz del proyecto.
- Cobertura lingüística restringida a árabe, alemán y roman urdu; no se documentan otros idiomas.
- El texto fuente no se redistribuye, lo que dificulta la reproducción exacta del dataset de entrenamiento.
- Riesgo de sobreajuste a las features derivadas y al protocolo de evaluación del propio proyecto.
- Con 512 parámetros, la capacidad de representación es muy limitada; no debe esperarse un rendimiento competitivo frente a retrievers neuronales densos.
- Licencia CC-BY-4.0: permite uso comercial con atribución, pero conviene verificar las condiciones de los datos derivados, que no se distribuyen.
- Sin datos publicados sobre sesgos; al operar sobre n-gramas de caracteres, puede amplificar sesgos léxicos presentes en el corpus original.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/husnainbinmunawar/polyretrieve-multilingual-experimental
- Research & Experimentation Lab: https://huggingface.co/spaces/husnainbinmunawar/exceptional-ai-portfolio-research-lab#project-03-polyretrieve
- Registro legible por máquina del portfolio: https://huggingface.co/spaces/husnainbinmunawar/exceptional-ai-portfolio-research-lab/resolve/main/research_data.json
- Ledger completo de experimentos: https://huggingface.co/spaces/husnainbinmunawar/exceptional-ai-portfolio-research-lab/resolve/main/experiment_ledger.jsonl
- Artefacto de evaluación V3 (adversarial shift): https://huggingface.co/spaces/husnainbinmunawar/exceptional-ai-portfolio-research-lab/resolve/main/evidence/polyretrieve_adversarial_shift_evaluation.json
