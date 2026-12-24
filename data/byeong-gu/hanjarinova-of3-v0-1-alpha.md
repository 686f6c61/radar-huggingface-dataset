# Byeong-gu/HanjariNova-OF3-v0.1-alpha

## Resumen

HanjariNova-OF3 v0.1-alpha es un checkpoint de ajuste fino de prueba de concepto (PoC) construido sobre la arquitectura de codigo abierto OpenFold3, en concreto sobre el checkpoint base `of3-ob-2025-06-30-174k`. Lo publica el usuario Byeong-gu en Hugging Face bajo licencia Apache 2.0 y esta orientado a la prediccion de estructura de proteinas y complejos proteina-ligando en modo todo-atomo (all-atom).

El modelo explora la adaptacion post-entrenamiento de los pesos de prediccion estructural para mejorar la geometria local del esqueleto (enlaces Cα–Cα) y la muestreo de conformaciones extendidas o no globulares. Se trata de un PoC muy temprano: solo 485 pasos de optimizador en precision mixta bf16 con decaimiento EMA de 0.999, pensado para estudios de reproducibilidad y benchmarking en investigacion, no para complejos multi-cadena proteina-binder ni interfaces GPCR.

Su relevancia radica en que demuestra, con pruebas estadisticas pareadas sobre 30 objetivos no vistos, que un ajuste fino corto puede reducir de forma significativa el error geometrico local sin empeorar la prediccion de poses en complejos con MSA, y que elimina los giros de 180 grados en el ligando del binder de dopamina 9V3B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | OpenFold3 (checkpoint base `of3-ob-2025-06-30-174k`), prediccion todo-atomo de estructura proteica |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (modelo de estructura molecular, sin ventana de texto) |
| Tipos de cuantizacion | no disponible (checkpoint bf16-mixed; `ema.params` y `state_dict` en raw) |
| Idiomas soportados | no disponible (modelo de biologia estructural, no linguistico) |
| Licencia | Apache 2.0 |
| Formato de pesos | `ema.params` (recomendado) y `state_dict` sin procesar (experimental); tamano del repo 4.6 GB |

## Arquitectura y entrenamiento

El modelo parte de OpenFold3, una implementacion abierta de prediccion de estructura de proteinas todo-atomo basada en la familia de arquitecturas tipo AlphaFold3, que predice cadenas proteicas, ligando y, segun la configuracion, complejos proteina-ligando mediante inferencia con o sin MSA. En esta version no se introduce una arquitectura nueva: se realiza un ajuste fino post-entrenamiento sobre los pesos del checkpoint base `of3-ob-2025-06-30-174k`.

El entrenamiento consistio en 485 pasos de optimizador en precision mixta bf16 con decaimiento EMA de 0.999. El objetivo es la adaptacion a geometria local del esqueleto y a conformaciones no globulares o extendidas. Los resultados se reportan mediante evaluacion pareada con tres semillas aleatorias por objetivo, usando test de Wilcoxon de rangos con signo y t-test pareado bilateral, lo que indica un diseño de evaluacion estadistico de rigor.

## Capacidades

- Prediccion de estructura de proteinas de cadena unica en modo todo-atomo.
- Prediccion de complejos proteina-ligando con inferencia con MSA activada (MSA-on) y sin MSA (MSA-on con `--use-templates false` y modo NO-MSA).
- Evaluacion de geometria local del esqueleto: error de longitud de enlace Cα–Cα y radio de giro (Rg).
- Analisis de colisiones estericas (soft y severe) y de alineamiento de bolsillo de ligando (Cα dentro de 8 Å del ligando de referencia).
- Inferencia con dos variantes de pesos: `ema.params` (estable, recomendada) y `state_dict` (mayor varianza, experimental).
- Capacidad de generar poses ligando-proteina con metrica de ligando HA-RMSD y orientacion angular (deteccion de giros de 180 grados).
- No es un modelo linguistico: no soporta generacion de texto, codigo, tool calling, agentes ni razonamiento multi-paso.

## Casos de uso

- Prediccion de estructura de proteinas de cadena unica para estudios de reproducibilidad: el modelo permite reproducir y comparar contra el baseline OpenFold3 los errores de geometria Cα–Cα y Rg en objetivos no vistos, con evaluacion estadistica pareada.
- Evaluacion de geometria local en pipelines de research: el reducido error de enlace Cα–Cα (0.0369 Å frente a 0.0393 Å del baseline, p = 0.00123) lo hace adecuado para validar mejoras de modelado de esqueleto antes de pasar a modelos de produccion.
- Reconstruccion de complejos proteina-ligando con MSA: en objetivos con MSA como `2HYY`, `9ZKG` y `22XI`, el checkpoint `ema.params` mantiene precision comparable al baseline (ipTM 0.9309 frente a 0.9129 en `9ZKG`), por lo que sirve para validar poses de ligando en entornos con informacion evolutiva.
- Analisis de robustez sin MSA: el checkpoint `ema.params` degrada menos que el baseline bajo estres NO-MSA (por ejemplo, desplazamiento medio de 11.589 Å frente a 15.198 Å en `9ZKG`), util para estudiar metodos de prediccion cuando no hay alineamientos disponibles.
- Evaluacion de binders de diseno de novo: en el ligando de dopamina `9V3B`, el modelo reduce el desplazamiento medio (1.035 Å frente a 1.426 Å) y elimina los giros de 180 grados (0/5 frente a 2/5), lo que lo hace util para cribado preliminar de disenos de ligando.
- Benchmarking academico de metodos de ajuste fino: el protocolo de evaluacion con 30 objetivos no vistos, tres semillas y tests de Wilcoxon y t pareado sirve como referencia metodologica para comparar estrategias de post-entrenamiento en modelos de estructura.
- Exploracion experimental con `state_dict`: la variante sin EMA puede utilizarse para generar poses diversas (mayor dispersión) en estudios de solucion conformational, aunque con cautela por su sobreconfianza en ipTM.

## Benchmarks y rendimiento

Resultados de holdout en 30 objetivos no vistos (tres semillas aleatorias por objetivo, test de Wilcoxon bilateral):

| Metrica | Baseline | v0.1-alpha | Delta | p-valor |
|---|---|---|---|---|
| Radio de giro (Rg, Å) | 21.9918 | 21.2912 | -0.7006 | 0.00256 |
| Error de longitud de enlace Cα–Cα (Å) | 0.0393 | 0.0369 | -0.0025 | 0.00123 |
| Colisiones estericas suaves (< 2.5 Å) | 667.7333 | 671.4000 | +3.6667 | 0.01009 |
| Colisiones estericas severas (< 2.0 Å) | 170.8667 | 170.3667 | -0.5000 | 0.56010 |

Resultados en complejos proteina-ligando de PDB (semilla 101, cinco muestras por modelo, sin plantillas):

| Objetivo / condicion | Modelo | Best Shift | Mean Shift | Mean Pkt CA | Mean ipTM |
|---|---|---|---|---|---|
| `2HYY` (control quinasa, MSA-on) | `ema.params` | comparable | comparable | — | estable |
| `9ZKG` core (MSA-on, A1C2O) | baseline | 0.80 Å | 0.95 ± 0.10 Å | — | 0.9129 |
| `9ZKG` core (MSA-on, A1C2O) | `hanjarinova` (ema) | 0.76 Å | 0.87 ± 0.11 Å | — | 0.9309 |
| `9ZKG` core (MSA-on, A1C2O) | `hanjarinova_sd` | 1.52 Å | 3.04 ± 1.09 Å | — | 0.8749 |
| `22XI` (MSA-on, A1MD1, 53/219 CA) | baseline | 0.319 Å | 0.682 ± 0.211 Å | 0.425 Å | 0.9349 |
| `22XI` (MSA-on, A1MD1, 53/219 CA) | `hanjarinova` (ema) | 0.655 Å | 0.801 ± 0.163 Å | 0.414 Å | 0.9405 |
| `22XI` (MSA-on, A1MD1, 53/219 CA) | `hanjarinova_sd` | 0.388 Å | 0.745 ± 0.277 Å | 0.634 Å | 0.9585 |
| `22XI` (NO-MSA, 53/219 CA) | baseline | 7.044 Å | 15.937 ± 5.421 Å | 7.581 Å | 0.5843 |
| `22XI` (NO-MSA, 53/219 CA) | `hanjarinova` (ema) | 4.668 Å | 14.203 ± 6.506 Å | 6.822 Å | 0.4942 |
| `9ZKG` core (NO-MSA, 41/265 CA) | baseline | 7.512 Å | 15.198 ± 7.262 Å | 12.555 Å | 0.5538 |
| `9ZKG` core (NO-MSA, 41/265 CA) | `hanjarinova` (ema) | 6.864 Å | 11.589 ± 3.434 Å | 12.459 Å | 0.4214 |

Binder de diseno de novo `9V3B` (LDP, 120 aa, 44/120 CA):

| Modelo | Best Shift | Mean Shift | Mean Pkt CA | Mean ipTM |
|---|---|---|---|---|
| baseline | 0.679 Å | 1.426 ± 1.128 Å | 0.482 Å | 0.7912 |
| `hanjarinova` (ema) | 0.621 Å | 1.035 ± 0.613 Å | 0.439 Å | 0.8474 |
| `hanjarinova_sd` | 0.344 Å | 2.519 ± 1.277 Å | 0.505 Å | 0.8861 |

RMSD de atomos pesados de ligando y orientacion en `9V3B` (RMSD con correccion de simetria):

| Modelo | Best HA-RMSD | Mean HA-RMSD | Angulo medio (rango) | Giros de 180° |
|---|---|---|---|---|
| baseline | 1.156 Å (s2) | 3.523 ± 1.531 Å | 74.0° (9.0°–162.2°) | 2/5 |
| `hanjarinova` (ema) | 0.951 Å (s2) | 2.186 ± 0.676 Å | 16.7° (4.5°–25.1°) | 0/5 |
| `hanjarinova_sd` | 2.033 Å (s4) | 3.365 ± 0.872 Å | 8.2° (1.7°–19.8°) | 0/5 |

Conclusiones clave del autor: `ema.params` conserva la precision del baseline en complejos con MSA, degrada menos en NO-MSA y elimina los giros de 180 grados en `9V3B`; `state_dict` tiene mayor varianza y tiende a sobreestimar ipTM en poses desplazadas o fallidas.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el repo ocupa 4.6 GB de pesos, por lo que la inferencia en bf16 requiere un entorno GPU de gama alta.
- GPU recomendadas: no disponibles en la documentacion. Por el tamano de pesos, se recomiendan GPU de datacenter como A100 o H100 para inferencia completa y reproduccion de benchmarks; el modelo no es un LLM de consumo clasico.
- Cabe en GPU consumer: no se confirma en la informacion disponible; el tamano del checkpoint (4.6 GB) y la naturaleza todo-atomo sugieren que puede requerir mas VRAM de la que ofrecen tarjetas consumer de menor gama, por lo que debe validarse.
- Opciones de despliegue: no se detallan; el modelo se ejecuta con el codigo de OpenFold3 y pesos en formato `ema.params` o `state_dict`. No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| HanjariNova-OF3 v0.1-alpha | no disponible | no aplica (molecular) | Rg 21.29 Å; Cα–Cα 0.0369 Å; ipTM 9ZKG 0.9309 | Apache 2.0 | Hugging Face (Byeong-gu) |
| OpenFold3 baseline (`of3-ob-2025-06-30-174k`) | no disponible | no aplica | Rg 21.99 Å; Cα–Cα 0.0393 Å; ipTM 9ZKG 0.9129 | codigo abierto (ver repo) | checkpoint base OpenFold3 |
| Otros predictores todo-atomo (p. ej. AlphaFold3) | no disponible | no aplica | no disponible en la informacion | no disponible | no disponible |

No se dispone de comparaciones cuantitativas con mas alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- Es un checkpoint PoC muy temprano (485 pasos de optimizador, v0.1-alpha); no esta destinado a uso en produccion.
- No esta ajustado para complejos multi-cadena proteina-binder ni interfaces GPCR.
- Bajo condiciones NO-MSA, la precision cae de forma notable; en `22XI` NO-MSA el ipTM baja de 0.5843 a 0.4942 y en `9ZKG` NO-MSA de 0.5538 a 0.4214, lo que indica fragilidad sin informacion evolutiva.
- `state_dict` (variante sin EMA) muestra mayor varianza y sobreconfianza en ipTM en poses fallidas o desplazadas; se recomienda `ema.params`.
- Las colisiones estericas suaves aumentan ligeramente (+3.6667, p = 0.01009); las severas no cambian de forma significativa.
- No se reportan sesgos ni evaluaciones linguisticas (el modelo no es linguistico). No hay datos sobre sesgos estructurales o de composicion del dataset.
- Licencia Apache 2.0: permite uso comercial segun los terminos, pero el autor limita explicitamente el alcance a investigacion y reproducibilidad; el estado de desarrollo desaconseja aplicaciones productivas.
- No hay informacion sobre idiomas (no aplica) ni sobre requisitos computacionales detallados, lo que dificulta planificar despliegues.

## Enlaces

- Hugging Face: https://huggingface.co/Byeong-gu/HanjariNova-OF3-v0.1-alpha
- Repositorio y arquitectura OpenFold3: no disponible en la informacion proporcionada (referenciado como OpenFold3, checkpoint `of3-ob-2025-06-30-174k`)
- Paper: no disponible en la informacion proporcionada
- Demo o blog: no disponible en la informacion proporcionada
