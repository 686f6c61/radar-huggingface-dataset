# hung2903/neurojepa-tiny

## Resumen
NeuroJEPA-Tiny (versión de dos redes) es un modelo de investigación para detección de crisis epilépticas a partir de EEG que combina dos transformadores inicializados desde el checkpoint público CBraMod. Cada red se somete a 1.000 pasos de entrenamiento autosupervisado con predicción conjunta de embeddings y regularización SIGReg (paso JEPA), y después ambas se entrenan con semillas distintas para puntuar ventanas de 10 segundos de EEG de 16 canales; la salida es la media de sus dos logits. La suma de parámetros de las dos redes, según los metadatos del Hub, es de 9.769.202 parámetros.

El modelo es relevante como referencia reproducible y de bajo coste (el repositorio ocupa 0,1 GB y se distribuye con exportaciones para Edge/ONNX), pero su propio autor advierte de que la mejora frente a una sola red es marginal y de que el paso JEPA no aporta beneficio claro. La licencia es Apache-2.0 sobre los ficheros del repositorio, aunque la model card etiqueta los usos previstos como "research-only" y prohíbe explícitamente su uso como dispositivo médico o alarma clínica.

Se trata de un modelo de entrada de señal y salida de un único logit, con contexto definido por ventanas de 10 s a 200 Hz (2.000 muestras por canal), no de un modelo de lenguaje general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de dos redes (transformadores de EEG inicializados en CBraMod, con paso JEPA autosupervisado) |
| Parametros totales | 9.769.202 (metadatos del Hub: 9.768.802 en la model card) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | Ventana de 10 s de EEG a 200 Hz (1.600 a 2.000 muestras de señal, entrada [1, 16, 2000]) |
| Tipos de cuantizacion | Dinámica INT8; FP32 |
| Idiomas soportados | en (metadatos; la entrada es señal EEG, no texto) |
| Licencia | Apache-2.0 en los ficheros del repositorio; la model card indica research-only y no dispositivo médico |
| Formato de pesos | safetensors, ONNX (`.onnx`), Executorch `.pte` (FP32 y dynamic INT8) |

## Arquitectura y entrenamiento
El modelo contiene dos transformadores que procesan EEG de 16 canales y devuelven cada uno un logit; la puntuación final es la media de ambos. Las dos redes parten del checkpoint público CBraMod (Wang et al., ICLR 2025), reciben 1.000 pasos de entrenamiento autosupervisado con predicción conjunta de embeddings y SIGReg, y luego se entrenan con semillas diferentes para la tarea supervisada de cribado de crisis. El entrenamiento supervisado usa ventanas de 10 s con 16 canales bipolares (FP1-F7, F7-T7, T7-P7, P7-O1, FP2-F8, F8-T8, T8-P8, P8-O2, FP1-F3, F3-C3, C3-P3, P3-O1, FP2-F4, F4-C4, C4-P4, P4-O2), muestreadas a 200 Hz con filtro paso banda Butterworth de segundo orden de 0,3 a 75 Hz, filtro notch de 60 Hz y escala unitaria de 100 microvoltios.

El autor reporta que el paso JEPA no produce una mejora clara frente a la media de dos redes sin él (+0,010, intervalo del 95 % de -0,018 a 0,036) y que frente a la primera red por separado aumenta las falsas alarmas en +3,3 por 24 h y paciente (0,7 a 6,7). La calibración se realiza mediante sigmoid(slope * logit + offset) con los valores de `calibration_params.json` y requiere un número de ventanas consecutivas para disparar alarma; además se incluye una compuerta de electrodos que impide alarmar aunque haya más de 4 canales planos, probada solo en otro experimento.

## Capacidades
- Puntuación de ventanas de 10 s de EEG de 16 canales concretos, con una salida de un único logit transformable en probabilidad calibrada.
- Detección de crisis epilépticas a nivel de ventana, con agregación por ventanas consecutivas según `calibration_params.json`.
- Inferencia en CPU de portátil con las exportaciones `.pte` (XNNPACK) y ONNX, pensada para despliegue en borde.
- Cuantización dinámica INT8 con pérdida medida de hasta 0,23 en el logit mayor y mediana de 0,02 frente a PyTorch.
- Compuerta de electrodos (electrode gate) para descartar ventanas con exceso de canales planos antes de la red.
- No dispone de generación de texto, tool calling, agentes, visión, audio ni capacidades multilingües: el modelo solo consume señal EEG y produce un escalar.

## Casos de uso
- Investigación en detección de crisis con CHB-MIT: el modelo permite reproducir el protocolo leave-one-patient-out con 23 pacientes, 198 crisis y 973,6 h de señal, sirviendo como línea base para comparar nuevas arquitecturas o pasos autosupervisados.
- Estudio de estrategias de combinación de modelos (ensemble de dos redes): útil para medir cuánto aporta duplicar tamaño y cómputo, dado que el autor documenta una mejora de +0,012 de AUROC medio por paciente.
- Evaluación de entrenamiento autosupervisado en EEG: comparación directa entre un par con paso JEPA (SIGReg) y otro sin él, con intervalos bootstrap y métricas de falsas alarmas por 24 h.
- Prototipado en borde: las exportaciones Executorch (39,7 MB FP32; 11,0 MB INT8 dinámico) y ONNX permiten inferencia en CPU de portátil a unos 140-155 ms por ventana de 10 s, adecuado para demostraciones offline en investigación.
- Validación de pipelines de calibración: `calibration_params.json` y `metrics.json` permiten ensayar recalibración local de slope y offset, y umbrales de falsas alarmas por día, antes de cualquier estudio posterior.
- Estudio de cuantización para CPU: comparar INT8 dinámico frente a INT8 con rangos fijos (que en un pliegue rompió la red, AUROC 0,50 frente a 0,90) para definir estrategias de despliegue en equipos sin acelerador.
- Filtrado de ventanas con electrodos defectuosos: la compuerta de >4 canales planos elimina ventanas sin crisis (512 en el experimento descrito) sin eliminar ventanas de crisis, útil como paso previo en pipelines de investigación.

## Benchmarks y rendimiento

Resultados en CHB-MIT, leave-one-patient-out (23 pacientes, 198 crisis, 973,6 h; intervalos bootstrap del 95 % entre paréntesis):

| Metrica | Dos redes | Primera sola | Segunda sola |
|---|---|---|---|
| AUROC medio por paciente | 0,902 | 0,889 | 0,901 |
| AUROC con todas las ventanas agrupadas tras escalado | 0,836 (0,737 a 0,905) | 0,842 (0,757 a 0,900) | 0,815 (0,703 a 0,895) |
| Average precision (prevalencia 0,34 %) | 0,096 (0,032 a 0,188) | 0,078 (0,037 a 0,144) | 0,097 (0,031 a 0,187) |
| ECE tras escalado | 0,0035 | 0,0025 | 0,0045 |
| Pendiente de calibración | 0,73 | 0,79 | 0,65 |

Umbral fijado para 5 falsas alarmas por 24 h:

| Modelo | Crisis detectadas | Media por paciente | Falsas alarmas por 24 h (agrupadas) | Paciente mediano | Retardo mediano |
|---|---|---|---|---|---|
| Dos redes | 66 de 198 (33 %) | 52 % | 10,7 | 2,0 | 20,5 s |
| Primera sola | 55 de 198 (28 %) | 47 % | 7,4 | 2,8 | 20 s |
| Segunda sola | 65 de 198 (33 %) | 48 % | 17,4 | 1,3 | 20 s |

Umbral fijado para 24 falsas alarmas por 24 h:

| Modelo | Crisis detectadas | Media por paciente | Falsas alarmas por 24 h (agrupadas) | Paciente mediano | Retardo mediano |
|---|---|---|---|---|---|
| Dos redes | 95 de 198 (48 %) | 67 % | 39,4 | 24,0 | 17 s |
| Primera sola | 90 de 198 (45 %) | 63 % | 33,5 | 29,4 | 19 s |
| Segunda sola | 106 de 198 (54 %) | 70 % | 41,6 | 5,9 | 16 s |

Rendimiento de exportaciones medidas en CPU de portátil sobre 96 ventanas de los pacientes de calibración:

| Fichero | Tamano (bytes) | Cambio maximo de logit frente a PyTorch | Tiempo por ventana de 10 s |
|---|---|---|---|
| `neurojepa_tiny_pair_fp32_xnnpack.pte` | 39.735.428 | < 0,00001 | ~155 ms |
| `neurojepa_tiny_pair_dynamic_int8_xnnpack.pte` | 11.041.028 | 0,23 (mediana 0,02) | ~140 ms |
| `neurojepa_tiny_pair_fp32.onnx` | 39.630.014 | < 0,00001 en una ventana | no medido |

## Requisitos de hardware
- Inferencia en CPU: los ficheros `.pte` (FP32 e INT8 dinámico) y `.onnx` están medidos en CPU de portátil, con aproximadamente 140-155 ms por ventana de 10 s.
- Huella de memoria: 39,7 MB en FP32 y 11,0 MB en INT8 dinámico para las exportaciones Executorch; el repositorio completo ocupa 0,1 GB.
- GPU: no se han publicado requisitos ni recomendaciones de GPU en la información disponible; por tamaño (9,77 M de parámetros) cabría en cualquier GPU de consumo, pero no hay datos de VRAM, latencia ni throughput en GPU.
- Despliegue: Executorch (XNNPACK) para CPU, ONNX Runtime y PyTorch para carga directa desde `model.safetensors`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Microntroladores: el autor indica que la cuantización INT8 dinámica es apta para CPU de borde y no para microcontroladores con CMSIS-NN.
- Nota de viabilidad: INT8 con rangos fijos de activación rompió la red en un pliegue (AUROC 0,50 frente a 0,90) y 200 pasos de entrenamiento con cuantización solo la repararon parcialmente (0,79), por lo que conviene usar INT8 dinámico o FP32.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NeuroJEPA-Tiny (dos redes) | 9,77 M | Ventana de 10 s, 16 canales a 200 Hz | AUROC medio por paciente 0,902; 33 % de crisis a 5 FA/24 h | Apache-2.0; uso etiquetado research-only | Pesos públicos en Hugging Face |
| CBraMod (base del modelo) | no disponible en la información | EEG; checkpoint público | no disponible en la información | Apache-2.0 | `weighting666/CBraMod` en Hugging Face |
| Electroencefalograma JEPA de arXiv:2608.00114 | no disponible | no disponible | no disponible | no disponible | Pesos no públicos |
| Alternativas de detección de crisis en CHB-MIT | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias
- Aviso explícito del autor: solo para investigación; no es un dispositivo médico, no está validado para uso clínico y no puede emplearse como alarma de crisis.
- Rentabilidad marginal: frente a la primera red sola, el AUROC medio por paciente sube +0,012 (0,001 a 0,024); frente a la segunda sola no hay diferencia clara (+0,001, -0,008 a 0,010); el tamaño y el tiempo de cómputo se duplican.
- El paso JEPA no demuestra beneficio: +0,010 (-0,018 a 0,036) frente a la media de dos redes sin él, y respecto a la primera red sola aumenta las falsas alarmas en +3,3 por 24 h y paciente (0,7 a 6,7).
- En un experimento de 5 grupos de pacientes, la red sin JEPA no se diferenció claramente de una con PolarReg (-0,002, -0,032 a 0,024) ni de una entrenada desde pesos aleatorios sin CBraMod (-0,005, -0,043 a 0,031).
- Generalización limitada: en pacientes nunca vistos detecta el 33 % de las crisis con un umbral pensado para 5 falsas alarmas al día, y en 6 de 23 pacientes no detecta ninguna; un solo conjunto de datos público, un par de semillas y ninguna validación externa.
- Los pesos publicados no corresponden a ninguno de los 23 pares evaluados: se entrenaron con la misma receta sobre 20 pacientes y se escalaron con chb01, chb02 y chb03, de modo que no queda ningún paciente de CHB-MIT para probarlos.
- La receta de publicación se eligió observando los mismos resultados, por lo que las métricas son ligeramente optimistas; el paso autosupervisado usó solo pacientes de entrenamiento pero con ventanas enriquecidas en crisis, por lo que no fue libre de etiquetas.
- Calibración dependiente del centro: la probabilidad requiere sigmoid(slope * logit + offset) y umbrales de `calibration_params.json`; el autor recomienda reajustar con datos locales.
- La compuerta de electrodos (>4 canales planos) no se probó con esta red, solo con otra variante, y protege frente a electrodos muertos pero no frente a otro tipo de ruido.
- ECE muy bajo (0,0035) atribuido por el autor a la baja prevalencia de crisis (0,34 %), no a una calibración robusta.
- Restricciones de entrada estrictas: solo los 16 canales indicados, 200 Hz, filtro 0,3-75 Hz, notch de 60 Hz y escala de 100 microvoltios.
- Confusión de licencia: el repositorio declara Apache-2.0, pero la model card incluye la etiqueta "research-only"; conviene revisar con asesoría legal antes de cualquier uso comercial.
- El modelo no es el EEG-JEPA de arXiv:2608.00114, cuyos pesos no son públicos.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/hung2903/neurojepa-tiny
- Modelo base CBraMod: https://huggingface.co/weighting666/CBraMod
- arXiv 2608.00114: https://arxiv.org/abs/2608.00114
- arXiv 2511.08544: https://arxiv.org/abs/2511.08544
- arXiv 2611.31216: https://arxiv.org/abs/2611.31216
- CHB-MIT 1.0.0 (PhysioNet), doi: https://doi.org/10.13026/C2K01R
- Shoeb et al., 2004, doi: https://doi.org/10.1016/j.yebeh.2004.05.005
- PhysioNet (referencia en la model card), doi: https://doi.org/10.1038/s44360-026-00096-z
