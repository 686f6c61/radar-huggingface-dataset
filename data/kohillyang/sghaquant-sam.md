# kohillyang/SGHAQuant-SAM

## Resumen

SGHAQuant-SAM es un conjunto de artefactos de inferencia en CUDA nativo para los codificadores de imagen de la familia Segment Anything (SAM v1) de Meta, publicados por kohillyang como acompañamiento del articulo "Localizing and Fixing the Instability of Hadamard Rotations on 4-bit Vision Transformers" (arXiv:2611.37100). Incluye los tres tamanos de codificador ViT (ViT-B, ViT-L y ViT-H) en dos precisiones cuantizadas: W4A4 (pesos y activaciones de 4 bits) y W8A8 (pesos y activaciones de 8 bits), generados con rotaciones de Hadamard agrupadas y pesos GPTQ.

El objetivo del trabajo es hacer viable la cuantizacion agresiva a 4 bits en Vision Transformers, un regimen donde las rotaciones de Hadamard clasicas introducen inestabilidad numerica. El modelo resuelve el problema de desplegar codificadores SAM con una huella de memoria muy reducida manteniendo la calidad de los embeddings de imagen.

Es relevante ahora porque la cuantizacion W4A4 de ViT sigue siendo un cuello de botella practico para sistemas de segmentacion a gran escala, y este release ofrece artefactos binarios listos para ejecutar sobre un motor CUDA propio. Conviene subrayar que el release exporta unicamente embeddings de imagen: no incluye el decodificador de segmentacion de SAM v1 ni una demo de segmentacion, y los pesos no son checkpoints de Transformers.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT) de SAM v1, con rotaciones de Hadamard agrupadas y pesos GPTQ |
| Parametros totales | no disponible (tres variantes: ViT-B, ViT-L, ViT-H) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, sin contexto de texto) |
| Tipos de cuantizacion | W4A4 (pesos y activaciones 4 bits) y W8A8 (pesos y activaciones 8 bits) |
| Idiomas soportados | en (metadatos del modelo; el modelo procesa imagenes) |
| Licencia | Apache-2.0 |
| Formato de pesos | artefactos binarios propietarios del motor SGHAQuant (`.bin`), no compatibles con `torch.load`; incluye `reference.pt` con checkpoints SAM2.1 originales donde aplica |

## Arquitectura y entrenamiento

El modelo parte de los codificadores de imagen de SAM v1 (ViT-B, ViT-L y ViT-H) y aplica una tecnica de cuantizacion post-entrenamiento basada en rotaciones de Hadamard agrupadas combinadas con GPTQ. La innovacion central, descrita en el paper, es localizar y corregir la inestabilidad que las rotaciones de Hadamard introducen en ViTs cuantizados a 4 bits, permitiendo operaciones W4A4 estables en el codificador. No se proporcionan datos sobre el volumen o composicion del dataset de calibracion, ni sobre si hubo reentrenamiento adicional mas alla del ajuste GPTQ.

Los artefactos se distribuyen como binarios compilados para el motor CUDA SGHAQuant, con kernels nativos INT4. El release corresponde al tag `encoders-v1` del repositorio GitHub, es un mirror sin modificaciones y publica hashes SHA-256 en `release-manifest.json` y `checksums.json`. El contrato de ejecucion exige Linux, Python 3.11, CUDA 12.9 y arquitectura Ada (`--arch 89`, probado en RTX 4090). Los kernels INT4 nativos actuales no soportan Hopper ni Blackwell.

## Capacidades

- Extraccion de embeddings de imagen mediante codificadores ViT-B, ViT-L y ViT-H de SAM v1.
- Inferencia cuantizada W4A4 y W8A8 sobre GPU Ada con el motor CUDA nativo.
- Generacion de mascaras como tarea declarada en el pipeline (`mask-generation`), aunque el release solo exporta embeddings y no incluye decodificador.
- Uso como componente de un sistema de segmentacion mayor: los embeddings producidos alimentan un decodificador externo (los `reference.pt` corresponden a checkpoints SAM2.1 para el decodificador oficial).
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso.
- No tiene capacidades multilingues ni de generacion de texto: es un modelo puramente visual.

## Casos de uso

- Investigacion en cuantizacion de ViT: reproducir y comparar los resultados del paper sobre inestabilidad de rotaciones de Hadamard en regimen W4A4, usando los artefactos binarios y el motor oficial.
- Benchmarking de codificadores cuantizados: medir degradacion de calidad de embeddings entre W4A4, W8A8 y los checkpoints originales en dominios de imagen controlados.
- Segmentacion a gran escala en pipelines propios: usar los embeddings de ViT-H cuantizado como entrada a un decodificador SAM externo, reduciendo la huella de memoria del codificador.
- Prototipado en estaciones con GPU de consumo: al requerir solo arquitectura Ada (por ejemplo RTX 4090), permite experimentar con codificadores SAM sin GPUs de datacenter.
- Preprocesado de datasets de vision: extraer embeddings de imagen de forma masiva con menor coste de memoria para tareas posteriores de retrieval o clustering.
- Validacion de integridad y reproducibilidad: verificar hashes SHA-256 del mirror y ejecutar el smoke check funcional descrito en la model card.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- GPU con arquitectura Ada obligatoria (`--arch 89`); probado en RTX 4090. Los kernels INT4 nativos no soportan Hopper (H100) ni Blackwell.
- Entorno: Linux, Python 3.11, CUDA 12.9, PyTorch 2.9.0 y torchvision 0.24.0 (rueda cu128).
- VRAM estimada: no disponible de forma explicita; el repo completo ocupa 3.9 GB e incluye las tres variantes en dos precisiones, por lo que la VRAM de inferencia por variante es inferior a esa cifra.
- Despliegue: exclusivamente mediante el motor CUDA SGHAQuant compilado con `build.py --family sam1 --arch 89`; no es compatible con vLLM, llama.cpp, Ollama ni TGI.
- Los pesos no son checkpoints de `AutoModel` de Transformers y los `.bin` no deben pasarse a `torch.load`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SGHAQuant-SAM (este) | ViT-B/L/H de SAM v1 | no aplica | W4A4 y W8A8 nativo CUDA | Apache-2.0 | Hugging Face + GitHub |
| SAM v1 original (Meta) | ViT-B/L/H | no aplica | FP32/FP16 | Apache-2.0 | Meta AI |
| SAM 2.1 (Meta) | ViT-B/L/H+ | no aplica | FP32/FP16 | Apache-2.0 | Meta AI / Hugging Face |

La comparativa se limita a la familia SAM por ser el origen de los pesos; no se dispone de datos de rendimiento cuantitativo para comparar calidad de embeddings entre estas variantes.

## Limitaciones y advertencias

- El release no incluye el decodificador de segmentacion de SAM v1 ni una demo de segmentacion; solo exporta embeddings de imagen.
- Los artefactos son binarios propietarios del motor SGHAQuant y no funcionan con frameworks estandar de Transformers.
- Requiere GPU Ada; no hay soporte para Hopper ni Blackwell en los kernels INT4 actuales.
- W4A4 se refiere solo a las operaciones seleccionadas del codificador, no a todas las operaciones del sistema de vision completo.
- Los resultados pueden ser inexactos, especialmente en dominios de imagen no familiares y con prompts ambiguos.
- No se ha validado el despliegue en entornos de seguridad critica.
- El modelo no procesa texto ni idiomas; los metadatos declaran solo `en`.
- Riesgo de alucinacion y sesgos: no documentados en la informacion disponible; al tratarse de un codificador de imagen, los riesgos se trasladan al decodificador y al sistema aguas abajo.
- Licencia Apache-2.0 permite uso comercial, pero la arquitectura y checkpoints originales son de Meta y deben respetarse los avisos de atribucion en `LICENSE` y `NOTICE`.

## Enlaces

- Hugging Face: https://huggingface.co/kohillyang/SGHAQuant-SAM
- Repositorio de codigo: https://github.com/kohillyang/SGHAQuant
- Commit fuente: https://github.com/kohillyang/SGHAQuant/tree/ac7e25e47a76398e1f4c56586ee6f16e87cb3611
- Paper (arXiv): https://arxiv.org/abs/2611.37100
- Paper en Hugging Face: https://huggingface.co/papers/2611.37100
- SAM 2 (Meta, dependencia del decodificador): https://github.com/facebookresearch/sam2
