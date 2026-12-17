# hugeparrot/singing-forensics-temporal-small

## Resumen

Singing Forensics temporal-small es un sistema de analisis forense de audio centrado en la deteccion de manipulaciones y artefactos en grabaciones de canto. Lo desarrolla el usuario hugeparrot y se publica bajo una licencia de uso exclusivamente investigador con terminos de terceros adicionales. El paquete combina un detector binario congelado (denominado R20 binary student) con una capa de calibracion de calidad compuesta por 178 escalares ajustados, sumando 199.952.686 parametros en total y tres ficheros de pesos que ocupan 801.485.214 bytes (aproximadamente 0,8 GB).

El modelo opera exclusivamente sobre audio en bruto: no requiere profesor, referencia limpia, cache de caracteristicas ni acceso a red durante la inferencia. Su proposito es producir puntuaciones por frame y por evento que permitan distinguir audio bona fide de audio procesado con operaciones DSP (filtrado, compresion, pitch shifting, etc.). La capa de calidad solo reordena la confianza de los eventos; no modifica probabilidades por frame ni clases, intervalos, conteos o NMS.

Es relevante ahora porque plantea un enfoque reproducible y verificable (semilla fija 2026111602, comprobacion de reproduccion de pesos publicada y particion de evaluacion abierta) para una tarea poco cubierta: la forense de canto, donde los sistemas comerciales de AutoTune y Melodyne son el caso de uso mas demandado pero, segun el propio autor, no quedan establecidos por estos experimentos controlados de DSP.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (sistema conjunto de audio con detector binario congelado R20 y capa de calibracion de calidad de 178 escalares) |
| Parametros totales | 199.952.686 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de audio; ventana de analisis no especificada) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | zh, en (etiquetas de idioma del repositorio; la tarea es sobre audio, no texto) |
| Licencia | research-use-and-upstream-terms (uso investigador con terminos de terceros) |
| Formato de pesos | No disponible explicitamente; el paquete se distribuye como directorio `Singing_Forensics` con tres assets (801.485.214 bytes) y requiere ejecutar `scripts/prepare_release.py` |

## Arquitectura y entrenamiento

La informacion disponible describe un sistema conjunto ("audio-only joint system") formado por un estudiante binario congelado R20 y una capa de calidad calibrada con 178 escalares ajustados. El paquete se identifica como "QUALITY_01 FULL temporal compact system" con semilla fija 2026111602 y calibracion de confianza-calidad en modo FULL. No se detalla en la model card si el backbone es un transformer, una CNN o un modelo hibrido, ni el numero de tokens o horas de audio empleados en el entrenamiento.

El entrenamiento se evaluo sobre un conjunto de desarrollo DSP "source-disjoint" abierto repetidamente (1.392 clips, 24 fuentes, 11 operaciones). Los deltas de eventos de las tres semillas frente a su propio padre son positivos, con media +0,006927317 y bootstrap condicional por fuente completa con correccion Holm2 p=0,00799960002; frente al control de duracion emparejada el resultado no es significativo (p=0,10684465777). El autor advierte que la busqueda adaptativa historica no queda corregida estadisticamente por estas pruebas condicionales. La comprobacion de reproduccion de pesos finales se publico antes de liberar la particion de evaluacion asociada.

## Capacidades

- Deteccion binaria de audio bona fide frente a audio procesado con operaciones DSP.
- Puntuacion por frame (frame macro AP) y por evento (event mAP) sobre clips de canto.
- Reordenacion de la confianza de eventos mediante la capa de calidad, sin alterar probabilidades por frame, clases, intervalos, conteos ni NMS.
- Inferencia solo con audio en bruto, sin referencia limpia ni cache de caracteristicas.
- Ejecucion en CPU (el autor reporta pruebas con cuatro nucleos y concurrencia dos).
- No se documentan capacidades de generacion de texto, codigo, vision, tool calling ni razonamiento multi-paso.

## Casos de uso

- Auditoria de grabaciones musicales: el sistema permite obtener puntuaciones por frame y por evento para marcar segmentos sospechosos de procesado DSP en una mezcla vocal, gracias a su salida temporal compacta y a la calibracion de calidad que reordena los eventos mas fiables.
- Investigacion en forense de audio: sirve como linea base reproducible (semilla fija y comprobacion de reproduccion publicada) para comparar nuevos detectores de manipulacion en canto frente a las metricas de referencia (frame macro AP 0,820 y event mAP 0,457 en desarrollo).
- Analisis de cadenas de procesado en archivos historicos: al evaluar 11 operaciones DSP distintas, puede emplearse para caracterizar que tipo de procesado es mas probable en un clip, siempre que se respeten las advertencias sobre generalizacion.
- Validacion de pipelines de restauracion: antes de publicar una grabacion restaurada, el modelo puede señalar si el resultado conserva caracteristicas bona fide o introduce artefactos detectables por el detector binario.
- Docencia y formacion tecnica: el paquete incluye scripts de preparacion e inferencia (`p10_event_quality_infer.py`) que permiten demostrar en aula como se evalua un sistema forense con particiones source-disjoint.
- Pruebas de robustez en laboratorio: con 1.392 clips y 24 fuentes en el conjunto de desarrollo, es adecuado para experimentos controlados de sensibilidad a duracion, fuente y operacion, aunque no para certificar identificacion de AutoTune o Melodyne.

## Benchmarks y rendimiento

| Metrica | Valor | Conjunto |
|---|---|---|
| Frame macro AP | 0,820048982 | Desarrollo DSP source-disjoint (1.392 clips / 24 fuentes / 11 operaciones) |
| Event mAP | 0,456709991 | Desarrollo DSP source-disjoint |
| EER (calidad binaria) | 9,579723 % | Sin cambios respecto a R20 |
| Bona-fide AP | 0,897113800 | Sin cambios respecto a R20 |
| Delta medio de eventos (3 semillas vs. padre) | +0,006927317 | Holm2 p=0,00799960002 |
| Delta vs. control de duracion emparejada | No significativo | p=0,10684465777 |

El autor indica explicitamente que estos resultados no son de un test ciego nuevo y que los experimentos DSP controlados no establecen identificacion comercial de AutoTune/Melodyne. Pitch y drift siguen siendo debiles.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el paquete pesa 0,8 GB en disco y el autor reporta ejecucion en CPU.
- GPU recomendadas: no disponible; no se documenta soporte GPU ni requisitos de VRAM.
- Cabe en GPU consumer: no disponible.
- Opciones de despliegue: ejecucion directa con Python (`scripts/prepare_release.py` y `scripts/p10_event_quality_infer.py`), dependencias en `Singing_Forensics/requirements.txt`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: en servidor CPU con cuatro nucleos y concurrencia dos, p95 temporal de 0,749245 s, p95 conjunto de 2,525561 s para peticiones de 6 s y p95 conjunto de 8,997630 s para clips de 60 s. Los PCs domesticos no estan medidos.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de forense de canto ni resultados frente a alternativas.

## Limitaciones y advertencias

- Los resultados proceden de desarrollo DSP abierto repetidamente, no de un test ciego nuevo; pueden estar optimistas.
- Los experimentos DSP controlados no permiten afirmar identificacion de AutoTune, Melodyne ni otras herramientas comerciales.
- Pitch y drift se describen como debiles.
- La capa de calidad solo reordena la confianza de eventos: no corrige probabilidades por frame ni clases, intervalos, conteos o NMS.
- El delta frente al control de duracion emparejada no es estadisticamente significativo (p=0,10684465777).
- La busqueda adaptativa historica no queda corregida por las pruebas condicionales reportadas.
- Licencia de uso investigador con terminos de terceros (`research-use-and-upstream-terms`): el uso comercial no esta permitido sin revisar `THIRD_PARTY_TERMS.md`.
- El autor declara explicitamente que es una demo de investigacion y no reclama preparacion para produccion.
- El codigo y las instrucciones completas estan en un repositorio privado con acceso solo para el propietario, lo que limita la reproducibilidad externa.
- El repositorio no tiene descargas ni likes y el pipeline no esta disponible en Hugging Face.
- La ventana de analisis y el comportamiento con audio fuera de dominio (voz hablada, instrumentos, ruido) no estan documentados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hugeparrot/singing-forensics-temporal-small
- Terminos de terceros: https://huggingface.co/hugeparrot/singing-forensics-temporal-small/blob/main/Singing_Forensics/THIRD_PARTY_TERMS.md
- Dataset de evaluacion: https://huggingface.co/datasets/hugeparrot/singing-forensics-evaluation
- Codigo (privado, acceso del propietario): https://github.com/SuperParrot/Singing_Forensics
