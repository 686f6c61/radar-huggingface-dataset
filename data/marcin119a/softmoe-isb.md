# marcin119a/softmoe-isb

## Resumen

SoftMoE ISB-CGC es un prototipo de investigacion publicado por el autor marcin119a que implementa una red de mezcla de expertos suave (Soft Mixture-of-Experts) para imputacion de datos multi-omicos. El modelo reconstruye una capa omica ausente (CNV, metilacion de ADN, miRNA o RNA-seq) a partir de las otras tres capas disponibles, resolviendo el problema recurrente en estudios oncologicos de cohortes con modalidades incompletas o muestras no emparejadas.

Tecnicamente es un modelo de dimension oculta `d_model=384` con 4 expertos y 2 capas MoE, entrenado sobre el dataset `marcin119a/ISB-CGC-MultiOmics` (revision `ade6772926f9eb0b362a34f270a12bb708439914`, CNV derivado de UCSC Xena GISTIC2) con entradas estandarizadas mediante z-score con estadisticos del split de entrenamiento. El modelo se distribuye como un unico `model.pt` con `state_dict` y `config` para `soft_moe.build_smoe_model`, acompanado de un `features.json` con los nombres ordenados de caracteristicas por modalidad.

Su relevancia radica en que ofrece una linea base reproducible y ligera para tareas de imputacion cross-omica, con resultados publicados de validacion leave-one-modality-out (Pearson aplanado medio de 0,7520). Es un prototipo de investigacion, no apto para uso clinico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Soft Mixture-of-Experts (MoE suave), `d_model=384`, 4 expertos, 2 capas MoE |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (no es un modelo de lenguaje; opera sobre vectores de caracteristicas por modalidad) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo numerico, no linguistico) |
| Licencia | no disponible |
| Formato de pesos | PyTorch (`model.pt` con claves `state_dict` y `config`); metadatos en `features.json` |

## Arquitectura y entrenamiento

El modelo es una red Soft MoE (mezcla de expertos con enrutamiento suave, sin seleccion discreta de expertos) con dimension de representacion `d_model=384`, 4 expertos y 2 capas MoE. La tarea es de reconstruccion: dada una entrada formada por las capas omicas observadas, el modelo predice los valores de la capa omitida. La salida se evalua en espacio de Pearson aplanado por modalidad.

Los datos de entrenamiento provienen del dataset `marcin119a/ISB-CGC-MultiOmics`, con CNV obtenido de UCSC Xena GISTIC2. Las entradas se normalizan con z-score usando los estadisticos del split de entrenamiento almacenados en `Main_Dataset/Preprocessing/zscore_train_stats.parquet`. El protocolo de evaluacion es leave-one-modality-out: se entrena con tres modalidades y se predice la cuarta. No se documenta en la informacion disponible el numero de tokens, la composicion exacta del dataset ni si se aplicaron tecnicas de regularizacion adicionales (dropout, weight decay, etc.).

## Capacidades

- Imputacion de una capa omica ausente a partir de las otras tres (CNV, metilacion de ADN, miRNA, RNA-seq).
- Reconstruccion cross-modal con enrutamiento suave de expertos, lo que permite combinar especializacion por subpoblaciones sin seleccion discreta.
- Entrada estandarizada por z-score, compatible con flujos de preprocesado tabulares de datos omicos.
- Evaluacion cuantitativa mediante correlacion de Pearson aplanada por modalidad.
- No es un modelo de lenguaje: no soporta generacion de texto, tool calling, agentes, razonamiento multi-paso ni capacidades multilingues.
- No dispone de modo de pensamiento, vision ni audio.

## Casos de uso

- Imputacion de CNV en cohortes con RNA-seq, metilacion y miRNA disponibles: el modelo predice el perfil de copias a partir de las otras tres capas, util cuando no todas las muestras tienen array de CNV.
- Completar metilacion de ADN en estudios donde solo se secuenciaron transcritos y miRNA: el modelo reconstruye la capa de metilacion con un Pearson de 0,7966 en el protocolo leave-one-modality-out, el mejor resultado por modalidad publicado.
- Imputacion de miRNA en cohortes con datos genomicos y transcriptomicos: el modelo alcanza 0,7926 de Pearson, adecuado para analisis exploratorios de regulacion post-transcripcional.
- Reconstruccion de RNA-seq cuando solo hay perfiles genomicos y epigeneticos: util en cohortes historicas con datos de array pero sin secuenciacion de RNA, con Pearson de 0,7000.
- Linea base reproducible para comparar metodos de imputacion multi-omica: el codigo en `wojtowicz-lab/SoftMoEOmics` y los pesos publicados permiten reproducir el protocolo leave-one-modality-out y comparar nuevos metodos.
- Analisis de integracion multi-omica en pipelines de investigacion oncologica: el modelo puede insertarse como paso de preprocesado para armonizar matrices incompletas antes de clustering o analisis de supervivencia.
- Prototipado rapido en entornos con recursos limitados: al ser un modelo ligero (`d_model=384`, 4 expertos, 2 capas MoE), puede ejecutarse en CPU o en una GPU consumer sin requisitos de memoria elevados.

## Benchmarks y rendimiento

Resultados publicados en la model card (leave-one-modality-out, Pearson aplanado):

| Modalidad imputada | Pearson |
|---|---:|
| CNV | 0,7189 |
| Metilacion | 0,7966 |
| miRNA | 0,7926 |
| RNA | 0,7000 |
| Media | 0,7520 |

No se han publicado resultados de benchmarks adicionales ni comparativas con otros metodos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con `d_model=384`, 4 expertos y 2 capas MoE el modelo es pequeno y cabe holgadamente en cualquier GPU consumer, probablemente por debajo de 1 GB en fp32.
- GPU recomendadas: no requiere GPU dedicada; cualquier RTX o incluso CPU es suficiente para inferencia.
- Cabe en GPU consumer: si, con margen amplio.
- Opciones de despliegue: PyTorch nativo mediante `soft_moe.build_smoe_model` y `torch.load`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se han identificado modelos comparables en la informacion proporcionada. Se trata de un prototipo de investigacion especifico para imputacion multi-omica sobre el dataset ISB-CGC, sin alternativas documentadas en la ficha.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SoftMoE ISB-CGC | no disponible | no aplica | Pearson medio 0,7520 (LOMO) | no disponible | Hugging Face + GitHub |
| Alternativas | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Prototipo de investigacion: la model card indica explicitamente que no es apto para uso clinico.
- Licencia no especificada: no se declara licencia en la ficha de Hugging Face, lo que impide confirmar si el uso comercial esta permitido.
- Sesgos conocidos: no documentados; al entrenarse sobre una cohorte concreta (ISB-CGC), el rendimiento puede degradarse en poblaciones o plataformas distintas.
- Riesgo de alucinacion: no aplica en el sentido linguistico, pero la imputacion puede generar valores plausibles pero incorrectos en muestras atipicas o con modalidades muy ruidosas.
- Limitaciones de contexto o idioma: no aplica; el modelo no procesa texto ni secuencias largas, sino vectores de caracteristicas por modalidad.
- Dependencia de preprocesado: requiere usar exactamente los estadisticos de z-score del split de entrenamiento (`zscore_train_stats.parquet`) y el orden de caracteristicas de `features.json`; cualquier desviacion invalida las predicciones.
- Caveat de produccion: el repo pesa 0,0 GB y tiene 0 descargas y 0 likes, lo que sugiere un artefacto recien publicado sin validacion externa; conviene reproducir los resultados antes de integrarlo en pipelines.

## Enlaces

- Hugging Face: https://huggingface.co/marcin119a/softmoe-isb
- Dataset: https://huggingface.co/datasets/marcin119a/ISB-CGC-MultiOmics
- Codigo: https://github.com/wojtowicz-lab/SoftMoEOmics
