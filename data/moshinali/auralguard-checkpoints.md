# MoshinAli/auralguard-checkpoints

## Resumen

AuralGuard es un sistema de deteccion de voz sintetica (deepfake de audio) desarrollado por investigadores de la American International University-Bangladesh (AIUB). No es un modelo generativo, sino un clasificador de audio que distingue habla autentica de habla generada por IA. Su propuesta central es un enfoque de aprendizaje de una sola clase (one-class) con multiples vistas, disenado para generalizar ante vocoders y codecs nunca vistos durante el entrenamiento.

El sistema combina dos flujos de representacion: por un lado, las capas superiores de WavLM-Large (315,45 M de parametros) capturan informacion linguistico-fonetica de alto nivel; por otro, caracteristicas fisicas de bajo nivel (LFCC y Modified Group Delay) procesadas por un ResNet 2D capturan artefactos de vocoder y fase. Ambos flujos se fusionan mediante cross-attention bidireccional con gating y una Graph Attention Network, y se optimizan con una perdida de centroide ortogonal (OCS) y alineamiento contrastivo supervisado.

Su relevancia actual radica en dos problemas practicos de la forense de audio: el colapso de generalizacion cross-domain (los detectores entrenados en un corpus fallan ante vocoders nuevos) y la mala calibracion de las probabilidades de salida, un requisito creciente para la admisibilidad de evidencia pericial (criterios Daubert, articulo 50 del Reglamento europeo de IA). El repositorio incluye checkpoints, manifiestos de evaluacion estandarizados y registros reproducibles de artefactos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Dual-stream: WavLM-Large (capas superiores) + ResNet 2D sobre LFCC/MGD, fusion con cross-attention bidireccional, GAT y scoring OCS |
| Parametros totales | 315,92 M |
| Parametros activos | no aplica (no es MoE); parametros entrenables: 38,26 M (12,1 %) |
| Longitud de contexto | no disponible (clasificacion por utterance de audio) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | checkpoints PyTorch (pytorch); no se especifican safetensors ni GGUF |

## Arquitectura y entrenamiento

AuralGuard es una arquitectura de dos flujos (dual-stream multi-view). La vista A fine-tunea solo las tres capas superiores del backbone WavLM-Large (aproximadamente 37,79 M de parametros) y congela el 88 % del backbone; la vista B extrae artefactos fisicos de vocoder y fase mediante coeficientes cepstrales de frecuencia lineal (LFCC) y Modified Group Delay (MGD), procesados por un ResNet 2D. En la etapa II, ambos flujos se fusionan con Bidirectional Cross-Attention Gating y una Graph Attention Network (GAT). Ademas se entrenan 0,47 M de parametros de adaptador y fusion.

El entrenamiento sigue un protocolo "train-once": el modelo se entrena estrictamente una vez sobre ASVspoof 2019 LA y se evalua zero-shot, sin fine-tuning, sobre corpus held-out (In-the-Wild, WaveFake), con 250.382 ensayos de evaluacion totales. La etapa III optimiza un centroide autentico hiperesferico compacto mediante Orthogonal Centroid Scoring (OCS) y alineamiento Supervised Contrastive (SupCon), produciendo probabilidades posteriores calibradas por temperatura. La innovacion principal es acoplar WavLM con artefactos de fase para superar la "ceguera a vocoders" de los modelos fundacionales, y usar clasificacion de una sola clase para detectar spoofs no modelados.

## Capacidades

- Clasificacion binaria de audio: distingue habla autentica de habla generada por IA (audio deepfake detection).
- Deteccion zero-shot de vocoders no vistos (HiFi-GAN, WaveGlow) y de audio transmitido por codecs.
- Generalizacion cross-domain: evaluado en ASVspoof 2019 LA, In-the-Wild y WaveFake sin reentrenamiento.
- Calibracion de probabilidades: salida posterior calibrada por temperatura, con metricas ECE y Brier score.
- Deteccion de una sola clase (one-class): modela la distribucion de habla autentica y detecta desviaciones.
- Analisis forense de artefactos fisicos de fase y vocoder (LFCC, MGD).
- Inferencia en tiempo casi real (RTF 0,0217).
- No soporta generacion de texto, codigo, vision, tool calling ni razonamiento multi-paso; es exclusivamente un clasificador de audio.

## Casos de uso

- Verificacion forense de grabaciones: el modelo emite probabilidades calibradas (ECE out-of-domain de 0,1028), lo que permite presentar un grado de confianza defendible en un informe pericial y cumplir requisitos de admisibilidad de evidencia.
- Moderacion de plataformas de audio: filtrado automatico de voces sinteticas en contenido subido por usuarios, con inferencia a RTF 0,0217 sobre GPU T4 para procesar grandes volumenes en tiempo casi real.
- Deteccion de fraude por suplantacion de voz: analisis de llamadas o mensajes de voz sospechosos antes de autorizar operaciones, apoyandose en la deteccion de artefactos de vocoder.
- Verificacion de autenticidad en periodismo y verificacion de hechos: comprobacion de entrevistas o clips de audio antes de su publicacion, con evaluacion zero-shot ante generadores desconocidos.
- Cumplimiento del Reglamento europeo de IA: sistemas de marcado y deteccion de contenido sintetico exigidos por el articulo 50, aprovechando la calibracion de probabilidades.
- Investigacion en forense de voz: banco de pruebas reproducible con manifiestos estandarizados y registros de artefactos para comparar detectores bajo protocolo train-once.
- Monitorizacion de pipelines de sintesis de voz: control de calidad en produccion de TTS para detectar si el audio generado es identificable como sintetico.

## Benchmarks y rendimiento

Resultados publicados en la model card (entrenamiento unico en ASVspoof 2019 LA, evaluacion zero-shot; intervalos bootstrap del 95 %):

| Modelo | Representacion | EER in-domain 19LA (%) | min t-DCF | EER zero-shot In-the-Wild (%) | EER zero-shot WaveFake (%) |
|---|---|---|---|---|---|
| B1 LFCC-LCNN | LFCC 60-dim | 16,29 | 0,6131 | 50,62 | 45,32 |
| B2 RawNet2 | Sinc-Conv raw | 8,99 | 0,3444 | 38,08 | 50,37 |
| B3 AASIST | Sinc-Conv raw | 10,63 | 0,3921 | 42,33 | 49,89 |
| B5 WavLM+OCS | WavLM-Large (ultimas 3 capas) | 2,86 | 0,1041 | 16,55 | 47,43 |
| AuralGuard v1 | WavLM + artefactos | 3,58 | 0,1326 | 26,02 | 30,66 |
| AuralGuard v2 | WavLM + artefactos + SupCon | 5,27 | 0,1881 | 19,90 | 28,76 |

AuralGuard v2 mejora el EER en WaveFake hasta 28,76 % (18,67 puntos mejor que WavLM de una sola vista) y alcanza 19,90 % de EER zero-shot en In-the-Wild, a costa de un peor rendimiento in-domain (5,27 % frente a 2,86 % de B5). La calibracion out-of-domain reportada es ECE de 0,1028. La model card menciona ademas una tabla de calibracion y metricas de decision (balanced accuracy, F1 en umbral EER) que no aparece completa en la informacion disponible.

## Requisitos de hardware

- VRAM de inferencia: 14,56 GB de pico segun la model card (medido en NVIDIA Tesla T4).
- GPU recomendadas: NVIDIA Tesla T4 valida para produccion; por memoria, tambien A100, H100, L4 o RTX 4090 (24 GB) son compatibles con el pico reportado.
- GPU de consumo: cabe en RTX 4090 y RTX 3090 (24 GB); no cabe en GPUs de 16 GB o menos con el pico de 14,56 GB mas overhead del framework.
- Despliegue: PyTorch nativo; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplicables a un clasificador de audio).
- Latencia y throughput: RTF de 0,0217, aproximadamente 46 veces mas rapido que tiempo real en T4.
- Tamano del repositorio: 121,0 GB (incluye checkpoints, manifiestos y registros; conviene descargar solo los artefactos necesarios).

## Comparativa con modelos similares

| Modelo | Parametros | Enfoque | EER In-the-Wild zero-shot (%) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AuralGuard v2 | 315,92 M | Multivista WavLM + artefactos, one-class calibrado | 19,90 | MIT | Hugging Face |
| WavLM+OCS (B5) | 315,45 M | WavLM-Large fine-tune ultimas 3 capas | 16,55 | no disponible | baseline del paper |
| AASIST | no disponible | Sinc-Conv raw waveform | 42,33 | no disponible | baseline del paper |
| RawNet2 | no disponible | Sinc-Conv raw waveform | 38,08 | no disponible | baseline del paper |
| LFCC-LCNN | no disponible | LFCC + LCNN | 50,62 | no disponible | baseline del paper |

Frente a los baselines clasicos (AASIST, RawNet2, LFCC-LCNN), AuralGuard mejora notablemente la generalizacion zero-shot en In-the-Wild y, sobre todo, en WaveFake. Frente a WavLM de una sola vista, sacrifica rendimiento in-domain y en In-the-Wild a cambio de una mejora sustancial en WaveFake y de calibracion de probabilidades, su ventaja diferencial.

## Limitaciones y advertencias

- El rendimiento in-domain (EER 5,27 %) es peor que el de WavLM+OCS (2,86 %); la mejora en generalizacion tiene coste en precision sobre el dominio de entrenamiento.
- El EER zero-shot en WaveFake sigue siendo alto (28,76 %): util como senal, pero insuficiente como unico criterio en decisiones de alto riesgo.
- El EER zero-shot en In-the-Wild (19,90 %) empeora respecto a WavLM de una sola vista (16,55 %); el cambio de canal acustico sigue siendo un reto.
- Riesgo de falsos positivos sobre habla autentica con codecs agresivos, ruido o condiciones acusticas atipicas; requiere umbral calibrado por dominio.
- No se especifican idiomas soportados; el entrenamiento se basa en corpus mayoritariamente en ingles (ASVspoof, WaveFake, In-the-Wild), por lo que el comportamiento en otras lenguas es incierto.
- No hay informacion sobre sesgos por genero, edad, acento o dialecto; conviene auditar antes de uso en produccion.
- Licencia MIT permite uso comercial, pero el modelo se distribuye como artefacto de investigacion; no hay garantias de soporte ni mantenimiento.
- El repositorio de 121 GB puede implicar costes de descarga y almacenamiento considerables.
- No se documentan cuantizaciones ni formatos alternativos de pesos, lo que limita el despliegue en entornos con poca VRAM.
- La publicacion esta en revision (Elsevier MLWA); los resultados no han pasado revision por pares en el momento de redactar esta ficha.

## Enlaces

- Hugging Face: https://huggingface.co/MoshinAli/auralguard-checkpoints
- Repositorio de codigo: https://github.com/MIHMahmudEli/auralguard.git
- Demostracion web: https://huggingface.co/spaces/MohsinElis/auralguard-deepfake-detector
- Manifiestos de evaluacion: https://huggingface.co/MoshinAli/auralguard-checkpoints/tree/main/manifests
- Registros de artefactos: https://huggingface.co/MoshinAli/auralguard-checkpoints/tree/main/logs
- ORCID autor principal: https://orcid.org/0009-0003-8687-2516
- ORCID coautor: https://orcid.org/0009-0001-6002-1896
