# IchikaHoshino/voiceaudit-p3-weights

## Resumen

VoiceAudit P3 es un conjunto de pesos y artefactos de evaluacion (out-of-fold, OOF) para la deteccion de deepfakes de voz y anti-spoofing, desarrollado por el usuario IchikaHoshino en el contexto del repositorio VoiceAudit de HoangLeKimLam. No se trata de un modelo generativo al uso, sino del paquete de pesos entrenados de una "lane" (carril) concreta del sistema VoiceAudit, la etiquetada como P3, que corresponde a la clase `02`: cancelacion de ruido profesional o agresiva y cambio de voz mediante procesado DSP o IA, tanto a nivel de fichero completo como local. El repositorio almacena los 45 ficheros binarios que el repositorio git original ignora por su politica de exclusion de pesos.

El paquete incluye la version principal `p3_v5` (combinacion V5 + GM2, conforme a la "regla 01/12") y los pesos compartidos de las versiones `p3_v2`, `p3_v3` y `p3_v4`, necesarios para que el script de puntuacion `p3_v5/score.py` funcione correctamente. Se distribuye como 45 ficheros sueltos organizados en la estructura `experts/P3/...` mas un archivo comprimido `voiceaudit_p3_weights.tar.gz` de 295,29 MiB, con un total de 415,70 MiB sin comprimir.

El modelo se apoya en dos backbones publicos de Hugging Face: `Gustking/wav2vec2-large-xlsr-deepfake-audio-classification` y `microsoft/wavlm-base-plus`, sobre los que se anaden cabezas de clasificacion, adaptadores LoRA y modelos de apilado (LightGBM, capas lineales y especrogramas 2D). La relevancia actual reside en que aborda una tarea de seguridad (deteccion de voz sintetica o manipulada) con metricas OOF publicadas y un enfasis explicito en reducir falsos positivos sobre voces reales con cambios de dispositivo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Ensemble de backbones wav2vec2-XLSR y WavLM con cabezas de clasificacion, adaptadores LoRA, especrogramas 2D y apilado LightGBM |
| Parametros totales | no disponible (el repositorio solo publica pesos, no recuento de parametros) |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no disponible (modelo de audio, no de texto) |
| Tipos de cuantizacion | no disponible; los pesos se distribuyen en `float16`/`float32` y el sistema reporta inferencia en CPU con cuantizacion dinamica `int8` |
| Idiomas soportados | vietnamita (`vi`) e ingles (`en`) |
| Licencia | other (licencia personalizada, sin texto publicado en la informacion disponible) |
| Formato de pesos | `.pt` (PyTorch), `.npz`, `.pkl`, `.txt` (LightGBM) y `.tar.gz` |

## Arquitectura y entrenamiento

El sistema P3 no es un unico transformer, sino un ensemble por capas. La base la forman dos backbones preentrenados de reconocimiento de voz: wav2vec2-large-XLSR, afinado para clasificacion de audio deepfake, y WavLM-base-plus. Sobre estas representaciones se montan varias cabezas: un adaptador LoRA (`xlsr_lora_lora_v5.pt`), un modelo de especrograma 2D (`spec2d_frame_s2df_v5.pt` y `spec2d_r34.pt`), una MLP sobre WavLM (`wavlm_mlp_wonly.pt`), regresiones lineales (`wavlm_lr_*.npz`, `toppush_lin_tpl5.npz`) y modelos de apilado LightGBM (`lgb_stack_stk_v5_*.txt`, `lgb_st2_v5_*.txt`). Tambien se incluyen componentes secuenciales (`seq.pt`, `seq_norm.npz`) y cabezas auxiliares (`headsB_v3.npz`, `xlsr_map.npz`).

El entrenamiento se valida mediante validacion cruzada de 5 folds, con matrices OOF publicadas (`oof_p3v5.pkl` con 13.407 identificadores y `heads_p3v5.pkl` con 24.717). La informacion no detalla el numero de tokens ni la composicion exacta del dataset de audio; solo se indica que el paquete no contiene audio original ni datos de entrenamiento, unicamente pesos y puntuaciones. Los umbrales de operacion declarados son `--f03 0.005`, `--freg 0.005` y `--fh 0.0025`, y se menciona una regla interna "01/12" para la construccion del paquete `p3_v5`. No se documenta el uso de RLHF ni DPO, algo esperable en un clasificador de audio.

## Capacidades

- Deteccion de audio deepfake y anti-spoofing de voz, con etiqueta especifica para cancelacion de ruido profesional o agresiva y cambio de voz por DSP o IA.
- Clasificacion tanto a nivel de fichero completo como de segmentos locales dentro del audio.
- Discriminacion entre voz real y voz manipulada en vietnamita e ingles.
- Control de falsos positivos ante cambios de dispositivo en la voz de fondo, con tasas declaradas del 0,0 % al 2-3 % segun el punto de operacion.
- Integracion con dos backbones publicos de Hugging Face, lo que permite reutilizar infraestructura de `transformers`.
- Puntuacion por lotes mediante el script `experts/P3/p3_v5/score.py` y utilidades de producto (`v6.product.ghep_thu`).
- No se documenta soporte de tool calling, agentes, vision, audio generativo ni modo de razonamiento extendido.

## Casos de uso

- Moderacion de contenido en plataformas de audio: el modelo puede marcar ficheros sospechosos de contener voz clonada o procesada con cancelacion de ruido agresiva antes de su publicacion, usando la puntuacion OOF como referencia de calibracion.
- Verificacion de identidad en soporte telefonico: permite comprobar si una locucion entrante ha sido manipulada con sintesis o DSP, reduciendo el riesgo de suplantacion en procesos de atencion al cliente.
- Analisis forense de grabaciones: los segmentos locales permiten senalar que tramos concretos de una grabacion han sido alterados, lo que ayuda al peritaje a acotar la manipulacion.
- Monitorizacion de campanas de desinformacion: integrado en un pipeline de ingesta, puede priorizar audios de origen dudoso para revision humana en redacciones y equipos de fact-checking.
- Filtrado previo en conjuntos de datos de voz: antes de entrenar otros modelos de habla, el sistema puede descartar muestras con ruido profesional o cambio de voz que degradarian el corpus.
- Despliegue en produccion con CPU: con un RTF de 0,0309 en CPU con cuantizacion dinamica `int8`, es viable procesar audio en servidores sin GPU dedicada, por ejemplo en tareas de auditoria por lotes.
- Evaluacion comparativa de detectores: las matrices OOF y las cabezas publicadas permiten reproducir el benchmark interno y comparar nuevos detectores contra esta linea base.

## Benchmarks y rendimiento

Resultados OOF de 5 folds oficiales para `p3_v5` (regla 01/12, con `--f03 0.005 --freg 0.005 --fh 0.0025`):

| Metrica | `v6naten` | `v6natvi` |
|---|---:|---:|
| Req 1 | 0,732 | 0,581 |
| Req 2 | 0,715 | 0,529 |
| Req 3 | 0,991 | 0,979 |
| Req 4 | 0,030 | 0,058 |
| Req 5 | 0,981 | 0,955 |
| Req 10_02 | 0,817 | 0,630 |
| Req 11_02 | 0,883 | 0,850 |
| Celdas `!` | 0 | 0 |

Prueba de falsos positivos ante cambio de voz de fondo (`p3nen_tn`):

| Punto de operacion | Cambio de dispositivo | Control con 2 bordes y WebRTC |
|---|---:|---:|
| Punto B | 0,0 % | 91-99 % |
| Punto C | 2-3 % | 98-100 % |

Rendimiento de inferencia: 300 s de audio en caliente, solo P3, CPU con `int8` dinamico en 9,27 s, lo que da un RTF de 0,0309, por debajo del limite de 0,06 declarado.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el paquete de pesos ocupa 415,70 MiB sin comprimir y 295,29 MiB comprimido, por lo que el modelo completo cabe holgadamente en GPUs de consumo.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM deberia bastar para cargar los backbones wav2vec2-large y WavLM-base junto con las cabezas; no se publican pruebas en A100, H100 ni RTX 4090.
- GPU de consumo: si, cabe en tarjetas tipo RTX 3060, RTX 4060 o superiores; tambien se ha validado ejecucion en CPU.
- Opciones de despliegue: scripts propios del repositorio VoiceAudit (`experts/P3/p3_v5/score.py`), `transformers` para los backbones y `huggingface_hub` para la descarga; no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: RTF de 0,0309 en CPU con `int8` dinamico para 300 s de audio en caliente (9,27 s de proceso); no se publican cifras en GPU.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| VoiceAudit P3 (`p3_v5`) | Ensemble de clasificacion de audio | no disponible | vi, en | other | Pesos en Hugging Face (repo de 0,7 GB) |
| `Gustking/wav2vec2-large-xlsr-deepfake-audio-classification` | wav2vec2 afinado para deepfake | no disponible en la informacion | no disponible | no disponible | Publico en Hugging Face |
| `microsoft/wavlm-base-plus` | WavLM base | no disponible en la informacion | no disponible | no disponible | Publico en Hugging Face |

No se dispone de datos de benchmarks de los modelos comparables en la informacion proporcionada, por lo que no es posible establecer una comparacion cuantitativa de rendimiento.

## Limitaciones y advertencias

- El repositorio no contiene audio, datos de entrenamiento ni herramientas del conjunto cerrado; solo pesos y matrices OOF, por lo que no es posible reentrenar desde cero con este paquete.
- La licencia es "other" y no se publica su texto; antes de un uso comercial es imprescindible contactar con el autor para conocer las condiciones exactas.
- Solo se declaran los idiomas vietnamita e ingles; el rendimiento en castellano u otras lenguas no esta documentado y probablemente sea inferior.
- Las metricas publicadas son internas (OOF de 5 folds) y no se han contrastado con benchmarks externos independientes, lo que limita la comparabilidad.
- El sistema depende de dos backbones externos que deben descargarse aparte; en entornos con `HF_HUB_OFFLINE=1` es necesario precargarlos o la inferencia fallara.
- Existe riesgo de falsos positivos en voces reales sometidas a cancelacion de ruido o cambios de dispositivo; el propio autor reporta hasta un 2-3 % en el punto de operacion C.
- No se documentan sesgos por genero, edad o acento, ni el comportamiento ante codecs telefonicos o audio de baja calidad distintos de los evaluados.
- Al ser un clasificador, no genera texto ni razona; no debe emplearse como sustituto de un sistema generativo ni de una revision humana en decisiones de alto impacto.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/IchikaHoshino/voiceaudit-p3-weights
- Repositorio VoiceAudit en GitHub: https://github.com/HoangLeKimLam/VoiceAudit
- Pull request de la lane P3: https://github.com/HoangLeKimLam/VoiceAudit/pull/3
- Backbone wav2vec2-XLSR para deepfake: https://huggingface.co/Gustking/wav2vec2-large-xlsr-deepfake-audio-classification
- Backbone WavLM-base-plus: https://huggingface.co/microsoft/wavlm-base-plus
