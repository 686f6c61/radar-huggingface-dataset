# Anshler/vad-jepa

## Resumen

VAD-JEPA es un conjunto de pesos preentrenados para deteccion de anomalias en video en linea (online video anomaly detection) sobre grabaciones de dashcam de trafico. Lo publica el autor independiente Anshler dentro del proyecto VAD-JEPA, cuyo codigo vive en GitHub. No es un modelo de lenguaje generativo, sino un modelo temporal de clasificacion de video que procesa secuencias de caracteristicas extraidas por un encoder visual congelado (V-JEPA) y decide, fotograma a fotograma, si la escena es normal o anomala.

El repositorio agrupa 29 variantes de checkpoint que combinan cuatro arquitecturas de modelado temporal (LSTM, Mamba, SlotSSM denso y SlotSSM con compuerta dispersa, SG-SlotSSM) con tres longitudes de contexto visual (VCL de 8, 28 y 64) y dos regimenes de entrenamiento (encoder congelado o fine-tuning). Todas las variantes comparten 4 caracteristicas por paso (NF = 4) y se distribuyen como ficheros `.pt` de PyTorch en un repositorio de 32,8 GB.

Su relevancia es acotada pero clara para quien investiga deteccion de anomalias en video: ofrece una comparativa reproducible de familias de modelos de estado (SSM) frente a recurrentes clasicos bajo el paradigma JEPA de prediccion en espacio latente, con licencia GPL-2.0 y sin dependencia de APIs propietarias. No hay datos publicados de benchmarks, idiomas ni parametros en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida: encoder visual V-JEPA congelado o afinado + modelo temporal (LSTM, Mamba, SlotSSM denso o SG-SlotSSM con compuerta dispersa) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | VCL de 8, 28 o 64 pasos temporales segun variante |
| Tipos de cuantizacion | no disponible (pesos en punto flotante PyTorch) |
| Idiomas soportados | no disponible (modelo de vision, sin componente linguistico) |
| Licencia | GPL-2.0 |
| Formato de pesos | `.pt` (PyTorch), ficheros `checkpoints/model-{epoch}.pt` |

## Arquitectura y entrenamiento

El pipeline sigue el esquema JEPA: un encoder visual V-JEPA, congelado en la mayoria de variantes o sometido a fine-tuning, extrae representaciones latentes de los fotogramas; sobre esa secuencia de caracteristicas actua un modelo temporal que predice el estado latente siguiente y, a partir del error de prediccion, se deriva la puntuacion de anomalia. El repositorio compara cuatro cabezas temporales: LSTM como linea base recurrente, Mamba como SSM selectivo, SlotSSM denso y SG-SlotSSM, una variante con compuerta dispersa parametrizada por `k` (valores 2, 4 y 8 en los checkpoints afinados con VCL 64).

Cada variante se entrena en dos fases: una con el encoder congelado y otra con fine-tuning, con mejores epocas que oscilan entre la 20 y la 150 segun configuracion. El campo NF = 4 indica cuatro caracteristicas por paso temporal. La informacion disponible no detalla el volumen de tokens de entrenamiento, la composicion exacta del dataset (los tags mencionan trafico, DOTA y dashcam), ni si se emplearon tecnicas de alineacion como RLHF o DPO, algo por otra parte poco habitual en este dominio.

## Capacidades

- Deteccion de anomalias en video en linea: clasifica cada instante de una secuencia de dashcam como normal o anomalo.
- Clasificacion de video (`pipeline_tag: video-classification`) sobre caracteristicas latentes, no sobre pixeles directos.
- Modelado temporal de dependencias a corto, medio y largo plazo segun la VCL elegida (8, 28 o 64 pasos).
- Prediccion en espacio latente al estilo JEPA, con puntuacion de anomalia derivada del error de prediccion.
- Comparativa controlada de familias de modelos de secuencia (recurrente, SSM selectivo, SSM con slots y compuerta dispersa).
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni generacion de texto.
- No dispone de capacidades multilingues, de vision general ni de audio: el dominio es exclusivamente trafico vial en dashcam.

## Casos de uso

- Monitorizacion de flotas de transporte: procesar el flujo de dashcams en tiempo real y marcar segmentos con comportamiento anomalo (frenadas bruscas, trayectorias erraticas) usando la variante de VCL 8 para baja latencia.
- Deteccion de incidentes en carretera: con VCL 64 y SG-SlotSSM afinado, capturar patrones anomalos que se desarrollan a lo largo de varios segundos, como incorporaciones peligrosas o cambios de carril sin senalizacion.
- Analisis forense de grabaciones: pasar un video almacenado por el modelo y ordenar los fotogramas por puntuacion de anomalia para revisión humana posterior.
- Investigacion en deteccion de anomalias: usar las 29 variantes como banco de pruebas reproducible para comparar LSTM, Mamba y SlotSSM bajo el mismo encoder V-JEPA y el mismo protocolo.
- Sistemas de alerta en vehiculo conectado: integrar el checkpoint en un pipeline embebido que consuma caracteristicas precalculadas y emita alertas con latencia de pocos pasos temporales.
- Etiquetado asistido de datasets de trafico: preanotar clips con scores de anomalia para reducir el coste de anotacion manual en la construccion de corpus de conduccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precision; el repositorio completo ocupa 32,8 GB, pero cada checkpoint individual es una fraccion de ese total y el encoder V-JEPA puede ejecutarse por separado.
- GPU recomendadas: no especificadas por el autor; por el perfil del proyecto (encoder V-JEPA mas cabeza temporal ligera) es razonable una GPU de 16-24 GB para el pipeline completo, aunque este dato no esta confirmado.
- Cabe en GPU de consumo: probablemente si para las cabezas temporales y el encoder V-JEPA en precision reducida; sin cifras oficiales.
- Opciones de despliegue: el autor solo documenta ejecucion con el repositorio de GitHub mediante `python main.py --config cfgs/vjepa_sparse_slotssm.yaml --phase test --epoch 50`; no hay soporte declarado para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Enfoque | Contexto temporal | Licencia | Disponibilidad |
|---|---|---|---|---|
| VAD-JEPA (este) | JEPA + SSM/recurrente sobre caracteristicas V-JEPA | VCL 8, 28, 64 | GPL-2.0 | Hugging Face y GitHub |
| Modelos clasicos de VAD (autoencoders, MemAE, MNAD) | Reconstruccion sobre pixeles o caracteristicas | variable, tipicamente corto | habitualmente MIT o Apache-2.0 | repositorios academicos |
| Enfoques basados en transformers de video (VideoMAE, TimeSformer) | Atencion espacio-temporal completa | limitado por coste cuadratico | variable | Hugging Face |

No se dispone de datos numericos comparativos publicados para VAD-JEPA, por lo que la comparacion se limita a enfoque, contexto y licencia.

## Limitaciones y advertencias

- No hay resultados de benchmarks ni metricas de validacion publicadas: el rendimiento real es desconocido.
- El modelo esta especializado en trafico vial con dashcam; su comportamiento fuera de ese dominio no esta documentado.
- La licencia GPL-2.0 es copyleft fuerte: integrarlo en productos propietarios exige liberar el codigo derivado, lo que puede ser incompatible con despliegues comerciales cerrados.
- Riesgo de falsos positivos y negativos en escenas con condiciones de iluminacion, climatologia o densidad de trafico distintas a las del entrenamiento.
- Dependencia de un encoder V-JEPA concreto: cambiar el extractor de caracteristicas invalida los pesos.
- Repositorio con 0 descargas y 0 likes: no hay evidencia de uso comunitario ni de validacion independiente.
- La informacion sobre composicion del dataset, sesgos y proceso de entrenamiento es muy escasa; conviene auditar el codigo del repositorio antes de usarlo en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/Anshler/vad-jepa
- Repositorio GitHub del proyecto: https://github.com/Anshler/vad-jepa
