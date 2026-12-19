# Dgalaxy/embeddinggemma-biomed-auscultation-lora

## Resumen

`Dgalaxy/embeddinggemma-biomed-auscultation-lora` es un adaptador LoRA de audio (17,2 MB, 4,26 M de parametros entrenables, 0,74 % del total, rango r=8) mas un conector que adapta la torre de audio del modelo base `google/embeddinggemma-biomed` a la auscultacion pulmonar clinica. El objetivo es construir un espacio de embeddings multimodal (texto-audio) para recuperacion aumentada por generacion (RAG) y triaje respiratorio, manteniendo invariante de forma bit a bit (`0.00e+00`) la torre de texto congelada del modelo base.

El adaptador se entrena sobre los conjuntos ICBHI 2017 (47 pacientes de test disjuntos, 2.636 ciclos) y se valida de forma zero-shot en el conjunto pediatrico externo SPRSound BioCAS 2022 (2.433 eventos respiratorios en 724 grabaciones). Incorpora soporte de Matryoshka Representation Learning (MRL), de modo que los embeddings de 768 dimensiones pueden truncarse a 256 dimensiones con una perdida minima de rendimiento (AUROC macro 0,7027 en 768d frente a 0,7043 en 256d).

Su relevancia actual radica en que demuestra que un adaptador de muy bajo coste computacional (menos de 5 millones de parametros entrenables) puede convertir un modelo de embeddings biomedico de proposito general en un recuperador especializado en sonidos respiratorios, sin reentrenar la torre de texto ni degradar sus capacidades linguisticas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (r=8) + conector sobre la torre de audio de `google/embeddinggemma-biomed` (modelo base multimodal de embeddings) |
| Parametros totales | 4,26 M entrenables (0,74 % del modelo base); adaptador de 17,2 MB |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | other (sujeta a los HAI-DEF Terms of Use de Google para el modelo base) |
| Formato de pesos | Checkpoint PyTorch (`.pt`, `best_audio_adapter.pt`) y vector de referencia `.npy`; libreria `sentence-transformers` |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 8 aplicado exclusivamente a la torre de audio del modelo base `google/embeddinggemma-biomed`, acompanado de un conector que proyecta las representaciones de audio al espacio de embeddings compartido con el texto. La torre de texto permanece congelada, lo que garantiza invarianza bit a bit (`0.00e+00`) en los embeddings de texto respecto al modelo original: cualquier consulta textual produce exactamente el mismo vector antes y despues de aplicar el adaptador.

El entrenamiento se realizo sobre ICBHI 2017, un corpus de auscultacion pulmonar con anotaciones de ciclos respiratorios y clases de sonidos adventicios (crackles, wheezes, ambos o ninguno). El adaptador incorpora Matryoshka Representation Learning (MRL), que permite truncar los embeddings de 768d a 256d manteniendo el rendimiento de recuperacion y clasificacion. No se dispone de informacion sobre el numero de tokens de audio procesados, la composicion exacta del dataset de entrenamiento, ni si se emplearon tecnicas de RLHF o DPO.

## Capacidades

- Generacion de embeddings de audio para auscultacion pulmonar (clasificacion de sonidos respiratorios: crackles, wheezes, normales).
- Recuperacion multimodal texto-audio y audio-a-texto en el espacio de embeddings compartido, orientada a RAG clinico.
- Clasificacion zero-shot de eventos respiratorios y triaje de pacientes (top-3 de triaje con 0,9133 de acierto en el benchmark ICBHI 2017).
- Soporte de dimensiones reducidas mediante MRL (256d con rendimiento equivalente a 768d: AUROC macro 0,7043 frente a 0,7027).
- Calibracion zero-label opcional mediante mean-shift amortiguado (`alpha=0.5`) para adaptacion a hardware de estetoscopio con deriva severa.
- Ventana deslizante configurable para analisis de grabaciones completas (`window_sec`, `hop_sec`).
- No soporta generacion de texto, tool calling, agentes ni capacidades de vision o audio general fuera del dominio de auscultacion.

## Casos de uso

- Triaje de pacientes en entornos de investigacion: el analizador procesa grabaciones de auscultacion con ventana deslizante (3 s de ventana, 1,5 s de salto) y devuelve un ranking top-3 de pacientes con mayor probabilidad de patologia respiratoria (0,9133 de acierto en ICBHI 2017).
- RAG multimodal clinico: indexar grabaciones de auscultacion en el espacio de embeddings de 256d (7,06 MB por indice de 6.898 clips) y recuperar fragmentos de audio relevantes a partir de consultas textuales, con nDCG@10 de 0,5778.
- Clasificacion de sonidos adventicios: identificar crackles, wheezes o ambos en ciclos respiratorios individuales con un score ICBHI de 0,5334 y sensibilidad de 0,415 en el conjunto de test.
- Validacion externa en hospitales con hardware distinto: el modelo funciona zero-shot en un conjunto pediatrico de otro pais y otro estetoscopio (SPRSound BioCAS 2022) con AUROC binario de 0,6175 y especificidad de 0,776.
- Deteccion de deriva de dominio en pipelines de datos: la calibracion mean-shift (`alpha=0.5`) triplica la especificidad en estetoscopios piezoelectricos (Litt3200) de 0,124 a 0,378, util para monitorizar cambios de hardware.
- Prototipado de sistemas de cribado respiratorio: construir demos interactivas (Gradio) que analicen archivos WAV de pacientes y devuelvan el triaje junto con los embeddings, como base para estudios de investigacion.
- Indexacion y busqueda de archivos clinicos de audio: generar indices vectoriales compactos (256d, 7,06 MB para casi 7.000 clips) que caben en memoria y permiten busqueda por similitud en tiempo real.

## Benchmarks y rendimiento

Resultados en ICBHI 2017 (47 pacientes de test disjuntos, 2.636 ciclos):

| Modelo | Dim / Indice (6.898 clips) | AUROC macro conciso | AUROC macro rico | Score ICBHI bruto | F1 macro bruto | nDCG@10 / mAP | Triaje top-3 |
|---|---|---|---|---|---|---|---|
| LAION-CLAP (htsat-unfused) | 512d / 14,13 MB | 0,5300 | 0,6230 | 0,5001 (Sen 0,001) | 0,1867 | 0,3292 / 0,2874 | 0,8266 |
| embeddinggemma-biomed congelado | 768d / 21,19 MB | 0,5401 | — | 0,4892 (Sen 0,000) | — | — | — |
| Phase 2.5 LoRA (768d) | 768d / 21,19 MB | 0,7027 | 0,7099 | 0,5327 (Sen 0,395) | 0,3932 | 0,5777 / 0,3946 | 0,9133 |
| Phase 2.5 LoRA (256d MRL) | 256d / 7,06 MB | 0,7043 | 0,7116 | 0,5334 (Sen 0,415) | 0,3982 | 0,5778 / 0,3999 | 0,9052 |

Validacion zero-shot en SPRSound BioCAS 2022 (2.433 eventos pediatricos en 724 grabaciones, 256d MRL):

| Configuracion | AUROC macro 4 clases | Score ICBHI 4 clases | AUROC binario / AP |
|---|---|---|---|
| Zero-shot bruto (256d MRL) | 0,6789 | 0,6275 (Sen 0,479, Spec 0,776) | 0,6175 / 0,5478 |
| Calibrado zero-label (alpha=0,5) | 0,6747 | 0,6251 (Sen 0,444, Spec 0,806) | 0,6122 / 0,5389 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el adaptador pesa 17,2 MB y el checkpoint se carga como `.pt`, por lo que el consumo dominante es el del modelo base `google/embeddinggemma-biomed`.
- GPU recomendadas: no disponible. Al tratarse de un adaptador de audio de 4,26 M de parametros sobre un modelo base de embeddings, es previsible que quepa en GPU consumer (RTX 4090, RTX 3090), aunque el autor no publica mediciones.
- Cabe en GPU consumer: no confirmado en la informacion disponible.
- Opciones de despliegue: libreria `sentence-transformers`; el autor proporciona un SDK propio (`biomed_auscultation`) con las clases `BiomedAuscultationAnalyzer` y `ClinicalMultimodalIndex`, y una demo Gradio (`app.py`). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros / tamano | Contexto | AUROC macro conciso (ICBHI) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Dgalaxy/embeddinggemma-biomed-auscultation-lora (256d MRL) | 4,26 M entrenables (17,2 MB) | No disponible | 0,7043 | other (HAI-DEF) | Hugging Face |
| embeddinggemma-biomed (congelado) | No disponible | No disponible | 0,5401 | other (HAI-DEF) | Hugging Face |
| LAION-CLAP (htsat-unfused) | No disponible (indice 14,13 MB a 512d) | No disponible | 0,5300 | No disponible | No disponible |

El adaptador supera al modelo base congelado en 0,1642 puntos de AUROC macro conciso (0,5401 frente a 0,7043) y a LAION-CLAP en 0,1743 puntos (0,5300 frente a 0,7043), con un indice vectorial de 7,06 MB frente a 14,13 MB de CLAP a 512d.

## Limitaciones y advertencias

- Prototipo de investigacion: no es un dispositivo medico, no esta validado clinicamente ni autorizado para decisiones diagnosticas o de triaje.
- La licencia del modelo base `google/embeddinggemma-biomed` exige aceptar los HAI-DEF Terms of Use de Google en Hugging Face; el uso comercial queda sujeto a dichos terminos.
- Sensibilidad limitada en clasificacion ICBHI: 0,415 en la configuracion de 256d MRL y 0,395 en 768d, lo que implica falsos negativos frecuentes en la deteccion de sonidos adventicios.
- Rendimiento zero-shot degradado en dominios externos: AUROC binario de 0,6175 en SPRSound, con especificidad de 0,124 en hardware piezoelectrico (Litt3200) sin calibracion.
- La calibracion mean-shift (`alpha=0.5`) no siempre mejora: en SPRSound reduce ligeramente el AUROC macro (0,6789 a 0,6747) y el score ICBHI (0,6275 a 0,6251), por lo que debe aplicarse como opcion selectiva.
- No hay informacion sobre sesgos demograficos, cobertura de idiomas ni comportamiento fuera del dominio de auscultacion pulmonar.
- El repositorio figura con 0 descargas y 0 likes, y el tamano del repo es 0,0 GB, lo que sugiere que los artefactos pueden no estar completos o publicados en el momento de la consulta.
- No se dispone de datos de cuantizacion, contexto, latencia ni throughput para planificar despliegues en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Dgalaxy/embeddinggemma-biomed-auscultation-lora
- Modelo base: https://huggingface.co/google/embeddinggemma-biomed
- Terminos HAI-DEF de Google: referenciados en la model card del modelo base en Hugging Face (no se proporciona URL directa en la informacion disponible)
