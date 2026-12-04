# hugeparrot/singing-forensics-temporal-small

## Resumen

Singing Forensics: QUALITY_01 FULL temporal compact system es un sistema de análisis forense de audio orientado a la detección de manipulaciones en grabaciones de canto. Lo desarrolla el usuario de Hugging Face `hugeparrot` y combina un detector binario congelado (denominado R20 binary student) con una capa de calibración de calidad compuesta por 178 escalares ajustados, sumando un total de 199.952.686 parámetros. Su propósito es identificar operaciones de procesado digital (DSP) sobre pistas vocales y estimar la confianza de los eventos detectados.

El modelo se distribuye como un paquete de inferencia autocontenido de 801.485.214 bytes (aproximadamente 0,8 GB) que no requiere profesor, referencia limpia, caché de características ni conexión de red durante la inferencia. Trabaja sobre audio en formato WAV y produce salidas JSON con probabilidades por frame y eventos detectados. Está etiquetado para chino (zh) e inglés (en) y su licencia es de uso exclusivamente investigador con términos de terceros adicionales.

Es relevante ahora porque aborda un nicho poco cubierto: la verificación forense de voces cantadas frente a retoques de producción musical. No obstante, el propio autor advierte que los resultados provienen de desarrollo con fuentes disjuntas y no de un test ciego independiente, y que los experimentos DSP controlados no permiten afirmar identificación de AutoTune o Melodyne comerciales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Sistema conjunto de audio con detector binario congelado (R20 binary student) y capa de calibración de calidad escalar; detalles de la arquitectura neuronal no disponibles |
| Parametros totales | 199.952.686 (incluye el estudiante binario congelado y 178 escalares de calidad ajustados) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (procesa clips de audio; ventana temporal no especificada) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | zh, en |
| Licencia | research-use-and-upstream-terms (uso investigador y términos de terceros) |
| Formato de pesos | no disponible (paquete PyTorch con scripts de preparación e inferencia) |

## Arquitectura y entrenamiento

El sistema es un pipeline de dos etapas sobre audio. La primera es un detector binario congelado (R20 binary student) que produce probabilidades por frame y eventos candidatos mediante NMS. La segunda es una capa de calidad (quality layer) que únicamente reordena la confianza de los eventos; según la model card, no modifica las probabilidades por frame, ni las clases de evento, ni los intervalos, ni los recuentos, ni el NMS. Los pesos, coeficientes de calidad, decodificadores, semilla seleccionada y funciones de puntuación permanecen fijos tras el empaquetado.

El entrenamiento se realizó con semilla fija 2026111602 y calibración de calidad-confianza FULL. La evaluación reportada se hizo sobre desarrollo DSP con fuentes disjuntas (1.392 clips, 24 fuentes, 11 operaciones), abierto repetidamente, lo que el autor señala explícitamente como no equivalente a un test ciego. No se distribuyen datos de audio, secretos, logs, borradores, estado del optimizador ni modelos rechazados. No hay información disponible sobre número de tokens, composición del dataset ni uso de RLHF o DPO, dado que es un modelo de audio y no de lenguaje.

## Capacidades

- Detección de manipulaciones DSP en audio de canto: genera probabilidades por frame y eventos con intervalos temporales.
- Puntuación de confianza por evento mediante la capa de calidad calibrada.
- Inferencia totalmente local y offline, sin red, sin profesor y sin referencia limpia.
- Procesamiento en CPU con hilos configurables (`--cpu-threads`).
- Salida estructurada en JSON por muestra (`--output`, `--sample-id`).
- Soporte de etiquetas de idioma zh y en a nivel de metadatos del modelo.
- No se documentan capacidades de tool calling, agentes, visión, audio generativo ni modo de razonamiento extendido.

## Casos de uso

- Verificación forense de grabaciones vocales en investigación musicológica: el sistema analiza un WAV y devuelve eventos con confianza, útil para estudiar si una pista presenta indicios de procesado DSP.
- Auditoría de cadena de custodia en contextos académicos: al ser offline y determinista con semilla fija, permite reproducir el análisis sin dependencias externas.
- Docencia en ingeniería de audio: sirve para ilustrar la diferencia entre detección por frame y reranking de eventos con una salida JSON interpretable.
- Evaluación de robustez de detectores forenses: el paquete incluye métricas (`metrics.json`) y un freeze técnico que facilita experimentos controlados de reproducibilidad.
- Investigación sobre calibración de confianza: los 178 escalares ajustados y las pruebas bootstrap documentadas permiten estudiar cómo una capa de calidad afecta al ranking de eventos sin alterar las detecciones base.
- Prototipado de herramientas de análisis de producción musical en laboratorio: aunque el autor no reclama identificación de AutoTune o Melodyne, el pipeline sirve como base para experimentos con operaciones DSP conocidas.
- Análisis por lotes en servidor de CPU: con concurrencia dos y peticiones de 6 s, puede integrarse en colas de procesamiento de clips cortos en entornos de investigación.

## Benchmarks y rendimiento

| Metrica | Resultado |
|---|---|
| Frame macro AP (desarrollo DSP, 1.392 clips / 24 fuentes / 11 operaciones) | 0,820048982 |
| Event mAP | 0,456709991 |
| EER binario de calidad | 9,579723 % |
| Bona-fide AP | 0,897113800 |
| Delta medio de eventos frente al padre (tres semillas) | +0,006927317 |
| Bootstrap Holm2 p (frente al padre) | 0,00799960002 |
| p frente al control de duración emparejado | 0,10684465777 (no significativo) |
| Latencia temporal p95 (CPU servidor, 4 núcleos, concurrencia 2, peticiones 6 s) | 0,749245 s |
| Latencia conjunta p95 (mismas condiciones) | 2,525561 s |
| Latencia conjunta p95 con clip de 60 s | 8,997630 s |

Estos resultados proceden de desarrollo con fuentes disjuntas y no de un test ciego fresco. El autor indica que la mejora frente al control de duración emparejado no es estadísticamente significativa y que la búsqueda adaptativa histórica no queda corregida por estas pruebas condicionales. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) por tratarse de un modelo de audio.

## Requisitos de hardware

- VRAM estimada: no disponible; el paquete está diseñado para inferencia en CPU.
- GPU recomendadas: no disponibles; no se documenta soporte GPU.
- Cabe en consumer GPU: no disponible; el autor menciona que los PCs domésticos no han sido medidos.
- Despliegue: scripts PyTorch propios (`prepare_release.py`, `p10_event_quality_infer.py`) con `requirements.txt`; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: en CPU de servidor con cuatro núcleos y concurrencia dos, p95 temporal de 0,749245 s y conjunta de 2,525561 s para peticiones de 6 s; 8,997630 s para clips de 60 s.
- Almacenamiento: 801.485.214 bytes para los tres activos del paquete.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de detección forense de canto ni datos de alternativas con los que contrastar parámetros, contexto, rendimiento o licencia.

## Limitaciones y advertencias

- Los resultados son de desarrollo con fuentes disjuntas abiertas repetidamente, no de un test ciego; pueden estar sobreajustados al conjunto de evaluación.
- Los experimentos DSP controlados no demuestran identificación de AutoTune o Melodyne comerciales.
- El autor reconoce que las estimaciones de pitch y drift son débiles.
- La capa de calidad solo reordena la confianza de eventos; no corrige probabilidades por frame ni clases, intervalos, recuentos o NMS.
- La mejora frente al control de duración emparejado no es estadísticamente significativa (p = 0,10684465777).
- Licencia de uso exclusivamente investigador con términos de terceros adicionales; el uso comercial no está permitido sin revisar `THIRD_PARTY_TERMS.md`.
- El autor no reclama madurez para producción ("production readiness is not claimed").
- Idiomas declarados zh y en; no se documenta cobertura multilingüe adicional.
- No se han medido latencias en PCs domésticos.
- Riesgo de alucinación o falsos positivos no cuantificado fuera del EER reportado (9,579723 %).
- No se distribuyen datos de entrenamiento ni estado del optimizador, lo que limita la auditoría externa del entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hugeparrot/singing-forensics-temporal-small
- Términos de terceros: https://huggingface.co/hugeparrot/singing-forensics-temporal-small/blob/main/Singing_Forensics/THIRD_PARTY_TERMS.md
