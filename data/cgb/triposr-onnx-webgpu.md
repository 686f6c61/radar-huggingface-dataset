# cgb/triposr-onnx-webgpu

## Resumen

`cgb/triposr-onnx-webgpu` es una exportación a ONNX de TripoSR, el modelo de reconstrucción 3D a partir de una sola imagen desarrollado originalmente por Stability AI. El objetivo de esta versión es ejecutar la inferencia íntegramente en el navegador del usuario mediante ONNX Runtime Web con el backend WebGPU, sin servidor, sin clave de API y sin subir la imagen a ningún servicio externo.

La arquitectura es la de TripoSR: un codificador de imagen DINO ViT-B/16 que genera un triplane de 3 canales y 64x64, seguido de un decodificador MLP que, dado un punto 3D y sus 120 características muestreadas del triplane, predice densidad y color. El repositorio ocupa 0,5 GB y contiene dos grafos: `triplane_q8.onnx` (int8 con cuantización por bloques de 32, 485 MB) y `decoder.onnx` (float32, 0,2 MB).

Es relevante porque demuestra que un modelo de image-to-3D de calidad puede desplegarse en cliente con WebGPU, eliminando costes de inferencia en servidor y problemas de privacidad, a cambio de un pipeline de preprocesado de imagen muy específico que el llamante debe respetar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TripoSR (codificador DINO ViT-B/16 + triplane + decodificador MLP), exportado a ONNX |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo image-to-3D) |
| Tipos de cuantizacion | int8 weight-only con block size 32 (triplane); float32 (decoder) |
| Idiomas soportados | no disponible (modelo de visión, sin componente de texto) |
| Licencia | MIT (pesos y código upstream); el encoder DINO ViT-B/16 es Apache-2.0 |
| Formato de pesos | ONNX (`.onnx` + `.data`) |

## Arquitectura y entrenamiento

TripoSR es un modelo de reconstrucción 3D de una sola imagen. Un codificador DINO ViT-B/16 procesa la imagen de entrada de 512x512 y produce un triplane de forma `[1, 3, 40, 64, 64]` (tres planos ortogonales de 40 canales y 64x64). El decodificador MLP toma 120 características (40 por plano, muestreadas en las coordenadas del punto 3D) y devuelve densidad y color.

En esta exportación se han aplicado varios cambios deliberados respecto al modelo original. Las dos activaciones del renderer están plegadas dentro del decodificador: la densidad se devuelve como `exp(raw + bias)` y el color pasa por una sigmoide, de modo que el llamante recibe valores listos para usar. El muestreo trilineal (`grid_sample`) se ha sacado de los grafos porque el backend WebGPU de ONNX Runtime tiene cobertura irregular de GridSample; el llamante debe normalizar el punto a -1..1 y hacer un muestreo bilineal por plano con `align_corners=false`, concatenando los tres resultados en 120 características. La cuantización es int8 con block size 32 en lugar de int4 o block 128, porque en reconstrucción un error en el triplane se traduce en un bache en la superficie.

La verificación reportada por el autor compara cada grafo contra la referencia PyTorch sobre una fotografía real: la exportación fp32 coincide con coseno 1.000000 en triplane, densidad y color; la build int8 mantiene 0.9998 en el triplane y un 99,1 % de acuerdo de ocupación frente al 96,6 % de block 128.

## Capacidades

- Reconstrucción 3D de una sola imagen (image-to-3D) a partir de una fotografía con el sujeto recortado.
- Generación de un triplane y posterior isosurfacing para obtener una malla.
- Inferencia completamente en el navegador sobre WebGPU, con los pesos cacheados por el navegador.
- Sin subida de datos: la imagen no sale del dispositivo del usuario.
- Preprocesado obligatorio del llamante: recorte del sujeto por alfa, encuadre al 85 % del ancho, composición sobre gris medio (0.5), redimensionado a 512x512.
- No incluye tool calling, agentes, razonamiento multi-paso ni capacidades de texto o audio.

## Casos de uso

- Generación de modelos 3D en una web de e-commerce: el visitante sube una foto de un producto y obtiene una malla 3D sin que la imagen abandone su dispositivo, lo que simplifica el cumplimiento de privacidad.
- Prototipado rápido de assets para juegos o impresión 3D: un desarrollador puede convertir una foto de referencia en una malla base y retocarla después en Blender.
- Herramientas de diseño colaborativo en navegador: integrar la reconstrucción en un editor web para previsualizar objetos 3D a partir de fotos de catálogo.
- Aplicaciones educativas de modelado 3D: demostrar el pipeline imagen-a-malla en el aula sin infraestructura de servidor.
- Demos y portfolios sin coste de inferencia: el modelo se ejecuta en la GPU del visitante, por lo que el coste marginal por uso es cero.
- Privacidad en aplicaciones médicas o industriales: reconstrucción de piezas o muestras a partir de fotos que no pueden salir de la red local.
- Integración en flujos de captura móvil: procesar fotos tomadas con el móvil directamente en el navegador antes de decidir si se sube la malla resultante.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor solo reporta métricas de verificación de la exportación frente a la referencia PyTorch:

| Metrica | Valor |
|---|---|
| Coseno triplane (fp32 vs PyTorch) | 1.000000 |
| Coseno densidad y color (fp32) | 1.000000 |
| Coseno triplane (int8 block 32) | 0.9998 |
| Acuerdo de ocupación (int8 block 32) | 99,1 % |
| Acuerdo de ocupación (int8 block 128) | 96,6 % |

## Requisitos de hardware

- VRAM estimada: alrededor de 0,5 GB para los pesos int8 del triplane más el decoder (0,2 MB), más el estado intermedio durante el isosurfacing.
- GPU recomendadas: cualquier GPU con soporte WebGPU (Chrome/Edge en Windows, Chrome en macOS, Chrome en Android). No se especifican modelos concretos en la información disponible.
- Cabe en GPU de consumo: sí, siempre que el navegador exponga WebGPU; el tamaño de pesos (485 MB) es asumible en GPUs integradas modernas.
- Opciones de despliegue: ONNX Runtime Web con backend WebGPU en el navegador; los grafos ONNX también pueden ejecutarse en servidor con ONNX Runtime.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| cgb/triposr-onnx-webgpu | no disponible | no aplica | verificación coseno 0.9998 (int8) | MIT | Hugging Face, ONNX |
| stabilityai/TripoSR | no disponible | no aplica | referencia PyTorch del export | MIT | Hugging Face |
| TripoSG | no disponible | no aplica | no disponible | no disponible | freegen.ai/shape |

## Limitaciones y advertencias

- El preprocesado de la imagen es crítico: si se compone sobre blanco en lugar de gris medio, el encoder interpreta el fondo brillante como superficie y aparecen geometrías fantasma; si no se encuadra al 85 %, las proporciones salen mal.
- El muestreo trilineal (`grid_sample`) no está en los grafos y debe implementarlo el llamante; un error en la normalización o en `align_corners` produce mallas incorrectas.
- La cuantización int8 introduce pequeñas diferencias de ocupación (99,1 % de acuerdo) que pueden manifestarse como irregularidades superficiales.
- Requiere un navegador con WebGPU; en navegadores o dispositivos sin soporte no funciona.
- No hay datos publicados de sesgos, tasas de alucinación geométrica ni evaluación cualitativa en la información disponible.
- Licencia MIT para los pesos y el código, Apache-2.0 para el encoder DINO ViT-B/16; ambas permiten uso comercial, pero conviene conservar los avisos de licencia de ambos componentes.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria independiente.

## Enlaces

- Hugging Face: https://huggingface.co/cgb/triposr-onnx-webgpu
- Modelo base: https://huggingface.co/stabilityai/TripoSR
- Demo: https://freegen.ai/shape
- Blog del autor: https://freegen.ai/blog
- FreeGen: https://freegen.ai
