# mlx-community/Ming-Image-0.2-Design-Layer-bf16

## Resumen

Ming-Image-0.2-Design-Layer es un modelo de difusion para descomposicion de disenos graficos en capas editables. Desarrollado originalmente por inclusionAI (upstream) y distribuido en este repositorio por mlx-community como snapshot en formato MLX bf16 para Apple Silicon, toma una imagen plana (un cartel, un diseno grafico o una ilustracion de personaje) y la separa en capas RGBA con canal alfa recto, ordenadas de la mas frontal a la mas trasera, junto con su propio composite. El problema que resuelve es practico: convertir un diseno aplanado en una pila de capas editables sin trabajo manual de recorte, lo que resulta util para flujos de diseno grafico, retoque y reutilizacion de assets.

La version 0.2 mantiene la misma arquitectura y configuracion que 0.1: el MLLM con su torre de vision y el VAE son byte-identicos, mientras que el conector, los query tokens, las cabezas de proyeccion y el DiT se reentrenan. Las novedades de 0.2 son la descomposicion guiada por bounding boxes y el rigging de personajes, ambas solicitadas en el texto del plan. El modelo trabaja con planes en texto plano, admite hasta 12 capas y esta disponible en tiers bf16 (49,8 GB), 8-bit (28,3 GB) y 4-bit (20,5 GB).

Este repositorio concreto es una conversion para Apple Silicon cargable por el port Swift/MLX ming-image-swift, con paridad verificada frente a la referencia PyTorch. Es relevante para desarrolladores que quieran ejecutar el modelo en Macs sin depender de CUDA ni de PyTorch.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DiT de difusion (s3-dit) con MLLM con torre de vision, VAE, conector y cabezas de proyeccion; variante bailingmm_moe_v2_lite |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bf16 (este repo), 8-bit (28,3 GB), 4-bit (20,5 GB) |
| Idiomas soportados | ingles, chino |
| Licencia | MIT |
| Formato de pesos | safetensors (MLX), componentes en bf16 y f32 segun el port |

## Arquitectura y entrenamiento

El modelo combina un MLLM con torre de vision que interpreta la imagen de entrada y el plan textual, un VAE para codificar y decodificar imagenes, un conector con query tokens y cabezas de proyeccion que alinean las representaciones, y un DiT (denominado s3-dit) que genera las capas mediante difusion. La descomposicion es multi-frame: el DiT produce varias capas en una sola pasada y el modelo devuelve ademas su propio composite. El plan de descomposicion se expresa en texto plano, con la capa mas frontal primero, y cada capa se describe en palabras o mediante una caja en coordenadas normalizadas 0-999 xyxy. Se admiten hasta 12 capas.

En 0.2 el MLLM y el VAE son byte-identicos a 0.1, mientras que el conector, los query tokens, las cabezas de proyeccion y el DiT se reentrenan. Las capacidades nuevas son la guia por bounding boxes (cada objeto sale aislado en su capa y el fondo se rellena detras) y el rigging de personajes (partes como pelo, ojos, cejas, boca, cabeza, torso, brazos, falda, piernas y fondo, una por capa). No se detalla en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se empleo RLHF o DPO.

## Capacidades

- Descomposicion de imagenes planas en capas RGBA editables con canal alfa recto, ordenadas de mas frontal a mas trasera.
- Generacion de un composite propio junto con la pila de capas.
- Descomposicion guiada por bounding boxes: cada objeto indicado en el plan se aisla en su capa y el fondo se rellena detras.
- Rigging de personajes: separacion en partes anatomicas y de vestuario segun el plan.
- Control mediante planes en texto plano en ingles o chino, con hasta 12 capas.
- Soporte de resoluciones de 512 y 1024 (buckets).
- Salida en PNG RGBA por capa.
- No se documentan en la informacion disponible capacidades de tool calling, agentes, thinking mode, audio o generacion de texto.

## Casos de uso

- Descomposicion de carteles y signage para produccion grafica: el modelo separa titulares, logotipos y fondo en capas editables a partir de una imagen aplanada, lo que permite reutilizar o retocar elementos sin rehacer el diseno.
- Rigging de ilustraciones de personajes para animacion 2D: con un plan que enumere pelo, ojos, boca, brazos, falda y piernas, el modelo entrega cada parte en su capa, lista para un pipeline de animacion por huesos o cut-out.
- Preparacion de assets para herramientas de diseno: las capas RGBA generadas pueden importarse directamente en editores que trabajen con capas y canal alfa.
- Extraccion de objetos concretos mediante bounding boxes: indicando cajas en coordenadas normalizadas, se aislan productos o figuras de una composicion para catalogos o fichas de producto.
- Localizacion de materiales de marketing: a partir de una pieza en ingles o chino, se generan capas separadas que facilitan sustituir textos o elementos por versiones de otro mercado.
- Prototipado en Mac sin GPU dedicada: gracias a los tiers 8-bit y 4-bit y al port Swift/MLX, un estudio puede ejecutar la descomposicion en un Mac de 36 o 48 GB de memoria unificada.
- Automatizacion de pipelines de retoque: integrado via ming-image-swift, el modelo puede descomponer lotes de imagenes y devolver las capas junto al composite para su revision o procesamiento posterior.

## Benchmarks y rendimiento

La model card incluye una comparacion de PSNR de recomposicion (capas reensambladas frente a la entrada) entre 0.1 y 0.2 en distintos tiers, sobre seis descomposiciones de imagenes reales de signage:

| Job | 0.1 | 0.2 bf16 | 0.2 8-bit | 0.2 4-bit |
|---|---|---|---|---|
| Customer spotlight, 512 | 28,1 dB | 29,3 | 29,3 | 29,4 |
| Keynote, 512 | 30,0 | 30,8 | 30,8 | 30,8 |
| Keynote, 1024 | 33,7 | 34,3 | 34,3 | 34,3 |
| Public sector, 512 | 29,8 | 30,9 | 30,8 | 30,9 |
| RBC photo, 512 (5 capas) | 24,4 | 25,8 | 26,7 | 26,4 |
| SNS, 512 | 31,3 | 32,2 | 32,0 | 32,0 |

0.2 recompone mejor en todos los jobs y en todos los tiers. En el job RBC, a bf16 y 8-bit, el titular cae en la capa del logotipo y el texto pequeno ocupa la capa del titular; el tier 4-bit y 0.1 siguen el plan. En el bucket de 1024, ocasionalmente 0.2 devuelve la capa mas trasera parcialmente transparente (uno de cada cuatro seeds en un poster con un plan escueto de tres capas). En el ejemplo de poster de upstream, 0.2 obtiene 25,1 dB frente a 24,2 de 0.1.

La paridad del port Swift frente a la referencia PyTorch en fp32 sobre CPU es: caracteristicas de vision 3,0e-5, condicionamiento <= 3,8e-5, DiT multi-frame <= 1,9e-5, y descomposicion de 2 pasos de extremo a extremo dentro de 1 LSB de las imagenes de referencia.

## Requisitos de hardware

- Memoria medida sobre 0.1 (formas de tensor identicas): 13,2 GB residentes tras la carga y pico de 50,1-50,4 GB en la etapa de condicionamiento, cuando se cargan los 34 GB del MLLM.
- MLXEngine declara 13,5 GB residentes mas 44,7 GB de activacion, lo que requiere un Mac de 96 GB para el tier bf16.
- Tier 8-bit (28,3 GB): recomendado en Macs de 48 GB.
- Tier 4-bit (20,5 GB): recomendado en Macs de 36 GB.
- Plataforma: Apple Silicon mediante el port Swift/MLX ming-image-swift; no se documentan opciones CUDA, vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ming-Image-0.2-Design-Layer (este) | no disponible | no disponible | PSNR de recomposicion 24,4-34,3 dB segun job | MIT | Hugging Face, tiers bf16/8-bit/4-bit |
| Ming-Image-0.2-Design-Layer 0.1 | identicos en MLLM y VAE | no disponible | PSNR 24,2-33,7 dB, inferior en todos los jobs | MIT | Hugging Face |
| Ming-Image-0.2-Design | no disponible | no disponible | no disponible | MIT | Hugging Face (texto a imagen) |

No se dispone en la informacion proporcionada de otros modelos comparables de descomposicion en capas.

## Limitaciones y advertencias

- En el job RBC a bf16 y 8-bit, el titular y el texto pequeno no siguen el plan de capas; conviene revisar la asignacion en planes complejos.
- En el bucket de 1024 puede aparecer la capa mas trasera parcialmente transparente de forma intermitente; probar otra seed, el bucket de 512 o el composite del modelo.
- El modelo solo admite planes en ingles o chino.
- Maximo de 12 capas por descomposicion.
- Riesgo de sesgos y de alucinacion no documentado en la informacion disponible.
- Licencia MIT, que permite uso comercial; se incluye la licencia upstream en el repositorio.
- El repositorio esta pensado para Apple Silicon via MLX; no es directamente utilizable en entornos CUDA sin conversion.
- El pico de memoria del tier bf16 ronda los 50 GB, por lo que no cabe en Macs de memoria unificada inferior a 96 GB.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mlx-community/Ming-Image-0.2-Design-Layer-bf16
- Modelo base upstream: https://huggingface.co/inclusionAI/Ming-Image-0.2-Design-Layer
- Licencia upstream: https://huggingface.co/inclusionAI/Ming-Image-0.2-Design-Layer/blob/main/LICENSE
- Port Swift/MLX: https://github.com/xocialize/ming-image-swift
- Coleccion Ming-Image (MLX): https://huggingface.co/collections/mlx-community/ming-image-mlx-6ab8008988cbe1b217f90c61
- Tier 8-bit: https://huggingface.co/mlx-community/Ming-Image-0.2-Design-Layer-8bit
- Tier 4-bit: https://huggingface.co/mlx-community/Ming-Image-0.2-Design-Layer-4bit
- Variante texto a imagen: https://huggingface.co/mlx-community/Ming-Image-0.2-Design-bf16
