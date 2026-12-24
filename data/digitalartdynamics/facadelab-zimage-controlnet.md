# digitalartdynamics/facadelab-zimage-controlnet

## Resumen
FacadeLab Z-Image ControlNet es una copia cuantizada a int8 de un archivo del ControlNet Union 2.1 de Z-Image Turbo, desarrollado originalmente por alibaba-pai. La modificacion la firma Digital Art Dynamics con el proposito de servir de motor de generacion de imagenes para su producto FacadeLab Studio, orientado a la produccion de mapas de fachada con ControlNet en tarjetas graficas de 12 o 16 GB de VRAM.

El archivo base es la variante de 8 pasos (identificada como 2602) que combina el modelo de difusion Z-Image Turbo con un ControlNet de tipo Union, es decir, un unico bloque de control capaz de aceptar varias modalidades de condicionamiento. El cambio introducido por FacadeLab es acotado: 136 capas Linear se convierten a int8 mediante optimum-quanto (pesos qint8 congelados) y el resto de capas se mantiene en bf16. El resultado es un peso de 3,765,200,736 bytes (3.8 GB) en un unico safetensors.

Es relevante porque demuestra un patron de reutilizacion muy practico para equipos con GPUs de consumo: cuantizar solo las capas Lineales del bloque ControlNet reduce el requisito de memoria sin tocar el resto del pipeline ni reentrenar nada. Conviene senalar que no es un lanzamiento oficial del autor original y que el autor no lo respalda.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusion Z-Image Turbo con ControlNet Union (condicionamiento multimodal unificado); no se detalla el backbone en la informacion disponible |
| Parametros totales | No disponible (el repo contiene un solo archivo de 3,765,200,736 bytes) |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | int8 (qint8 congelado via optimum-quanto en 136 capas Linear) + bf16 en el resto |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (un unico archivo) |

## Arquitectura y entrenamiento
La pieza es la variante ControlNet Union 2.1 de Z-Image Turbo, distribuida por alibaba-pai bajo licencia Apache 2.0. El archivo original utilizado es `Z-Image-Turbo-Fun-Controlnet-Union-2.1-2602-8steps.safetensors` (revision `5155fc56d17821007d6f62ac192c09e0f0e72016`, sha256 `d1251cc7bc3486bc61d25c3be498ef394c31c85ddf4ee9137d2e933411f4a689`). La denominacion "8 steps" indica una configuracion pensada para pocos pasos de denoising, y "Union" indica que un mismo adaptador cubre varios tipos de control (tipicamente edge, depth o pose, aunque la informacion disponible no enumera cuales).

La modificacion realizada es exclusivamente de cuantizacion: 136 capas Linear se convierten a int8 con optimum-quanto en modo de pesos qint8 congelados, y todas las demas capas permanecen en bf16 sin alterar. No hay datos de entrenamiento, dataset, tokens, RLHF ni DPO en la informacion disponible; se trata de un artefacto derivado de un modelo ya entrenado. El archivo final pesa 3,765,200,736 bytes y tiene sha256 `de67c047ad8b251c67c3f34519c0f57a2bba3acf1346f8d00be3499f7a926c5a`.

## Capacidades
- Generacion de imagenes condicionada por ControlNet: el adaptador Union permite control espacial de la composicion a partir de mapas de control.
- Ejecucion en 8 pasos de denoising, adecuada para pipelines de baja latencia.
- Ajuste de memoria: la cuantizacion int8 de las capas Linear reduce el pico de VRAM para GPUs de 12 y 16 GB.
- Integracion como motor generativo dentro de un producto cerrado (Z-Image engine de FacadeLab Studio, orientado a mapas de fachada).
- No se dispone de informacion sobre tool calling, agentes, capacidad multilingue, audio o vision. No hay datos de evaluacion publicados por el autor de la copia.

## Casos de uso
- Generacion de alzados y mapas de fachada: el ControlNet Union fija la geometria del edificio y el modelo genera acabados, materiales y vegetacion respetando esa estructura, que es el proposito declarado de FacadeLab Studio.
- Previsualizacion arquitectonica rapida: con 8 pasos de denoising y un archivo de 3.8 GB, se pueden producir variantes de una fachada en una workstation con GPU de 12 o 16 GB sin recurrir a un servidor.
- Prototipado de assets para visualizacion urbana: se emplea el control espacial para mantener coherencia entre planos y vistas consecutivas de un mismo inmueble.
- Integracion en herramientas de escritorio o instalaciones locales: al ser un unico safetensors con licencia Apache 2.0, encaja en distribuciones que no pueden depender de APIs en la nube.
- Base para cuantizaciones adicionales: al estar las capas Linear ya en int8, sirve como punto de partida para experimentar con formatos de 4 bits sin partir del modelo completo.
- Reproduccion interna del pipeline de FacadeLab: el sha256 y la revision del archivo base permiten fijar el artefacto exacto en un entorno de CI para regenerar resultados deterministas.
- Diego Diego: caso no disponible (no hay datos de evaluacion ni de rendimiento que respalden este uso).

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. El autor de la modificacion no aporta metricas comparativas entre la version int8 y el original bf16, ni valores de FID, CLIP score o latencia.

## Requisitos de hardware
- El objetivo declarado es ejecutar en GPUs de 12 o 16 GB de VRAM; el archivo pesa 3,765,200,736 bytes (3.8 GB) en disco.
- VRAM estimada de inferencia: no disponible de forma explicita; el rango declarado por el autor es 12-16 GB.
- GPUs de consumo compatibles: cualquier tarjeta con 12 GB o mas, como serie RTX 3060 12 GB, RTX 4070 Ti, RTX 4080 o RTX 4090.
- GPUs de datacenter: compatible en terminos de capacidad con A100, H100 y L40S; no se indican optimizaciones especificas.
- Opciones de despliegue: al ser un unico safetensors, encaja en pipelines de difusion basados en PyTorch; no se confirma soporte para llama.cpp, Ollama o TGI (no aplica a modelos de imagen). El uso de optimum-quanto como formato de cuantizacion condiciona la libreria de carga.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / pasos | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| FacadeLab Z-Image ControlNet int8 (esta ficha) | No disponible | 8 pasos | int8 + bf16 | Apache 2.0 | Hugging Face, copia no oficial |
| alibaba-pai/Z-Image-Turbo-Fun-Controlnet-Union-2.1 (base) | No disponible | 8 pasos (variante 2602) | bf16 | Apache 2.0 | Hugging Face, oficial |
| Otras variantes ControlNet Union | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de rendimiento que permitan una comparativa cuantitativa; la unica diferencia documentada frente al modelo base es la cuantizacion int8 de 136 capas Linear.

## Limitaciones y advertencias
- No es un lanzamiento oficial de alibaba-pai y el autor original no lo respalda.
- La cuantizacion int8 puede degradar la calidad de la generacion frente a la version bf16; la model card no reporta mediciones de esa perdida.
- No hay datos de evaluacion, benchmarks ni pruebas de calidad.
- Modelo orientado a un caso de uso concreto (mapas de fachada); su comportamiento fuera de ese dominio no esta documentado.
- Idiomas, sesgos y riesgos de alucinacion no aplican en el sentido habitual de un LLM, pero no se documenta el conjunto de datos de entrenamiento subyacente, por lo que los sesgos visuales del modelo base son desconocidos.
- Licencia Apache 2.0: permite uso comercial con atribucion; conservar el archivo `LICENSE` y la atribucion a alibaba-pai y a Digital Art Dynamics.
- Dependencia tecnica de optimum-quanto para cargar los tensores qint8; un entorno sin esa libreria no podra interpretar el archivo.
- Repo con 0 descargas y 0 likes en el momento de la consulta, creado el 23 de diciembre de 2026; la adopcion y el soporte son inexistentes.
- No se indica que el archivo incluya el resto del pipeline (VAE, text encoder); es un unico safetensors de ControlNet, por lo que requiere el pipeline Z-Image Turbo completo aparte.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/digitalartdynamics/facadelab-zimage-controlnet
- Modelo base: https://huggingface.co/alibaba-pai/Z-Image-Turbo-Fun-Controlnet-Union-2.1
- Revision del archivo base: 5155fc56d17821007d6f62ac192c09e0f0e72016
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- optimum-quanto (libreria de cuantizacion): https://github.com/huggingface/optimum-quanto
