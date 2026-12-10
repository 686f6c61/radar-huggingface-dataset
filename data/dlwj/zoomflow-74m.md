# dlwj/zoomflow-74m

## Resumen

ZoomFlow 74M es un modelo de difusion latent de 76,71 millones de parametros, denominado `LatentHourglassDiT74M`, desarrollado por el usuario dlwj y publicado bajo licencia Apache 2.0. Resuelve un problema muy concreto: la generacion de zoom infinito coherente en coordenadas y sin necesidad de prompt de texto, pensado para ejecutarse integramente en el navegador del cliente sin servidor. El modelo se distribuye en formato ONNX con pesos cuantizados a INT8 y se complementa con un par de autoencoders TAESDXL en FP16 para codificar y decodificar latentes.

La propuesta tecnica se apoya en una arquitectura DiT (Diffusion Transformer) con atencion global en forma de reloj de arena, entrenada con rectified flow y destilada a un estudiante de dos pasos con CFG incorporado, que despues se afina con un PatchGAN de rollout recursivo a cuatro profundidades. El paquete completo del runtime web ocupa 89,72 MB (85,01 MB del DiT INT8 mas 2,35 MB de encoder y 2,35 MB de decoder), lo que permite generar teselas de zoom en 93,4 ms de mediana en Chrome WebGPU.

Su relevancia actual radica en que demuestra que un modelo generativo de imagen con coherencia global a largo plazo puede caber en el presupuesto de descarga de una pagina web y ejecutarse en GPU integrada del navegador, sin backend ni servicios externos. No es un modelo de proposito general: es una pieza especializada para experiencias de zoom infinito interactivo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `LatentHourglassDiT74M`, Diffusion Transformer con atencion global tipo reloj de arena (32x32 -> 16x16 -> 8x8) |
| Parametros totales | 76,71 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; condicionamiento por teselas y codigos de escena) |
| Tipos de cuantizacion | INT8 weight-only para el DiT; FP16 para encoder y decoder TAESDXL; checkpoints PyTorch en el repo |
| Idiomas soportados | no disponible (modelo sin prompt de texto) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (runtime web), PyTorch `.pt` (checkpoints de estudiante y profesor) |

## Arquitectura y entrenamiento

El nucleo es un Diffusion Transformer de 76,71 M de parametros con una estructura de atencion global en tres resoluciones (32x32, 16x16 y 8x8), de ahi el nombre de reloj de arena. El modelo opera en el espacio latente de TAESDXL: un encoder de 2,35 MB comprime una imagen RGB de 256x256 a un latente de 32x32x4, y un decoder del mismo tamano lo reconstruye. El entrenamiento sigue rectified flow y despues se aplica reflow para destilar al profesor en un estudiante de dos pasos con CFG incorporado (operador `FusedLatentEuler`), lo que reduce drasticamente el coste de inferencia.

El ajuste final usa un PatchGAN de rollout recursivo a cuatro profundidades (experimentos EXP-054 a EXP-059). La idea es desenrollar el estudiante rapido de uno a cuatro niveles sobre sus propias salidas decodificadas por TAESDXL, con un 25 % de aumento de estres sobre el padre desenfocado, para eliminar el sesgo de exposicion en zoom profundo sin reentrenar al profesor. El condicionamiento se hace sobre franjas de solapamiento de 4 pixeles latentes (32 px) con 26 codigos de escena hasheados por coordenadas, de modo que un quadtree de paso 7/8 con enteros grandes (`BigInt`) cose las teselas sin costuras de rejilla. La fidelidad de la version INT8 respecto a FP32 se reporta con un coseno de 0,999995.

## Capacidades

- Generacion de imagen en modo image-to-image: produce teselas de zoom coherentes a partir de una tesela padre y coordenadas.
- Zoom infinito sin prompt: no requiere texto ni condicionamiento semantico, solo posicion en la jerarquia de teselas.
- Coherencia de coordenadas a traves de codigos de escena hasheados, lo que permite navegar en cualquier direccion sin perder consistencia.
- Cosido sin costuras mediante solapamiento de 7/8 de paso y franjas de 32 px.
- Inferencia en navegador sobre WebGPU con runtime ONNX, sin servidor.
- Rendimiento interactivo: 93,4 ms p50 y 99,0 ms p95 por tesela en Chrome WebGPU, compatible con un viewport WebGL2 a 120 fps.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues; es un modelo puramente visual y sin texto.

## Casos de uso

- Experiencias web de zoom infinito: una galeria o visualizador que permite ampliar indefinidamente una imagen generando teselas bajo demanda en el propio navegador, sin coste de backend ni latencia de red por tesela.
- Arte generativo interactivo: instalaciones o demos donde el usuario explora un fractal o paisaje onirico que se genera en tiempo real a 93 ms por tesela, con la coherencia de coordenadas garantizada por los codigos de escena.
- Prototipado de interfaces creativas: estudiar como se comporta un modelo de difusion en el cliente permite disenar editores de imagen ligeros que no envian datos del usuario a un servidor.
- Visualizacion cientifica o educativa de estructuras jerarquicas: mapas, micrografias o diagramas donde el zoom progresivo necesita rellenar detalle plausible manteniendo la estructura global.
- Investigacion en destilacion y rollout: el par profesor/estudiante y el PatchGAN de rollout sirven como referencia reproducible para estudiar sesgo de exposicion en modelos generativos recursivos.
- Demos de WebGPU y ONNX Runtime Web: caso de referencia para medir latencia de un DiT cuantizado a INT8 en GPU de navegador y comparar con alternativas de despliegue.
- Fondos y texturas procedurales: generacion de teselas de alta resolucion para videojuegos o web, donde el coste cero de servidor y la licencia Apache 2.0 facilitan la integracion.

## Benchmarks y rendimiento

Evaluacion sobre un rollout de profundidad 10 (zoom de 1.024x) con 8 raices no vistas:

| Metrica | Baseline reflow 2 pasos | Con Rollout-GAN 4 profundidades (publicado) | Mejora |
|---|---:|---:|---:|
| Energia de borde en profundidad 10 (`d10_edge`) | 0,0346 | 0,1728 | 5,0x mas nitido |
| Rango dinamico en profundidad 10 (`d10_dyn`) | ~0,33 | 0,6666 | 2,0x mas contraste |
| Ratio de gradiente en costura (`seam_grad_ratio`) | no disponible | 0,7886 | solapamiento 7/8 sin costuras |
| Raices nitidas no vistas en profundidad 10 | no disponible | 8/8 | sin colapso tipo bokeh o confeti |
| Latencia por tesela en Chrome WebGPU | no disponible | 93,4 ms p50 / 99,0 ms p95 | 16x mas rapido que el profesor de 16 pasos con CFG |

No se han publicado resultados en benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, lo cual es esperable dado que el modelo no es linguistico.

## Requisitos de hardware

- VRAM estimada para inferencia: el runtime completo pesa 89,72 MB en disco; en memoria, el DiT INT8 mas los dos TAESDXL FP16 requieren del orden de cientos de MB incluyendo buffers de activacion y el contexto WebGPU, aunque no se publica una cifra exacta de VRAM.
- GPU recomendadas: cualquier GPU con soporte WebGPU en Chrome; el dato de latencia se obtuvo en Chrome WebGPU sin especificar el modelo de GPU.
- Cabe en GPU de consumo: si, el diseno esta pensado para ello; al ser un modelo de 76,71 M de parametros en INT8, es viable en graficas integradas y dedicadas de gama media.
- Opciones de despliegue: ONNX Runtime Web con backend WebGPU (runtime previsto por el autor); los checkpoints PyTorch permiten exportar a otros runtimes, pero no se documentan recetas para vLLM, llama.cpp, Ollama ni TGI, que ademas no aplican a este tipo de modelo.
- Latencia y throughput: 93,4 ms p50 y 99,0 ms p95 por tesela en Chrome WebGPU, lo que permite unos 10,7 tiles por segundo en el percentil 50.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / condicionamiento | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ZoomFlow 74M | 76,71 M | Teselas con codigos de escena, sin prompt | DiT latent + rectified flow + rollout GAN, ONNX INT8 | Apache 2.0 | Hugging Face, Space en vivo |
| Modelos de difusion de imagen de proposito general (p. ej. SDXL o similares) | Cientos de millones a miles de millones | Prompt de texto, resolucion fija | UNet o DiT latent con CFG | Varía segun modelo | Amplia |
| Modelos de superresolucion o inpainting | Decenas a cientos de millones | Imagen de entrada y mascara | CNN o diffusion | Varía | Amplia |

La comparacion directa con modelos de difusion de imagen de proposito general no es del todo justa: ZoomFlow no busca generar imagenes desde texto, sino mantener coherencia de coordenadas en zoom recursivo dentro del navegador. En ese nicho concreto no se dispone en la informacion proporcionada de alternativas publicas equivalentes con las que comparar parametros, contexto y latencia; se indica por tanto "no disponible" para una comparativa homogenea.

## Limitaciones y advertencias

- Modelo especializado: no genera imagenes desde texto ni responde a instrucciones; solo produce teselas de zoom condicionadas por coordenadas y solapamiento.
- Riesgo de alucinacion visual: al ser generativo, el detalle inventado en zoom profundo puede no corresponder con la escena original; el autor reporta 8/8 raices nitidas, pero la fidelidad semantica no se evalua con metricas estandar.
- Sesgos: no se documentan sesgos conocidos, pero al entrenarse presumiblemente sobre un corpus de imagenes no especificado, puede heredar sesgos visuales de ese dataset; la composicion del dataset no se detalla.
- Limitaciones de contexto e idioma: no aplica idioma; el condicionamiento se limita a 26 codigos de escena y franjas de 32 px, lo que restringe la variabilidad controlable.
- Restricciones de licencia: Apache 2.0 permite uso comercial y modificacion con atribucion; conviene revisar los terminos de TAESDXL y de cualquier dataset de entrenamiento no documentado.
- Caveats de produccion: el rendimiento de 93,4 ms p50 se midio en Chrome WebGPU y puede degradarse en otros navegadores o GPUs; el repo pesa 76,9 GB por los checkpoints y logs de entrenamiento, lo que encarece la descarga completa si solo se necesita el runtime ONNX.
- Madurez: el modelo tiene 0 descargas y 0 likes en el momento de la consulta y fue creado en noviembre de 2026, por lo que carece de validacion independiente de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dlwj/zoomflow-74m
- Space en vivo (zero-server, navegador): https://huggingface.co/spaces/dlwj/zoomflow
