# cangyeone/seismic-snr-filtering-bias

## Resumen

`cangyeone/seismic-snr-filtering-bias` no es un modelo de lenguajes, sino un archivo de reproducibilidad científica publicado en Hugging Face por el autor cangyeone (manuscrito atribuido a Ziye Yu, Xin Liu y Yuqi Cai). El repositorio acompaña a un estudio titulado en versiones anteriores "Seismic deep learning does not need signal-to-noise screening" y, en la versión actual del 17 de diciembre de 2026, "Do clearer signals make better training data for seismic deep learning?". Investiga si filtrar registros sísmicos por relación señal-ruido (SNR) antes de entrenar modelos profundos de sismología mejora realmente la calidad de los datos de entrenamiento y los resultados posteriores de *phase picking*, asociación y tomografía de dispersión.

El repositorio tiene 33,5 GB e incluye figuras (PDF), código de trazado, tablas numéricas, manifiestos de partición, checkpoints entrenados y estados guardados, historiales de validación, matrices de errores por trayectoria, predicciones candidatas de monitorización y análisis de dependencias. Se distribuye bajo licencia CC-BY-4.0 y se documenta con DOI 10.57967/hf/9778 (además del DOI anterior 10.57967/hf/9115, ambos resuelven al mismo depósito).

Su relevancia es metodológica: el trabajo sostiene que el filtrado por SNR no es necesario para el aprendizaje profundo sísmico, y ofrece el paquete completo para verificar esa afirmación, incluidas pruebas de resolución con tableros de ajedrez, sensibilidad a la regularización y comparaciones entre arquitecturas. Todo el material está orientado a la reproducción offline a partir de entradas guardadas.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible como modelo único; el archivo contiene checkpoints de varios modelos de aprendizaje profundo para *phase picking* y análisis sísmico, sin especificar arquitectura en la información proporcionada |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (artefacto científico, no modelo de lenguaje) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | No disponible; el paquete incluye checkpoints y estados guardados en archivos comprimidos (tar, zip) junto con PDF, CSV, JSON y Markdown |

## Arquitectura y entrenamiento

La información disponible no describe una arquitectura de modelo concreta ni datos de entrenamiento con número de tokens o composición del dataset. Lo que sí se documenta es un conjunto de experimentos de *deep learning* sísmico con comparaciones entre arquitecturas ("cross-architecture experiments"), con instrucciones de entrenamiento y evaluación en `nc_cross_architecture_20261205/REPRODUCE.md`.

El eje del estudio es la selección de datos por SNR: se compara el rendimiento de modelos entrenados con registros filtrados por relación señal-ruido frente a registros sin filtrar, evaluando la recuperación de catálogo, errores de trayectoria y mapas de velocidad de fase (Figura 6). Las figuras suplementarias 20–24 documentan recuperación con tableros de ajedrez, resolución y sensibilidad a la regularización. Además, el paquete incluye comparadores emparejados por composición de fases (con un 72,75 % de solapamiento esperado de registros), muestreo por importancia (citando ICML 2018 / PMLR 80) y análisis de sesgo por filtrado. No se indica si se empleó RLHF, DPO ni técnicas de alineación, algo esperable al no tratarse de un modelo generativo de lenguaje.

## Capacidades

- Reproducción offline de los resultados del manuscrito a partir de entradas guardadas (paquete `NC_v8_Source_Data_and_Code.zip`).
- Evaluación de *phase picking* sísmico y de su impacto aguas abajo (asociación de fases, recuperación de catálogo).
- Análisis de error por trayectoria (`C_rmse.csv`) y métricas de recuperación de velocidad de fase.
- Pruebas de resolución con tableros de ajedrez y análisis de sensibilidad a la regularización.
- Comparación entre arquitecturas de modelos sísmicos entrenados con y sin cribado por SNR.
- Monitorización de candidatos y análisis de dependencias entre predicciones.
- Verificación de integridad mediante sumas de comprobación SHA-256 y manifiestos por fichero.
- No incluye generación de texto, visión, tool calling, agentes ni capacidades multilingües.

## Casos de uso

- Replicación de un estudio de *phase picking*: un investigador puede descargar el paquete completo y reproducir las seis figuras principales y los análisis aguas abajo sin acceso a los datos brutos, ya que el archivo incluye las entradas guardadas.
- Auditoría metodológica de filtrado por SNR: permite comprobar de forma independiente si el cribado por relación señal-ruido mejora o no el rendimiento de modelos profundos sísmicos, usando los comparadores emparejados por composición de fases incluidos.
- Evaluación de arquitecturas sísmicas: el directorio `nc_cross_architecture_20261205` proporciona instrucciones para reproducir los experimentos entre arquitecturas, útil para comparar modelos de *picking* en un mismo conjunto de datos.
- Validación de resolución tomográfica: las figuras suplementarias 20–24 y sus datos permiten reproducir pruebas de tablero de ajedrez y sensibilidad a la regularización en mapas de velocidad de fase.
- Integración en flujos de monitorización sísmica: los manifiestos de selección, predicciones candidatas y asociaciones permiten estudiar cómo cambia la monitorización cuando se elimina el filtrado por SNR.
- Formación y revisión por pares: el paquete incluye inventarios, sumas SHA-256, informes de aceptación de reparaciones y listas de lagunas (`archive_gap_list.md`), lo que facilita la verificación de procedencia en revisiones editoriales.
- Referencia para diseñar pipelines de datos sísmicos: los ejemplos de particiones, selección y análisis de dependencias sirven como plantilla para construir conjuntos de entrenamiento reproducibles en sismología.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El repositorio incluye tablas numéricas, historiales de validación y matrices de error (por ejemplo, `nc_v6_20261212/inputs/Fig4/panel_d.csv` y `nc_v8_20261217/C_rmse.csv`), pero no se proporcionan cifras concretas de MMLU, HumanEval, GSM8K ni equivalentes sísmicos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio no documenta tamaños de checkpoint ni requisitos de memoria.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: no aplica como servicio de inferencia; el paquete se reproduce ejecutando código Python con los datos guardados, según `REPRODUCTION_GUIDE.md` y los distintos `README.md` por versión.
- Almacenamiento: el repositorio ocupa 33,5 GB, por lo que se necesita espacio en disco suficiente para descargar el paquete completo o los subpaquetes individuales.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se han identificado en la información proporcionada modelos o artefactos comparables de la misma categoría (archivos de reproducibilidad sísmica con evaluación de filtrado por SNR).

## Limitaciones y advertencias

- El propio autor advierte de que se trata de un artefacto de investigación y no de una afirmación de que el manuscrito esté publicado o aceptado.
- El repositorio no redistribuye los conjuntos de datos brutos; solo cita las fuentes, por lo que la reproducción completa depende de disponer de esos datos originales.
- Existen lagunas documentadas: `archive_gap_list.md` sigue sin estar vacío y especifica límites en predicciones, identidad histórica del modelo de monitorización y arranques limpios.
- Las Source Data no proporcionan probabilidades completas ni predicciones de periodo, ni establecen la identidad histórica del selector de monitorización.
- Algunas referencias están marcadas como no verificadas, por ejemplo la cita de SeisLM conserva `[VERIFY VENUE]` porque no se verificó una versión de revista.
- El repositorio ha sufrido correcciones fechadas (por ejemplo, la corrección del 30 de septiembre de 2026 que añade 72 matrices enteras TP/FP/FN excluidas por error), por lo que conviene citar un commit inmutable concreto.
- Los DOI 10.57967/hf/9778 y 10.57967/hf/9115 resuelven al mismo depósito; ninguno es un DOI nuevo para esta entrega.
- La licencia CC-BY-4.0 permite uso comercial con atribución, pero no se especifican restricciones adicionales sobre los checkpoints incluidos.
- No es un modelo desplegable para inferencia en producción: no hay pipeline, idiomas ni formatos de pesos documentados.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/cangyeone/seismic-snr-filtering-bias
- DOI actual: https://doi.org/10.57967/hf/9778
- DOI anterior: https://doi.org/10.57967/hf/9115
- Paquete de análisis completo (relativo al repo): `nc_v8_20261217/NC_v8_Source_Data_and_Code.zip`
- Figura 6: `nc_v8_20261217/Fig6.pdf`
- Figuras suplementarias 20–24: `nc_v8_20261217/Resolution_and_selection.pdf`
- Errores de mapa: `nc_v8_20261217/C_rmse.csv`
- Sumas de comprobación: `nc_v8_20261217/SHA256SUMS`
- Figuras 1–5 (versión anterior): `nc_v6_20261212/Figures_1-5.pdf`
- Código y datos de trazado (versión anterior): `nc_v6_20261212/Figure_source_v6.zip`
- Figuras vectoriales e impresas: `nc_v6_20261212/Figures_v6_print.zip`
- Contraste de distancias emparejadas (Figura 4d): `nc_v6_20261212/inputs/Fig4/panel_d.csv`
- Reproducción entre arquitecturas: `nc_cross_architecture_20261205/REPRODUCE.md`
- Sumas SHA-256 (versión anterior): `nc_v6_20261212/CHECKSUMS.sha256`
- Manuscrito v3 archivado: `nc_followup_items_20261123/revised_manuscript_NC_v3.pdf`
- Información suplementaria: `nc_submission_repair_20261123/supplementary_information_NC.pdf`
- Inventario del código fuente: `nc_submission_repair_20261123/README_NC.md`
- Reporting Summary oficial: `nc_submission_repair_20261123/reporting_summary_NC.pdf`
- Carta de presentación: `nc_submission_repair_20261123/cover_letter_NC.md`
- Informe de correcciones: `nc_followup_items_20261123/editorial/followup_items_20261123/revision_report.md`
- Informe de aceptación de reparación: `nc_submission_repair_20261123/editorial/repair_pass_20261123/acceptance_report.md`
- Source Data y bootstrap: `nc_submission_package_20261123/source_data/README.md`
- Renderizador de seis figuras: `nc_v3_figure_reorganization_20261122/README.md`
- Corrección fechada del 30-09-2026: `nc_revision_20260929/provenance/count_array_correction_20260930.json`
- Lista de lagunas: `nc_revision_20260929/archive_gap_list.md`
- Cobertura y limitaciones: `nc_revision_20260929/COVERAGE.md`
- Fuentes de datos y particiones: `nc_revision_20260929/DATA_SOURCES_AND_SPLITS.md`
- Guía de reproducción: `nc_revision_20260929/REPRODUCTION_GUIDE.md`
- Índice de artefactos: `nc_revision_20260929/ARTIFACT_INDEX.json`
- Sumas SHA-256 generales: `CHECKSUMS.sha256`
