# MIHMahmudEli/davidnet-experiments

## Resumen

DAVID-Net (Decoupled Audio-Visual Forensic Network) es una red neuronal multimodal disenada para la deteccion de deepfakes audiovisuales, es decir, para identificar videos manipulados mediante tecnicas de sintesis facial, clonacion de voz o sincronizacion labial artificial. El modelo lo desarrolla MIHMahmudEli y combina ramas independientes de video y audio con mecanismos de sincronizacion y desacoplamiento de subespacios latentes, lo que permite atribuir la deteccion a cada modalidad por separado.

El repositorio `MIHMahmudEli/davidnet-experiments` no es un checkpoint unico, sino un archivo experimental persistente: contiene los pesos SafeTensors de 160 ejecuciones de entrenamiento multi-semilla (5 semillas: 7, 42, 123, 456 y 2024), configuraciones JSON y telemetria CSV. La campana cubre pretraining contrastivo, baselines in-domain, un estudio de ablacion de 11 variantes, un estudio leave-one-generator-out (LOGO) y barridos auxiliares de escalado.

Es relevante ahora porque documenta de forma reproducible el rendimiento de un sistema forense multimodal con particionado estricto por identidad (0,0 % de solapamiento entre sujetos de train y test) sobre FakeAVCeleb, e incluye evaluacion de generalizacion zero-shot frente a generadores no vistos (Wav2Lip, FSGAN, FaceSwap). El tamano del repositorio, 810,2 GB, refleja el caracter de archivo de checkpoints mas que de modelo distribuible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red multimodal audio-visual con ramas desacopladas, sincronizacion cross-modal, cabezas de localizacion y pretraining contrastivo por cuadrantes (QACP) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (entrada por clip de video; longitud de clip no especificada) |
| Tipos de cuantizacion | no disponible (pesos en SafeTensors sin comprimir) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | SafeTensors (`best_model/model.safetensors` por ejecucion), configuraciones JSON y telemetria CSV |

## Arquitectura y entrenamiento

DAVID-Net se articula en dos fases. La Fase A es un pretraining autosupervisado denominado Quadrant-Aware Contrastive Pretraining (QACP), que genera medios sinteticos proxy a partir de grabaciones pristinas usando self-blended video y sintesis de voz por copia con vocoder. La Fase B es el entrenamiento end-to-end supervisado, con ramas separadas de video y audio, un modulo de sincronizacion cross-modal, cabezas de localizacion y objetivos de desacoplamiento de subespacios. Las ablaciones confirman que cada componente (sincronizacion, desacoplamiento, localizacion, modality dropout, QACP) se aisla de forma independiente.

La campana empirica comprende 160 ejecuciones: 30 de QACP (6 variantes x 5 semillas), 35 de baselines in-domain (7 arquitecturas x 5 semillas), 55 de ablacion (11 variantes x 5 semillas), 15 de LOGO (3 generadores retenidos x 5 semillas) y 25 auxiliares de baseline y escalado. El particionado de FakeAVCeleb es identity-disjoint estricto. No se especifican en la informacion disponible el numero de tokens ni la composicion detallada del dataset, ni si se empleo RLHF o DPO.

## Capacidades

- Deteccion de deepfakes audiovisuales a nivel de clip, con puntuaciones AUC independientes para video, audio y clip completo.
- Atribucion desacoplada por modalidad: permite saber si la manipulacion es visual, auditiva o ambas.
- Localizacion de artefactos mediante cabezas dedicadas (`no_loc` como ablacion de control).
- Robustez a modality dropout: el modelo mantiene rendimiento cuando falta una de las dos modalidades.
- Generalizacion zero-shot a generadores no vistos, medida mediante el protocolo leave-one-generator-out.
- Clasificacion de video (pipeline `video-classification`), no generacion de texto.
- No soporta tool calling, function calling ni razonamiento multi-paso: es un modelo discriminativo forense, no un LLM.
- Capacidades multilingues: no aplica ni disponible.

## Casos de uso

- Moderacion de contenido en plataformas de video: el modelo puntua clips completos con AUC de clip de 0,976 y permite filtrar automaticamente material sintetico antes de publicacion.
- Verificacion periodistica de material audiovisual: la atribucion desacoplada indica si la manipulacion afecta a la cara, a la voz o a la sincronizacion labial, lo que orienta la investigacion forense.
- Peritaje en entornos judiciales: el particionado identity-disjoint y la documentacion multi-semilla con desviaciones estandar permiten citar intervalos de confianza reproducibles.
- Deteccion de fraude en videollamadas (KYC, banca): la rama de audio alcanza AUC 0,999, adecuada para detectar clonacion de voz en tiempo casi real si se despliega con latencia controlada.
- Monitorizacion de campanas de desinformacion: el protocolo LOGO cuantifica la degradacion frente a generadores nuevos (por ejemplo, AUC de video 0,425 con Wav2Lip retenido), lo que informa la frecuencia de reentrenamiento.
- Investigacion academica en forense digital: el archivo de 160 ejecuciones con telemetria CSV y 5 semillas sirve como referencia reproducible para comparar nuevas arquitecturas.
- Auditoria de datasets de entrenamiento: la rama de video detecta material sintetico dentro de corpus audiovisuales antes de usarlos para entrenar otros modelos.

## Benchmarks y rendimiento

Resultados in-domain sobre FakeAVCeleb, media de 5 semillas (desviacion estandar incluida):

| Modelo / configuracion | Video AUC | Audio AUC | Clip AUC |
|---|---|---|---|
| `davidnet` | 0,979 ± 0,003 | 0,999 ± 0,002 | 0,976 ± 0,006 |
| `davidnet-legacy` | 0,985 ± 0,004 | 1,000 ± 0,000 | 0,985 ± 0,002 |
| `davidnet-e2e` | 0,976 ± 0,005 | 1,000 ± 0,000 | 0,978 ± 0,005 |
| `davidnet-compose_quad` | 0,979 ± 0,004 | 1,000 ± 0,000 | 0,978 ± 0,003 |
| `avff` | 0,978 ± 0,003 | 1,000 ± 0,000 | 0,981 ± 0,003 |
| `avoid-df` | 0,922 ± 0,003 | 1,000 ± 0,000 | 0,938 ± 0,004 |
| `cross-attn` | 0,938 ± 0,007 | 0,999 ± 0,001 | 0,939 ± 0,008 |
| `effnet-b4` | 0,996 ± 0,001 | no disponible | 0,926 ± 0,002 |
| `aasist` | no disponible | 1,000 ± 0,000 | 0,748 ± 0,004 |
| `late-fusion` | 0,914 ± 0,020 | 1,000 ± 0,000 | 0,918 ± 0,015 |
| `video-probe` | 0,896 ± 0,008 | no disponible | 0,830 ± 0,007 |
| `audio-probe` | no disponible | 0,999 ± 0,001 | 0,732 ± 0,001 |

Generalizacion LOGO (generador retenido):

| Generador retenido | Video AUC | Audio AUC | Clip AUC |
|---|---|---|---|
| `logo_faceswap` | 0,912 ± 0,006 | 1,000 ± 0,000 | 0,903 ± 0,003 |
| `logo_fsgan` | 0,934 ± 0,004 | 1,000 ± 0,000 | 0,932 ± 0,007 |
| `logo_wav2lip` | 0,425 ± 0,018 | 0,994 ± 0,010 | 0,919 ± 0,014 |

Ablaciones destacadas: `no_qacp` (0,981 ± 0,002 de Video AUC), `no_sync` (0,973 ± 0,005) y `no_disentangle` (0,979 ± 0,002). El caso Wav2Lip muestra una caida severa de la rama visual (0,425) compensada parcialmente por audio y por la fusion a nivel de clip (0,919).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio no publica el numero de parametros ni el tamano de un checkpoint individual; el total de 810,2 GB corresponde al archivo completo de 160 ejecuciones, no a un unico modelo desplegable.
- GPU recomendadas: no disponibles en la informacion proporcionada. Para un modelo audiovisual con backbone tipo EfficientNet-B4 y rama de audio, una GPU con 16-24 GB seria suficiente en principio, pero es una inferencia no confirmada por el autor.
- Encaje en GPU de consumo: no confirmado. El checkpoint individual (`best_model/model.safetensors`) deberia ser sustancialmente menor que el repositorio completo, pero no se especifica su tamano.
- Opciones de despliegue: los pesos estan en SafeTensors y la libreria es PyTorch; el codigo esta en el repositorio GitHub `david-net-av`. No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI, que no aplican a un modelo discriminativo de video.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Modalidad | Video AUC | Audio AUC | Clip AUC | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| DAVID-Net | Audio-visual | 0,979 | 0,999 | 0,976 | MIT | Pesos publicados (archivo experimental) |
| AVFF | Audio-visual | 0,978 | 1,000 | 0,981 | no disponible | Baseline comparado en el mismo estudio |
| AVoiD-DF | Audio-visual | 0,922 | 1,000 | 0,938 | no disponible | Baseline comparado en el mismo estudio |
| AASIST | Solo audio | no aplica | 1,000 | 0,748 | no disponible | Baseline comparado en el mismo estudio |
| EfficientNet-B4 | Solo video | 0,996 | no aplica | 0,926 | no disponible | Baseline comparado en el mismo estudio |

DAVID-Net no supera a AVFF en AUC de clip (0,976 frente a 0,981) ni a EfficientNet-B4 en AUC de video (0,979 frente a 0,996), pero ofrece atribucion desacoplada por modalidad y un protocolo de evaluacion multi-semilla con particionado identity-disjoint documentado.

## Limitaciones y advertencias

- El repositorio es un archivo experimental de 810,2 GB con 160 ejecuciones; no es un paquete listo para produccion ni un unico modelo desplegable.
- La generalizacion a generadores no vistos es fragil en la rama visual: con Wav2Lip retenido, el AUC de video cae a 0,425 ± 0,018, aunque el AUC de clip se mantiene en 0,919 gracias al audio.
- Las ablaciones muestran diferencias pequenas y dentro del ruido en varios casos (`no_qacp` 0,981 frente a `davidnet` 0,979), lo que sugiere que algunos componentes aportan poco en el regimen in-domain.
- No hay informacion sobre sesgos demograficos, etnicos o de genero en el dataset FakeAVCeleb ni sobre su impacto en la deteccion.
- Riesgo de falsos positivos en contenido real con compresion agresiva, reencoding o sincronizacion imperfecta; no se documentan tasas de FPR a umbrales operativos.
- El rendimiento se reporta exclusivamente en AUC; no se publican precision, recall, F1 ni EER, metricas mas utiles para decidir umbrales en produccion.
- Licencia MIT permite uso comercial, pero la ausencia de una model card de uso responsable y de limitaciones documentadas traslada al integrador la evaluacion de riesgos.
- No se especifican requisitos de hardware, latencia ni formato de entrada exacto (resolucion, duracion de clip, frecuencia de muestreo de audio).

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/MIHMahmudEli/davidnet-experiments
- Modelo principal: https://huggingface.co/MIHMahmudEli/david-net-av
- Datasets preprocesados: https://huggingface.co/datasets/MIHMahmudEli/david-net-av
- Codigo fuente: https://github.com/MIHMahmudEli/david-net-av
- Demo interactiva: https://david-net-av.vercel.app/
