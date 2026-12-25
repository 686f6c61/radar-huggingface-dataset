# ManniX-ITA/Qwen4-27B-A3B-Coder-Ternary-v2-kfac-factors

## Resumen

Qwen4-27B-A3B-Coder-Ternary-v2-kfac-factors es un repositorio de artefactos de cuantización publicado por ManniX-ITA, no un modelo listo para inferencia. Contiene los factores K-FAC por experto (matrices A = E[xxᵀ] de segundo momento de la entrada y G = E[ggᵀ] del gradiente de salida) empleados para redondear a ternario los expertos enrutados de ManniX-ITA/Qwen4-27B-A3B-Coder, un modelo derivado de la familia Qwen4-27B-A3B orientado a código.

El repositorio se generó con la librería omk-model-optimizer (módulo omk_qad.kfac) y constituye el seed del paso 0 del pipeline de cuantización QAD que desemboca en Qwen4-27B-A3B-Coder-Ternary-GGUF. Su interés es metodológico: documenta cómo se aplica el redondeo K-FAC (sección 6.7 de la documentación del proyecto) sobre modelos Mixture-of-Experts, permitiendo reproducir la cuantización ternaria de los expertos enrutados con una aproximación de Hessiana H ≈ G ⊗ A por experto, incluso para expertos raramente activados.

El repositorio ocupa 84,6 GB y contiene 40 ficheros layer_NN.pt (uno por capa) más un meta.json con los argumentos de recolección. La licencia es Apache-2.0, heredada del modelo base. No hay pipeline de inferencia declarado: estos factores no se cargan directamente en un runtime de inferencia, sino que alimentan la herramienta omk_qad.kfac_round.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Factores K-FAC por experto (H ≈ G ⊗ A) para expertos enrutados de un MoE; el modelo base es Qwen4-27B-A3B-Coder |
| Parámetros totales | No disponible (el modelo base se denomina 27B-A3B; el repositorio contiene factores, no pesos) |
| Parámetros activos | No disponible (el nombre del modelo base sugiere ~3B activos, sin confirmación en la información proporcionada) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | Factores para redondeo ternario (qtype PTQ1_0, layout LAYOUT) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | Ficheros PyTorch .pt (layer_NN.pt, 40 capas) más meta.json |

## Arquitectura y entrenamiento

El repositorio no contiene pesos de un modelo, sino estadísticas de segundo orden recolectadas sobre el modelo base ManniX-ITA/Qwen4-27B-A3B-Coder. Por cada experto enrutado de cada una de las 40 capas se almacenan dos matrices: A = E[xxᵀ], segundo momento de las activaciones de entrada, y G = E[ggᵀ], segundo momento de los gradientes de salida. Con ambas se aproxima la Hessiana del experto como H ≈ G ⊗ A, lo que permite aplicar redondeo K-FAC a los pesos de los expertos enrutados de forma individualizada, incluso cuando un experto recibe muy poco tráfico de enrutamiento.

La recolección se realizó con omk_qad.kfac de omk-model-optimizer sobre 512 ventanas de 2.048 tokens con semilla 1 y la opción --down-g diag. El meta.json registra los argumentos de recolección, la identidad de la caché QAD (578b5e9344104de2) y las filas de las ventanas. El uso previsto es invocar omk_qad.kfac_round con --stems qwen_routed, --qtype PTQ1_0, --ternary-layout LAYOUT y --factors apuntando a este repositorio, siguiendo la receta omk_qad/recipes/qwen4_27b_ternary_qad. Los factores solo son válidos para el modelo exacto sobre el que se recolectaron.

## Capacidades

- No es un modelo de inferencia: no genera texto ni ejecuta tareas por sí mismo.
- Proporciona los factores K-FAC necesarios para reproducir el redondeo ternario de los expertos enrutados del modelo base.
- Permite cuantización individualizada por experto, incluidos expertos raramente enrutados, gracias a la aproximación H ≈ G ⊗ A.
- Sirve como seed del paso 0 del pipeline QAD que produce Qwen4-27B-A3B-Coder-Ternary-GGUF.
- Reproducibilidad: el meta.json documenta argumentos, semilla, identidad de caché y ventanas empleadas.
- No dispone de soporte de tool calling, agentes, visión, audio ni capacidades multilingües propias, al no ser un modelo ejecutable.

## Casos de uso

- Reproducción de la cuantización ternaria: un investigador puede ejecutar omk_qad.kfac_round sobre Qwen4-27B-A3B-Coder usando estos factores para regenerar el checkpoint ternario y comparar resultados con el GGUF publicado.
- Auditoría del pipeline QAD: el meta.json permite verificar exactamente qué ventanas, semilla y opciones se usaron, útil para validar que el redondeo ternario es reproducible bit a bit.
- Investigación en cuantización de MoE: los factores por experto permiten estudiar cómo varía la Hessiana aproximada entre expertos muy y poco enrutados, y su impacto en la pérdida de calidad tras el redondeo.
- Desarrollo de métodos de cuantización: sirven como referencia para comparar K-FAC con otras aproximaciones (GPTQ, AWQ, redondeo naive) sobre el mismo modelo base y los mismos expertos.
- Integración en pipelines de compresión de modelos: equipos que despliegan variantes ternarias de modelos MoE pueden reutilizar los factores para generar sus propios GGUF y ajustar el layout ternario.
- Validación de la herramienta omk-model-optimizer: el repositorio actúa como caso de prueba real de omk_qad.kfac y omk_qad.kfac_round sobre un modelo de 40 capas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Almacenamiento: el repositorio ocupa 84,6 GB, por lo que se necesita espacio en disco suficiente para descargarlo completo.
- VRAM para inferencia: no aplica directamente; estos factores no se usan para inferir. La inferencia se realiza con el modelo base o con el GGUF ternario derivado.
- VRAM para el proceso de redondeo: no disponible en la información proporcionada; depende de cómo omk_qad.kfac_round cargue los factores y el modelo base.
- GPU recomendadas: no disponible; el proceso de cuantización K-FAC suele requerir GPU con memoria suficiente para el modelo base, pero no se especifica en la documentación.
- Opciones de despliegue: no aplica a este repositorio; el artefacto desplegable es Qwen4-27B-A3B-Coder-Ternary-GGUF, ejecutable con runtimes de GGUF como llama.cpp u Ollama.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Repositorio | Tipo de artefacto | Contenido | Licencia |
|---|---|---|---|
| ManniX-ITA/Qwen4-27B-A3B-Coder-Ternary-v2-kfac-factors | Factores K-FAC | 40 ficheros layer_NN.pt + meta.json (84,6 GB) | Apache-2.0 |
| ManniX-ITA/Qwen4-27B-A3B-Coder-Ternary-QAD-assets | Assets QAD | Caché QAD, seeds y checkpoint entrenado | No disponible |
| ManniX-ITA/Qwen4-27B-A3B-Coder-Ternary-GGUF | Modelo cuantizado | Pesos GGUF ternarios listos para inferencia | No disponible |
| ManniX-ITA/Qwen4-27B-A3B-Coder | Modelo base | Pesos del modelo original | No disponible |

## Limitaciones y advertencias

- No es un modelo ejecutable: no puede usarse para generar texto, código ni ninguna tarea de inferencia.
- Los factores solo son válidos para el modelo exacto sobre el que se recolectaron (ManniX-ITA/Qwen4-27B-A3B-Coder); aplicarlos a otro modelo o a una versión distinta produce resultados incorrectos.
- La aproximación H ≈ G ⊗ A es una simplificación de la Hessiana real; su fidelidad depende de las 512 ventanas de 2.048 tokens y de la opción --down-g diag empleadas.
- El repositorio tiene 0 descargas y 0 likes, y fue creado en diciembre de 2026; no hay evidencia pública de validación por terceros.
- No se documentan idiomas soportados ni benchmarks del modelo base en la información disponible.
- El uso comercial está permitido por la licencia Apache-2.0, pero conviene verificar la licencia del modelo base antes de redistribuir derivados.
- El tamaño de 84,6 GB puede ser prohibitivo para entornos con almacenamiento limitado.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/ManniX-ITA/Qwen4-27B-A3B-Coder-Ternary-v2-kfac-factors
- Modelo base: https://huggingface.co/ManniX-ITA/Qwen4-27B-A3B-Coder
- Modelo ternario GGUF: https://huggingface.co/ManniX-ITA/Qwen4-27B-A3B-Coder-Ternary-GGUF
- Assets QAD: https://huggingface.co/ManniX-ITA/Qwen4-27B-A3B-Coder-Ternary-QAD-assets
- Herramienta omk-model-optimizer: https://github.com/mann1x/omk-model-optimizer
- Documentación de redondeo K-FAC: https://github.com/mann1x/omk-model-optimizer/blob/omk-main/omk/docs/kfac-rounding.md
