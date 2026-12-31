# Jetzu77/CellGen

## Resumen

CellGen es una familia de generadores de imagenes de celulas sanguineas basados en Flow Matching Diffusion Transformers, publicada por el usuario Jetzu77 en Hugging Face y con el codigo en el repositorio SC-Group5/CellGen. No es un modelo de lenguaje: es un modelo generativo de dominio biologico que trabaja sobre latentes congelados de FLUX.1 d16 (16 canales, factor de compresion f = 8, de 256x256 a 32x32) y produce imagenes de microscopia y hematologia sinteticas, con capacidades de tincion virtual, fusion de sensores e inpainting.

La familia abarca varios checkpoints: desde SiT-B/2 de 131,5M y 169,5M de parametros en las primeras fases hasta SiT-L/2 de 578,8M-579,9M y, en la fase mas reciente, CellGenUniverse v9-Bio con 1.044,4M de parametros en una arquitectura Dense2MoE. El checkpoint mas reciente es un EMA en formato safetensors float32, sin estado del optimizador, y el repositorio ocupa 33,0 GB en total.

Su relevancia actual radica en que la generacion sintetica de imagenes hematologicas y de tincion virtual permite aumentar datasets escasos, calibrar variaciones entre instrumentos y escaneres, y simular modalidades que no se han adquirido fisicamente. Todo se distribuye bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Flow Matching Diffusion Transformer (Lightning-SiT) con 2D RoPE, QK-Norm, RMSNorm, SwiGLU y REPA; variante Dense2MoE en CellGenUniverse v9-Bio |
| Parametros totales | 1.044,4M (CellGenUniverse v9-Bio, N018/N022); 578,8M-579,9M (SiT-L/2); 465,9M (Joint SiT-L/2); 169,5M y 131,5M (SiT-B/2) |
| Parametros activos | no disponible |
| Longitud de contexto | no aplica (modelo de difusion sobre latentes de 32x32, no modelo de lenguaje) |
| Tipos de cuantizacion | no disponible (checkpoints publicados en float32) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (float32, solo pesos EMA, sin estado del optimizador) |

## Arquitectura y entrenamiento

CellGen emplea una arquitectura de Flow Matching Diffusion Transformer denominada Lightning-SiT, con codificacion posicional 2D RoPE, QK-Norm, RMSNorm, activaciones SwiGLU y regularizacion representacional REPA. Los modelos trabajan sobre latentes congelados de FLUX.1 d16 de 16 canales con f = 8 (resolucion 256x256 mapeada a 32x32). Las versiones v8.x incorporan dos adaptadores SuperBloom-L con diseno anti-fuga (anti-leakage) para condicionamiento por metadatos e instrumento. La version insignia de la fase 7, CellGenUniverse v9-Bio, escala a 1.044,4M de parametros con una topologia Dense2MoE y cubre cinco dominios: hematologia, histologia, perturbaciones (RxRx3), proteomica y espacial/SIM.

El entrenamiento es from scratch sobre corpus propios que han crecido por fases: Corpus v2 (282k muestras), Corpus v3 (431k), Corpus v4 (588k) y Corpus v5b+v6 para la fase 7. El numero de pasos de entrenamiento oscila entre 8.000 y 60.000 segun checkpoint. La model card no documenta el numero total de tokens ni el uso de RLHF o DPO, algo esperable en un modelo generativo de imagenes y no de lenguaje. Las innovaciones destacadas son la tincion virtual (staining) entre modalidades, la fusion de sensores multi-vista, el outpainting con zoom-out, la calibracion de tincion APG y la estimacion de incertidumbre en inpainting.

## Capacidades

- Generacion de imagenes de celulas sanguineas y microscopia en multiples modalidades, con variantes especificas para Giemsa y un modelo omni de 16 modalidades.
- Tincion virtual: transformacion entre canales y modalidades (por ejemplo, de 3 a Giemsa o de campo brillante a fluorescencia), con tareas evaluadas tipo 7-task virtual staining.
- Generacion de-novo conjunta de pares de modalidades (BF+Fluor).
- Condicionamiento por metadatos: modalidad, instrumento, escaner y clase celular, con tasas de acierto de condicionamiento superiores al 99% en v7.
- Fusion de sensores y vistas variables (V en {1, 2, 3, 5}) en CellGenOmni.
- Inpainting con estimacion de incertidumbre (K = 4 muestras, correlacion r = 0,55 en v7).
- Outpainting con zoom-out y calibracion de tincion APG (fases 6).
- Cobertura multi-dominio en v9-Bio: hematologia, histologia (H&E), perturbaciones (RxRx3), proteomica y espacial/SIM.
- No dispone de capacidades de lenguaje natural, tool calling, agentes ni razonamiento textual: no es un modelo de lenguaje.

## Casos de uso

- Aumento de datasets hematologicos escasos: generar imagenes sinteticas de frotis Giemsa condicionadas por clase celular y escaner para equilibrar clases poco representadas en entrenamiento de clasificadores, aprovechando los adaptadores de metadatos anti-fuga que evitan que el modelo copie muestras del conjunto de entrenamiento.
- Tincion virtual en laboratorio: obtener una imagen equivalente a Giemsa a partir de campo brillante o fluorescencia sin realizar la tincion fisica, con resultados medidos de 28,65 dB PSNR en la conversion 3 a Giemsa de v7.
- Armonizacion entre instrumentos y escaneres: simular la respuesta de distintos escaneres (S-BIAD452, Cleanet IFC y otros hasta 8 instrumentos en Corpus v3) para calibrar pipelines de analisis o entrenar modelos robustos a dominio.
- Simulacion de modalidades no adquiridas: generar fluorescencia o canales adicionales a partir de las modalidades disponibles, util cuando el coste o la disponibilidad del marcaje impiden la adquisicion completa.
- Generacion de datos para pipelines de analisis de imagen: crear pares imagen-mascara o pares multi-canal etiquetados para validar algoritmos de segmentacion y conteo celular antes de disponer de datos reales anotados.
- Exploracion de perturbaciones y proteomica: en v9-Bio, generar imagenes de los dominios de histologia, perturbaciones (RxRx3), proteomica y espacial/SIM para previsualizar efectos o aumentar coberturas experimentales.
- Inpainting y reconstruccion con medida de incertidumbre: completar regiones ocultas o danadas de una imagen de microscopia y obtener una estimacion de confianza por pixel (K = 4 muestras) para decidir si el resultado es fiable.

## Benchmarks y rendimiento

Los resultados publicados en la model card son metricas de generacion de imagenes (FDBD, FID, KID, PSNR, SSIM, CAS, correlacion de marcadores), no benchmarks de lenguaje. Se resumen los principales:

| Checkpoint | Backbone | Parametros | Pasos | Metrica destacada |
|---|---|---:|---:|---|
| cellgen_universe_v9_bio_v2 (N022) | CellGenUniverse MoE | 1.044,4M | 25.000 | Giemsa-1024 FDBD 493,5 (+52,2), KID 29,2; Histo FP2D 50,1; Pert 20,1; Prot 19,4; Spatial KID 6,9 |
| cellgen_universe_v9_bio (N018) | CellGenUniverse MoE | 1.044,4M | 25.000 | Giemsa-1024 FDBD 498,9 (+57,6), KID 35,2; Histo 50,0; Pert 27,0; Prot 24,8; Spatial KID 6,0 |
| cellgen_omni_v8_3b (N020b) | CellGenOmni SiT-L/2 | 579,9M | 8.000 | Giemsa-2048 FDBD 388,3 (+157,7), KID 97,1, F1 0,542; Mode B 68,5%; F1+AE 65,0%; F2 66,8% |
| cellgen_giemsa_v8_3 (N021) | Giemsa SiT-L/2 | 579,9M | 22.500 | Giemsa-2048 FDBD 339,1 (+108,4), KID 58,9, F1 0,550; Mode B 69,5%; F1+AE 67,3%; F2 64,1% |
| cellgen_omni_v8_3 (N020) | CellGenOmni SiT-L/2 | 579,9M | 22.500 | Giemsa-2048 FDBD 362,5 (+131,8), KID 75,6, F1 0,583; Mode B 58,7%; F1+AE 66,8%; F2 62,6% |
| cellgen_omni_v8_2 (N017c) | CellGenOmni SiT-L/2 | 579,9M | 15.000 | 16-mod meta FDBD 224,1, FID 22,59, 12-mk r 0,542; 3→2 Fluor FDBD 29,1; 2→1 CP Org. 147,0 / 25,5 dB |
| cellgen_omni_v7 (N015) | CellGenOmni SiT-L/2 | 578,8M | 25.000 | 16-mod meta FID 20,05, CAS 92,7%, mod 99,9%, scanner 99,9%; V=2 test FDBD 133,0 (PSNR 22,01 dB); 3→Giemsa 28,65 dB; r inpainting 0,55 |
| upgraded_multimodal_v6a (N013) | SiT-L/2 | 578,8M | 35.000 | 16-mod meta FDBD 197,7, FID 20,58, CAS 91,6%, modality 99,8%, 12-mk r 0,535 |
| joint_multichannel_v6b (N014) | Joint SiT-L/2 | 465,9M | 25.000 | 7-task virtual staining media r 0,835, PSNR 21,85 dB, SSIM 0,599, FDBD 160,2 (3,95x menor que v5b) |
| upgraded_multimodal_v5a (N011) | SiT-L/2 | 578,8M | 35.000 | 16-mod meta FDBD 217,7, FID 22,18, CAS 90,6%, modality 97,9%, 12-mk r 0,479 |
| joint_multichannel_v5b (N012) | Joint SiT-B/2 | 131,5M | 30.000 | 7-task virtual staining media r 0,748, PSNR 18,89 dB, SSIM 0,465 |
| upgraded_sitL_v4 (N008) | SiT-L/2 | 578,7M | 60.000 | Giemsa-6 FDBD 387,4/188,0 (meta/cls), FID 23,83, CAS 86,6%, scanner 99,85%, 11-mk r 0,531 |
| upgraded_markers_v3 (N007) | SiT-B/2 | 169,5M | 40.000 | Giemsa-6 FDBD 464,2/288,0, FID 29,22, CAS 75,0%, scanner 99,27%, 11-mk r 0,484 |
| upgraded_dual_v2 (N005) | SiT-B/2 | 169,5M | 20.000 | Giemsa-6 FDBD 507,6/360,2, FID 30,24, CAS 85,3%, scanner 99,71% |

Advertencia del autor: FDBD (1024-d) y FID (2048-d) tienen sesgo de muestras finitas cuando n < d, por lo que las comparaciones de FDBD Giemsa-6 entre corpus no son directamente comparables (suelo de 303 en Corpus v4 con n = 1.400 frente a 638 en v5a-v7 con n = 573; exceso sobre el suelo de +59 en v7 frente a +85 en v4).

## Requisitos de hardware

- VRAM para inferencia: no disponible de forma explicita en la model card. Como referencia por tamano en float32, los checkpoints de 131,5M-169,5M requieren del orden de 1 GB de pesos; los de 465,9M-579,9M del orden de 2-2,5 GB; el de 1.044,4M del orden de 4-4,5 GB. A ello hay que sumar la memoria del VAE de FLUX.1 d16 congelado y las activaciones de inferencia, no cuantificadas en la documentacion.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Compatibilidad con GPU de consumo: no disponible de forma explicita. Por volumen de pesos, todos los checkpoints caben en GPUs de consumo con 8 GB o mas, aunque la memoria real dependera del decodificador de FLUX.1 d16 y del tamaño de lote.
- Opciones de despliegue: los pesos son safetensors de PyTorch y el codigo de inferencia esta en el repositorio SC-Group5/CellGen; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (herramientas de servicios de lenguaje, no aplicables a este tipo de modelo).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CellGen (v9-Bio) | 1.044,4M | no aplica | Giemsa-1024 FDBD 493,5; KID 29,2; Spatial KID 6,9 | Apache 2.0 | Hugging Face Jetzu77/CellGen y GitHub SC-Group5/CellGen |
| CellGen Omni v8.3b | 579,9M | no aplica | Giemsa-2048 FDBD 388,3; KID 97,1; F1 0,542 | Apache 2.0 | Mismo repositorio |
| CellGen Giemsa v8.3 | 579,9M | no aplica | Giemsa-2048 FDBD 339,1; KID 58,9; F1 0,550 | Apache 2.0 | Mismo repositorio |
| Alternativas externas de generacion de imagenes celulares | no disponible | no disponible | no disponible | no disponible | no disponible |

La informacion proporcionada no incluye modelos externos comparables (tampoco modelos de lenguaje, ya que CellGen no pertenece a esa categoria), por lo que la comparativa se limita a las variantes de la propia familia CellGen.

## Limitaciones y advertencias

- Es un modelo generativo de imagenes de dominio biologico, no un modelo de lenguaje: no sirve para tareas de texto, razonamiento, codigo ni atencion al cliente.
- Los benchmarks publicados son metricas de imagenes (FDBD, FID, KID, PSNR, SSIM) y no incluyen evaluaciones de utilidad clinica ni validacion por patologos.
- FDBD y FID presentan sesgo de muestras finitas cuando n < d; el propio autor advierte que las comparaciones de FDBD Giemsa-6 entre corpus (v4 frente a v5a-v7) no son directamente comparables.
- Los checkpoints son solo pesos EMA sin estado del optimizador: no se puede reanudar el entrenamiento desde ellos sin preparar de nuevo el estado.
- Dependencia de los latentes congelados de FLUX.1 d16 (16 canales, f = 8): la calidad y los sesgos del VAE subyacente condicionan las imagenes generadas.
- No se documentan el numero de tokens de entrenamiento, la composicion completa de los corpus, ni evaluaciones de sesgo o de fidelidad biologica de las imagenes sinteticas.
- Licencia Apache 2.0: permite uso comercial con atribucion y sin garantia; conviene revisar las obligaciones de la licencia antes de integrarlo en productos.
- Uso en produccion sanitaria: las imagenes generadas son sinteticas y no deben emplearse como sustituto de diagnostico real; cualquier aplicacion clinica requiere validacion independiente y supervision profesional.
- El repositorio ocupa 33,0 GB, por lo que el despliegue completo exige espacio de almacenamiento considerable.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta: no existe aun validacion por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/Jetzu77/CellGen
- Codigo: https://github.com/SC-Group5/CellGen
