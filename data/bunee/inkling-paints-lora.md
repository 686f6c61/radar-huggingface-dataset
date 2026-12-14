# bunee/inkling-paints-lora

## Resumen

Inkling Paints es un adaptador LoRA desarrollado por el usuario bunee sobre el modelo base `thinkingmachines/Inkling-2-Mini`, orientado a la generacion de imagenes en formato SVG con estetica de acuarela. El adaptador no genera mapas de bits, sino que el modelo escribe directamente formas y colores en SVG, y seis filtros de pincel predefinidos (`swatch`, `wet`, `bleed`, `grain`, `dry`, `paper`) anaden la textura de acuarela al resultado renderizado. Fue creado para la competicion White Circle Halo, en la pista `ft-inkling`.

Tecnicamente se trata de un LoRA de rango 16 y alpha 32 aplicado unicamente a las capas de atencion, entrenado mediante SFT con la herramienta Halo sobre una unica GPU H200 durante 63 pasos (aproximadamente 25 minutos). El conjunto de entrenamiento son 500 pinturas generadas por el propio modelo base, seleccionadas entre 16 intentos por prompt mediante un scorer independiente basado en LAION CLIP ViT-L/14, distinto del scorer de evaluacion.

La relevancia del adaptador es acotada pero concreta: mejora la tasa de exito en la generacion de SVG validos (del 92% al 96%) y aumenta ligeramente la similitud semantica entre imagen renderizada y prompt. El autor es explicito al senalar que no anade nueva capacidad de pintura, sino que hace mas reconocible el sujeto y reduce los fallos de renderizado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer, solo capas de atencion |
| Parametros totales | no disponible (adaptador LoRA r 16, alpha 32) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo base) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (PEFT) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 16 y alpha 32 aplicado exclusivamente a las capas de atencion del modelo base `thinkingmachines/Inkling-2-Mini`. El entrenamiento se realizo con Halo (LoRA SFT) sobre una H200, con 63 pasos y unos 25 minutos de duracion. El dataset, `bunee/inkling-paints-data`, consta de 500 pinturas generadas por el propio modelo base: para cada prompt se generaron 16 intentos y se conservo el mejor segun un scorer de seleccion basado en LAION CLIP ViT-L/14, deliberadamente distinto del scorer de evaluacion (SigLIP 2) para evitar sobreajuste a la metrica.

La innovacion principal no esta en la arquitectura del adaptador, sino en el enfoque de generacion: el modelo emite codigo SVG con formas y colores, y la textura de acuarela se obtiene aplicando seis filtros de pincel predefinidos (`swatch`, `wet`, `bleed`, `grain`, `dry`, `paper`) sobre el SVG renderizado. La revision del modelo base empleada es `5703cc202c340ac1bfcaa761345d5fd4cfc1d21c`.

## Capacidades

- Generacion de imagenes en formato SVG a partir de prompts de texto cortos.
- Produccion de ilustraciones con estetica de acuarela: lavados translucidos, bordes suaves e irregulares, paleta reducida, espacio vacio y un sujeto claro.
- Emision de codigo SVG estructurado (formas y colores) que se renderiza con filtros de pincel predefinidos.
- Mayor tasa de SVG validos frente al modelo base (96% frente a 92% de media).
- Capacidad de razonamiento y generacion de texto heredada del modelo base (no es el foco del adaptador).
- Soporte de tool calling, agentes o modo thinking: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Generacion de ilustraciones para articulos y blogs: el adaptador produce SVG vectoriales con estetica de acuarela que escalan sin perdida y pesan poco, adecuados para cabeceras y figuras editoriales.
- Prototipado rapido de iconografia y motivos decorativos: a partir de un prompt corto se obtiene un SVG editable con formas y colores separados, facil de retocar a mano.
- Creacion de assets para interfaces web: al ser SVG, los resultados se integran directamente en HTML/CSS y se pueden recolorear o animar sin regenerar la imagen.
- Exploracion creativa y variaciones: con temperatura 0.7 y top_p 0.95 se generan variantes de un mismo sujeto para iterar sobre una direccion artistica.
- Generacion de material para impresion de bajo coste: la estetica de papel crema y grano encaja en tarjetas, portadas y pequenos formatos.
- Evaluacion de pipelines de generacion vectorial: el repositorio incluye un script de evaluacion (`examples/inkling_paints/eval_paints.py`) que permite medir similitud prompt-imagen con SigLIP 2 y tasa de exito, util para comparar adaptadores o configuraciones.

## Benchmarks y rendimiento

Evaluacion sobre 150 prompts reservados, 3 semillas por prompt, temperatura 0.7, top_p 0.95, thinking desactivado y hasta 7.168 tokens nuevos. La puntuacion es 100 x coseno de SigLIP 2 (so400m-patch14-384) entre la imagen renderizada y su prompt, con valor 0 si el SVG falla alguna comprobacion (ausente, demasiado largo, no renderiza, en blanco o plano, elementos no permitidos).

| Modelo | Semilla 0 | Semilla 1 | Semilla 2 | Media | Tasa de exito (media) |
|---|---|---|---|---|---|
| Inkling-2-Mini | 12,96 | 12,75 | 12,67 | 12,80 | 92% |
| + este adaptador | 13,25 | 12,96 | 13,48 | 13,23 | 96% |

La mejora es modesta en similitud semantica (+0,43 puntos de media) y mas clara en tasa de exito (+4 puntos porcentuales). El autor indica que el adaptador no anade nueva habilidad de pintura.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; depende del modelo base `Inkling-2-Mini`, cuyas especificaciones no se detallan.
- GPU recomendadas: el entrenamiento se realizo en una unica H200; para inferencia no se especifican requisitos.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: PEFT sobre el modelo base; el script de evaluacion del repositorio Halo permite cargar el adaptador mediante `--adapter`. No se documentan opciones como vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles. La generacion permite hasta 7.168 tokens nuevos por imagen, lo que condiciona el tiempo de respuesta.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye otros adaptadores o modelos comparables de generacion de SVG con estetica de acuarela, ni datos de alternativas sobre el mismo modelo base.

## Limitaciones y advertencias

- El propio autor senala que la mejora es modesta y que el adaptador no anade nueva habilidad de pintura; solo hace mas reconocible el sujeto y reduce fallos.
- La galeria completa incluye prompts en los que el resultado empeoro respecto al modelo base.
- Dependencia estricta del modelo base `thinkingmachines/Inkling-2-Mini` en la revision `5703cc202c340ac1bfcaa761345d5fd4cfc1d21c`; otras revisiones pueden alterar el comportamiento.
- Riesgo de SVG invalidos o no renderizables: aunque la tasa de exito sube al 96%, persiste un 4% de fallos (SVG ausente, demasiado largo, en blanco o con elementos no permitidos).
- Entrenado sobre 500 imagenes autogeneradas por el modelo base, lo que puede limitar la diversidad estilistica y arrastrar sesgos del modelo original.
- Idiomas soportados no documentados; el comportamiento con prompts en castellano no esta verificado.
- Licencia apache-2.0, que permite uso comercial, pero conviene verificar la licencia del modelo base y de los filtros de pincel incluidos.
- Sin descargas ni likes en el momento de la consulta; proyecto de competicion sin validacion externa independiente.

## Enlaces

- Hugging Face: https://huggingface.co/bunee/inkling-paints-lora
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Dataset: https://huggingface.co/datasets/bunee/inkling-paints-data
- Repositorio Halo: https://github.com/whitecircle/halo
- Codigo y evaluacion (rama `work`): https://github.com/handshek/halo
