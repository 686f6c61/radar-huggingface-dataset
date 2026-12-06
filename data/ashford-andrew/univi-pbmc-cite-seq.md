# ashford-andrew/UniVI-PBMC-CITE-seq

## Resumen

UniVI-PBMC-CITE-seq es un checkpoint de referencia del modelo UniVI, un autoencoder variacional (VAE) multimodal disenado para el analisis integrado de datos de celula unica. Lo publica el autor ashford-andrew como parte del trabajo "UniVI" (Ashford AJ et al., Genome Research, 2026). El modelo aprende representaciones latentes conjuntas de expresion genica (RNA) y niveles de proteinas de superficie (ADT) a partir de datos CITE-seq, y permite predecir la abundancia de proteinas a partir del perfil transcriptomico.

Este checkpoint concreto se ha reentrenado sobre el conjunto publico PBMC CITE-seq de Hao et al. (GEO GSE164378), con un split estratificado por tipo celular de 37.862 celulas de entrenamiento, 4.722 de validacion y 119.180 de test, cubriendo un panel de 228 etiquetas derivadas de anticuerpos. No es el checkpoint original del articulo, sino una referencia reproducible con preprocesado fijado.

Su relevancia practica esta en que ofrece un pipeline completo y versionado (pesos, transformaciones de preprocesado, orden de features y metricas de evaluacion) para tareas de prediccion de proteinas, alineamiento multimodal y transferencia de etiquetas en inmunologia de celula unica. El repositorio ocupa 0,0 GB y acumula 84 descargas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Autoencoder variacional (VAE) multimodal para integracion RNA/ADT |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje) |
| Tipos de cuantizacion | no disponible (pesos en `model.pt`, sin variantes GGUF/AWQ) |
| Idiomas soportados | no disponible (dominio biologico, no linguistico) |
| Licencia | no disponible en la model card; el codigo fuente de UniVI es MIT y el dataset original reporta CC BY 4.0, pero la licencia de los pesos no se especifica |
| Formato de pesos | `model.pt` (PyTorch) junto con `preprocessing.joblib` (joblib) |

## Arquitectura y entrenamiento

UniVI es un autoencoder variacional multimodal que proyecta dos modalidades (expresion genica y conteos de anticuerpos) a un espacio latente compartido. El checkpoint almacena en `model.pt` los pesos, la configuracion y los conmutadores de objetivos de entrenamiento; el preprocesado correspondiente se guarda por separado en `preprocessing.joblib` y debe usarse conjuntamente con los pesos, sin reajustarlo al aplicar la referencia. El orden de las features transformadas queda registrado en `rna_features.json` y `adt_features.json`.

El entrenamiento se realizo sobre el dataset PBMC CITE-seq de Hao et al., con un split estratificado por tipo celular (no por donante) de 37.862 celulas de entrenamiento, 4.722 de validacion y 119.180 de test. El preprocesado se ajusto unicamente sobre las celulas de entrenamiento. Las predicciones de proteinas se expresan en unidades preprocesadas de ADT, no en conteos crudos. Las versiones de paquetes estan fijadas en `versions.json` y el codigo fuente de UniVI esta anclado al commit `c573e6637edd635189a906e996ca8e521b3aca71`.

## Capacidades

- Prediccion de niveles de proteinas de superficie (228 ADT) a partir de perfiles de expresion genica.
- Aprendizaje de representaciones latentes multimodales conjuntas de RNA y proteina.
- Alineamiento entre modalidades, evaluado con FOSCTTM bidireccional y Recall@1/5/10 sobre embeddings latentes originales (no sobre coordenadas UMAP).
- Transferencia de etiquetas: clasificacion de tipos celulares usando celulas de entrenamiento como referencia y celulas retenidas como consulta, con metricas de accuracy, macro-F1 y matrices de confusion.
- Exploracion interactiva de los datos CITE-seq en 3D mediante un Space de Hugging Face.
- No exporta una cabeza de clasificacion de tipos celulares entrenada; las anotaciones se emplean solo para evaluacion.

## Casos de uso

- Prediccion de panel de proteinas en experimentos de scRNA-seq: dado un AnnData de conteos de RNA, el modelo estima la abundancia de las 228 proteinas del panel sin necesidad de realizar la libreria de anticuerpos, reduciendo coste experimental.
- Integracion multimodal en estudios de inmunologia: proyectar RNA y ADT en un espacio latente comun para analizar poblaciones de celulas mononucleares de sangre periferica (PBMC) de forma conjunta.
- Transferencia de etiquetas en nuevos datasets: usar las celulas de entrenamiento como referencia para anotar celulas consulta de un experimento propio, con metricas de accuracy y macro-F1 ya documentadas.
- Validacion de pipelines bioinformaticos: servir como referencia reproducible con preprocesado fijado y versiones ancladas para comparar implementaciones de integracion multimodal.
- Analisis exploratorio interactivo: el Space asociado permite inspeccionar la estructura del dataset CITE-seq en 3D antes de disenar analisis downstream.
- Docencia y formacion en biologia computacional: ejemplo completo de VAE multimodal con codigo MIT, documentacion en Read the Docs y datos publicos CC BY 4.0.

## Benchmarks y rendimiento

| Metrica | Resultado |
|---|---|
| Correlacion de Pearson RNA-proteina (mediana, test) | 0,5388 |
| FOSCTTM bidireccional | en `alignment_metrics.json` / `alignment_metrics.csv` (no se detalla el valor en la informacion disponible) |
| Recall@1/5/10 | en `alignment_metrics.json` / `alignment_metrics.csv` (no se detalla el valor) |
| Accuracy y macro-F1 de transferencia de etiquetas | en `alignment_metrics.json` / `alignment_metrics.csv` (no se detalla el valor) |

Los ficheros `metrics.json`, `protein_metrics.csv`, `alignment_metrics.json` y `alignment_metrics.csv` contienen las metricas completas, incluidos los conteos de consultas y candidatos evaluados. No se han publicado en la informacion disponible comparaciones numericas con otros modelos.

## Requisitos de hardware

- El repositorio ocupa 0,0 GB y los pesos se distribuyen en un unico `model.pt`; el modelo es de escala pequena en comparacion con LLM, por lo que la inferencia cabe con holgura en GPU consumer.
- VRAM estimada: no disponible de forma explicita; por el tamano del repositorio, es esperable que quepa en GPUs con 8-16 GB, aunque no se confirma en la documentacion.
- GPU recomendadas: no especificadas; cualquier GPU con soporte CUDA y suficiente memoria para cargar el checkpoint y los lotes de celulas deberia ser suficiente.
- Despliegue: inferencia via PyTorch directamente; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI (no aplican a este tipo de modelo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Modalidades | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| UniVI-PBMC-CITE-seq | VAE multimodal | RNA + ADT | no aplica | no disponible para pesos | Hugging Face |
| Modelos de integracion CITE-seq tipo totalVI / scVI | VAE multimodal | RNA + ADT | no aplica | MIT (codigo) | scvi-tools |
| Metodos de transferencia de etiquetas tipo Seurat | basados en anclas | RNA (+ ADT opcional) | no aplica | GPL (segun version) | CRAN / GitHub |

No se dispone de resultados numericos comparativos en la informacion proporcionada; la comparativa anterior es cualitativa y se basa en la categoria de herramienta, no en mediciones.

## Limitaciones y advertencias

- El split esta estratificado por tipo celular y no retenido por donante, por lo que los resultados no demuestran generalizacion a donantes no vistos.
- Las predicciones de proteinas usan unidades preprocesadas de ADT, no conteos crudos; comparaciones directas con conteos requieren aplicar la misma transformacion.
- No se exporta una cabeza de clasificacion de tipos celulares entrenada; las anotaciones solo se usan para evaluacion.
- El preprocesado no debe reajustarse al aplicar la referencia: debe usarse `preprocessing.joblib` tal cual.
- La licencia de los pesos no esta especificada; la licencia MIT del codigo no cubre automaticamente datos ni pesos, y el dataset original reporta CC BY 4.0.
- Solo deben cargarse checkpoints y ficheros de preprocesado de confianza, segun advierte la propia model card.
- Ambito limitado a PBMC y al panel de 228 ADT; no se garantiza su validez en otros tejidos o paneles de proteinas.
- Riesgo de sesgo derivado de la composicion del dataset de origen (PBMC de Hao et al.) y de la estratificacion por tipo celular.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ashford-andrew/UniVI-PBMC-CITE-seq
- Explorador interactivo 3D: https://huggingface.co/spaces/ashford-andrew/UniVI-explorer
- Dataset procesado (Zenodo): https://zenodo.org/records/22883697
- Articulo UniVI (Genome Research, 2026): https://doi.org/10.1101/gr.281431.125
- Codigo fuente: https://github.com/Ashford-A/UniVI
- Documentacion: https://univi.readthedocs.io/
- Version anterior del repositorio: https://huggingface.co/ashford-andrew/UniVI-PBMC-CITE-seq/tree/575bf05e4070d8aec6e7d18fe9492dca0cf14167
- Checkpoint anterior archivado (Zenodo): https://doi.org/10.5281/zenodo.24150907
- Dataset original Hao et al. (GEO): GSE164378
