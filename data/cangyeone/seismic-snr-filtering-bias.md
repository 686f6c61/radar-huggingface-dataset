# cangyeone/seismic-snr-filtering-bias

## Resumen

`cangyeone/seismic-snr-filtering-bias` no es un modelo de lenguage ni una red neuronal entrenada lista para inferencia: es un repositorio de artefactos de reproducibilidad asociado a un manuscrito de sismologia titulado "Higher signal-to-noise ratio alone does not make better seismic training data", firmado por Ziye Yu, Xin Liu y Yuqi Cai. El repositorio contiene codigo de trazado, datos fuente de figuras, checkpoints entrenados, manifiestos de particiones, registros de ejecucion y sumas de verificacion SHA-256 para reproducir los experimentos del articulo.

El objeto de estudio es si el filtrado por relacion senal-ruido (SNR) mejora realmente los datos de entrenamiento para tareas de sismologia profunda como phase picking y dispersion. El repositorio ocupa 33,4 GB y se distribuye bajo licencia CC-BY-4.0. No declara pipeline, idiomas ni arquitectura de modelo, y su tarjeta no describe pesos utilizables mediante `transformers` ni ningun otro runtime de inferencia estandar.

Es relevante ahora porque documenta un resultado metodologico con implicaciones practicas para quien construye conjuntos de datos sismicos: un SNR mas alto por si solo no garantiza mejores datos de entrenamiento. Ademas, el repositorio expone de forma explicita sus propias lagunas (trazas de probabilidad completas ausentes, identidad del selector historico de monitoring no establecida), lo que lo convierte en un ejemplo de archivo cientifico con trazabilidad declarada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (repositorio de artefactos de investigacion, no un modelo desplegable) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | cc-by-4.0 |
| Formato de pesos | checkpoints y estados guardados dentro de bundles tar; no se declara safetensors ni GGUF |

## Arquitectura y entrenamiento

La informacion disponible no describe una arquitectura de red concreta. El repositorio agrupa experimentos de "cross-architecture" (carpeta `nc_cross_architecture_20261205/REPRODUCE.md`) junto con checkpoints entrenados, historiales de validacion y matrices derivadas de TP/FP/FN. Los datos de entrenamiento no se redistribuyen: la tarjeta indica que los conjuntos originales CREDIT-X1local, SeisDispFusion-NCF y SeismicX-Cont deben obtenerse de sus proveedores citados bajo sus propios terminos.

Como innovacion metodologica destacable, el archivo incluye una correccion de fecha 2026-09-30 que anade 72 arrays enteros TP/FP/FN excluidos por error como caches de forma de onda, y una correccion posterior que documenta un comparador emparejado por composicion de fases con un 72,75% de solapamiento esperado de registros. Tambien se cita muestreo por importancia con referencia a ICML 2018 / PMLR 80. No se detalla el numero de tokens, la composicion del dataset ni si hubo RLHF o DPO, porque no aplica a este tipo de artefacto.

## Capacidades

- Reproduccion de figuras: las cinco figuras principales del manuscrito, con codigo de trazado y datos fuente en `nc_v6_20261212/Figure_source_v6.zip`.
- Exportacion de figuras en vectorial, impresion y escala de grises (`Figures_v6_print.zip`).
- Verificacion de integridad mediante sumas SHA-256 a nivel de fichero y de miembro de tar.
- Reproduccion de experimentos de cross-architecture con guia `REPRODUCE.md`.
- Contraste emparejado de distancias para el panel 4d (`inputs/Fig4/panel_d.csv`).
- Documentacion de particiones y seleccion mediante manifiestos, IDs derivados, metadatos de etiquetado manual y valores SNR.
- Analisis de dependencias, asociaciones y salidas de emparejamiento para monitoring.
- No es un modelo generativo: no hay generacion de texto, codigo, tool calling, agentes, vision ni audio.

## Casos de uso

- Revision metodologica de pipelines de curado de datos sismicos: el archivo permite comprobar si aplicar un umbral de SNR antes del entrenamiento altera las metricas de phase picking, usando los manifiestos de particion y las tablas de puntuacion incluidas.
- Auditoria de reproducibilidad de un articulo: un revisor puede descargar un commit inmutable, verificar los checksums SHA-256 y regenerar las cinco figuras con el codigo de trazado suministrado.
- Reentrenamiento de modelos de phase picking: los bundles incluyen checkpoints entrenados, historiales de validacion y estados guardados, de modo que un grupo puede partir de esos artefactos en lugar de reentrenar desde cero, obteniendo antes los datasets originales de sus proveedores.
- Analisis de dispersion: la figura 3 y sus datos fuente permiten estudiar el efecto del filtrado SNR sobre estimaciones de dispersion, comparando los contrastes emparejados del panel 4d.
- Diseno de experimentos con muestreo por importancia: el repositorio documenta el uso de importance sampling con referencia a ICML 2018 / PMLR 80, util para quien planifique comparaciones con distribuciones de registros desbalanceadas.
- Control de calidad de monitoring sismico: los JSONL de monitoring, las predicciones candidatas y las salidas de asociacion permiten reproducir el analisis de dependencias, con la advertencia de que la identidad del selector historico no esta establecida.
- Formacion y docencia: el paquete archivado de la v3 (19 paginas, seis figuras, una tabla y 49 referencias, mas 48 paginas de informacion suplementaria con Notas 1-20 y Tablas 1-32) sirve como material de estudio sobre evaluacion de sesgos de seleccion en datos cientificos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio contiene tablas de puntuacion, matrices TP/FP/FN y estadisticos suficientes de los experimentos, pero la informacion proporcionada no incluye valores numericos de metricas como MMLU, HumanEval o GSM8K, que ademas no aplican a este tipo de artefacto. Tampoco se aportan cifras de rendimiento de phase picking o dispersion en el texto disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio no declara un modelo desplegable ni requisitos de inferencia.
- GPU recomendadas: no disponible.
- Cabe en consumer GPU: no disponible.
- Opciones de despliegue: no aplica vLLM, llama.cpp, Ollama ni TGI. El consumo previsto es de almacenamiento y CPU para descomprimir bundles, verificar checksums y ejecutar el codigo de trazado de figuras.
- Almacenamiento: el repositorio ocupa 33,4 GB, por lo que se recomienda reservar espacio adicional para la descompresion de los bundles tar y para los datasets originales, que no se redistribuyen.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No disponible. No se identifican en la informacion proporcionada repositorios comparables de la misma categoria (archivos de reproducibilidad sismica con experimentos de filtrado SNR), ni modelos de lenguaje con los que establecer una comparacion significativa.

## Limitaciones y advertencias

- No es un modelo: no debe esperarse inferencia, generacion de texto ni carga mediante APIs de modelos. Es un archivo de investigacion.
- El propio autor declara que el repositorio no implica que el manuscrito haya sido publicado o aceptado.
- Las trazas completas de probabilidad y las predicciones periodo a periodo no estan disponibles para todas las comparaciones de aprendizaje; los estadisticos agregados no deben presentarse como esas predicciones completas.
- La identidad del selector historico de monitoring no esta establecida y la lista de lagunas del archivo sigue sin vaciarse.
- Los datasets originales (CREDIT-X1local, SeisDispFusion-NCF, SeismicX-Cont) no se redistribuyen y deben obtenerse de sus proveedores bajo sus terminos; las caches de evaluacion con formas de onda y los ficheros de claves de particion restringidos estan excluidos.
- La correccion de 2026-09-30 anade 72 arrays TP/FP/FN que se habian excluido por error; conviene revisar si afecta a cifras derivadas antes de citar totales.
- El comparador emparejado por composicion de fases archivado tiene un 72,75% de solapamiento esperado de registros, lo que limita la independencia de la comparacion.
- La cita a SeisLM mantiene una marca de verificacion de sede porque no se confirmo version de revista.
- Licencia CC-BY-4.0: permite uso comercial con atribucion, pero no cubre los datasets de terceros, sujetos a sus propias condiciones.
- Riesgo de alucinacion y sesgos: no aplica en el sentido habitual de un modelo generativo; el riesgo relevante es de mala interpretacion de estadisticos agregados como si fueran predicciones completas.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/cangyeone/seismic-snr-filtering-bias
- DOI del deposito: https://doi.org/10.57967/hf/9115
- DOI del manuscrito: https://doi.org/10.57967/hf/9778
- Figuras 1-5: `nc_v6_20261212/Figures_1-5.pdf`
- Codigo de trazado y datos fuente: `nc_v6_20261212/Figure_source_v6.zip`
- Figuras vectoriales, de impresion y escala de grises: `nc_v6_20261212/Figures_v6_print.zip`
- Contrastes emparejados del panel 4d: `nc_v6_20261212/inputs/Fig4/panel_d.csv`
- Reproduccion cross-architecture: `nc_cross_architecture_20261205/REPRODUCE.md`
- Checksums: `nc_v6_20261212/CHECKSUMS.sha256`
- Manuscrito v3 archivado: `nc_followup_items_20261123/revised_manuscript_NC_v3.pdf`
- Informacion suplementaria v3: `nc_submission_repair_20261123/supplementary_information_NC.pdf`
- Reporting Summary: `nc_submission_repair_20261123/reporting_summary_NC.pdf`
- Cobertura y limitaciones: `nc_revision_20260929/COVERAGE.md`
- Fuentes de datos y particiones: `nc_revision_20260929/DATA_SOURCES_AND_SPLITS.md`
- Guia de reproduccion: `nc_revision_20260929/REPRODUCTION_GUIDE.md`
- Indice de artefactos: `nc_revision_20260929/ARTIFACT_INDEX.json`
- Correccion de arrays TP/FP/FN: `nc_revision_20260929/provenance/count_array_correction_20260930.json`
- Lista de lagunas: `nc_revision_20260929/archive_gap_list.md`
