# mlx-community/Ming-Image-0.2-Design-Layer-4bit

## Resumen

Ming-Image-0.2-Design-Layer es un modelo de difusion especializado en descomposicion de disenos graficos en capas editables. Dado un diseno plano o una ilustracion de personaje, el modelo lo separa en capas RGBA con alfa recto (straight-alpha), ordenadas de la mas frontal a la mas trasera, y genera ademas su propio composite. Lo desarrolla inclusionAI, y esta version concreta es una conversion pre-cuantizada de la comunidad mlx-community para Apple Silicon.

La arquitectura combina un MLLM con torre de vision que interpreta la imagen y el plan textual, un conector y cabezas de proyeccion, y un DiT (S3-DiT) que genera las capas. La version 0.2 mantiene identicos el MLLM, la torre de vision y el VAE respecto a 0.1, y reentrena el conector, los query tokens, las cabezas de proyeccion y el DiT. Las novedades de 0.2 son la descomposicion guiada por bounding boxes y la descomposicion para rigging de personajes, ambas solicitadas en el texto del plan.

Este repositorio aplica cuantizacion afin de solo pesos con grupo de tamano 64: el MLLM a 4 bits y el conector y las capas de atencion y feed-forward del DiT a 8 bits. Se mantienen en precision completa los routers MoE, embeddings, norms, torre de vision, cabezas de proyeccion, VAE y capas de condicionamiento del DiT. El resultado ocupa 20,5 GB frente a los 49,8 GB de la version bf16, lo que permite usar el modelo en un Mac sin necesidad de cargar nunca los pesos bf16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MLLM con torre de vision + conector + DiT S3-DiT (difusion) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (el MLLM es MoE, sin cifra publicada) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits (MLLM), 8 bits (conector y DiT); bf16 disponible en repo aparte |
| Idiomas soportados | en, zh |
| Licencia | MIT |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

El modelo es un pipeline de difusion para image-to-image compuesto por un MLLM multimodal con torre de vision que procesa la imagen de entrada y el plan textual en lenguaje natural, un conector que proyecta esas representaciones, y un DiT de tipo S3-DiT que sintetiza las capas RGBA. Los planes se expresan en texto plano, con la capa mas frontal primero, y cada capa se describe en palabras o mediante una caja en coordenadas normalizadas 0-999 en formato xyxy. Se admiten hasta 12 capas.

Respecto a la version 0.1, la arquitectura y todas las configuraciones son identicas: el MLLM con su torre de vision y el VAE son byte a byte iguales. Se reentrenan el conector, los query tokens, las cabezas de proyeccion y el DiT. La conversion se hizo desde la revision upstream `8cee63bf`. No se han publicado en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO. La cuantizacion es afin de solo pesos con grupo 64 y produce parametros bit a bit identicos a cuantizar el snapshot bf16 en el momento de la carga, verificado para cada parametro.

## Capacidades

- Descomposicion de disenos planos en capas RGBA editables con alfa recto, ordenadas de frontal a trasera.
- Generacion del composite propio del modelo ademas de las capas.
- Descomposicion guiada por bounding boxes: cada objeto se aisla en su capa y el fondo se rellena por detras.
- Descomposicion para rigging de personajes: partes como pelo, ojos, cejas, boca, cabeza, torso, brazos, falda, piernas, pelo trasero y fondo, una por capa y en el orden del plan.
- Interpretacion de planes en texto natural con hasta 12 capas.
- Procesamiento multimodal: la imagen de entrada y el plan textual se interpretan conjuntamente mediante el MLLM.
- Soporte de dos idiomas: ingles y chino.
- No se documenta soporte de tool calling, function calling ni razonamiento multi-paso agentico.

## Casos de uso

- Descomposicion de carteles y senaletica para edicion: a partir de una imagen plana de un cartel, el modelo separa titulares, logotipos, ilustraciones y fondo en capas RGBA que un disenador puede retocar por separado en su herramienta de edicion.
- Preparacion de assets para animacion de personajes: la descomposicion de rigging divide una ilustracion en partes anatomicas (pelo, ojos, boca, brazos, piernas), lo que permite animarlas de forma independiente en un pipeline de motion graphics.
- Extraccion de elementos por region: usando planes con bounding boxes en coordenadas normalizadas, se aisla un objeto concreto (por ejemplo, una figura o un jarrón) en su propia capa con el fondo rellenado por detras.
- Reconstruccion y edicion de material grafico existente: el composite del modelo y las capas permiten reconstruir el original (PSNR de 25,8 a 34,3 dB segun el trabajo) y modificar solo una capa sin rehacer el resto.
- Prototipado en local sobre Apple Silicon: al ocupar 20,5 GB y requerir unos 7,6 GB residentes tras la carga, se puede integrar en flujos de trabajo de estudio en un Mac de 36 GB sin depender de servicios en la nube.
- Generacion de capas para herramientas de diseno grafico: las capas RGBA con alfa recto se exportan directamente a formatos compatibles con editores de imagen, lo que facilita incorporar la descomposicion a un plugin o pipeline automatizado.
- Automatizacion de produccion de material de marketing: lotes de imagenes de campana se descomponen en capas para adaptar titulares y elementos graficos a distintos formatos sin volver a disenar desde cero.

## Benchmarks y rendimiento

Resultados de PSNR de recomposicion (capas recompuestas frente a la entrada), sobre seis descomposiciones de imagenes reales de senaletica, con el mismo ruido semilla y el mismo scorer:

| Trabajo | 0.1 | 0.2 bf16 | 0.2 8-bit | 0.2 4-bit |
|---|---|---|---|---|
| Customer spotlight, 512 | 28,1 dB | 29,3 | 29,3 | 29,4 |
| Keynote, 512 | 30,0 | 30,8 | 30,8 | 30,8 |
| Keynote, 1024 | 33,7 | 34,3 | 34,3 | 34,3 |
| Public sector, 512 | 29,8 | 30,9 | 30,8 | 30,9 |
| RBC photo, 512 (5 capas) | 24,4 | 25,8 | 26,7 | 26,4 |
| SNS, 512 | 31,3 | 32,2 | 32,0 | 32,0 |

La version 0.2 recompone mejor en todos los trabajos y en todos los niveles. En el trabajo RBC, bf16 y 8 bits no siguen el plan (el titular cae en la capa del logotipo y el texto pequeno toma la capa del titular); el nivel 4 bits y la version 0.1 si siguen el plan. Los otros cinco trabajos se dividen exactamente como se planifico, con la misma cobertura por capa que 0.1.

En las tres muestras de 0.2 publicadas por upstream, procesadas con el paquete Swift a 8 bits y bucket 512: en bounding boxes (5 objetos mas fondo) cada objeto sale solo en su capa y el fondo se rellena por detras, frente a 0.1 que puso dos objetos en una capa y dejo tres vacias; en rigging de personaje (11 partes) cada parte ocupa su capa en el orden del plan, frente a 0.1 que repite la figura completa en varias capas; el poster de 6 capas obtiene 25,1 dB de recomposicion frente a 24,2 de 0.1.

## Requisitos de hardware

- Memoria tras la carga: 7,6 GB residentes medidos (M5 Max, `phys_footprint`, cache MLX limitada a 2 GB).
- Pico de memoria: 20,6 GB con 12 capas en el bucket 1024.
- MLXEngine declara 7,9 GB residentes mas 15,6 GB de activacion, admisible en un Mac de 36 GB.
- Plataforma: Apple Silicon exclusivamente; el paquete Swift/MLX `ming-image-swift` es el encargado de la carga.
- No hay soporte documentado para GPU NVIDIA ni para vLLM, llama.cpp, Ollama o TGI; el modelo esta empaquetado para MLX.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ming-Image-0.2-Design-Layer 4-bit (este) | no disponible | no disponible | PSNR de recomposicion 25,8-34,3 dB segun trabajo | MIT | MLX, Apple Silicon |
| Ming-Image-0.2-Design-Layer bf16 | no disponible | no disponible | PSNR 25,8-34,3 dB; un trabajo no sigue el plan a bf16 | MIT | safetensors, 49,8 GB |
| Ming-Image-0.2-Design-Layer 0.1 | no disponible | no disponible | PSNR 24,4-33,7 dB | MIT | MLX |
| Ming-Image-0.2-Design (text-to-image) | no disponible | no disponible | no disponible | MIT | MLX, bf16 |

No se dispone de datos de benchmarks frente a modelos de descomposicion de capas de otros autores en la informacion proporcionada.

## Limitaciones y advertencias

- En el bucket 1024, la version 0.2 devuelve ocasionalmente la capa mas trasera parcialmente transparente (una semilla de cada cuatro en un poster con un plan escueto de tres capas); no ocurre a 512 ni en 0.1. Otra semilla, el bucket 512 o el composite del modelo lo evitan.
- En el trabajo RBC, bf16 y 8 bits no siguen el plan de descomposicion; si se necesita fidelidad estricta al plan en ese tipo de imagen, conviene usar el nivel 4 bits.
- Solo admite planes en ingles o chino; no se documenta soporte de otros idiomas.
- Limite de 12 capas por descomposicion.
- El modelo esta empaquetado exclusivamente para MLX y Apple Silicon; no hay artefactos para CUDA ni para runtimes de inferencia habituales en servidores.
- La licencia es MIT, sin restricciones de uso comercial documentadas, pero se incluye la licencia upstream y conviene revisarla.
- Riesgo de alucinacion y sesgos: no se documentan en la informacion disponible; al tratarse de un modelo de difusion condicionado por un plan textual, la fidelidad al plan puede variar segun la semilla y la resolucion.
- El repositorio tiene muy pocas descargas (75) y ningun like en el momento de la consulta, por lo que la validacion por parte de la comunidad es limitada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mlx-community/Ming-Image-0.2-Design-Layer-4bit
- Modelo base upstream: https://huggingface.co/inclusionAI/Ming-Image-0.2-Design-Layer
- Licencia upstream: https://huggingface.co/inclusionAI/Ming-Image-0.2-Design-Layer/blob/main/LICENSE
- Version bf16: https://huggingface.co/mlx-community/Ming-Image-0.2-Design-Layer-bf16
- Version text-to-image: https://huggingface.co/mlx-community/Ming-Image-0.2-Design-bf16
- Coleccion Ming-Image (MLX): https://huggingface.co/collections/mlx-community/ming-image-mlx-6ab8008988cbe1b217f90c61
- Paquete Swift/MLX de carga: https://github.com/xocialize/ming-image-swift
