# HCedric/IMPACTSeg

## Resumen

IMPACT-Seg es un modelo de segmentación semántica 3D para imagen médica desarrollado por HCedric (grupo HEMONCedric, ligado a radioterapia oncológica). Su propuesta central es un único conjunto de pesos capaz de segmentar 126 estructuras anatómicas sobre tres modalidades distintas —TC de planificación, CBCT de haz cónico y resonancia magnética— sin indicador de modalidad ni ajuste fino por modalidad. El problema que resuelve es el de la contorneado automático en flujos de radioterapia, donde el mismo paciente se escanea repetidamente en TC, CBCT diarios y RM.

El repositorio distribuido contiene dos variantes de red de segmentación fina: una red 2.5D (U-Net con codificador residual, cinco pliegues de 206 MB cada uno, entrada de 5 cortes axiales adyacentes a 288×288) y una red 3D (U-Net con codificador residual, cinco pliegues de 608 MB, parche de 128×128×128). Ambas se entrenaron durante 2 millones de iteraciones sobre TC, CBCT real y simulado, y RM. Además se incluye una red 3D ligera "coarse" de 7 millones de parámetros que predice 11 clases de regiones corporales y tejidos.

Su relevancia actual radica en dos resultados publicados por el autor: robustez muy superior a los comparadores sobre CBCT real (Dice medio 0.842 frente a 0.671 del mejor método alternativo en SynthRAD) y el primer puesto en las clasificaciones de Learn2Reg AbdomenMRCT y ThoraxCBCT usando las características de la última capa del decodificador 3D como similitud para registro multimodal. La licencia es Apache 2.0, pero el autor indica explícitamente que es de uso en investigación y no un dispositivo clínicamente validado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | U-Net con codificador residual; variantes 2.5D (entrada de 5 cortes axiales) y 3D (volumétrica) |
| Parametros totales | No disponible de forma explícita; la red coarse-3d declara 7 M de parámetros |
| Parametros activos | No disponible (no es un modelo MoE) |
| Longitud de contexto | No aplica; entrada por parche. 2.5D: 5 cortes de 288 × 288 px. 3D: parche de 128 × 128 × 128 vóxeles. Red coarse: 128 × 128 × 128 a 3 mm |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (modelo de imagen, sin componente de texto) |
| Licencia | Apache 2.0 |
| Formato de pesos | Pesos en formato nativo de la librería konfai; el modelo anuncia salidas NIfTI. Tamaño del repo: 12.4 GB. Pesos por pliegue: 206 MB (fine-2.5d), 608 MB (fine-3d), 29 MB (coarse-3d) |

Otras especificaciones relevantes: normalización BatchNorm en la variante 2.5D e InstanceNorm en las variantes 3D; 131 etiquetas en `fine` (126 efectivamente predichas) y 11 clases en `coarse`; pipeline de Hugging Face `image-segmentation`.

## Arquitectura y entrenamiento

Las redes finas son U-Nets con codificador residual. La variante 2.5D procesa cinco cortes axiales adyacentes a resolución 288 × 288 con normalización BatchNorm y predice la máscara del corte central; la variante 3D opera sobre volúmenes de 128 × 128 × 128 con InstanceNorm y, según el autor, obtiene mayor precisión gracias a un contexto espacial más amplio, relevante para asignar niveles de vértebras y costillas. La red coarse es una U-Net residual 3D ligera de 7 millones de parámetros, entrenada a 3 mm de resolución.

El entrenamiento conjunto se realizó durante 2 millones de iteraciones sobre TC, CBCT real, CBCT simulado y RM, en cinco pliegues con particiones de pacientes distintas; cada pliegue es un modelo completo y el ensamble de los cinco es la opción más precisa sobre datos nuevos. La red coarse se entrenó con una única partición (2661 volúmenes de entrenamiento, 100 de validación y 64 de prueba). No se indica en la información disponible el uso de RLHF/DPO (no aplica a un modelo de segmentación), ni el número de tokens o vóxeles totales del corpus de entrenamiento. Como innovación destacable, el autor señala que las características de la última capa del decodificador del modelo 3D funcionan como métrica de similitud para registro multimodal, habiendo alcanzado el primer puesto en los leaderboards Learn2Reg AbdomenMRCT y ThoraxCBCT.

## Capacidades

- Segmentación semántica 3D de 126 estructuras anatómicas: órganos abdominales y torácicos, los cinco lóbulos pulmonares, cámaras cardiacas y grandes vasos, cada vértebra y costilla por nivel, huesos pélvicos y de extremidades, musculatura del tronco y órganos en riesgo de cabeza y cuello.
- Funcionamiento sin indicador de modalidad: los mismos pesos procesan TC de planificación, CBCT real y simulado, y RM, sin ajuste fino por modalidad.
- Predictor adicional de 11 clases coarse de región corporal y tejido: tejido subcutáneo, músculo, cavidades abdominal y torácica, huesos, estructura glandular, pericardio, implante mamario, mediastino, médula espinal y cerebro.
- Extracción de características del decodificador 3D para tareas de registro multimodal de imágenes (similitud de registro), con resultados de primer nivel en Learn2Reg.
- Inferencia NIfTI end-to-end: entra un volumen clínico y sale la máscara.
- No incluye generación de texto, razonamiento, código, tool calling, capacidades de agentes ni procesamiento de lenguaje natural.

## Casos de uso

- Contorneado automático de órganos en riesgo en planificación de radioterapia: la red 3D predice 126 estructuras sobre el TC de planificación, incluyendo cada vértebra y costilla por nivel, lo que ahorra el contorno manual del médico y reduce variabilidad interobservador.
- Seguimiento diario con CBCT en imagen guiada por radiación (IGRT): la variante 3D mantiene un Dice de 0.842 sobre CBCT real en SynthRAD, frente a 0.671 del mejor comparador, lo que la hace apta para recontorneado adaptativo diario del paciente sobre el CBCT de acelerador.
- Radioterapia guiada por RM: los mismos pesos segmentan RM sin reentrenamiento, con un Dice de 0.822 en RM de SynthRAD, útil para unidades de RM-linac donde se requiere contorno en RM sin emparejamiento rígido previo a TC.
- Registro multimodal TC–CBCT y CT–RM: las características de la última capa del decodificador 3D sirven como similitud de registro, con acuerdos de predicción de 0.881 sobre pares TC–CBCT registrados y 0.790 sobre pares TC–RM; aplicación directa en pipelines de deformable image registration.
- Segmentación rápida de cuerpo completo para cuantificación de composición corporal: con un TC cuerpo entero en 8.0 s (2.5D) o 14.8 s (3D) y menos de 6 GB de memoria, la red coarse y la fina permiten obtener áreas de músculo, tejido subcutáneo y huesos en estudios de cribado o de sarcopenia.
- Investigación retrospectiva sobre cohortes masivas: el ensamble de 3D sobre TC externo (247 casos) y RM externa (253 casos) del benchmark TotalSegmentator v3 alcanza Dice de 0.846 y 0.795 respectivamente, suficiente para extraer etiquetas automáticas en estudios poblacionales sin contorno manual.
- Aplicaciones de oncología digestiva (páncreas): el autor reporta Dice gastrointestinal de 0.735 en CBCT independiente de radioterapia pancreática, frente a 0.634 de TotalSegmentator, un escenario clínicamente exigente por el bajo contraste de tejidos blandos en CBCT.
- Generación de datos de entrenamiento y pseudoetiquetas: las predicciones sobre TC y RM externas, validadas con el ensamble de cinco pliegues, pueden usarse para preetiquetar nuevos conjuntos de imagen médica.

## Benchmarks y rendimiento

Los resultados publicados por el autor son Dice medio sobre las estructuras compartidas con los métodos comparados, con predicciones out-of-fold en los benchmarks internos y el ensamble de cinco pliegues en los externos, usando los mismos casos y etiquetas para todos los métodos.

| Benchmark | 2.5D | 3D | Mejor otro método |
|---|---:|---:|---:|
| CBCT real (SynthRAD, 139 casos) | 0.819 | 0.842 | 0.671 (NV-Segment-CTMR) |
| CBCT simulado (497 casos) | 0.833 | 0.855 | 0.741 (TotalSegmentator) |
| TC (VISCERAL, 58 casos) | 0.833 | 0.850 | 0.853 (TotalSegmentator) |
| RM (SynthRAD, 52 casos) | 0.817 | 0.822 | 0.820 (TotalSegmentator) |
| TC externo, TotalSegmentator v3 (247 casos, ensamble 5 pliegues) | 0.816 | 0.846 | 0.932 (TotalSegmentator) |
| RM externa, TotalSegmentator v3 (253 casos, ensamble 5 pliegues) | 0.780 | 0.795 | 0.843 (TotalSegmentator) |

Datos adicionales reportados por el autor:

| Metrica | Valor |
|---|---|
| Dice gastrointestinal en CBCT independiente de radioterapia pancreática | 0.735 (frente a 0.634 de TotalSegmentator) |
| Acuerdo de predicción en pares TC–CBCT registrados | 0.881 |
| Acuerdo de predicción en pares TC–RM registrados | 0.790 |
| Dice a nivel de caso de la red coarse en TC | 0.888 |
| Dice a nivel de caso de la red coarse en CBCT | 0.859 |
| Dice a nivel de caso de la red coarse en RM | 0.812 |
| Dice a nivel de caso de la red coarse en 100 RM de validación (indicativo, referencias parcialmente auditadas) | 0.768 |
| Rendimiento Learn2Reg AbdomenMRCT | Primer puesto en el leaderboard de test |
| Rendimiento Learn2Reg ThoraxCBCT | Primer puesto en el leaderboard de test |

No se han publicado resultados de MMLU, HumanEval ni GSM8K, por ser un modelo exclusivamente de segmentación de imagen médica.

## Requisitos de hardware

- Memoria VRAM: menos de 6 GB para un TC de cuerpo completo con la red 2.5D (5.7 GB reportados) y 4.4 GB con la red 3D; la red coarse consume menos de 1 GB.
- GPU recomendadas: el autor reporta tiempos sobre una RTX A6000; por el consumo de memoria, el modelo cabe también en tarjetas de consumo como RTX 3090, RTX 4090 o RTX 4060 Ti de 16 GB, e incluso en GPUs de 8 GB en inferencia por parches.
- Latencia y throughput: un TC de cuerpo completo se procesa en 8.0 s con la variante 2.5D y en 14.8 s con la 3D sobre una RTX A6000; la red coarse tarda menos de 3 s por volumen.
- Opciones de despliegue: la librería declarada es konfai; no se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a segmentación de imagen). La salida se produce en NIfTI.
- Almacenamiento: el repositorio ocupa 12.4 GB; un único pliegue de red 3D pesa 608 MB, lo que facilita desplegar un solo modelo en lugar del ensamble completo.

## Comparativa con modelos similares

| Modelo | Enfoque | Modalidades | Dice reportado en el benchmark del autor | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| IMPACT-Seg 3D | U-Net 3D multijuegos, 126 estructuras | TC, CBCT real y simulado, RM, sin flag de modalidad | 0.842 en CBCT real; 0.846 en TC externo; 0.795 en RM externa | Apache 2.0 | Hugging Face (HCedric/IMPACTSeg), código en GitHub, dataset publicado |
| TotalSegmentator | Segmentación de TC/RM con conjunto de estructuras muy amplio | TC y RM (rara vez CBCT) | 0.671 en CBCT real del benchmark (mejor otro método en SynthRAD); 0.932 en su propio benchmark de TC v3 y 0.843 en RM | No disponible en la información proporcionada | Disponible públicamente |
| NV-Segment-CTMR | Segmentación multimodal con especialización en CBCT | TC, RM, CBCT | 0.671 en CBCT real del benchmark | No disponible en la información proporcionada | Disponible públicamente |

Síntesis: IMPACT-Seg supera notablemente a TotalSegmentator en CBCT real (0.842 frente a 0.671) y en CBCT simulado (0.855 frente a 0.741), pero TotalSegmentator mantiene ventaja en benchmarks de TC y RM externos (0.932 y 0.843 frente a 0.846 y 0.795). No se dispone en la documentación proporcionada de comparativas con otros modelos de radioterapia como RACOON, OAR-Net o AutoSeg.

## Limitaciones y advertencias

- El autor declara explícitamente "research use only, not a clinically validated device": no es un dispositivo clínico validado, no apto para uso diagnóstico o terapéutico sin evaluación regulatoria.
- No aprende cinco de las 131 etiquetas de `mask_fine`: cócleas, quiasma óptico y nervios ópticos, por ser estructuras de apenas decenas de vóxeles a la resolución de entrenamiento; estas etiquetas están marcadas como `not_output_by_the_models` en `labels.json` y nunca se predicen.
- Parte de las referencias del conjunto coarse son pseudoetiquetas auditadas, por lo que las métricas de validación son indicativas, incluyendo un Dice de 0.768 en 100 RM de validación.
- La red 2.5D tiene menor precisión que la 3D en tareas dependientes de contexto anatómico extenso (asignación de niveles de vértebras y costillas), con diferencias de hasta 0.03 en Dice en TC externo.
- Sesgos potenciales por dominio de entrenamiento: los resultados superiores se obtienen en CBCT y CBCT simulado; el modelo pierde frente a TotalSegmentator en TC y RM externas, lo que sugiere una calibración particular a la distribución de datos de radioterapia.
- Riesgo de predicciones aberrantes en adquisiciones fuera de la distribución (artefactos metálicos, campos de visión parciales, anatomía pediátrica o post-quirúrgica no representada en entrenamiento); no se reportan métricas de robustez ante esas condiciones.
- Licencia Apache 2.0 con condiciones estándar de atribución; aun así, el aviso del autor restringe el uso a investigación.
- Los almacenamientos en disco y RAM deben contemplar el ensamble completo de cinco pliegues (12.4 GB) si se quiere la opción más precisa; un único pliegue reduce la precisión sobre datos nuevos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/HCedric/IMPACTSeg
- Dataset asociado: https://huggingface.co/datasets/HCedric/IMPACTSeg
- Paper: https://arxiv.org/abs/2611.32903
- Código en GitHub: https://github.com/HEMONCedric/IMPACTSeg
- Leaderboard Learn2Reg AbdomenMRCT: https://learn2reg.grand-challenge.org/evaluation/test/leaderboard/
- Leaderboard Learn2Reg ThoraxCBCT: https://learn2reg.grand-challenge.org/evaluation/thoraxcbct/leaderboard/
