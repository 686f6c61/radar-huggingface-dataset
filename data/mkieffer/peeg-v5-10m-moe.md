# mkieffer/pEEG-v5-10M-MoE

## Resumen

pEEG-v5-10M-MoE es un modelo fundacional de representación (feature extraction) para electroencefalografía (EEG) de cuero cabelludo, desarrollado por Max Kieffer en el marco del proyecto pEEG (thepiglab). No es un modelo de lenguaje: procesa series temporales fisiológicas y devuelve embeddings por ventana y por canal, pensados para alimentar clasificadores lineales aguas abajo. Su relevancia radica en que demuestra que una arquitectura híbrida de estado (Gated DeltaNet bidireccional) con mezcla de expertos dispersa puede igualar o superar a modelos fundacionales de EEG cinco veces mayores en tareas clínicas y de BCI.

La versión v5 introduce un backbone PEEGFlow BiGDN con Block AttnRes y SparseSwiGLUMoE (1 experto compartido + top-2 de 8 enrutados), con 9,87 M de parámetros totales y d_model=192, profundidad 6 y 6 cabezas. Trabaja sobre ventanas multiescala de 4 a 30 s a 200 Hz, con soporte para montajes referenciales y bipolares arbitrarios de 2 a 128+ canales mediante un codificador posicional de electrodos (ElectrodePE6D).

El modelo se publica con resultados de validación estricta sobre 14 tareas (media macro del 55,12 %, +2,06 pp frente al ancla v2_big de 51,1 M), con especial mejora en imaginación motora (BCIC-IV-2a: 45,63 %) y potenciales evocados P300 (ERP-BCI: 76,20 % AUROC). La licencia es de uso responsable y restringe el uso comercial: el corpus de preentrenamiento incluyó un 0,42 % de un almacén de audio verificado como CC BY-NC 4.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | PEEGFlow BiGDN (Gated DeltaNet bidireccional) + Block AttnRes + SparseSwiGLUMoE (1 compartido + top-2/8 enrutados) |
| Parametros totales | 9,87 M (checkpoint); tier etiquetado como 10,1 M MoE |
| Parametros activos | No disponible (top-2 de 8 expertos enrutados, sin recuento activo publicado) |
| Longitud de contexto | Ventanas multiescala de 4 a 30 s; escalado lineal en tiempo de secuencia |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No aplica (modelo de senal EEG, no linguistico) |
| Licencia | peeg-responsible-use-research (uso academico y evaluacion no comercial) |
| Formato de pesos | PyTorch (`ckpt.pt`, 37,8 MB) + `config.json` |

Especificaciones adicionales del backbone: `d_model=192`, `depth=6`, `n_heads=6`, `patch_samples=100`. Entrada: EEG de cuero cabelludo a 200 Hz, filtro paso banda 0,3-75 Hz con notch de red, normalizacion `uV/100` y recorte a `[-20, 20]`.

## Arquitectura y entrenamiento

El backbone combina una capa de estado bidireccional tipo Gated DeltaNet (BiGDN) con atención residual por bloques (Block AttnRes) y una capa de mezcla de expertos dispersa con activación SwiGLU. La elección de DeltaNet bidireccional aporta escalado lineal en la longitud de secuencia, lo que permite procesar grabaciones de alta densidad de canales y ventanas largas sin el coste cuadrático de la atención completa. El patchado fijo de 100 muestras (0,5 s a 200 Hz) junto con ventanas multiescala de 4 a 30 s configura la entrada.

El preentrenamiento es auto-supervisado (self-supervised) sobre un corpus agregado de 5.791 sujetos con protocolo de retención sin fuga (subject-disjoint zero-leakage). El corpus Commercial-27 pre-cuarentena comprende 10.124 horas; el 0,42 % corresponde a un almacén de audio auditivo posteriormente verificado como CC BY-NC 4.0, motivo por el que el checkpoint se libera solo para investigación. La model card menciona flow matching entre las etiquetas del modelo, aunque no se detalla la función de pérdida exacta ni el desglose completo del dataset. No se documenta RLHF ni DPO (no aplica a un modelo de representación).

## Capacidades

- Extracción de embeddings de EEG en dos vistas: `pooled` (vector de 192 dimensiones por ventana) y `per_channel` (192 dimensiones por canal).
- Soporte zero-shot de montajes referenciales 10-20 y 10-10, así como bipolares, de 2 a 128+ canales, mediante codificación posicional de electrodos (ElectrodePE6D).
- Clasificación aguas abajo con sondas lineales congeladas (regresión logística L2) sobre tres cabezas: pooled, per-channel y pooled-time.
- Tareas fisiológicas cubiertas en evaluación: imaginación motora, potenciales evocados P300, detección de eventos EEG (TUEV), crisis epilépticas (Siena), estadificación del sueño (HMC, Sleep-EDF), carga cognitiva (EEGMAT), afecto (FACED), SSVEP, habla interna e ICU (HMS-6).
- Procesamiento en bfloat16 en GPU con `torch.amp.autocast`.
- No soporta tool calling, agentes, generación de texto ni capacidades multimodales linguisticas: es exclusivamente un codificador de senal.

## Casos de uso

- Decodificación de imaginación motora en interfaces cerebro-computador: el modelo obtiene 45,63 % de balanced accuracy en BCIC-IV-2a, por lo que sirve como extractor congelado para prototipos de BCI que necesiten calibrar con pocos datos por sujeto.
- Detección de potenciales evocados P300: con 76,20 % AUROC en ERP-BCI, es adecuado para sistemas de speller o selección de estímulos en paradigmas oddball, usando el embedding per-channel para localizar la respuesta en electrodos posteriores.
- Monitorización de crisis epilépticas: 94,81 % AUROC en Siena permite integrar el encoder en pipelines de alerta temprana sobre EEG continuo, con la salvedad de que no es un dispositivo médico.
- Estadificación automática del sueño: 74,95 % en HMC y 73,01 % en Sleep-EDF lo hacen utilizable como extractor para clasificadores de fases (N1-N3, REM, vigilia) en estudios de sueño.
- Detección de eventos anómalos en EEG clínico: 61,70 % en TUEV para identificación de espigas, ondas lentas y artefactos, útil en triaje previo a revisión humana.
- Evaluación de carga cognitiva en entornos de trabajo: 87,94 % AUROC en EEGMAT permite construir estimadores de esfuerzo mental para estudios de factor humano.
- Investigación en neurociencia computacional: al ser un modelo de 9,87 M parámetros con throughput 1,23x superior al ancla v2_big (3,86 ms por ventana de 19 canales x 10 s), es viable para barridos masivos de sujetos y condiciones en un solo servidor.

## Benchmarks y rendimiento

Resultados de validación estricta (`VAL`, particiones disjuntas por sujeto; `TEST` sellado) con sondas lineales congeladas, comparados con el ancla `pEEG v2_big` (51,1 M):

| Benchmark | Metrica | pEEG-v5-10M-MoE | v2_big | Delta |
|---|---|---|---|---|
| HMS-6 (ICU) | BAcc (%) | 50,52 | 56,78 | -6,26 pp |
| TUEV (eventos) | BAcc (%) | 61,70 | 54,62 | +7,08 pp |
| Siena (crisis) | AUROC (%) | 94,81 | 97,86 | -3,06 pp |
| HMC (sueno) | BAcc (%) | 74,95 | 75,14 | -0,20 pp |
| Sleep-EDF | BAcc (%) | 73,01 | 74,13 | -1,13 pp |
| BCIC-IV-2a (MI) | BAcc (%) | 45,63 | 38,28 | +7,36 pp |
| BCIC-2a NA (4-40 Hz) | BAcc (%) | 32,68 | 28,40 | +4,28 pp |
| PhysioNet-MI (64ch) | BAcc (%) | 46,43 | 45,62 | +0,81 pp |
| PhysMI NA (4-40 Hz) | BAcc (%) | 32,25 | 34,10 | -1,85 pp |
| FACED (afecto) | BAcc (%) | 28,52 | 25,88 | +2,64 pp |
| ERP-BCI (P300) | AUROC (%) | 76,20 | 59,54 | +16,65 pp |
| EEGMAT (carga) | AUROC (%) | 87,94 | 90,34 | -2,40 pp |
| SSVEP-Nakanishi | BAcc (%) | 41,11 | 35,56 | +5,56 pp |
| Inner Speech | BAcc (%) | 25,88 | 26,54 | -0,66 pp |
| Media 14 tareas | Macro mean | 55,12 % | 53,06 % | +2,06 pp (7/14 victorias) |

## Requisitos de hardware

- VRAM para inferencia: el checkpoint ocupa 37,8 MB en disco; con 9,87 M de parámetros, la inferencia en bfloat16 requiere del orden de decenas de MB de pesos, más activaciones según lote y número de canales. No se publica una cifra oficial de VRAM.
- GPU recomendadas: cualquier GPU con soporte bfloat16 (Ampere o posterior) es suficiente; el modelo está pensado para ejecutarse en CUDA o CPU. No requiere A100 ni H100.
- Cabe holgadamente en GPU de consumo: RTX 3060, RTX 4060, RTX 4090, e incluso en CPU para lotes pequeños.
- Opciones de despliegue: el paquete `thepiglab/pEEG` (PyTorch) mediante `eegfm.eval.run.load_encoder`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia: 3,86 ms por ventana de 19 canales x 10 s en GPU, con throughput 1,23x superior al ancla v2_big y escalado lineal en la longitud de secuencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / ventana | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| pEEG-v5-10M-MoE | 9,87 M | 4-30 s, 2-128+ canales | BiGDN + MoE dispersa, SSL | Uso responsable, solo no comercial | Hugging Face + GitHub |
| pEEG v2_big (ancla interna) | 51,1 M | Multiescala | Generación previa del mismo proyecto | No disponible en esta ficha | Referenciado como ancla |
| Otros modelos fundacionales de EEG | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone en la información proporcionada de comparaciones con modelos fundacionales de EEG de terceros (por ejemplo, arquitecturas tipo transformer sobre señales EEG de otros grupos); la única comparación publicada es contra el ancla interna v2_big.

## Limitaciones y advertencias

- No es un dispositivo médico: la model card lo declara explícitamente como modelo de investigación e ingeniería; los resultados no deben usarse para diagnóstico clínico.
- Licencia restrictiva: `peeg-responsible-use-research` limita el uso a investigación académica y evaluación no comercial, derivado de que el 0,42 % del corpus de preentrenamiento es CC BY-NC 4.0.
- Los resultados reportados son solo sobre `VAL`; las particiones `TEST` permanecen selladas, por lo que no hay cifras de test independientes publicadas.
- Rendimiento desigual: pierde frente al ancla en HMS-6 (-6,26 pp), Siena (-3,06 pp) y EEGMAT (-2,40 pp); no es superior en todas las tareas pese a la mejora media.
- Tareas con rendimiento cercano al azar: Inner Speech (25,88 %) y FACED (28,52 %) indican que el modelo no captura bien habla interna ni estados afectivos con estas sondas.
- Dependencia de la normalización de entrada: requiere 200 Hz, filtro 0,3-75 Hz con notch y recorte a `[-20, 20]`; entradas fuera de ese preprocesado degradarán los embeddings.
- Riesgo de fuga en evaluación: aunque el protocolo es subject-disjoint, la evaluación con sondas lineales congeladas puede no reflejar el rendimiento con fine-tuning completo.
- Sin datos publicados sobre sesgos por subpoblación (edad, patología, equipo de registro), cuantizaciones soportadas ni comportamiento fuera del dominio de EEG de cuero cabelludo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mkieffer/pEEG-v5-10M-MoE
- Repositorio de código: https://github.com/thepiglab/pEEG
- Licencia (archivo en el repo del modelo): https://huggingface.co/mkieffer/pEEG-v5-10M-MoE/blob/main/LICENSE
- Cita: Kieffer, Max; Negoita, Serban; et al. "pEEG: Scaling, Causal Physics, and Client-Side Generative Foundation Modeling for Scalp EEG" (2026).
