# jssaluja/sravaani-sggs-kirtan-kl-stems-2000-epochs-8-test-677-heads-base-first

## Resumen

SraVaani SGGs Kirtan KL Stems 2000 es un modelo de reconocimiento automático del habla (ASR) especializado en *kirtan* sij, es decir, canto devocional del Sri Guru Granth Sahib (SGGs) acompanado de instrumentos. Lo desarrolla el usuario jssaluja y deriva por *fine-tuning* del modelo base `jssaluja/sravaani-sggs-ncer-train-211891-epochs-21-test-2246-heads-base-first`. El objetivo es transcribir canto religioso en punjabi con instrumentacion de fondo, un escenario sensiblemente mas dificil que el habla limpia por la presencia de musica, melismas y reverberacion.

La arquitectura subyacente es un encoder FastConformer con cabecera CTC (y cabeceras auxiliares de letras), entrenado mediante destilacion por divergencia KL a nivel de frame desde un profesor congelado sobre voces limpiadas con BS-RoFormer, combinada con CTC supervisado sobre kirtan con instrumentos remezclados, *replay* de *paath* hablado limpio y *replay* de musica pura. El modelo entrenable suma 433.489.503 parametros.

Es relevante porque aborda un nicho poco cubierto por los ASR genericos: la transcripcion de canto devocional punjabi con acompanamiento instrumental, manteniendo ademas un rendimiento muy alto en habla limpia (WER 0,70 % en validacion de *paath*) y una tasa baja de falsos positivos sobre musica pura. El checkpoint publicado corresponde a la epoca 1, que segun el autor es el mejor en el conjunto de test de kirtan no visto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FastConformer con cabecera CTC y cabeceras auxiliares (base_head, first_head) |
| Parametros totales | 433.489.503 parametros entrenables |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (se menciona exportacion ONNX y Core ML) |
| Idiomas soportados | punjabi (pa) |
| Licencia | no disponible |
| Formato de pesos | `final/model.pt` (PyTorch); compatible con `final/gurbani_512.model`; exportacion ONNX y Core ML |

## Arquitectura y entrenamiento

El modelo es un FastConformer (familia Conformer con atencion eficiente) con salida CTC y dos cabeceras auxiliares de letras (`base_head` y `first_head`). El entrenamiento combina tres senales: destilacion por KL a nivel de frame desde un profesor congelado sobre voces aisladas con BS-RoFormer, CTC supervisado con transcripcion de referencia sobre kirtan con instrumentos remezclados (ganancia instrumental `g` entre 0,0 y 1,8), y un esquema de *replay* compuesto por un 25 % de *paath* hablado limpio (3.000 clips, excluyendo *paath* cantado o instrumental) y un 2,5 % de musica pura (379 clips). Los pesos de las perdidas son `kl=0.1`, `ctc=1`, `enc=0.05` y auxiliares a 0,3 cada una.

El conjunto de entrenamiento principal consta de 2.000 *stems* de kirtan y 0 de Sukhpal no raag, con lotes balanceados 50/50. Se optimiza con AdamW a `lr=1e-05`, con *warmup* lineal del 10 % y decaimiento coseno, durante 8 epocas de 500 pasos cada una y tamano de lote 8. Los datos de validacion y test incluyen 677 clips de kirtan no visto, validacion de *paath* hablado limpio y 179 clips de musica pura para medir falsos positivos.

## Capacidades

- Reconocimiento automatico del habla en punjabi, con enfasis en canto devocional (*kirtan*) con instrumentacion.
- Transcripcion de *paath* hablado limpio con muy baja tasa de error (WER 0,70 % en validacion).
- Discriminacion frente a musica pura: solo 6 falsos positivos sobre 179 clips en la mejor epoca.
- Salida CTC a nivel de caracteres (se reportan WER, CER y nCER, lo que sugiere normalizacion de transcripcion).
- Cabeceras auxiliares de letras (`base_head`, `first_head`) que aportan senal adicional durante el entrenamiento.
- Exportacion a ONNX y Core ML para despliegue en entornos nativos.
- No se documentan capacidades de *tool calling*, agentes, vision ni audio mas alla del ASR.

## Casos de uso

- Transcripcion de grabaciones de kirtan en templos (gurdwaras): el modelo esta entrenado especificamente con instrumentacion remezclada, por lo que tolera la mezcla de voces y tablas armonicas que degrada a los ASR genericos.
- Archivado y busqueda de material devocional: convertir horas de grabaciones en texto indexable para catalogos y buscadores internos de comunidades sij.
- Subtitulado automatico de retransmisiones de kirtan: el bajo nCER (7,15 % en test no visto) permite generar subtitulos con correccion humana ligera.
- Verificacion de *paath* hablado: al mantener WER de 0,70 % en habla limpia, sirve para comprobar la correcta recitacion de pasajes.
- Filtrado de falsos positivos en pipelines de audio: la baja tasa de falsos positivos sobre musica pura (6/179) permite descartar segmentos musicales antes de enviarlos a un ASR general.
- Investigacion en ASR de dominio religioso: la receta de destilacion KL con profesor congelado y *replay* mixto es replicable para otros repertorios cantados.
- Despliegue en dispositivos: la exportacion a Core ML y ONNX facilita integrar el modelo en aplicaciones moviles o de escritorio para transcripcion local.

## Benchmarks y rendimiento

Resultados reportados por el autor en la model card (mejor checkpoint, epoca 1):

| Metrica | Kirtan test no visto (677 clips) | Paath hablado val | Musica pura (179 clips) |
|---|---|---|---|
| WER | 19,97 % | 0,70 % | no aplica |
| CER | 8,43 % | 0,17 % | no aplica |
| nCER | 7,15 % | 0,05 % | no aplica |
| Falsos positivos | no aplica | no aplica | 6/179 (0,0 % reportado) |

Historial de epocas (extracto):

| Epoca | Train loss | Kirtan WER | Kirtan nCER | Paath WER | Paath nCER | Music FA |
|---:|---:|---:|---:|---:|---:|---:|
| 1 | 0,0960 | 19,97 % | 7,15 % | 0,70 % | 0,05 % | 6/179 |
| 2 | 0,0606 | 19,87 % | 7,24 % | 1,01 % | 0,12 % | 0/179 |
| 4 | 0,0506 | 21,28 % | 7,78 % | 1,32 % | 0,26 % | 0/179 |
| 8 | 0,0254 | 20,10 % | 7,42 % | 1,16 % | 0,19 % | 1/179 |

No se han publicado comparaciones con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card; con 433 millones de parametros, en FP32 el peso ronda 1,7 GB y en FP16 unos 0,9 GB, mas el coste del encoder y de las activaciones.
- GPU recomendadas: no especificadas por el autor. Por tamano, una GPU consumer de gama media-alta (RTX 3060/4070 o superior) deberia ser suficiente para inferencia en FP16.
- Cabe en GPU consumer: previsiblemente si, dado el numero de parametros, aunque no hay confirmacion oficial.
- Opciones de despliegue: PyTorch (`final/model.pt`), exportacion ONNX (`export_sravaani_onnx.py`) y Core ML; no se mencionan vLLM, llama.cpp ni TGI (no aplicables a un modelo ASR).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye comparaciones con otros modelos ASR de punjabi o de canto devocional.

## Limitaciones y advertencias

- El checkpoint publicado es la epoca 1, no la de menor *loss* de entrenamiento; el autor la elige por su mejor WER en kirtan no visto, pero el resto de epocas no se distribuyen como pesos.
- WER del 19,97 % en kirtan no visto: util para subtitulado asistido, insuficiente para transcripcion sin revision.
- El modelo solo cubre punjabi; no se documenta soporte multilingue.
- La licencia no esta disponible, por lo que no puede asumirse uso comercial sin consultar al autor.
- Entrenado con 2.000 *stems* de kirtan y sin datos Sukhpal no raag, lo que puede limitar la generalizacion a otros estilos devocionales.
- El *replay* de musica pura es limitado (379 clips); la tasa de falsos positivos puede variar en repertorios musicales distintos.
- Riesgo de alucinacion en pasajes instrumentales largos o con coros superpuestos, no cuantificado en la model card.
- No se documentan sesgos demograficos ni de grabacion (calidad de micro, reverberacion de sala) mas alla de las condiciones de entrenamiento.
- El repositorio ocupa 43,7 GB, lo que incluye artefactos de entrenamiento ademas de los pesos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jssaluja/sravaani-sggs-kirtan-kl-stems-2000-epochs-8-test-677-heads-base-first
- Modelo base: https://huggingface.co/jssaluja/sravaani-sggs-ncer-train-211891-epochs-21-test-2246-heads-base-first
