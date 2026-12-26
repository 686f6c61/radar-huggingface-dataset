# fernandotonon/QtMeshEditor-triposg-vae-encoder-onnx

## Resumen

Exportación a ONNX del codificador (encoder) del VAE de forma de TripoSG, publicado por el desarrollador fernandotonon dentro del ecosistema de su editor de mallas QtMeshEditor. El modelo original es TripoSG, desarrollado por VAST-AI Research, un modelo de generación de mallas 3D a partir de imágenes cuya licencia es MIT. Mientras que el pipeline publicado de TripoSG solo utiliza el decodificador del VAE (de latente a superficie), este repositorio expone la otra mitad: el encoder que convierte una malla existente en el latente de 2048 x 64 que el modelo de flujo de TripoSG desruidiza.

La relevancia práctica es que permite aplicar SDEdit o "3D img2img" sobre mallas ya existentes: se codifica la malla original, se le añade ruido parcialmente y se desruidiza de nuevo para producir variantes que conservan pose, escala y forma general pero cambian detalles. El grafo tiene 110 MB en fp32, opera con opset 17 y muestra una diferencia máxima absoluta de aproximadamente 5e-6 frente a PyTorch.

Se trata de un artefacto de despliegue (una exportación de pesos existentes), no de un modelo entrenado desde cero. No incluye tokens de idioma ni generación de texto: es un componente puramente geométrico dentro de una herramienta de edición 3D.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VAE de forma (encoder) del modelo TripoSG, exportado a grafo ONNX |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no aplica (entrada: nube de puntos `[1, N, 6]` y consultas `[1, 2048, 6]`) |
| Tipos de cuantizacion | fp32 (única precisión publicada) |
| Idiomas soportados | no disponible |
| Licencia | MIT (Copyright VAST-AI Research y colaboradores) |
| Formato de pesos | ONNX (opset 17, archivo `triposg_vae_encoder.onnx`, unos 110 MB) |

## Arquitectura y entrenamiento

El componente es el encoder `encoder.*` y `quant.*` del checkpoint original de VAST-AI/TripoSG, extraído y exportado a ONNX. Las entradas del grafo son dos tensores: `cloud`, de forma `[1, N, 6]`, que representa puntos de la superficie con coordenadas xyz en [-1, 1] y normales unitarias (N es dinámico y funciona bien en el rango de 32k a 65k), y `queries`, de forma `[1, 2048, 6]`, que es el subconjunto de 2048 filas de `cloud` muestreado por farthest point sampling. Las salidas son `mean` y `logvar`, ambas de forma `[1, 2048, 64]`; la latente media se utiliza directamente porque TripoSG no aplica factor de escala.

El muestreo FPS se ejecuta fuera del grafo de forma deliberada, porque la implementación upstream basada en `torch_cluster.fps` no tiene lowering a ONNX; la persona que llama debe seleccionar las 2048 filas de consulta. La verificación documentada compara ONNX Runtime frente a PyTorch con una diferencia máxima absoluta de aproximadamente 5e-6 en dos valores distintos de N, y un round trip con una esfera de radio 0,6 codificada con este grafo y decodificada con el decoder de TripoSG coloca el cruce por cero en r = 0,6000. No se documentan datos de entrenamiento ni proceso de optimización propios, ya que los pesos son los originales de TripoSG.

## Capacidades

- Codificación de mallas 3D existentes en latentes de 2048 x 64 a partir de nubes de 32k a 65k puntos con normales.
- Producción de variantes de malla mediante SDEdit: re-ruido parcial del latente y desruido con el modelo de flujo de TripoSG.
- Conservación de pose, escala y forma general de la malla original, con variación en los detalles.
- Opción `--keep-topology` para envolver la topología original sobre cada variante.
- Integración como comando `qtmesh variants`, como herramienta MCP `generate_mesh_variants` y en la sección "AI: Variations" del Inspector de QtMeshEditor.
- No dispone de generación de texto, visión por lenguaje natural ni tool calling fuera de la herramienta MCP mencionada.

## Casos de uso

- Generación de variantes de un asset 3D: el pipeline `qtmesh variants model.glb -o variant_%02d.glb --count 4 --strength 0.4` produce hasta cuatro versiones del modelo con detalles distintos manteniendo su pose y escala, útil para poblar escenas con activos similares.
- Pipeline de edición con topología preservada: usando `--keep-topology`, se envuelve la malla original sobre cada variante, lo que conviene cuando el asset debe seguir siendo animable o compatible con rigs existentes.
- Integración en herramientas de IA conversacional: al exponerse como herramienta MCP `generate_mesh_variants`, un asistente puede invocar la generación de variantes desde un flujo de trabajo guiado dentro de QtMeshEditor.
- Exploración de diseños en modelado de producto: codificar un modelo base y generar variantes con distintas fuerzas de ruido permite iterar variaciones estéticas o de detalle sin rehacer el asset desde cero.
- Reconstrucción fidelizada de mallas escaneadas: la codificación de nubes con 32k a 65k puntos y normales a latentes de 2048 x 64 sirve para reproyectar y refinar escaneos manteniendo la silueta.
- Investigación en modelos generativos 3D: al ser un grafo ONNX autónomo y ligero (110 MB), se puede usar en cuadernos y scripts para estudiar el espacio latente de TripoSG sin cargar el pipeline completo, o para fine-tuning con datos de mallas propias.
- Despliegue ligero en cliente: al no requerir PyTorch ni `torch_cluster` en tiempo de inferencia, el encoder puede ejecutarse con ONNX Runtime en entornos de escritorio o integrado en aplicaciones que no tengan acceso a las dependencias de PyTorch.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo documenta pruebas de verificación: diferencia máxima absoluta de aproximadamente 5e-6 entre ONNX Runtime y PyTorch en dos valores distintos de N, y un round trip sobre una esfera de radio 0,6 que recupera el cruce por cero en r = 0,6000.

## Requisitos de hardware

- VRAM estimada: el archivo ONNX pesa unos 110 MB en fp32; la memoria de ejecución dependerá de N (32k a 65k puntos) y del subconjunto de consultas, pero no se proporcionan cifras concretas.
- GPU recomendadas: no disponible; por el tamaño del grafo, debe ejecutarse en cualquier GPU con soporte de ONNX Runtime, incluida una GPU de gama media.
- Cabe en GPU de consumo: el tamaño del archivo (0,1 GB en total en el repositorio) sugiere que sí, aunque no se especifican modelos concretos ni mínimos.
- Opciones de despliegue: ONNX Runtime (única ruta documentada) y su integración en QtMeshEditor; el muestreo FPS debe hacerse fuera del grafo antes de llamar al modelo.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|---|
| QtMeshEditor-triposg-vae-encoder-onnx | Encoder de VAE de forma (ONNX) | no disponible | no aplica | MIT | ONNX | Hugging Face |
| VAST-AI/TripoSG | Modelo de flujo para generación de mallas | no disponible | no disponible | MIT | PyTorch (checkpoint original) | Hugging Face |
| QtMeshEditor-triposg-onnx | Otros grafos de TripoSG en ONNX | no disponible | no disponible | MIT | ONNX | Hugging Face |

No se identifican alternativas equivalentes de encoder de VAE 3D en ONNX en la información proporcionada, por lo que la comparación técnica queda limitada al propio ecosistema de TripoSG.

## Limitaciones y advertencias

- Es un artefacto derivado de VAST-AI/TripoSG; no incorpora entrenamiento adicional, por lo que hereda las limitaciones del modelo original.
- El muestreo FPS queda fuera del grafo: la persona que llama debe seleccionar correctamente las 2048 filas de `queries` de la nube de puntos; un muestreo incorrecto degrada la codificación.
- Las entradas exigen puntos en coordenadas [-1, 1] con normales unitarias; datos fuera de ese rango no están cubiertos por la verificación documentada.
- Solo se publica fp32 (opset 17); no hay variantes cuantizadas.
- No admite texto ni otros idiomas: es un componente geométrico, no un modelo de lenguaje.
- No se publican datos de sesgos ni de calidad sobre mallas reales aparte del round trip de una esfera.
- La licencia MIT es permisiva, pero la model card recomienda atribuir a VAST-AI Research por los pesos originales; el archivo `LICENSE-TripoSG.txt` recoge la licencia del código y pesos de origen.
- El repositorio indicado como principal de descarga en tiempo de ejecución es `fernandotonon/QtMeshEditor-models` (bajo `triposg/`); esta ficha es la tarjeta independiente y el espejo, no el repositorio que QtMeshEditor descarga realmente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/fernandotonon/QtMeshEditor-triposg-vae-encoder-onnx
- Modelo base original: https://huggingface.co/VAST-AI/TripoSG
- Repositorio de modelos compartidos: https://huggingface.co/fernandotonon/QtMeshEditor-models
- Otros grafos TripoSG en ONNX: https://huggingface.co/fernandotonon/QtMeshEditor-triposg-onnx
- Proyecto QtMeshEditor: https://github.com/fernandotonon/QtMeshEditor
- SHA-256 del archivo `triposg_vae_encoder.onnx`: `d17dd742d19da63d1260576b485779bd994c31fdf677545e462f84d6d1917926`
