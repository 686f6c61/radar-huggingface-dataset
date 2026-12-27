# IAHispano/HSPE

## Resumen

HSPE (Harmonic-Spectral Pitch Estimation) es un estimador neuronal de frecuencia fundamental (F0) y confianza de sonoridad, desarrollado por IAHispano y publicado en Hugging Face. Funciona a 100 Hz de resolución temporal (hop de 160 muestras a 16 kHz, equivalente a 10 ms), cubre seis octavas completas (32,7-2134 Hz, C1-C7+) y se distribuye como artefactos ONNX autocontenidos que no requieren PyTorch en inferencia.

El modelo se publica en dos presets: uno offline no causal (`tcn_bigru`, 585.955 parámetros, 4,49 MB en ONNX) y uno estrictamente causal (`tcn_realtime_v2`, 122.787 parámetros, 0,97 MB en ONNX, con 40 ms de lookahead). Ambos estan pensados para extraccion de pitch en voz, canto y musica, y destacan por su robustez en condiciones acusticas degradadas (reverberacion, ruido de sala, microfono) frente a estimadores clasicos y neuronales.

Su relevancia actual radica en que, segun los datos publicados por el autor en `pitch-benchmark` v2.1 sobre diez corpus, ocupa la primera posicion en dominancia global (11-0-0 en el preset offline y 10-1-0 en el causal) a un coste computacional muy bajo en CPU de un solo nucleo (65,7x y 270,6x tiempo real respectivamente).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de estimacion de F0 con preset offline `tcn_bigru` (TCN + BiGRU, no causal) y preset causal `tcn_realtime_v2` (40 ms de lookahead, 9/9 capas `Pad→Conv` fusionadas) |
| Parametros totales | 585.955 (offline `tcn_bigru`); 122.787 (realtime `tcn_realtime_v2`) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de audio; ventana concreta no especificada) |
| Tipos de cuantizacion | No disponible (se distribuye ONNX en precision del preset; no se listan variantes cuantizadas) |
| Idiomas soportados | No disponible (estimacion de F0 agnostica al idioma; no se declaran idiomas) |
| Licencia | `research-weights-mit-code` (pesos de investigacion, codigo MIT) |
| Formato de pesos | ONNX (`hspe_offline.onnx`, `hspe_realtime.onnx`); se menciona tambien soporte PyTorch en tags |

## Arquitectura y entrenamiento

HSPE estima la frecuencia fundamental a 100 Hz (hop de 160 muestras a 16 kHz) con un rango de 32,7 a 2134 Hz, es decir, seis octavas completas. El preset `tcn_bigru` combina bloques de red convolucional temporal (TCN) con una capa BiGRU, lo que lo hace no causal y apto para procesamiento offline. El preset `tcn_realtime_v2` es una variante estrictamente causal con 40 ms de lookahead en la que las nueve operaciones `Pad→Conv` estan fusionadas, reduciendo el coste a 122.787 parametros.

El autor documento un estudio controlado de seleccion de arquitectura con seis ejecuciones pareadas (3 semillas: 42, 137 y 2026), orden alterno, particiones disjuntas por cantante, 35 epocas por ejecucion con 12.000 ejemplos, batch 16 y SWA de 7 epocas, con 585.955 parametros por candidato. El preset offline final se entreno a 65 epocas. No se detalla la composicion exacta del dataset de entrenamiento ni si hubo RLHF o DPO (no aplica a un modelo de audio). La diferencia maxima entre PyTorch y ONNX reportada es de 0,0018 cents / 0,0 de confianza (offline) y 0,0022 cents / 0,0 de confianza (realtime).

## Capacidades

- Estimacion de F0 (frecuencia fundamental) y confianza de sonoridad a 100 Hz de resolucion temporal.
- Cobertura de seis octavas (C1-C7+, 32,7-2134 Hz).
- Procesamiento de voz, canto y musica.
- Modo offline no causal (`tcn_bigru`) y modo causal con 40 ms de lookahead (`tcn_realtime_v2`).
- Ejecucion en CPU de un solo nucleo con alto factor de tiempo real (65,7x y 270,6x RT en Ryzen 5 5600).
- Inferencia ONNX autocontenida sin dependencia de PyTorch.
- Salida con umbral de sonoridad calibrado (`voiced_pitch(0.5)`); el umbral por defecto θ=0,50 da 0,8218 en el preset offline y 0,8099 en el causal.
- API de deteccion parametrizable en rango de frecuencia (`fmin`, `fmax`).
- No se documentan capacidades de generacion de texto, razonamiento, codigo, vision, tool calling ni agentes.

## Casos de uso

- Analisis de afinacion en canto: el modelo entrega F0 a 10 ms con 75,5% de predicciones por debajo de 10 cents en el preset offline, lo que permite detectar desafinaciones y vibrato con precision en grabaciones de estudio.
- Correccion de pitch en produccion musical (autotune): el preset causal con 40 ms de lookahead (270,6x tiempo real) encaja en cadenas de audio en directo o en plugins de DAW donde la latencia debe ser acotada.
- Transcripcion melodica de musica: el rango de seis octavas y la evaluacion sobre Bach10Synth, Vocadito y URMP lo hacen util para extraer la linea melodica de instrumentos y voz.
- Analisis prosodico del habla: la salida de F0 y confianza de sonoridad alimenta estudios de entonacion, enfasis y ritmo en investigacion linguistica (corpus KEELE, APLAWD, AVID).
- Filtrado de ruido y robustez en campo: los resultados en `room`, `scene` y `scene+room+mic` (0,869 y 0,698 en offline) permiten procesar grabaciones reverberantes o con microfono degradado sin reentrenar.
- Deteccion de voz y actividad vocal: la confianza de sonoridad a 10 ms sirve como VAD ligero en pipelines de audio en dispositivos embebidos gracias al consumo minimo en CPU.
- Evaluacion de calidad de sintesis de voz: el modelo offline no causal, con F1@50c de 0,826, sirve como referencia para medir la fidelidad de prosodia en TTS.
- Procesado en tiempo real en hardware modesto: 270,6x tiempo real en un solo nucleo permite desplegar en Raspberry Pi o portatiles sin GPU.

## Benchmarks y rendimiento

Resultados publicados por el autor en `pitch-benchmark` v2.1 (10 corpus, matriz degradada 2^3, 20.000 muestras bootstrap pareadas, CPU de un nucleo Ryzen 5 5600):

| Tracker | Pitch F1@50c | Voicing F1 | Clean F1 | room | scene+room+mic | <10c | <25c | <50c | Oct up/down | Chirp lag (ms) | CPU xRT | Dominancia (W-L-U) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| HSPE (`tcn_bigru`, 65 ep) | 0,826 | 0,868 | 0,945 | 0,869 | 0,698 | 75,5% | 88,8% | 93,8% | 0,20 / 0,11% | 2,43 | 65,7 | 11-0-0 |
| HSPE-Realtime (`tcn_realtime_v2`, 40 ms) | 0,810 | 0,857 | 0,947 | 0,857 | 0,666 | 71,5% | 87,2% | 92,8% | 0,25 / 0,23% | 10,23 | 270,6 | 10-1-0 |
| AstraF0 (1,08M) | 0,785 | 0,841 | 0,944 | 0,791 | 0,629 | 69,8% | 85,1% | 91,7% | 0,26 / 0,16% | 0,72 | 320,0 | 7-2-2 |
| SwiftF0 | 0,781 | 0,844 | 0,949 | 0,784 | 0,628 | 67,7% | 84,8% | 91,4% | 0,34 / 0,42% | 0,92 | 151,7 | 7-2-2 |
| RMVPE | 0,768 | 0,837 | 0,943 | 0,786 | 0,591 | 68,5% | 83,3% | 89,8% | 0,76 / 0,52% | 0,30 | 11,8 | 7-2-2 |
| FCPE | 0,728 | 0,812 | 0,935 | 0,744 | 0,513 | 66,0% | 82,1% | 89,3% | 0,73 / 1,02% | 1,34 | 33,0 | 6-5-0 |
| PESTO | 0,680 | 0,850 | 0,868 | 0,674 | 0,485 | 38,3% | 71,3% | 81,5% | 3,39 / 0,80% | 2,34 | 14,4 | 5-6-0 |
| SHS | 0,657 | 0,773 | 0,894 | 0,675 | 0,454 | 58,7% | 79,0% | 85,9% | 1,43 / 1,65% | 0,41 | 860,8 | 3-7-1 |
| Praat | 0,651 | 0,815 | 0,925 | 0,706 | 0,416 | 57,1% | 70,7% | 78,0% | 0,40 / 4,47% | 0,01 | 452,0 | 3-7-1 |
| Harvest | 0,600 | 0,782 | 0,826 | 0,611 | 0,404 | 56,2% | 71,8% | 81,0% | 0,64 / 0,68% | 0,21 | 9,4 | 2-9-0 |
| DIO | 0,560 | 0,710 | 0,880 | 0,637 | 0,288 | 53,5% | 70,2% | 79,5% | 1,67 / 1,07% | 0,05 | 121,0 | 1-10-0 |
| pYIN | 0,506 | 0,656 | 0,678 | 0,605 | 0,336 | 52,2% | 71,5% | 82,4% | 0,53 / 1,77% | 0,80 | 42,3 | 0-11-0 |

Ganancias destacadas declaradas por el autor: +4,12 pp sobre AstraF0, +4,48 pp sobre SwiftF0 y +5,77 pp sobre RMVPE en dominancia global; bajo `room`/`room+mic` HSPE alcanza 0,869/0,870 y Realtime 0,857/0,856; bajo `scene+room+mic` HSPE logra 0,698 y Realtime 0,666 frente a 0,629 de AstraF0. El umbral por defecto θ=0,50 pierde solo 0,40 pp respecto al optimo en offline (0,8218) y 0,01 pp en causal (0,8099).

## Requisitos de hardware

- Consumo minimo: los artefactos son de 4,49 MB (offline) y 0,97 MB (realtime), por lo que la VRAM requerida es practicamente despreciable; se puede ejecutar en CPU sin GPU.
- GPU recomendadas: no se especifican; cualquier GPU consumer o datacenter es sobredimensionada para el tamano del modelo.
- Cabe en cualquier GPU consumer (RTX 4090, incluso iGPU o CPU embebida); el benchmark publicado se hizo en CPU de un solo nucleo (Ryzen 5 5600).
- Throughput medido en Ryzen 5 5600, un nucleo: 65,7 ± 0,5x tiempo real (offline) y 270,6 ± 2,2x tiempo real (realtime).
- Latencia estructural: 40 ms de lookahead en el preset causal; el lag de chirp medido es 2,43 ms (offline) y 10,23 ms (realtime).
- Opciones de despliegue: ONNX Runtime (`library_name: onnxruntime`), inferencia en Python mediante `HSPE(model_path, device="cpu")`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).

## Comparativa con modelos similares

| Modelo | Parametros | Pitch F1@50c | Voicing F1 | CPU xRT (1 nucleo) | Licencia | Disponibilidad |
|---|---:|---:|---:|---:|---|---|
| HSPE offline (`tcn_bigru`) | 585.955 | 0,826 | 0,868 | 65,7 | research-weights-mit-code | ONNX en HF |
| HSPE-Realtime (`tcn_realtime_v2`) | 122.787 | 0,810 | 0,857 | 270,6 | research-weights-mit-code | ONNX en HF |
| AstraF0 | 1.080.000 | 0,785 | 0,841 | 320,0 | No disponible | Referenciado en benchmark |
| SwiftF0 | No disponible | 0,781 | 0,844 | 151,7 | No disponible | Referenciado en benchmark |
| RMVPE | No disponible | 0,768 | 0,837 | 11,8 | No disponible | Referenciado en benchmark |

## Limitaciones y advertencias

- Licencia `research-weights-mit-code`: los pesos son de investigacion; el uso comercial de los pesos requiere verificacion expresa con el autor. El codigo es MIT, pero eso no cubre automaticamente los pesos.
- Repo de 0,0 GB y 0 descargas en el momento de la consulta: el modelo es reciente (creado 2026-12-27) y carece de adopcion publica; la estabilidad de API y mantenimiento no estan contrastados.
- Reproducibilidad: los benchmarks son autoevaluados por el autor en un unico entorno (Ryzen 5 5600, un nucleo); no hay validacion independiente mas alla de MIR-1K mencionada en la documentacion.
- La rama de arquitectura citada en el resumen del estudio de seleccion (BiGRU directo `D`) aparece truncada en la informacion disponible; no se puede verificar el resultado completo de las seis ejecuciones.
- Sesgos conocidos: no se documentan sesgos especificos; al tratarse de un estimador de F0 sobre voz, canto y musica, el rendimiento puede degradarse en senales fuera de ese dominio o en rangos fuera de 32,7-2134 Hz.
- Riesgo de alucinacion: no aplica en el sentido de generacion de texto; existe riesgo de falsos positivos de sonoridad y errores de octava (0,20 subidas / 0,11% bajadas en offline), mas acusados en el preset causal (0,25 / 0,23%).
- Sin informacion sobre idiomas ni sobre composicion del dataset de entrenamiento, lo que limita la evaluacion de generalizacion a voces o instrumentos no representados.
- No hay datos de cuantizacion ni variantes de precision reducida; el despliegue en entornos muy restringidos depende de la precision del ONNX tal cual se distribuye.
- El preset causal anade 40 ms de lookahead: no apto para aplicaciones con requisitos sub-10 ms.

## Enlaces

- Hugging Face: https://huggingface.co/IAHispano/HSPE
- Articulo tecnico (PDF citado en la model card): `hspe_paper.pdf` (ruta relativa en el repositorio)
- Informe de benchmark: `BENCHMARK_REPORT.md`, `pitch-benchmark` v2.1
- Decision de arquitectura: `DECISION.md`
- Informe zero-shot MIR-1K: `MIR1K_REPORT.md`
- Protocolo de seleccion: `release/PROTOCOL.md`
- Manifiesto y hashes: `release/SHA256SUMS`, `release/MANIFEST.json`
- Artefactos: `release/hspe_offline.onnx`, `release/hspe_realtime.onnx`
