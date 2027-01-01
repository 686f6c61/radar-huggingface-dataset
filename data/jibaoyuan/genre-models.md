# jibaoyuan/GenRe-Models

## Resumen

GenRe-Models es un paquete de 46 checkpoints preentrenados de evaluadores de calidad de agarre (grasp quality scorers) en 6 grados de libertad (6-DoF), distribuidos por el autor jibaoyuan en Hugging Face. No es un modelo generativo de lenguaje, sino una coleccion de redes neuronales de vision 3D orientadas a robotica: dada una nube de puntos y una propuesta de agarre, predicen su calidad para permitir el reranking de candidatos. Se organizan en dos protocolos: 36 checkpoints `generalist` (18 arquitecturas distintas evaluadas con camaras RealSense y Kinect) y 10 checkpoints `zeroshot` (5 evaluadores en ambas camaras).

El repo ocupa 0,7 GB y cada checkpoint individual es muy ligero (desde 478 KiB hasta 154 MiB), lo que permite integrarlos en pipelines de manipulacion robotica en tiempo real. La relevancia actual radica en que agrupa en un unico lugar implementaciones entrenadas sobre GraspNet-1Billion con un protocolo comun, facilitando la comparacion entre evaluadores como GE-HGN, GPD, PointNetGPD, GraspGen, SE(3)-DiF o L2G. El modelo esta asociado al paper arXiv:2612.38039 y a una demo de robot en video.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Redes neuronales de vision 3D para scoring de agarres (incluye GE-HGN, PointNetGPD, SE(3)-DiF, entre otras; 18 variantes) |
| Parametros totales | No disponible (tamanos de checkpoint entre 478 KiB y 154,44 MiB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de vision 3D, no de lenguaje) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (metadatos; el modelo no procesa lenguaje) |
| Licencia | MITNC-1.0 (LicenseRef-MITNC-1.0; licencia "other" con nombre personalizado) |
| Formato de pesos | Checkpoints PyTorch (`.pt`) |

## Arquitectura y entrenamiento

El paquete reune 18 arquitecturas de scoring de agarre entrenadas durante 80 epocas sobre el dataset GraspNet-1Billion, con dos variantes de camara (RealSense y Kinect) por arquitectura en el protocolo generalist. Cada checkpoint almacena entre 30 y 341 claves de estado (`state keys`), lo que refleja la diversidad de disenos: desde modelos ligeros como GTG2 (80 claves, 478 KiB) hasta GraspGen (341 claves, 154 MiB). La arquitectura GE-HGN aparece explicitamente en las etiquetas del repo; el resto de variantes se identifican por nombre (edge_grasp, generalizing_grasp, giga, gpd, gpnet, grare, graspgen, gtg2, l2g, mscq_opnet, neugraspnet, pointnetgpd, regnet, se3_dif).

No se detalla en la informacion disponible la composicion exacta del dataset de entrenamiento, el numero de tokens o muestras, ni si se emplearon tecnicas de RLHF o DPO (no aplicables a un modelo de vision). Se menciona una excepcion relevante: el checkpoint `pointnetgpd_kinect_generalist.pt` utiliza pesos recalibrados con BatchNorm (`final_bn_recal.pt`), mientras que los otros 45 provienen de `final.pt`. El protocolo `zeroshot` cubre 5 evaluadores por camara, orientados a evaluacion sin ajuste previo.

## Capacidades

- Evaluacion de calidad de agarres 6-DoF sobre nubes de puntos RGB-D.
- Reranking de propuestas de agarre generadas por otros metodos (grasp reranking).
- Inferencia con camaras RealSense y Kinect (checkpoints especificos por sensor).
- Protocolo generalist (18 evaluadores) y protocolo zeroshot (5 evaluadores).
- Integracion en pipelines de robotica mediante la CLI `genre` (`fetch`, `--dry-run`).
- Carga directa en PyTorch mediante `state_dict`.
- No soporta generacion de texto, tool calling, agentes ni capacidades multilingues.

## Casos de uso

- Reranking de agarres en manipulacion robotica: dado un conjunto de candidatos generados por un sampler, los scorers de GenRe puntuan cada agarre y se seleccionan los mejores, mejorando la tasa de exito en recogida de objetos.
- Seleccion de dedo/pose en pinzas paralelas: usar `pointnetgpd` o `gpd` para evaluar agarres sobre objetos vistos por RealSense en tareas de pick-and-place.
- Benchmarking reproducible de evaluadores de agarre: los 46 checkpoints permiten comparar 18 arquitecturas bajo el mismo protocolo sobre GraspNet-1Billion sin reentrenar.
- Despliegue embebido en robot movil: checkpoints de menos de 20 MiB (salvo GraspGen) caben en GPU consumer o incluso CPU, aptos para robots con computo limitado.
- Transferencia entre sensores: disponer de pares RealSense/Kinect permite adaptar un pipeline a la camara disponible sin cambiar la arquitectura.
- Investigacion en zero-shot grasping: los 10 checkpoints zeroshot sirven para evaluar generalizacion a objetos no vistos sin fine-tuning.
- Prototipado rapido con CLI: `genre fetch --models gehgn --camera both` descarga pesos en segundos para pruebas locales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; por tamano de checkpoint, la mayoria (< 20 MiB) requieren muy poca memoria (inferior a 1 GB en FP32 incluyendo activaciones), y GraspGen (154 MiB) podria necesitar 1-2 GB.
- GPU recomendadas: no especificadas. Por tamano, cualquier GPU consumer reciente (RTX 3060 o superior) es suficiente; A100/H100 no son necesarias.
- Cabe en GPU consumer: si, practicamente todos los checkpoints.
- Opciones de despliegue: PyTorch nativo y la CLI `genre`. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GenRe-Models (este) | No disponible (checkpoints 478 KiB-154 MiB) | No aplica | No disponible | MITNC-1.0 | Hugging Face |
| GE-HGN | No disponible | No aplica | No disponible | No disponible | Incluido en GenRe |
| GraspGen | No disponible | No aplica | No disponible | No disponible | Incluido en GenRe |
| PointNetGPD | No disponible | No aplica | No disponible | No disponible | Incluido en GenRe |

No se dispone de datos comparativos publicados de rendimiento frente a alternativas externas en la informacion proporcionada.

## Limitaciones y advertencias

- Licencia MITNC-1.0 personalizada: revisar el archivo `LICENSE` antes de uso comercial; no es una licencia estandar conocida.
- Sesgos: dependencia de la distribucion de GraspNet-1Billion; el rendimiento puede degradarse en objetos o sensores fuera de dominio.
- Riesgo de alucinacion: no aplica en sentido linguistico, pero los scorers pueden sobrestimar agarres inviables fisicamente.
- Limitaciones de idioma: el modelo no procesa lenguaje; el campo `language: en` es solo metadato.
- Caveat de produccion: `pointnetgpd_kinect_generalist.pt` usa pesos recalibrados con BatchNorm distintos del resto; verificar consistencia en pipelines mixtos.
- No se documentan requisitos minimos de hardware ni latencias medidas.
- El repo tiene 0 descargas y 0 likes en el momento de la consulta (2027-01-01), por lo que la validacion comunitaria es nula.

## Enlaces

- Hugging Face: https://huggingface.co/jibaoyuan/GenRe-Models
- Paper (arXiv): https://arxiv.org/abs/2612.38039
- Video de la charla (YouTube, 11:49): https://youtu.be/QcWJ5ZNSZ2c
- Demo de robot (MP4, 3:19): https://huggingface.co/jibaoyuan/GenRe-Models/resolve/main/media/GenRe-Demo.mp4
- Licencia: https://huggingface.co/jibaoyuan/GenRe-Models/blob/main/LICENSE
