# j-h/wave-audit-open

## Resumen

WAVE-AUDIT Open es un conjunto de pesos abiertos publicado por Jonas Höppner (investigador independiente, Alemania) bajo licencia Apache-2.0 para la detección y clasificación de señales bioacústicas. No es un modelo de lenguaje: es un sistema de procesamiento de audio compuesto por un proponedor neuronal (una ResUNet que opera sobre espectrogramas complejos multi-resolución) y un árbitro físico determinista en dominio temporal que distingue tres hipótesis: silbidos armónicos (H_T), trenes de pulsos periódicos (H_P) e impulsos dispersos (H_I). El paquete incluye además una jerarquía taxonómica (`BioTaxonHierarchy`) que clasifica las detecciones sin depender de un fondo de entrenamiento supervisado.

El modelo resuelve un problema clásico en bioacústica marina: los detectores supervisados sobreajustan al dominio de entrenamiento y generan falsos positivos ante ruido antropogénico o eventos no biológicos. WAVE-AUDIT aborda esto con un diseño "physics-informed": el proponedor propone candidatos y el árbitro físico verifica que la estructura temporal sea compatible con un fenómeno bioacústico real, usando nulos sustitutos internos a la grabación. Los pesos se entrenan exclusivamente con formas de onda sintéticas generadas físicamente (71.680 muestras en el caso de `v5_open`), sin audio real, lo que permite una procedencia limpia para uso comercial.

El checkpoint insignia comercial, `v5_open`, tiene 5,49 M de parámetros y 22 MB en disco; la variante ligera `v3_open` baja a 1,98 M de parámetros y 7,9 MB. El modelo cubre cetáceos (delfines, ballenas de barba, orcas), murciélagos ultrasónicos y, con menor rendimiento, aves. Es relevante ahora porque ofrece pesos Apache-2.0 libres de restricciones NOAA DCLDE y de audio de campo, algo poco habitual en el ecosistema bioacústico, donde la mayoría de los modelos punteros arrastran herencia no comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ResUNet sobre STFT complejo multi-resolución (proponedor) + árbitro físico determinista en dominio temporal + clasificador jerárquico `BioTaxonHierarchy` |
| Parametros totales | 5,49 M (`v5_open` y `v6_open`); 1,98 M (`v3_open`) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (procesa grabaciones completas por ventanas; `v6_open` entrenado sobre fragmentos de 840 s) |
| Tipos de cuantizacion | no disponible (pesos PyTorch nativos `.pt`) |
| Idiomas soportados | no disponible (modelo de audio, no lingüístico) |
| Licencia | Apache-2.0 (`v5_open`, `v3_open`, `taxon_v6_open.json`); `v6_open` con herencia CC BY-NC-SA 4.0 de Orcasound |
| Formato de pesos | PyTorch `.pt` (checkpoints) y JSON (jerarquía taxonómica) |

## Arquitectura y entrenamiento

El proponedor es una ResUNet que consume representaciones STFT complejas en varias resoluciones temporales: `v5_open`/`v6_open` usan triple resolución (4, 12 y 32 ms) con 9 canales de entrada, atención axial y bloques SE; `v3_open` usa doble resolución (8 y 32 ms) con 6 canales. La salida son propuestas de eventos con umbral de probabilidad configurable (0,42 en el ejemplo de la model card) y hysteresis. Sobre esas propuestas actúa el árbitro físico (`wave_audit/core.py`), que aplica un criterio de razón de verosimilitud basado en BIC entre las hipótesis H_T, H_P y H_I, exige una fracción tonal mínima (0,18) y un Delta BIC_T de al menos 25 para aceptar un evento como energía tonal coherente. El sistema incorpora *residual peeling* y nulos sustitutos internos a la grabación para estimar falsos positivos sin necesidad de un conjunto negativo externo.

El entrenamiento de `v5_open` y `v3_open` es 100 % sintético: 71.680 formas de onda generadas por modelos físicos, sin audio real, lo que constituye un caso de *clean-room* que permite licenciar los pesos como Apache-2.0 sin herencia de datasets restringidos. `v6_open` se entrena en cambio con un bucle de resta causal y remezcla condicionada por física sobre 840 s de audio real disjunto: 480 s de NOAA SanctSound GR01 (dominio público) y 360 s de fragmentos de Orcasound (herencia CC BY-NC-SA 4.0). La jerarquía taxonómica `taxon_v6_open.json` se construye solo con invariantes físicos (H_T + H_P + H_I), sin fondo supervisado.

## Capacidades

- Detección de silbidos armónicos de cetáceos (delfines, ballenas de barba) con verificación física de coherencia tonal.
- Detección de trenes de pulsos periódicos (orcas SRKW, chasquidos de ecolocalización) mediante la hipótesis H_P.
- Detección de impulsos dispersos y eventos transitorios (H_I), incluyendo señales de murciélagos en rango ultrasónico (5,8 ms).
- Clasificación taxonómica jerárquica en tres niveles (gremio, orden, especie) con `BioTaxonHierarchy`.
- Estimación de falsos positivos mediante nulos sustitutos internos a la grabación, sin requerir conjunto negativo.
- Procesamiento multi-pasada (`n_passes`) con resta residual para separar eventos solapados.
- Soporte de dominio declarado en la llamada (`domain="dolphin"`), que guía la clasificación de nivel 2.
- No soporta tool calling, agentes, visión ni texto: es un pipeline de audio especializado.

## Casos de uso

- Monitorización de cetáceos en parques eólicos marinos: el pipeline puede procesar grabaciones continuas de hidrófonos y emitir detecciones con verificación física, reduciendo falsos positivos por ruido de maquinaria; `v5_open` ofrece procedencia Apache-2.0 apta para uso comercial en proyectos de cumplimiento ambiental.
- Investigación acústica de ballenas de barba: `v5_open` opera en la banda de 15–150 Hz con un 37,5 % de TPR en ballena jorobada y 0 % de FPR en sustitutos, adecuado para estudios de presencia estacional con verificación manual posterior.
- Detección de murciélagos en estudios de impacto: `v3_open` (7,9 MB, 1,98 M de parámetros) cabe en dispositivos de borde y detecta señales ultrasónicas de 5,8 ms, útil para despliegues en campo con hardware limitado.
- Seguimiento de orcas residentes del sur (SRKW): `v6_open` alcanza un 79,2 % de TPR en pulsos de orca con 0,0 % de FPR en sustitutos, apropiado para alertas tempranas de presencia en rutas marítimas.
- Clasificación taxonómica asistida: `taxon_v6_open.json` permite asignar gremio y orden a detecciones sin fondo supervisado; en pruebas ciegas rankeó *Tursiops truncatus* en primera posición sobre `002.wav`, útil como triaje previo a revisión experta.
- Auditoría de calidad de datasets bioacústicos: el árbitro físico y los nulos internos permiten estimar la tasa de falsos positivos de un corpus antes de usarlo para entrenar modelos supervisados.
- Despliegue en estaciones de monitoreo autónomas: los checkpoints ligeros y el procesamiento por ventanas permiten integrar el pipeline en sistemas de bajo consumo con PyTorch, sin dependencia de GPU dedicada.

## Benchmarks y rendimiento

| Benchmark / metrica | `v5_open` | `v3_open` | `v6_open` |
|---|---|---|---|
| F1_25 en DCLDE held-out | 0,809 (94,1 % precision) | 0,773 | no disponible |
| SRKW pulsed TPR | no disponible | no disponible | 79,2 % (0,0 % FPR sustituto) |
| Zero-shot 4 especies F1 | no disponible | no disponible | 0,7898 |
| Compuesto cinco bóvedas | no disponible | no disponible | 0,7788 (+0,3397 sobre `v6a`) |
| Murciélagos ultrasónicos | 5,8 ms (S=0,125) | no disponible | no disponible |
| Ballenas de barba 15–150 Hz | 37,5 % TPR jorobada, 0 % FPR sustituto | no disponible | no disponible |
| Recall externo DOLPHINFREE (4.210 contornos) | 98,4 % proposer → 77,5 % aceptación nivel 1 | no disponible | no disponible |
| Micro-acc nivel 2 (6 gremios) | no disponible | no disponible | 84,3 % (89,6 % pooled) |
| LOSO nivel 3 (14 sitios) | no disponible | no disponible | 57,1 % (8/14) |
| Comparativa supervisados: murciélagos UK | 40,9 % vs. BatDetect2 81,8 % | no disponible | no disponible |
| Comparativa supervisados: aves alpinas | 66,7 % vs. BirdNET/Perch 75–96 % | no disponible | no disponible |
| Presupuesto 745 propuestas NOAA delfín común | 303 vs. SAM-Whistle 453 (de 1.665) | no disponible | no disponible |

## Requisitos de hardware

- VRAM estimada: inferior a 1 GB para inferencia de cualquiera de los tres checkpoints (5,49 M de parámetros, 22 MB en disco); el cuello de botella es el procesamiento STFT y el árbitro físico, no el modelo.
- GPU recomendadas: cualquier GPU con soporte CUDA es suficiente; A100/H100 no aportan ventaja significativa frente a una RTX 4090 o incluso una GPU de gama media para este tamaño.
- Cabe en GPU consumer: sí, en cualquier GPU con al menos 2 GB de VRAM; también es viable en CPU para grabaciones cortas.
- Opciones de despliegue: PyTorch nativo (librería `wave_audit`, módulos `core.py` y `proposer.py`); no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles en la información proporcionada; dependen de la duración de la grabación, la tasa de muestreo y el número de pasadas (`n_passes`).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / ventana | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| WAVE-AUDIT `v5_open` | 5,49 M | ventanas multi-res (4/12/32 ms) | F1_25 0,809 en DCLDE | Apache-2.0 | Hugging Face |
| BatDetect2 | no disponible | no disponible | 81,8 % recall en murciélagos UK (vs. 40,9 % de WAVE-AUDIT) | no disponible | público |
| BirdNET / Perch | no disponible | no disponible | 75–96 % recall en aves alpinas (vs. 66,7 % de WAVE-AUDIT) | no disponible | público |
| SAM-Whistle | no disponible | presupuesto 745 propuestas | 453 de 1.665 en delfín común NOAA (vs. 303 de WAVE-AUDIT) | no disponible | público |

La comparativa refleja el patrón declarado por el autor: los especialistas supervisados mantienen mayor recall en su dominio (murciélagos, aves), mientras WAVE-AUDIT prioriza procedencia limpia y control de falsos positivos mediante física. No se dispone de datos de parámetros ni licencia de los modelos comparados en la información proporcionada.

## Limitaciones y advertencias

- Las detecciones de nivel 1 (energía tonal coherente) no equivalen a silbidos individuales certificados; en `002.wav`, solo el 10,0 % de los eventos aceptados eran pares armónicos 2x/3x, y una auditoría VLM ciega confirmó un 95,0 % de señales coherentes pero un 70,0 % de silbidos fundamentales, no identidades individuales.
- Bajo clics densos y fuertes (≥ 50/s), la pérdida de recall adicional es de +40 pp, ya que los silbidos débiles se desplazan a la rama de impulsos H_I.
- En flujos no-delfín aparecen sustitutos pre-FDR no nulos: 29,2 % en BirdSet para `v6_open`.
- Los especialistas supervisados superan a WAVE-AUDIT en sus dominios: BatDetect2 (81,8 % vs. 40,9 %) y BirdNET/Perch (75–96 % vs. 66,7 %).
- Las afirmaciones sobre retardos de llegada de silbidos individuales se retiraron en v2.0.0 al no replicarse (2,28 ms de mediana en `002.wav`; 48,5° en llamadas naturales TETRA de DOLPHINFREE frente a 4,5° en reproducción).
- `v6_open` hereda la cláusula CC BY-NC-SA 4.0 de Orcasound: revisar la procedencia antes de cualquier uso comercial; para uso comercial limpio debe usarse `v5_open` o `v3_open`.
- Nivel 3 de la jerarquía taxonómica limitado: 57,1 % de acierto LOSO (8/14 sitios) y 2/6 fallos entre órdenes.
- No es un modelo de lenguaje: no procesa texto, no soporta tool calling ni agentes, y las etiquetas de idioma no aplican.
- Riesgo de alucinación en sentido bioacústico: el árbitro físico puede aceptar eventos no biológicos con estructura tonal coherente; se recomienda validación experta en producción.

## Enlaces

- Hugging Face: https://huggingface.co/j-h/wave-audit-open
- Preprint Paper 2 (Zenodo, DOI concepto): https://doi.org/10.5281/zenodo.24582677
- Código fuente: https://github.com/j-hoeppner/wave-audit
- Observatorio interactivo: https://hoeppner.quest/science-quests/wave-audit/
- Stack compañero Paper 3 (WAVE-Token & WaveGPT): https://huggingface.co/j-h/wave-token-gpt-open
- Paper 4 (SYNCHRO-LIFT): https://hoeppner.quest/science-quests/synchro-lift/
- ORCID del autor: https://orcid.org/0009-0004-4311-7708
