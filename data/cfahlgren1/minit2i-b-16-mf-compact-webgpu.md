# cfahlgren1/MiniT2I-B-16-MF-compact-webgpu

## Resumen

MiniT2I-B-16-MF-compact-webgpu es una conversión a ONNX del modelo de generación de imágenes texto-a-imagen MiniT2I-B-16-MF-compact, empaquetada en un único grafo ejecutable con onnxruntime-web sobre WebGPU. El modelo original (MiniT2I) fue desarrollado por Xianbang Wang, Hanhong Zhao, Yiyang Lu, Kangyang Zhou, Linrui Ma y Kaiming He, y la versión compacta por el usuario lox9973; esta conversión para navegador la firma cfahlgren1.

El paquete integra en un solo grafo el codificador de texto T5, los cuatro pasos de muestreo Mean Flow y el transformer de imagen, de modo que la entrada es un prompt tokenizado más un tensor de ruido y la salida es directamente una imagen de 512 × 512 píxeles. Los pesos se almacenan en int8 y se deconvierten a fp16 dentro del grafo, reduciendo el tamaño de descarga a unos 0,3 GB sin penalizar la velocidad.

Su relevancia radica en que permite ejecutar generación texto-a-imagen de forma local en el navegador (Chrome con WebGPU), sin servidor ni GPU dedicada, con un rendimiento aproximado de 0,55 s por imagen en un Apple M3 Max. Está pensado para demos interactivas, prototipos y aplicaciones web que necesiten inferencia en cliente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de difusion con Mean Flow (4 pasos de muestreo) y codificador de texto T5 integrado |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 256 tokens de texto (entrada `input_ids` de forma [1, 256]) |
| Tipos de cuantizacion | int8 con deconversion a fp16 en el grafo; T5 en fp32; transformer de imagen en fp16 |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | ONNX (grafo unico `minit2i.onnx` + datos externos `minit2i.onnx.data`) |
| Resolucion de salida | 512 × 512 |
| Tamano del repositorio | 0,3 GB |
| Libreria | onnx / onnxruntime-web (WebGPU) |
| Modelo base | lox9973/MiniT2I-B-16-MF-compact |

## Arquitectura y entrenamiento

El modelo sigue la familia MiniT2I, un enfoque de generacion texto-a-imagen basado en Mean Flow que reduce el numero de pasos de muestreo a cuatro. La inferencia combina un codificador de texto T5 (que convierte el prompt en embeddings) con un transformer de imagen que opera en el espacio latente/difusion, y produce pixeles normalizados en el rango [-1, 1] que se reescalan a [0, 255] mediante `clamp(x, -1, 1) * 127.5 + 128`.

La conversion a ONNX introduce varias optimizaciones tecnicas: cuantizacion int8 de todos los pesos de matmul y de la tabla de embeddings de T5 con una escala por columna de salida, seguida de `DequantizeLinear` y cast a fp16; precision mixta (T5 en fp32 porque sus estados ocultos alcanzan ~286.000, por encima del limite de 65.504 de fp16, y el transformer de imagen en fp16 con RMSNorm a prueba de desbordamiento); tablas precalculadas como angulos RoPE, embeddings de posicion, bias de posicion de T5 y tokens fijos de timestep y guidance; y ajustes fijos de guidance scale 12, intervalo de guidance [0.2, 0.8] y cuatro pasos. La precision reportada frente al pipeline PyTorch fp32 es de 8-13 niveles de 255 por pixel en Chrome WebGPU, con 2,9 adicionales por la cuantizacion int8. No se dispone de datos sobre el dataset de entrenamiento ni sobre el uso de RLHF/DPO en la informacion proporcionada.

## Capacidades

- Generacion de imagenes texto-a-imagen a 512 × 512 a partir de un prompt tokenizado con T5.
- Muestreo en cuatro pasos (Mean Flow), con guidance scale e intervalo fijos (12 y [0.2, 0.8]).
- Ejecucion completamente en cliente mediante onnxruntime-web y WebGPU, sin dependencia de servidor.
- Pesos cuantizados en int8 con deconversion a fp16 dentro del grafo, manteniendo la velocidad.
- Entrada determinista con tensor de ruido controlable (permite reproducir imagenes con la misma semilla).
- No dispone de tool calling, agentes, razonamiento multi-paso ni capacidades de audio o video.
- Capacidades multilingues: no disponibles en la informacion proporcionada (el codificador T5 es multilingue en su version original, pero no se documenta el soporte en esta ficha).

## Casos de uso

- Demos interactivas en navegador: integracion directa en una pagina web con onnxruntime-web sobre WebGPU, donde el usuario escribe un prompt y obtiene una imagen en menos de un segundo en hardware compatible (M3 Max reporta ~0,55 s).
- Prototipado de interfaces de generacion de imagenes: validar UX y flujos de producto en cliente antes de invertir en infraestructura GPU en servidor.
- Aplicaciones de privacidad por diseno: la inferencia ocurre en el dispositivo del usuario, de modo que los prompts no salen del navegador, adecuado para entornos con requisitos de confidencialidad.
- Generacion de miniaturas y assets ligeros: imagenes de 512 × 512 para placeholders, ilustraciones de apoyo o contenido generado bajo demanda en aplicaciones web.
- Educacion y talleres: demostrar el funcionamiento de modelos de difusion y de cuantizacion int8 ejecutandose localmente en un portatil sin GPU dedicada.
- Investigacion en eficiencia de inferencia web: servir como referencia reproducible para medir latencia y precision de grafos ONNX cuantizados en WebGPU frente al pipeline PyTorch fp32.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (FID, CLIP score, MMLU, etc.) en la informacion disponible. Los unicos datos de rendimiento reportados por el autor son:

| Metrica | Valor |
|---|---|
| Latencia por imagen | ~0,55 s en Chrome con WebGPU sobre Apple M3 Max |
| Diferencia frente a PyTorch fp32 | 8-13 niveles de 255 por pixel |
| Penalizacion adicional por int8 | 2,9 niveles de 255 de media |
| Pasos de muestreo | 4 (Mean Flow) |
| Resolucion | 512 × 512 |

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el repositorio ocupa 0,3 GB, por lo que la huella en memoria deberia ser del orden de cientos de MB a ~1 GB incluyendo activaciones, aunque no se confirma.
- GPU recomendadas: cualquier GPU con soporte WebGPU en Chrome; el autor reporta Apple M3 Max. No se documentan resultados en A100, H100 ni RTX 4090.
- Compatibilidad con GPU de consumo: si, el objetivo del modelo es ejecutarse en navegador con WebGPU, lo que incluye GPUs integradas y dedicadas de consumo compatibles con WebGPU.
- Opciones de despliegue: onnxruntime-web con execution provider WebGPU (unico modo documentado); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: ~0,55 s por imagen en Apple M3 Max con Chrome; no se reporta throughput para otros dispositivos.

## Comparativa con modelos similares

No se dispone de datos comparativos publicados en la informacion proporcionada para modelos de la misma categoria (texto-a-imagen en navegador con ONNX/WebGPU). Se indica "no disponible".

## Limitaciones y advertencias

- Ajustes fijos: guidance scale 12, intervalo [0.2, 0.8] y cuatro pasos estan horneados en el grafo; no se pueden modificar sin reconvertir el modelo.
- Resolucion fija de 512 × 512 y longitud de prompt limitada a 256 tokens.
- Precisión reducida frente al pipeline fp32 (8-13 niveles de 255 por pixel, mas 2,9 por int8), lo que puede afectar a detalles finos.
- Dependencia de WebGPU: requiere un navegador y hardware compatibles; no funciona en entornos sin WebGPU.
- No se documentan sesgos conocidos, riesgo de alucinacion visual ni cobertura idiomatica del codificador de texto en esta ficha.
- Licencia MIT: permite uso comercial, pero debe conservarse el aviso de licencia original de MiniT2I incluido en `LICENSE-MiniT2I.txt`.
- El modelo se publico con 0 descargas y 9 likes en el momento de la consulta; es una conversion reciente y poco validada por la comunidad.
- No apto para tareas fuera de la generacion de imagenes (no hay tool calling, agentes ni razonamiento).

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/cfahlgren1/MiniT2I-B-16-MF-compact-webgpu
- Modelo base compacto: https://huggingface.co/lox9973/MiniT2I-B-16-MF-compact
- Demo en Spaces: https://huggingface.co/spaces/cfahlgren1/imagine
- Paper de MiniT2I: https://peppaking8.github.io/minit2i/
- Documentacion de onnxruntime-web: https://onnxruntime.ai/docs/tutorials/web/
- Perfil del autor del modelo base: https://huggingface.co/lox9973
