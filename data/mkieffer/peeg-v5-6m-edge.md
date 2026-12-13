# mkieffer/pEEG-v5-6M-Edge

## Resumen

pEEG-v5-6M-Edge es un modelo fundacional de electroencefalografía (EEG) de escala ultraligera desarrollado por Max Kieffer en el marco del proyecto pEEG (thepiglab). Con 6,46 millones de parámetros, procesa señal EEG cruda a 200 Hz como forma de onda continua y es agnóstico al montaje, admitiendo entre 2 y 128 o más canales en configuraciones 10-20, 10-10 o bipolar gracias a coordenadas dipolares de electrodo de 6 dimensiones (ElectrodePE6D). Se distribuye para extracción de características y síntesis generativa de formas de onda, no como modelo de chat.

El modelo pertenece a la familia arquitectónica PEEGFlow, basada en predicción x con JiT y flow matching de transporte óptimo continuo (OT-CFM) a 200 Hz, con un backbone de 6 capas, dimensión 192 y 6 cabezas de atención. Se presenta como el campeón de la generación v5 en su tier Edge, con una media estricta de 54,88% sobre 14 tareas de validación mediante sondas lineales congeladas, superando en 1,82 puntos porcentuales al ancla v2_big de 51,1M de parámetros y en 1,64 puntos al v2_smol de 6,5M.

Su relevancia actual radica en dos factores: ofrece rendimiento competitivo frente a modelos hasta ocho veces mayores con una huella mínima (24,7 MB de checkpoint) y una latencia de 2,14 ms por ventana de 19 canales y 10 segundos, lo que lo hace apto para despliegue en el borde. No obstante, su licencia restringe el uso a investigación académica y evaluación no comercial, y el propio autor advierte que no es un dispositivo médico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | PEEGFlow (JiT x-prediction, OT-CFM continuo a 200 Hz) |
| Parametros totales | 6,46 M (checkpoint de 6,5M en tier Edge) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | Ventanas de 4 a 50 s (hasta 10.000 muestras a 200 Hz en el ejemplo de uso) |
| Tipos de cuantizacion | no disponible (checkpoint PyTorch en bf16/autocast; no se documentan GGUF ni otras) |
| Idiomas soportados | no disponible (modelo de señal EEG, no de lenguaje) |
| Licencia | peeg-responsible-use-research (research / non-commercial evaluation) |
| Formato de pesos | PyTorch (`ckpt.pt`, 24,7 MB) + `config.json` |

Parámetros adicionales de arquitectura: `d_model=192`, `depth=6`, `n_heads=6`, `patch_samples=100`. Entrada: EEG de cuero cabelludo a 200 Hz, filtro paso banda 0,3–75 Hz con notch de red, normalización uV/100 y recorte a [-20, 20].

## Arquitectura y entrenamiento

pEEG-v5-6M-Edge emplea la familia PEEGFlow, un transformer de 6 capas con dimensión 192 que opera directamente sobre forma de onda continua muestreada a 200 Hz, con parches de 100 muestras. La innovación central es el uso de flow matching de transporte óptimo continuo (OT-CFM) con predicción x y JiT sobre la variedad limpia, lo que permite tanto extracción de representaciones como síntesis generativa de señal EEG (resolución de EDO en 12 pasos). El modelo es agnóstico al montaje: codifica cada electrodo mediante coordenadas dipolares de 6 dimensiones (ElectrodePE6D), de modo que admite montajes referenciales y bipolares de 2 a 128 o más canales sin reentrenamiento.

El preentrenamiento se realizó en la campaña pEEG v5 (v5g4) con destilación REPA de un único profesor de 314,5M (v5a12) sobre ventanas de 4 a 50 segundos, usando un holdout unificado de 5.791 sujetos con protocolo de cero fuga entre sujetos. El corpus pre-cuarentena Commercial-27 comprende 10.124 horas y excluye HBN (CC BY-SA 4.0) y Stieger (CC BY-NC 4.0), aunque incluye 42,7 horas (0,42%) de un almacén auditivo que en la auditoría de v6 se verificó como CC BY-NC 4.0; por ello el checkpoint se libera estrictamente para investigación académica y evaluación no comercial. El entrenamiento es auto-supervisado, sin datos de etiquetas clínicas en esta fase.

## Capacidades

- Extracción de características EEG: genera embeddings agrupados (`pooled`, [B, 192]) y por canal (`per_channel`, [B, C, 192]) para sondas lineales y clasificación downstream.
- Procesamiento agnóstico al montaje: acepta montajes 10-20, 10-10 y bipolares de 2 a 128 o más canales de forma zero-shot.
- Síntesis generativa de formas de onda EEG mediante OT-CFM con resolución de EDO en 12 pasos (GRI de 0,372 en EEGMAT 19ch y 0,496 en Siena 19ch).
- Clasificación downstream demostrada en 14 tareas: detección de crisis epilépticas, eventos TUEV, sueño (HMC, Sleep-EDF), interfaces cerebro-computador (BCIC-IV-2a, PhysioNet-MI), afecto (FACED), P300 (ERP-BCI), carga de trabajo (EEGMAT), SSVEP e inner speech.
- Procesamiento de señal de 200 Hz con filtrado paso banda y notch de red integrado en el pipeline de entrada.
- No soporta tool calling, function calling, agentes ni razonamiento multi-step en el sentido de los LLM; es un modelo de señal, no de lenguaje.
- Capacidades multilingües: no aplicable.

## Casos de uso

- Detección de crisis epilépticas en monitorización clínica: el modelo alcanza un AUROC de 96,35% en Siena con sondas lineales congeladas, por lo que puede actuar como extractor de características en un pipeline de alerta temprana sobre EEG continuo de 19 canales.
- Clasificación de etapas de sueño: con 74,91% de BAcc en HMC y 74,46% en Sleep-EDF, se integra en dispositivos de polisomnografía doméstica para segmentar automáticamente el sueño a partir de montajes reducidos.
- Interfaces cerebro-computador (BCI): los 41,84% de BAcc en BCIC-IV-2a y 44,72% en SSVEP-Nakanishi permiten usarlo como codificador congelado en sistemas de control por imaginación motora o potenciales evocados visualmente.
- Detección de P300 en paradigmas ERP: el AUROC de 71,49% (frente a 59,54% del ancla) lo hace adecuado para sistemas de deletreo o selección basados en potenciales evocados en tiempo real.
- Monitorización de carga cognitiva en entornos operativos: con AUROC de 89,21% en EEGMAT, puede desplegarse en el borde para estimar carga de trabajo en cabinas, simuladores o puestos de control.
- Análisis de afecto y estados emocionales: el 28,38% de BAcc en FACED permite explorar clasificación de valencia/arousal en investigación de neurociencia afectiva, siempre con validación adicional.
- Generación de datos sintéticos de EEG: la síntesis OT-CFM (GRI 0,372–0,496) permite aumentar datasets escasos o simular señales para entrenamiento y pruebas de otros sistemas.
- Evaluación en el borde: con 2,14 ms por ventana de 19 canales × 10 s y 2,96× el throughput del v2_big, es viable en hardware embebido con GPU de baja potencia para procesamiento en streaming.

## Benchmarks y rendimiento

Evaluación con sondas lineales congeladas (TorchProbe, regresión logística L2, máximo de 3 cabezas) estrictamente sobre splits de validación con separación por sujeto. Los splits de test permanecen sellados.

| Benchmark | Metrica | pEEG-v5-6M-Edge (VAL) | v2_big (VAL) | Delta vs v2_big |
|---|---|---|---|---|
| HMS-6 (UCI) | BAcc (%) | 51,66 | 56,78 | -5,12 pp |
| TUEV (eventos) | BAcc (%) | 58,77 | 54,62 | +4,15 pp |
| Siena (crisis) | AUROC (%) | 96,35 | 97,86 | -1,51 pp |
| HMC (sueño) | BAcc (%) | 74,91 | 75,14 | -0,24 pp |
| Sleep-EDF | BAcc (%) | 74,46 | 74,13 | +0,33 pp |
| BCIC-IV-2a (MI) | BAcc (%) | 41,84 | 38,28 | +3,57 pp |
| BCIC-2a NA (4-40Hz) | BAcc (%) | 31,80 | 28,40 | +3,40 pp |
| PhysioNet-MI (64ch) | BAcc (%) | 44,17 | 45,62 | -1,45 pp |
| PhysMI NA (4-40Hz) | BAcc (%) | 32,65 | 34,10 | -1,45 pp |
| FACED (afecto) | BAcc (%) | 28,38 | 25,88 | +2,50 pp |
| ERP-BCI (P300) | AUROC (%) | 71,49 | 59,54 | +11,94 pp |
| EEGMAT (carga) | AUROC (%) | 89,21 | 90,34 | -1,13 pp |
| SSVEP-Nakanishi | BAcc (%) | 44,72 | 35,56 | +9,17 pp |
| Inner Speech | BAcc (%) | 27,85 | 26,54 | +1,32 pp |
| Media 14 tareas | Macro mean | 54,88% | 53,06% | +1,82 pp (8/14 victorias) |

Métricas generativas: GRI de 0,372 (Band-JSD 0,067) en EEGMAT 19ch y GRI de 0,496 en Siena 19ch clínico, con EDO de 12 pasos.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en bf16 para el checkpoint de 6,46M (24,7 MB de pesos); el consumo dominante es el tamaño del lote y la longitud de la secuencia, no los parámetros.
- GPU recomendadas: cualquier GPU moderna con soporte bf16; el modelo está pensado para despliegue en el borde (Edge), por lo que cabe en GPUs integradas y aceleradores de baja potencia.
- Cabe en GPU de consumo: sí, en cualquier RTX (incluso series antiguas) e incluso en CPU; el ejemplo oficial ejecuta en CPU si no hay CUDA.
- Opciones de despliegue: PyTorch nativo vía la librería `eegfm` del repositorio thepiglab/pEEG (`load_encoder`); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: 2,14 ms por ventana de 19 canales × 10 s en GPU, con 2,96× el throughput del v2_big (51,1M).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / ventana | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| pEEG-v5-6M-Edge | 6,46M | 4-50 s a 200 Hz, 2-128+ canales | Media VAL 14 tareas: 54,88% | Responsible-use (solo investigación) | Hugging Face |
| pEEG v2_big | 51,1M | no disponible | Media VAL 14 tareas: 53,06% | no disponible | Referencia interna del proyecto |
| pEEG v2_smol | 6,5M | no disponible | Media VAL 14 tareas: 53,24% (inferido del delta +1,64 pp) | no disponible | Referencia interna del proyecto |
| pEEG v5a12 (profesor) | 314,5M | 4-50 s | no disponible | no disponible | Profesor de destilación |

No se dispone de datos de benchmarks de modelos fundacionales EEG de terceros en la información proporcionada, por lo que la comparativa se limita a la propia familia pEEG.

## Limitaciones y advertencias

- No es un dispositivo médico: el autor lo declara explícitamente como modelo de investigación e ingeniería; no debe usarse para diagnóstico o decisión clínica.
- Licencia restrictiva: la licencia peeg-responsible-use-research limita el uso a investigación académica y evaluación no comercial; el uso comercial requiere autorización expresa.
- Procedencia de datos parcialmente contaminada: el corpus incluye 42,7 h (0,42%) de un almacén auditivo verificado como CC BY-NC 4.0, lo que motiva la restricción de licencia del checkpoint v5.
- Riesgo de sobreajuste a las sondas lineales: los resultados se reportan solo en validación con sondas congeladas; los splits de test permanecen sellados y no hay evidencia pública de generalización fuera del protocolo del autor.
- Rendimiento desigual entre tareas: pierde frente al ancla en HMS-6 (-5,12 pp), Siena (-1,51 pp), PhysioNet-MI (-1,45 pp) y EEGMAT (-1,13 pp); el rendimiento en inner speech (27,85%) y FACED (28,38%) es bajo en términos absolutos.
- Sesgos poblacionales: el holdout de 5.791 sujetos no se describe en composición demográfica, por lo que se desconoce el sesgo por edad, sexo o patología.
- Limitaciones de contexto: ventanas de 4 a 50 s; no se documenta procesamiento de grabaciones continuas largas sin segmentación.
- Dependencia de la librería `peeg`: el uso requiere el paquete `eegfm` del repositorio del autor, lo que añade una dependencia de mantenimiento externo.
- Idiomas: no aplica, pero tampoco hay soporte documentado de metadatos clínicos multilingües.

## Enlaces

- Hugging Face: https://huggingface.co/mkieffer/pEEG-v5-6M-Edge
- Repositorio de código: https://github.com/thepiglab/pEEG
- Cita: Kieffer, Max y Negoita (2026), "pEEG: Scaling, Causal Physics, and Client-Side Generative Foundation Modeling for Scalp EEG" (BibTeX en la model card)
- Licencia: archivo `LICENSE` en el repositorio de Hugging Face (términos de uso responsable peeg-responsible-use-research)
