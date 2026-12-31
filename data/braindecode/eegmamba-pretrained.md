# braindecode/eegmamba-pretrained

## Resumen

EEGMamba es un modelo fundacional para senales de electroencefalografia (EEG) basado en la arquitectura Mamba (modelos de espacio de estados, SSM). El checkpoint publicado en `braindecode/eegmamba-pretrained` contiene los pesos preentrenados del backbone de EEGMamba en el corpus TUEG, espejo del repositorio upstream `weighting666/EEGMamba` bajo licencia MIT. El modelo ha sido desarrollado por investigadores del grupo liderado por Gang Pan y publicado en la revista *Neural Networks* en 2025.

El checkpoint esta pensado para integrarse en la libreria Braindecode como `braindecode.models.EEGMamba`, un PR en curso (`braindecode/braindecode#2014`). A diferencia de transformers sobre EEG, Mamba ofrece coste lineal en la longitud de la secuencia, lo que resulta especialmente adecuado para senales EEG de miles de muestras. El checkpoint se distribuye sin cabeza de tarea (readout): solo cubre el backbone, por lo que debe adaptarse con una capa especifica para cada tarea downstream (clasificacion de patologias, deteccion de eventos, BCI).

El archivo pesa 12,70 MB (`pretrained_EEGMamba.pth`) y se ha verificado con el conversor `eegmamba` de `neuraltrain`, coincidiendo 115 de 121 claves del modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mamba (SSM selectivo) para EEG |
| Parametros totales | no disponible (checkpoint de 12,70 MB, backbone sin cabeza) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible de forma explicita; el ejemplo de uso emplea `n_times=1000` a 250 Hz (4 s) |
| Tipos de cuantizacion | no disponible (pesos en `torch` fp32) |
| Idiomas soportados | no aplica (modelo sobre senales EEG) |
| Licencia | MIT |
| Formato de pesos | `.pth` (PyTorch state dict) |

## Arquitectura y entrenamiento

EEGMamba emplea bloques Mamba (State Space Models selectivos) en lugar de atencion. La eleccion de SSM reduce el coste computacional de O(L^2) a O(L) respecto a la longitud L de la senal, lo que permite manejar ventanas EEG de miles de muestras con memoria acotada. El modelo se disenyo como backbone fundacional: se preentrena de forma auto-supervisada (los detalles concretos del objetivo de preentrenamiento no se especifican en la model card) y se le anade una cabeza de tarea especifica (`readout` + `final_layer`) para cada problema downstream.

El checkpoint ha sido preentrenado sobre TUEG (Temple University Hospital EEG Corpus), uno de los mayores corpus publicos de EEG clinico. El preentrenamiento se realizo en el repositorio upstream `weighting666/EEGMamba`. Esta version de Braindecode incluye unicamente los pesos del backbone: faltan las claves `readout.0.{weight,bias}`, `readout.3.{weight,bias}` y `final_layer.{weight,bias}`, que corresponden a la cabeza de tarea y a buffers no preentrenados. No se indica en la informacion disponible el numero exacto de tokens de senal, la composicion detallada del dataset ni si hubo fases de RLHF.

## Capacidades

- Representacion de senales EEG multicanal (el ejemplo de uso configura `n_chans=22`).
- Clasificacion downstream mediante fine-tuning con cabeza especifica (`n_outputs=4` en el ejemplo).
- Acepta configuracion variable de ventana temporal (`n_times=1000`) y frecuencia de muestreo (`sfreq=250`).
- Extraccion de caracteristicas para tareas de BCI, deteccion de eventos y diagnostico neurologico.
- Integracion con la libreria Braindecode y el conversor `neuraltrain` para carga de pesos.
- No soporta tool calling, agentes, vision, audio ni generacion de texto: es un modelo especifico de senales.

## Casos de uso

- Deteccion de crisis epilepticas: fine-tuning del backbone sobre ventanas etiquetadas de EEG multicanal para clasificar segmentos ictales frente a interictales; la ventana de 1000 muestras a 250 Hz (4 s) encaja con la duracion tipica de eventos epileptiformes.
- Clasificacion de estados de sueno: adaptar la cabeza a 4-5 clases (vigilia, N1, N2, N3, REM) y entrenar sobre registros PSG; la eficiencia O(L) de Mamba permite procesar epocas largas sin explotar la memoria.
- Interfaces cerebro-computadora (BCI): usar el backbone como extractor de caracteristicas congelado y entrenar una regresion o clasificacion ligera para tareas de imagineria motora en 22 canales.
- Monitorizacion cognitiva en investigacion: fine-tuning para estimar carga mental o atencion a partir de senales EEG de laboratorio con configuraciones de adquisicion comparables al corpus TUEG.
- Sistema de deteccion de artefactos: entrenar la cabeza para etiquetar segmentos corruptos por parpadeo, movimiento o ruido muscular y filtrar automaticamente registros clinicos.
- Base para investigacion comparativa: emplear el checkpoint como linea base reproducible en `braindecode` frente a arquitecturas transformer (EEGFormer, LaBraM) en tareas de clasificacion con ventanas cortas.
- Prototipado rapido con el conversor `neuraltrain`: cargar pesos preentrenados en un script de Braindecode en una sola llamada y evaluar transferencia a datasets propios.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El articulo de Wang et al. (2025, *Neural Networks* 192: 107816) es la fuente de referencia, pero su contenido no se recoge en la model card proporcionada.

## Requisitos de hardware

- VRAM en inferencia: el checkpoint pesa 12,70 MB en fp32, por lo que la inferencia cabe holgadamente en cualquier GPU consumer (RTX 3060 12 GB o superior) y en CPU.
- La VRAM efectiva depende de la configuracion de `n_chans`, `n_times` y del batch; para `n_chans=22` y `n_times=1000` la activacion es minima.
- GPU recomendadas: no se requiere GPU dedicada para inferencia puntual; para fine-tuning se recomienda RTX 3090/4090 o A100 si se escala el batch y la longitud de secuencia.
- Opciones de despliegue: PyTorch nativo a traves de `braindecode.models.EEGMamba`; no hay soporte documentado en vLLM, llama.cpp, Ollama ni TGI (son herramientas para LLM en texto).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| EEGMamba (este) | Mamba (SSM) | no disponible (backbone de 12,7 MB) | no disponible (ejemplo: 1000 muestras) | MIT | Hugging Face, `braindecode/eegmamba-pretrained` |
| LaBraM | Transformer | no disponible | no disponible | MIT (repositorio publico) | Hugging Face / GitHub |
| EEGFormer | Transformer / SSM hibrido | no disponible | no disponible | MIT (repositorio publico) | GitHub |
| BIOT | Transformer | no disponible | no disponible | MIT (repositorio publico) | GitHub / Hugging Face |

La tabla compara la categoria (modelos fundacionales para EEG); los parametros, contextos y resultados exactos de LaBraM, EEGFormer y BIOT no se recogen en la informacion proporcionada y por tanto se marcan como no disponibles.

## Limitaciones y advertencias

- El checkpoint solo contiene el backbone; las claves `readout.0.*`, `readout.3.*` y `final_layer.*` faltan y deben entrenarse para cada tarea.
- No se especifican los datos de preentrenamiento en detalle; el corpus TUEG proviene de un contexto clinico de EE. UU., lo que puede sesgar el rendimiento hacia montajes y equipos concretos.
- El ejemplo usa `n_chans=22` y `sfreq=250`; otras configuraciones de montaje o de frecuencia requieren validar el comportamiento del encoder.
- La longitud de contexto efectiva no esta documentada; ventanas muy superiores a 1000 muestras pueden degradar la calidad de las representaciones.
- Riesgo de alucinacion no aplica como en LLM, pero si es posible la sobreconfianza en tareas fuera de dominio (p. ej. EEG de alta densidad, registros pediatricos, senales con artefactos atipicos).
- La licencia MIT permite uso comercial sin restricciones, siempre que se preserve el aviso de copyright.
- El PR de integracion en Braindecode (`#2014`) puede no estar fusionado; confirmar compatibilidad con la version de la libreria antes de depender de `braindecode.models.EEGMamba`.

## Enlaces

- Hugging Face: https://huggingface.co/braindecode/eegmamba-pretrained
- Upstream Hugging Face: https://huggingface.co/weighting666/EEGMamba
- Checkpoint upstream: https://huggingface.co/weighting666/EEGMamba/blob/main/pretrained_EEGMamba.pth
- Articulo: Wang, J. et al. (2025), *EEGMamba: An EEG foundation model with Mamba*, Neural Networks 192: 107816, DOI 10.1016/j.neunet.2025.107816
- PR de Braindecode: `braindecode/braindecode#2014`
- Braindecode: https://github.com/braindecode/braindecode
