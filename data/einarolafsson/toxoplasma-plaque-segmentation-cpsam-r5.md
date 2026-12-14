# einarolafsson/toxoplasma-plaque-segmentation-cpsam-r5

## Resumen

Toxoplasma Plaque v2 (identificador `toxoplasma_plaque_v2`, ronda de entrenamiento 5, pesos `cpsam_plaque_r5`) es un modelo de segmentación de imágenes especializado en la detección de placas de *Toxoplasma gondii* en pocillos de ensayo de placa teñidos con violeta de cristal. Lo desarrolla el autor de Hugging Face einarolafsson y se distribuye como un ajuste fino del modelo base Cellpose-SAM (`cpsam_v2`, de mouseland/cellpose-sam), que actúa como punto de partida para la segmentación celular genérica.

El modelo resuelve un problema muy concreto del laboratorio de parasitología: contar y medir placas de lisis en imágenes de ensayos de placa, una tarea que tradicionalmente se hace a mano o con umbrales de intensidad poco robustos ante variaciones de iluminación, cámara o tinción. Al estar entrenado sobre 332 campos procedentes de figuras publicadas, pocillos fotografiados con móvil y dos conjuntos de placas de microscopio, está pensado para funcionar en condiciones heterogéneas de captura.

Es relevante ahora porque forma parte del ecosistema spaCR (`github.com/EinarOlafsson/spacr`), que lo descarga y verifica automáticamente al primer uso. No obstante, el propio autor lo marca como un modelo predeterminado anterior, conservado únicamente para reproducir ejecuciones ya registradas; el modelo por defecto actual de spaCR es `toxoplasma_plaque_v4`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cellpose-SAM (ajuste fino de `cpsam_v2`; segmentación de imágenes) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión, no de texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de imagen, sin capacidades lingüísticas) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | no disponible (tamaño del repositorio: 1,2 GB) |

## Arquitectura y entrenamiento

El modelo se construye sobre Cellpose-SAM, la variante de Cellpose que incorpora el encoder de Segment Anything (SAM) para la segmentación de objetos en imágenes de microscopía. Se trata de un ajuste fino de `cpsam_v2`, el modelo base de mouseland/cellpose-sam, especializado en la tarea de segmentar placas de *Toxoplasma gondii* en pocillos teñidos con violeta de cristal. La información disponible no detalla el número de parámetros, la resolución de entrada ni los hiperparámetros de entrenamiento.

El conjunto de entrenamiento comprende 332 campos agrupados por figura y por placa, procedentes de tres fuentes: figuras de publicaciones científicas, pocillos fotografiados con cámara de móvil y dos conjuntos de placas capturados con microscopio de laboratorio. El agrupamiento por figura y placa sugiere una partición orientada a evitar fuga de datos entre entrenamiento y validación. El entrenamiento se realizó el 19 de septiembre de 2026 y corresponde a la ronda 5 del modelo de placas `toxoplasma_plaque_v2`. No se indica si hubo aumento de datos, funciones de pérdida específicas ni validación cruzada.

## Capacidades

- Segmentación de imágenes de microscopía: detecta y delimita placas de *Toxoplasma gondii* en pocillos de ensayo de placa teñidos con violeta de cristal.
- Segmentación de instancias: al heredar la arquitectura Cellpose-SAM, produce máscaras por objeto, no solo una máscara binaria.
- Robustez a condiciones de captura variadas: entrenado con figuras publicadas, fotos de móvil y placas de microscopio, lo que cubre rangos amplios de iluminación, enfoque y tinción.
- Integración con spaCR: se carga mediante la clave `toxoplasma_plaque_v2`, con descarga y verificación automática de los pesos.
- Reproducibilidad de experimentos: conservado como versión anterior para reproducir ejecuciones registradas.
- No dispone de capacidades de texto, razonamiento, código, tool calling, agentes, visión general fuera del dominio de microscopía ni multilingüismo.

## Casos de uso

- Cuantificación de ensayos de placa en laboratorio: el modelo segmenta cada placa de lisis en el pocillo y permite contar y medir áreas de forma automática, sustituyendo el conteo manual y reduciendo la variabilidad entre operadores.
- Análisis de imágenes de móvil en trabajo de campo o de bajo coste: al haberse entrenado con pocillos fotografiados con teléfono, es adecuado para laboratorios sin microscopio dedicado o para capturas rápidas de cribado.
- Reanálisis de datos de publicaciones: al incluir figuras publicadas en el entrenamiento, puede aplicarse a la extracción de medidas de placas en figuras de artículos científicos para meta-análisis.
- Reproducción de pipelines previos: los grupos que registraron resultados con `toxoplasma_plaque_v2` pueden volver a ejecutar spaCR con esta versión para verificar que los números coinciden con los publicados.
- Cribado de fármacos o condiciones de cultivo: la segmentación automática de placas permite procesar lotes de pocillos y comparar el efecto de tratamientos sobre la lisis de *Toxoplasma*, siempre que la tarea encaje en el dominio de placas teñidas con violeta de cristal.
- Generación de máscaras para entrenamiento posterior: las segmentaciones producidas pueden servir como preanotaciones para revisar y corregir manualmente, acelerando la creación de nuevos conjuntos etiquetados.
- Control de calidad de placas de microscopio: la segmentación por instancias permite detectar pocillos mal teñidos, con burbujas o con placas solapadas antes de pasar a la cuantificación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card incluye imágenes (`cards/page1.png`, `cards/page2.png`, `cards/page3.png`) que, según su pie de figura, muestran puntuaciones frente al modelo base y datos de entrenamiento, pero los valores numéricos no están disponibles en el texto proporcionado.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio ocupa 1,2 GB, lo que da una cota superior del tamaño de los pesos, pero no se especifica el consumo en memoria durante la inferencia.
- GPU recomendadas: no disponible. Al estar basado en Cellpose-SAM, cabe esperar que funcione en GPU de consumo, aunque no hay datos confirmados en la información proporcionada.
- Cabe en GPU de consumo: no confirmado; no disponible.
- Opciones de despliegue: spaCR (carga mediante la clave `toxoplasma_plaque_v2` con descarga y verificación automática de pesos) y, por herencia de Cellpose-SAM, los entornos de Cellpose; no se detallan otras opciones como vLLM, llama.cpp, Ollama o TGI, que no aplican a un modelo de segmentación de imágenes.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Entrenamiento específico | Licencia | Disponibilidad |
|---|---|---|---|---|
| Toxoplasma Plaque v2 (`cpsam_plaque_r5`) | Ajuste fino de Cellpose-SAM para placas de *Toxoplasma* | 332 campos (figuras, móvil, microscopio) | CC-BY-4.0 | Hugging Face y spaCR |
| `cpsam_v2` (mouseland/cellpose-sam) | Cellpose-SAM base, segmentación celular genérica | No específico de placas | no disponible | Hugging Face |
| `toxoplasma_plaque_v4` | Versión por defecto actual en spaCR para placas de *Toxoplasma* | no disponible | no disponible | spaCR |

El modelo base `cpsam_v2` es la alternativa genérica, pero no está ajustado al dominio de placas teñidas con violeta de cristal. La versión `toxoplasma_plaque_v4` es la recomendada por el autor para nuevos análisis; `toxoplasma_plaque_v2` solo debería usarse para reproducir ejecuciones anteriores. No se dispone de datos de rendimiento comparativo entre estas variantes.

## Limitaciones y advertencias

- Modelo obsoleto como predeterminado: el autor lo marca explícitamente como versión anterior y recomienda `toxoplasma_plaque_v4` para uso nuevo; emplearlo en producción sin justificación de reproducibilidad no es aconsejable.
- Dominio muy restringido: solo segmenta placas de *Toxoplasma gondii* en ensayos de placa teñidos con violeta de cristal; no es un modelo de segmentación general ni de texto.
- Riesgo de alucinación de segmentaciones: como todo modelo de segmentación, puede producir máscaras falsas positivas o fusionar placas solapadas; no se han publicado métricas de precisión o recall en la información disponible.
- Sesgos de dominio: el entrenamiento procede de un número limitado de fuentes (figuras publicadas, móvil y dos conjuntos de microscopio), por lo que puede degradarse ante tinciones, iluminaciones o especies distintas a las cubiertas.
- Sin datos de cuantización ni de requisitos de memoria: no se puede planificar el despliegue en hardware concreto sin medirlo.
- Licencia CC-BY-4.0: permite uso comercial con atribución, pero exige citar al autor y la licencia; conviene revisar los términos exactos antes de integrarlo en productos.
- Sin información sobre idiomas ni sobre versiones de Cellpose-SAM compatibles: la integración debe hacerse a través de spaCR o del entorno Cellpose, no directamente como modelo de texto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/einarolafsson/toxoplasma-plaque-segmentation-cpsam-r5
- Modelo base Cellpose-SAM (`cpsam_v2`): https://huggingface.co/mouseland/cellpose-sam/blob/main/cpsam_v2
- Repositorio spaCR: https://github.com/EinarOlafsson/spacr
