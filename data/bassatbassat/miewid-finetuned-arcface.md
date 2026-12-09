# bassatbassat/miewid-finetuned-arcface

## Resumen

MiewID fine-tuned with ArcFace es un codificador de imagenes orientado a la reidentificacion individual de animales salvajes. Lo desarrolla el equipo Made In Alexandria AI (autor `bassatbassat`) partiendo del modelo base `conservationxlabs/miewid-msv3`, al que se ha aplicado un ajuste fino con la funcion de perdida ArcFace (margen angular aditivo) sobre los datos de entrenamiento de la competicion AnimalCLEF 2026. El modelo no genera texto ni responde a prompts: transforma una fotografia de un animal en un vector de embedding tal que las imagenes del mismo individuo quedan proximas en el espacio y los individuos nuevos pueden distinguirse de los ya conocidos (reconocimiento open-set).

Su relevancia es doble. Por un lado, es uno de los backbones de la solucion que obtuvo el primer puesto en AnimalCLEF 2026 (CVPR x CLEF). Por otro, ejemplifica un pipeline de reidentificacion de fauna listo para produccion: segmentacion del animal, extraccion de embeddings, calibracion de similitudes y agrupamiento con Chinese Whispers para asignar clusters confiables a identidades conocidas y tratar el resto como nuevos individuos.

El repositorio pesa 0,2 GB y distribuye unicamente los pesos en PyTorch (`best_miewid_finetuned_arcface.bin`), no un modelo completo con configuracion y tokenizador. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Codificador de imagenes basado en MiewID-msv3 (no disponible el detalle interno de capas) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de texto) |
| Tipos de cuantizacion | no disponible (se distribuyen pesos PyTorch en punto flotante) |
| Idiomas soportados | no aplica (modelo de imagen) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (`.bin`, state dict) |
| Objetivo de entrenamiento | ArcFace (additive angular margin) |
| Modelo base | conservationxlabs/miewid-msv3 |
| Tarea | Image feature extraction / reidentificacion open-set |
| Tamano del repositorio | 0,2 GB |

## Arquitectura y entrenamiento

El modelo parte del backbone MiewID-msv3 de Conservation X Labs, un codificador de imagenes disenado para reidentificacion de fauna, y se ajusta con la perdida ArcFace, que introduce un margen angular aditivo para separar mejor las clases (individuos) en el espacio de embeddings. Este tipo de perdida de metric learning es habitual en reconocimiento facial y se traslada aqui al dominio de animales, donde el numero de individuos por especie es elevado y el regimen es open-set: en inferencia aparecen individuos no vistos durante el entrenamiento.

Los datos de entrenamiento corresponden al split de entrenamiento de AnimalCLEF 2026, con las imagenes segmentadas para eliminar el fondo (dataset `bassatbassat/animalclef2026-segmented`). La model card no detalla el numero de imagenes, especies ni individuos, ni si hubo tecnicas adicionales de aumento o regularizacion. El modelo se usa en el pipeline ganador junto a una variante entrenada con SphereFace2 y cabeza focal, combinando similitudes calibradas (WildFusion) y agrupamiento con Chinese Whispers.

## Capacidades

- Extraccion de embeddings de imagenes de animales para comparacion por similitud.
- Reidentificacion individual: agrupa fotos del mismo ejemplar y separa individuos distintos.
- Reconocimiento open-set: permite detectar individuos no presentes en el conjunto de referencia como nuevos.
- Funciona como backbone dentro de pipelines de metric learning con similitudes calibradas.
- Integrable con segmentacion previa del animal para mejorar la calidad del embedding.
- No soporta generacion de texto, tool calling, agentes ni capacidades multilingues.
- No incluye vision multimodal ni modo de razonamiento; es exclusivamente un extractor de caracteristicas visuales.

## Casos de uso

- Monitorizacion de poblaciones de fauna: extraer embeddings de fototrampas y agrupar imagenes por individuo para estimar tamanos poblacionales y rangos de movimiento.
- Conservacion de especies amenazadas: identificar ejemplares concretos (por ejemplo, grandes felinos o cetaceos) a partir de catalogos fotograficos y detectar recapturas.
- Ciencia ciudadana: procesar lotes de imagenes enviadas por voluntarios y asignarlas automaticamente a individuos ya catalogados.
- Gestion de reservas y zoologicos: mantener un registro biometrico visual de animales para seguimiento sanitario y de comportamiento.
- Investigacion en ecologia: construir matrices de recaptura para modelos de marcaje-recaptura sin necesidad de marcado fisico.
- Antipatrullaje y trazabilidad: verificar la identidad de ejemplares en mercados o decomisos comparandolos con bases de datos de referencia.
- Benchmarking de metodos de reidentificacion: servir de backbone de referencia en competiciones tipo AnimalCLEF y en evaluaciones open-set.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente indica que este modelo forma parte de la solucion que quedo primera en la competicion AnimalCLEF 2026, sin cifras concretas de metricas (por ejemplo, accuracy, mAP o F1) en el material proporcionado.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precision; al tratarse de un codificador de imagenes de 0,2 GB de pesos, es previsible que quepa en GPU de consumo, pero no se confirma en la informacion.
- GPU recomendadas: no disponible. Por el tamano del checkpoint, una GPU consumer moderna (RTX 3060 o superior) deberia ser suficiente en la mayoria de casos, aunque no se especifica.
- Cabe en GPU consumer: probablemente si, sin datos oficiales.
- Opciones de despliegue: carga manual con PyTorch (`torch.load`) sobre el backbone MiewID-msv3; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (herramientas orientadas a modelos de lenguaje).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MiewID fine-tuned with ArcFace (este) | no disponible | no aplica | Reidentificacion animal open-set | Apache 2.0 | Hugging Face y Kaggle |
| conservationxlabs/miewid-msv3 | no disponible | no aplica | Reidentificacion animal (base) | no disponible en la informacion | Hugging Face |
| Finetuned_MiewIDv3_Sphereface2_focalhead | no disponible | no aplica | Reidentificacion animal (variante del mismo pipeline) | no disponible en la informacion | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- Solo se distribuye el state dict en PyTorch; es necesario reconstruir el backbone MiewID-msv3 para cargarlo, lo que anade complejidad de integracion.
- No se documentan sesgos, pero al entrenarse sobre el split de AnimalCLEF 2026 puede tener un rendimiento desigual entre especies, condiciones de iluminacion o calidad de imagen.
- Riesgo de confusion entre individuos visualmente similares, especialmente en regimen open-set y con imagenes de baja resolucion.
- Depende de una segmentacion previa de calidad; fondos no eliminados pueden degradar los embeddings.
- No es un modelo de texto: no admite prompts, tool calling ni razonamiento multi-paso.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar las condiciones de los datos de entrenamiento originales de AnimalCLEF 2026.
- Ausencia de benchmarks publicados en la informacion disponible, lo que dificulta estimar su rendimiento antes de desplegarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/bassatbassat/miewid-finetuned-arcface
- Modelo base: https://huggingface.co/conservationxlabs/miewid-msv3
- Variante SphereFace2: https://huggingface.co/bassatbassat/Finetuned_MiewIDv3_Sphereface2_focalhead
- Dataset segmentado: https://huggingface.co/datasets/bassatbassat/animalclef2026-segmented
- Modelo en Kaggle: https://www.kaggle.com/models/mohamedbassat/dyn-arcface-finetuned-miewid-for-clef26
- Repositorio del pipeline: https://github.com/MIA-AI-Team/AnimalCLEF26
- Paper: https://arxiv.org/abs/2608.02469
- Competicion AnimalCLEF 2026: https://www.kaggle.com/competitions/animal-clef-2026/leaderboard
- Equipo: https://huggingface.co/Made-In-Alexandria-AI
