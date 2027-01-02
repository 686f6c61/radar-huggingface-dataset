# AXONVERTEX-AI-RESEARCH/AXV-3B-D-MLX-8bit

## Resumen

AXV-3B-D-MLX-8bit es la version cuantizada a 8 bits en formato MLX del modelo AXV-3B-D, un modelo de decision (judge/clasificador) desarrollado por AXONVERTEX-AI-RESEARCH. A diferencia de un modelo generativo al uso, no escribe texto: recibe un texto o una imagen junto con una pregunta y entre un minimo de 2 y un maximo de 26 opciones, y devuelve una probabilidad para cada opcion. Esta orientado a tareas de clasificacion y evaluacion automatica, y se distribuye con licencia Apache-2.0.

La arquitectura declarada en los metadatos es Mistral3 (transformer multimodal con codificador de imagen), con un tamano nominal de 3B parametros segun el identificador del modelo; no obstante, el recuento de parametros no esta verificado y no debe usarse para inferir el tamano de los pesos ni la VRAM. El repositorio ocupa 4,5 GB e incluye el codificador de imagen. El contexto por pregunta es de hasta 4.096 tokens: si el texto es mas largo, el codigo conserva el principio y el final y descarta el centro.

Es relevante ahora porque ofrece una alternativa local en Macs con Apple Silicon (MLX, macOS 15 o superior, Python 3.11 o superior, sin PyTorch) para ejecutar un juez de decisiones con un rendimiento casi identico al modelo completo de 16 bits: 84,7 % en Decision Bench y 72,3 % en JevBench, frente a 84,9 % y 72,7 % del modelo completo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mistral3 (transformer multimodal con codificador de imagen) |
| Parametros totales | 3B segun el identificador; recuento no verificado |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 4.096 tokens por pregunta (truncado por extremos si se supera) |
| Tipos de cuantizacion | 8 bits (esta version); existe version MLX 5-bit y versiones GGUF |
| Idiomas soportados | en, fr, pt, ru, it, de, zh, es |
| Licencia | Apache-2.0 |
| Formato de pesos | MLX safetensors, cuantizacion 8-bit |
| Tamano del repositorio | 4,5 GB (4,52 GB con codificador de imagen) |
| Opciones por pregunta | De 2 a 26 |
| Entradas | Texto e imagenes |
| Libreria | MLX |
| Requisitos de entorno | macOS 15 o superior, Python 3.11 o superior; probado con macOS 27.3.1 y Python 3.12 |

## Arquitectura y entrenamiento

La model card de esta version no detalla los datos de entrenamiento ni el proceso de ajuste; remite a la model card principal de AXV-3B-D para esa informacion. Los metadatos indican una arquitectura Mistral3 con codificador de imagen, y la model card confirma que la version 8-bit incluye dicho codificador (ocupa 0,8 GB y puede desactivarse con `--no-images`).

Un dato relevante del proceso: esta version aplica la mitad del entrenamiento de esta ronda. La primera version, a plena intensidad, no supero todas las comprobaciones internas; esta si las supero en un segundo test con preguntas nuevas y los mismos umbrales. El modelo incluye un archivo `decision_config.json` con temperaturas propias que determinan la calibracion de las probabilidades. El razonamiento con calculadora solo esta disponible en las versiones GGUF.

## Capacidades

- Clasificacion y decision: devuelve una probabilidad para cada una de las opciones (entre 2 y 26) en lugar de generar texto.
- Evaluacion automatica (judge): puede puntuar respuestas o alternativas de forma numerica.
- Entrada multimodal: acepta texto e imagenes.
- Multilingue: 8 idiomas declarados (en, fr, pt, ru, it, de, zh, es).
- Calibracion de confianza: las probabilidades se ajustan mediante temperaturas definidas en `decision_config.json`; el error de calibracion (ECE) reportado es 0,0609.
- Despliegue como servicio local: incluye un servidor HTTP (`axv_decide_mlx.py serve`) con el mismo formato de peticion que el modelo completo.
- Modo solo texto: `--no-images` omite el codificador de imagen y ahorra 0,8 GB de memoria.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Modo de razonamiento (thinking): no disponible.

## Casos de uso

- Moderacion de contenido: clasificar publicaciones o mensajes en categorias mutuamente excluyentes con probabilidad asociada; la calibracion permite fijar umbrales de revision humana.
- Enrutamiento de tickets de soporte: asignar cada incidencia a una de las 26 opciones posibles combinando texto e imagen del caso, con un contexto de 4.096 tokens por peticion.
- Evaluacion automatica de respuestas (LLM-as-a-judge): puntuar generaciones de otro modelo entre opciones discretas, aprovechando el ECE de 0,0609 para priorizar las revisiones.
- Clasificacion documental con imagenes: facturas, albaranes o etiquetas cuya decision depende tanto del texto como de la imagen adjunta.
- Verificacion de completitud en formularios: formular preguntas del tipo si/no (`model.yes_no`) sobre registros escritos, como el ejemplo de la model card sobre el estado de un pedido.
- Filtrado de calidad en pipelines de datos: decidir si un par pregunta-respuesta supera criterios predefinidos antes de incluirlo en un dataset de entrenamiento.
- Clasificacion multilingue de gran volumen: el soporte de ocho idiomas permite reutilizar un unico modelo en entornos mixtos sin traducir primero.

## Benchmarks y rendimiento

Resultados reportados por el autor (probados con el codigo de los propios benchmarks):

| Version | Decision Bench (1.071 preguntas) | JevBench public (231 preguntas) | ECE (menor es mejor) |
|---|---|---|---|
| Full, 16-bit | 84,9 % (909 correctas) | 72,7 % (168 correctas) | 0,0605 |
| MLX 8-bit (esta version) | 84,7 % (907 correctas) | 72,3 % (167 correctas) | 0,0609 |
| MLX 5-bit | 84,9 % (909 correctas) | 72,3 % (167 correctas) | 0,0604 |

Notas: Decision Bench guio el entrenamiento, por lo que sus resultados son de desarrollo. Las versiones MLX se ejecutaron en un Apple M1 con 16 GB; la version completa en una GPU NVIDIA. Los umbrales de aceptacion se fijaron antes de medir estas versiones (maximo 10 aciertos menos en Decision Bench, 2 en JevBench y 0,01 mas de ECE). En la prueba de confianza, esta version coincidio con el modelo completo en el 98,8 % de las preguntas. Los autores indican que las diferencias entre filas son compatibles con el azar.

Rendimiento y memoria en Apple M1 con 16 GB (mediana por decision):

| Version | Texto corto (170 tokens) | Medio (686 tokens) | Largo (2.549 tokens) | Memoria solo texto | Memoria con imagenes |
|---|---|---|---|---|---|
| MLX 8-bit | 0,87 s | 3,16 s | 12,0 s | 5,0 GB | 10,1 GB |
| MLX 5-bit | 0,89 s | 3,24 s | 12,4 s | 3,8 GB | 8,8 GB |

## Requisitos de hardware

- VRAM/RAM estimada: 5,0 GB para texto solo; 10,1 GB con imagenes en las pruebas del autor; 4,2 GB adicionales de codificador si no se usa `--no-images` (0,8 GB menos).
- Plataforma objetivo: Macs con Apple Silicon mediante MLX; macOS 15 o superior y Python 3.11 o superior.
- GPU probeadas: Apple M1 con 16 GB (unica plataforma indicada para esta version). No se han probado Macs con 8 GB de memoria ni chips mas recientes.
- Cabe en consumer GPU: si, al menos en Apple M1 de 16 GB; el modelo base (no MLX) se ejecuto en una GPU NVIDIA no especificada.
- Despliegue: libreria MLX; servicio local via `python axv_decide_mlx.py serve --model . --port 8000`. Existen versiones GGUF para otros entornos y version MLX 5-bit.
- Latencia medida: 0,87 s (texto corto), 3,16 s (medio) y 12,0 s (2.549 tokens) por decision en M1 de 16 GB. Throughput no disponible.
- Almacenamiento: 4,5 GB de repositorio.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Decision Bench | JevBench | Licencia | Plataforma |
|---|---|---|---|---|---|---|
| AXV-3B-D-MLX-8bit | 3B (nominal, no verificado) | 4.096 tokens | 84,7 % | 72,3 % | Apache-2.0 | MLX / Apple Silicon |
| AXV-3B-D-MLX-5bit | 3B (nominal, no verificado) | 4.096 tokens | 84,9 % | 72,3 % | Apache-2.0 | MLX / Apple Silicon |
| AXV-3B-D completo (16-bit) | 3B (nominal, no verificado) | 4.096 tokens | 84,9 % | 72,7 % | Apache-2.0 | GPU NVIDIA (probeado) |
| AXV-3B-D GGUF | 3B (nominal, no verificado) | 4.096 tokens | No disponible | No disponible | Apache-2.0 | GGUF (incluye razonamiento con calculadora) |

No se dispone de modelos de terceros comparables en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo conversacional: usarlo en una aplicacion de chat produce texto y no probabilidades; hay que invocar el script o el servicio.
- El contexto de 4.096 tokens por pregunta se recorta por el centro si se supera, lo que puede eliminar informacion relevante.
- Los autores advierten que no han probado Macs con 8 GB ni chips Apple mas recientes, por lo que el comportamiento en esos equipos es desconocido.
- Decision Bench guio el entrenamiento y sus resultados son de desarrollo; la model card principal incluye pruebas donde el modelo obtiene puntuaciones bajas.
- El ECE de 0,0609 implica que las probabilidades no son perfectamente calibradas: conviene fijar umbrales arbitrarios altos para automatizacion y derivar el resto a revision.
- No incluye razonamiento con calculadora, capacidad que solo esta en las versiones GGUF.
- La version 8-bit no aporta ventaja de velocidad frente a la 5-bit en las pruebas publicadas, y consume mas memoria.
- Sesgos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: no aplica en la misma medida que en un generativo, pero si hay incertidumbre en la probabilidad asignada a cada opcion.
- Restricciones de licencia: Apache-2.0 permite uso comercial; el archivo NOTICE contiene los creditos que deben conservarse.
- Hay que mantener `decision_config.json` junto al modelo para conservar la calibracion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/AXONVERTEX-AI-RESEARCH/AXV-3B-D-MLX-8bit
- Model card principal (AXV-3B-D): https://huggingface.co/AXONVERTEX-AI-RESEARCH/AXV-3B-D
- Guia de uso (HOWTO): https://huggingface.co/AXONVERTEX-AI-RESEARCH/AXV-3B-D/blob/main/HOWTO.md
- Proyecto en Hugging Face Spaces: https://huggingface.co/spaces/AXONVERTEX-AI-RESEARCH/AXV-3B-D
- Version MLX 5-bit: https://huggingface.co/AXONVERTEX-AI-RESEARCH/AXV-3B-D-MLX-5bit
- Versiones GGUF: https://huggingface.co/AXONVERTEX-AI-RESEARCH/AXV-3B-D-GGUF
- NOTICE (creditos): https://huggingface.co/AXONVERTEX-AI-RESEARCH/AXV-3B-D-MLX-8bit/blob/main/NOTICE
- MLX (repositorio): https://github.com/ml-explore/mlx
- Web AXONVERTEX AI: https://axonvertex.com , https://axonvertex.ai , https://research.axonvertex.dev
