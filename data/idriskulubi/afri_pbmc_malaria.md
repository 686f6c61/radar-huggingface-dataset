# IdrisKulubi/afri_pbmc_malaria

## Resumen

`afri_pbmc_malaria` es un decodificador de expresion génica de etapa 2 (`ExpressionDecoder`) calibrado para el modelo base `google/cellgemma-e4b`. Lo desarrolla IdrisKulubi como parte del benchmark preregistrado cellgemma-ancestry-audit, y su objetivo es corregir el sesgo de ascendencia en la prediccion de respuestas transcripcionales a perturbaciones en celulas mononucleares de sangre periferica (PBMC) de poblacion africana.

El modelo mantiene completamente congelada la etapa 1 (`google/cellgemma-e4b`, commit `6212145e0131d3744171739ea5232afc6aaa7c76`) y solo adapta dos componentes ligeros: un MLP decodificador de etapa 2 (`input_dim = 12`, `hidden_dims = [32, 32, 32]`) y un vector empirico de desplazamiento de medias (`mean_delta_global.json`) sobre 14.458 genes solapados con el decodificador `dong` de CellGemma.

La relevancia radica en que, segun la evaluacion preregistrada del autor (`F004`, n = 14 ejecuciones pareadas), el modelo pasa de una recuperacion de senal normalizada (NSR) de -2,2739 en el brazo con decodificador occidental a +0,0162, con una mejora de precision Top-50 DEG de 0,1526 a 0,2683 y una estabilidad de ranking entre semillas 4,5 veces mayor. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MLP decodificador de etapa 2 sobre `google/cellgemma-e4b` congelado; `input_dim = 12`, `hidden_dims = [32, 32, 32]` |
| Parametros totales | No disponible (el decodificador es un MLP de tres capas de 32 unidades; el recuento exacto no se publica) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada del modelo base, no especificada en la model card) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | `safetensors` (`model.safetensors`) mas `mean_delta_global.json` y `config.json` |

## Arquitectura y entrenamiento

La etapa 1 es `google/cellgemma-e4b`, que se mantiene congelada en el commit `6212145e0131d3744171739ea5232afc6aaa7c76`. Sobre ella se entrena un decodificador MLP de etapa 2 con dimension de entrada 12 y tres capas ocultas de 32 unidades, compatible con `ExpressionDecoder` y `reconstruct()` de DeepMind y con `cellgemma_audit.decoder.load_local_decoder()`.

El entrenamiento del decodificador utiliza perdida Huber junto con una perdida auxiliar de similitud coseno sobre los 200 genes diferencialmente expresados (DEG) principales, y se realiza con validacion cruzada agrupada por donante (out-of-fold, con folds agrupados por donante). El vector de desplazamiento de medias se calcula de forma empirica sobre 14.458 genes que solapan con el decodificador `dong` de CellGemma, a partir de cohortes pediatricas de Burkina Faso (Fulani y Mossi, infectados y no infectados) con datos de 10x Genomics Chromium 3' en formato `log1p-CP10K` pseudobulk.

La innovacion tecnica principal es el mecanismo de "rescate": en lugar de reentrenar la etapa 1, se amortigua la magnitud de los residuos mal calibrados que produce la etapa 1 congelada mediante un prior de desplazamiento de medias especifico de ascendencia y un decodificador reentrenado, lo que corrige la explosion del error cuadratico en poblaciones no representadas en el decodificador original.

## Capacidades

- Prediccion de expresion génica y log-fold-change (LFC) tras perturbaciones en PBMC humanas.
- Reconstruccion de perfiles de expresion a partir de la salida textual de la etapa 1 (`stage1_text`).
- Calibracion especifica para ascendencia africana en cohortes pediatricas de malaria por *Plasmodium falciparum*.
- Recuperacion de genes diferencialmente expresados (precision Top-50 DEG).
- Estabilidad estocastica de muestreo entre semillas (estabilidad de ranking 4,5 veces superior al decodificador occidental).
- Compatibilidad directa con las APIs `ExpressionDecoder`, `reconstruct()` y `load_local_decoder()`.
- Verificacion local mediante la CLI `afriperturb verify`.
- No se documentan capacidades de generacion de texto libre, codigo, matematicas, vision, audio ni tool calling propias; estas dependen del modelo base `cellgemma-e4b` y no se detallan en la model card.

## Casos de uso

- Auditoria de sesgo de ascendencia en modelos de biologia computacional: el modelo sirve como brazo de control calibrado para medir cuanto del error de prediccion de expresion proviene de la etapa 1 congelada y cuanto del decodificador. Se usa comparando NSR, precision Top-50 DEG y exactitud de signo frente al decodificador `dong` original.
- Prediccion de respuesta a perturbaciones en PBMC pediatricas de Burkina Faso: permite estimar cambios de expresion en cohortes Fulani y Mossi infectadas por malaria sin reentrenar la etapa 1, gracias al prior de desplazamiento de medias especifico de ascendencia.
- Seleccion de genes candidatos en estudios de malaria: la mejora en precision Top-50 DEG (de 0,1526 a 0,2683) lo hace util para priorizar genes diferencialmente expresados antes de validacion experimental.
- Analisis de estabilidad de pipelines de inferencia: la estabilidad de ranking entre semillas (0,7658 frente a 0,2108) permite usar el modelo en flujos donde la reproducibilidad del ranking de genes es critica.
- Integracion en pipelines de investigacion reproducibles: la CLI `afriperturb verify` y la compatibilidad con `cellgemma_audit` facilitan la validacion local de resultados en entornos de laboratorio.
- Benchmarking de decodificadores alternativos: el modelo actua como referencia calibrada para evaluar nuevos decodificadores sobre las mismas cohortes y el mismo protocolo de validacion cruzada agrupada por donante.

## Benchmarks y rendimiento

Evaluacion preregistrada `F004`, n = 14 ejecuciones pareadas (5 folds `CD14_Mono` + 3 folds `CD4_T`):

| Brazo | NSR | Precision@50 Top-50 DEG | Exactitud de signo | Estabilidad de ranking (5 semillas) |
|---|---|---|---|---|
| A (etapa 1 congelada + prior `dong` occidental + decodificador `dong` occidental) | -2,2739 | 0,1526 | 0,5218 | 0,2108 |
| B (etapa 1 congelada + prior africano + decodificador `dong` occidental) | -2,4234 | 0,1237 | 0,4858 | 0,1686 |
| C (`afri_pbmc_malaria`, decodificador de etapa 2 reentrenado) | +0,0162 | 0,2683 | 0,4934 | 0,7658 |
| Contraste C - B (bootstrap pareado corregido por Holm) | +2,4397 (p < 0,0001) | +0,1446 (p < 0,0001) | +0,0075 (p = 0,0018) | Ganancia de 4,5x |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card. El decodificador de etapa 2 es un MLP de tres capas de 32 unidades, por lo que su huella de memoria es minima; el coste dominante corresponde a la etapa 1 congelada (`google/cellgemma-e4b`), cuyo requisito no se especifica.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: carga local mediante `cellgemma_audit.decoder.load_local_decoder()` y verificacion con la CLI `afriperturb verify`. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `afri_pbmc_malaria` | MLP de etapa 2 (`input_dim = 12`, `hidden_dims = [32, 32, 32]`) sobre `cellgemma-e4b` congelado | No disponible | NSR +0,0162; Precision@50 0,2683; exactitud de signo 0,4934; estabilidad 0,7658 | MIT | Hugging Face (0 descargas, 0 likes) |
| Decodificador `dong` occidental (brazo A) | No disponible | No disponible | NSR -2,2739; Precision@50 0,1526; exactitud de signo 0,5218; estabilidad 0,2108 | No disponible | Referenciado en la model card |
| Decodificador `dong` occidental con prior africano (brazo B) | No disponible | No disponible | NSR -2,4234; Precision@50 0,1237; exactitud de signo 0,4858; estabilidad 0,1686 | No disponible | Referenciado en la model card |

## Limitaciones y advertencias

- Especificidad de ensayo: entrenado estrictamente con datos de 10x Genomics Chromium 3' en PBMC (`log1p-CP10K` pseudobulk). No debe transferirse sin recalibracion a otras quimicas como Parse Evercode o Seq-Well.
- Alcance de cohorte: ajustado sobre cohortes pediatricas transversales de Burkina Faso (Fulani y Mossi, infectados y no infectados; `GSE273781`, `GSE273785`, Zenodo `10.5281/zenodo.14719257`). No hay evidencia de generalizacion a otras poblaciones, grupos de edad o geografias.
- El modelo no es un generador de texto autonomo: depende de la etapa 1 congelada y de la salida textual de esta; su uso fuera del pipeline `cellgemma_audit` no esta documentado.
- La exactitud de signo (0,4934) apenas mejora respecto al brazo A (0,5218) y empeora ligeramente frente a este; la ganancia se concentra en NSR, precision Top-50 DEG y estabilidad de ranking.
- El repositorio muestra 0 descargas y 0 likes en el momento de la consulta, y el tamano del repo figura como 0.0 GB; no hay evidencia de validacion independiente por terceros.
- No se documentan sesgos conocidos adicionales, riesgos de alucinacion en texto, limitaciones de idioma ni restricciones de licencia para uso comercial; la licencia MIT no impone restricciones comerciales segun la informacion disponible.
- La model card no detalla requisitos de hardware ni latencia, por lo que cualquier despliegue en produccion requiere una evaluacion de recursos propia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/IdrisKulubi/afri_pbmc_malaria
- Repositorio del benchmark cellgemma-ancestry-audit: https://github.com/IdrisKulubi/cellgemma-ancestry-audit
- Modelo base: https://huggingface.co/google/cellgemma-e4b
- Dataset GSE273781: https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE273781
- Dataset GSE273785: https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE273785
- Zenodo: https://doi.org/10.5281/zenodo.14719257
