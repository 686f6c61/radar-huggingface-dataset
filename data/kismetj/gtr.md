# kismetJ/GTR

## Resumen

GTR+ (Generative Retrieval for Unsupervised Text-Based Person Search) es un framework de recuperacion persona-texto presentado por sus autores en IEEE Transactions on Pattern Analysis and Machine Intelligence (TPAMI) en 2026, con implementacion oficial en PyTorch publicada en el repositorio de Hugging Face kismetJ/GTR. Aborda la busqueda de personas basada en texto (TBPS) en regimen no supervisado, eliminando la dependencia de descripciones humanas anotadas, que son costosas de obtener.

El enfoque es de tipo generacion y luego recuperacion: genera descripciones pseudo-anotadas diversas y entrena modelos de recuperacion imagen-texto robustos frente a la supervision ruidosa. Combina tres componentes: generacion de descripciones en tres niveles, aprendizaje de recuperacion con pesos de confianza adaptativos y el dataset LargeFine-Person para preentrenamiento.

El repositorio incluye 16 checkpoints (nueve basados en BLIP y seis en IRRA) y el dataset LargeFine-Person (18,12 GB, con 1.203.797 imagenes JPEG y cerca de 3,6 millones de registros de anotacion en tres ficheros JSON). El checkpoint principal reportado para CUHK-PEDES alcanza un R@1 de 64,65 tras fine-tuning sobre BLIP.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Framework de recuperacion generativa; checkpoints basados en BLIP e IRRA (backbones vision-lenguaje) |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponibles (las descripciones son en ingles segun los datasets de referencia) |
| Licencia | No disponible |
| Formato de pesos | PyTorch (.pth); dataset en JSON y ZIP de imagenes |

## Arquitectura y entrenamiento

GTR+ es un framework de generacion y recuperacion para busqueda de personas basada en texto sin supervison. En lugar de depender de captions humanas, genera descripciones pseudo-anotadas en tres niveles (ficheros LargeFine_Person_qa.json, LargeFine_Person_com.json y LargeFine_Person_sty.json con 1.190.553, 1.199.874 y 1.198.990 registros respectivamente), lo que produce supervision fina y estilisticamente diversa. Posteriormente entrena modelos de recuperacion imagen-texto con pesos de confianza adaptativos para mitigar el ruido de las pseudo-etiquetas.

Los checkpoints liberados emplean como backbones BLIP y IRRA. No se detalla en la informacion disponible el numero de tokens de entrenamiento ni el uso de RLHF/DPO. El dataset LargeFine-Person contiene 1.203.797 imagenes y 1.199.999 imagenes referenciadas por las anotaciones; los ficheros se corresponden por el campo `file_path`.

## Capacidades

- Recuperacion imagen-texto orientada a busqueda de personas (text-based person search).
- Re-identificacion de personas (person re-identification).
- Generacion de descripciones pseudo-anotadas en tres variantes: QA, comentario y estilo.
- Aprendizaje de recuperacion robusto frente a ruido en la supervision.
- Soporte de evaluacion estandar con metricas R@1, R@5, R@10 y mAP.
- No se documentan capacidades de tool calling, agentes, vision general, audio ni modo de razonamiento explicito.

## Casos de uso

- Busqueda de personas en archivos de videovigilancia mediante descripcion textual: por ejemplo, localizar individuos descritos como "camisa roja y mochila negra" aplicando recuperacion imagen-texto con los checkpoints BLIP/IRRA sobre indices de camaras.
- Sistemas de seguridad y control de acceso: integrar el modelo en pipelines de re-identificacion entre camaras para cruzar apariciones de la misma persona con descripciones generadas o anotadas.
- Preentrenamiento de modelos TBPS sin anotaciones humanas: usar LargeFine-Person y el flujo de generacion de pseudo-descripciones para entrenar modelos propios sin coste de etiquetado.
- Investigacion academica en recuperacion multimodal: reproducir resultados en CUHK-PEDES, ICFG-PEDES y RSTPReid con los checkpoints oficiales y checksums SHA-256.
- Analisis forense y revision de material audiovisual: recuperar fotogramas de personas a partir de descripciones textuales en volumenes grandes de imagenes.
- Evaluacion comparativa de metodos de recuperacion: emplear el framework como referencia para medir mejoras frente a metodos como GAAP o MUMA sobre BLIP.

## Benchmarks y rendimiento

Resultados en CUHK-PEDES (busqueda de personas no supervisada, baseline BLIP):

| Metodo | Baseline | Fine-tuning | R@1 | R@5 | R@10 | mAP |
|---|---|---:|---:|---:|---:|---:|
| GTR | BLIP | no | 47,53 | 68,23 | 75,91 | 42,91 |
| GAAP | BLIP | no | 47,64 | 67,79 | 76,08 | 41,28 |
| MUMA | BLIP | no | 59,52 | 77,79 | 84,65 | 52,75 |
| GTR+ (preentrenado) | BLIP | no | 62,65 | no disponible | no disponible | no disponible |
| GTR+ (fine-tuned) | BLIP | si | 64,65 | no disponible | no disponible | no disponible |
| GTR+ (run extra) | BLIP | no | 62,99 | no disponible | no disponible | no disponible |

Nota: los datos de la tabla proceden de la model card; el resto de filas y metricas de ICFG-PEDES y RSTPReid no estan completos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible.
- GPU recomendadas: no disponible.
- Cabe en GPU consumer: no disponible.
- Opciones de despliegue: inferencia PyTorch; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.
- El repositorio completo ocupa 54,7 GB; el dataset LargeFine-Person ocupa 18,12 GB.

## Comparativa con modelos similares

| Metodo | Baseline | R@1 (CUHK-PEDES) | mAP (CUHK-PEDES) | Fine-tuning | Licencia |
|---|---|---:|---:|---|---|
| GTR | BLIP | 47,53 | 42,91 | no | no disponible |
| GAAP | BLIP | 47,64 | 41,28 | no | no disponible |
| MUMA | BLIP | 59,52 | 52,75 | no | no disponible |
| GTR+ | BLIP | 64,65 (fine-tuned) | no disponible | si | no disponible |

## Limitaciones y advertencias

- Licencia no especificada en el repositorio: no se puede asumir uso comercial sin consultar al autor.
- Idiomas no declarados; los datasets de referencia (CUHK-PEDES, ICFG-PEDES, RSTPReid) son en ingles.
- El framework depende de descripciones pseudo-anotadas que pueden introducir ruido; los pesos de confianza adaptativos lo mitigan parcialmente.
- Riesgo de alucinacion en descripciones generadas que afecte a la recuperacion.
- Los benchmarks completos para ICFG-PEDES y RSTPReid no estan disponibles en la informacion proporcionada.
- Uso de imagenes de personas: aplicar controles de privacidad y cumplimiento normativo.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta; validar reproducibilidad con los checksums SHA-256 antes de produccion.

## Enlaces

- Hugging Face: https://huggingface.co/kismetJ/GTR
- Paper (TPAMI 2026): https://ieeexplore.ieee.org/abstract/document/11619579/
- Paper GTR original (arXiv): https://arxiv.org/abs/2305.12964
- Codigo: https://github.com/Flame-Chasers/GTR
- Checkpoints: https://huggingface.co/kismetJ/GTR/tree/main/ckpts
- LargeFine-Person: https://huggingface.co/kismetJ/GTR/tree/main/LargeFine-Person
- CUHK-PEDES: https://github.com/ShuangLI59/Person-Search-with-Natural-Language-Description
- ICFG-PEDES: https://github.com/zifyloo/SSAN
- RSTPReid: https://github.com/NjtechCVLab/RSTPReid-Dataset
- GAAP: https://www.ijcai.org/proceedings/2024/116
- MUMA: https://ojs.aaai.org/index.php/AAAI/article/view/32543
