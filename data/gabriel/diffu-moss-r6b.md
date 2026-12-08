# Gabriel/diffu-moss-r6b

## Resumen

diffu-moss-r6b es un ajuste fino completo del transformador de difusión (DiT) de MOSS-Image-Base, desarrollado por el usuario Gabriel en el marco del proyecto diffu (repositorio diffu2). Su funcion no es la generacion de imagenes generica, sino la sintesis de paginas completas de archivo manuscrito sueco de los siglos XVI a XIX, concebidas como datos de entrenamiento para reconocimiento de escritura manual a nivel de pagina (HTR, handwritten text recognition). El modelo recibe una plantilla de maquetacion (fichero PAGE/ALTO o cajas de lineas en JSON), el texto que debe escribirse y una pagina de muestra, y devuelve una imagen de pagina junto con sus etiquetas ALTO y PAGE exactas.

Tecnicamente se trata de un fine-tune del DiT de MOSS-Image-Base, con 5.082.308.608 parametros totales segun los pesos en safetensors, y se distribuye unicamente el DiT (10,2 GB en bfloat16, 462 tensores); el codificador de texto, el tokenizer, el VAE y el scheduler son los originales de MOSS-Image-Base. La version actual (9 de noviembre de 2026) corresponde a la "run B", entrenada sobre la totalidad del ground truth (54 colecciones, 203 volumenes) en el supercomputador Leonardo durante 7.000 pasos con 16 muestras por paso, usando los pesos promediados por EMA.

Su relevancia radica en que aborda un cuello de botella clasico del HTR historico: la escasez de pares pagina-imagen/transcripcion alineados a nivel de pagina. Al generar paginas sinteticas con etiquetas exactas y control sobre maquetacion, texto y aspecto del papel y la tinta, permite aumentar datos de entrenamiento de forma controlada para sistemas de transcripcion de archivos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DiT (diffusion transformer) de MOSS-Image; implementacion `diffu_moss.transformer.MossTransformer` |
| Parametros totales | 5.082.308.608 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de difusion; no aplica contexto de texto) |
| Tipos de cuantizacion | MXFP8 (cuantizacion al cargar en GPU Blackwell); pesos originales en bfloat16 |
| Idiomas soportados | sueco (sv) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bfloat16, 462 tensores, 10,2 GB); repo de 20,3 GB |

## Arquitectura y entrenamiento

El modelo es un transformer de difusion (DiT) que opera sobre tokens de imagen, con el mismo esquema de nombres y formas que el DiT de MOSS-Image-Base. La inferencia sigue la receta de MOSS-Image: aproximadamente 1 MP de resolucion, 50 pasos, guidance 3, shift 5 y salto del bloque 22 en la pasada incondicional. Sobre esa base, diffu anade una tercera pasada de "reference guidance" (valor 2) hacia la pagina de muestra, que condiciona el aspecto del papel y la tinta; con muestras en microfilm gris produce paginas grises de forma fiable. El modelo lee un prompt de tipo MOSS Layout (un elemento de texto por linea, con su texto exacto y su caja) y recibe la pagina de muestra como tokens de imagen adicionales.

El entrenamiento se realizo sobre el ground truth completo de escritura manuscrita de archivo sueco del proyecto diffu, a aproximadamente 1 MP: 143.379 filas de entrenamiento (paginas completas y dos ventanas de lineas completas por pagina) procedentes de 54 colecciones y 203 volumenes, cada una emparejada con una pagina de muestra del mismo volumen; el 10 % de los volumenes (11.920 filas) quedo reservado para validacion. El corpus cubre registros judiciales, cancillerescos, eclesiasticos, policiales, mineros, militares y de viajes, de los siglos XVI a XIX. Las formas de prompt fueron: solo la pagina de muestra (60 %), la muestra con el aspecto descrito en palabras (20 %) y sin muestra (20 %); ningun prompt nombra archivo, anos ni mano concreta. El autor documenta un defecto en la construccion del conjunto (detectado el 11 de noviembre de 2026 y corregido en ejecuciones posteriores) que ligo cada forma de prompt a un tipo de fila: la forma "solo muestra" se entreno unicamente con ventanas (86.027 ventanas, ninguna pagina completa). Los pesos publicados son la media movil exponencial (decay 0,999) en el paso 7.000, tras 7.000 pasos de 16 muestras.

## Capacidades

- Generacion de imagenes de paginas completas de manuscrito historico sueco (siglos XVI-XIX) a partir de una maquetacion y un texto.
- Respeto de la maquetacion: acepta plantillas PAGE/ALTO o cajas de lineas en JSON y coloca cada linea de texto en su caja correspondiente.
- Transferencia de aspecto: la pagina de muestra condiciona papel, tinta y apariencia general (por ejemplo, muestras en microfilm gris producen paginas grises).
- Salida etiquetada: genera la imagen JPEG junto con sus etiquetas ALTO y PAGE exactas, listas para entrenamiento de HTR.
- Tres formas de prompt: solo muestra, muestra con aspecto descrito en palabras y sin muestra.
- Generacion de datos sinteticos de entrenamiento para reconocimiento de escritura manual a nivel de pagina.
- Ejecucion en precision MXFP8 en GPU Blackwell, con compilacion de bloques.
- Exportacion al formato oficial de MOSS-Image para SGLang Diffusion mediante `diffu-moss-export-hf` y el plugin `diffu_sglang_moss`.
- No soporta tool calling, agentes, vision general ni audio: es un modelo text-to-image especializado.

## Casos de uso

- Aumento de datos para HTR de archivos suecos: generar miles de paginas sinteticas con transcripcion exacta a partir de maquetaciones reales y textos de dominio, para ampliar el conjunto de entrenamiento de sistemas de transcripcion alli donde faltan pares pagina-transcripcion.
- Simulacion de colecciones completas: usando como plantilla los ficheros PAGE/ALTO de un volumen y como muestra una pagina del mismo volumen, producir paginas coherentes en papel, tinta y escala de escritura con las del fondo original.
- Reproduccion de condiciones de digitalizacion: con `reference_guidance` 2 y una muestra de microfilm en gris, generar paginas con el mismo aspecto degradado, utiles para entrenar modelos robustos a digitalizaciones de baja calidad.
- Pruebas de estres de motores de layout: generar paginas con maquetaciones concretas (numero y posicion de lineas) para evaluar la deteccion de lineas y regiones de sistemas OCR/HTR.
- Creacion de corpus de investigacion controlados: variar el texto manteniendo la maquetacion y el aspecto para estudiar el efecto de la cantidad y diversidad de datos sinteticos en el rendimiento del HTR.
- Prototipado de visores y herramientas de archivo: producir imagenes de pagina de ejemplo con etiquetas ALTO/PAGE validas para probar visores, pipelines de indexacion o interfaces de transcripcion sin depender de escaneos reales.
- Docencia y divulgacion sobre paleografia: generar facsimiles sinteticos de registros judiciales, eclesiasticos o mineros con el texto conocido, para ejercicios de lectura y transcripcion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card incluye curvas de Tensorboard (perdida, norma del gradiente, tasa de aprendizaje, tiempo por paso, memoria y perdida de validacion por forma de prompt cada 500 pasos), pero no se proporcionan cifras concretas de evaluacion comparativa.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos del DiT en bfloat16 ocupan 10,2 GB; a ello se suman el codificador de texto, el tokenizer, el VAE y el scheduler de MOSS-Image-Base, por lo que se requiere una GPU con holgura por encima de los 10,2 GB (cifra exacta total no disponible).
- GPU recomendadas: el entrenamiento de la run B se realizo en el supercomputador Leonardo; la primera version se entreno en una DGX Spark. En GPU Blackwell el DiT puede ejecutarse en MXFP8 con `{"precision": "mxfp8", "compile_blocks": true}`, lo que reduce los requisitos de memoria respecto a bfloat16.
- GPU de consumo: no se dispone de datos confirmados sobre ejecucion en GPUs de consumo; el tamano de los pesos (10,2 GB solo el DiT) hace que las tarjetas con 16 GB o menos sean ajustadas, y no hay informacion publicada al respecto.
- Opciones de despliegue: el flujo principal es diffu (comandos `diffu-moss-init`, `diffu-run`, `diffu-generate`), con soporte de ejecucion en cluster Ray o KubeRay; tambien SGLang Diffusion mediante `diffu-moss-export-hf` y el plugin `diffu_sglang_moss`. No se menciona soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. La configuracion recomendada es de 50 pasos de muestreo con guidance 3, shift 5 y reference guidance 2, lo que implica al menos tres pasadas por pagina.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| diffu-moss-r6b | 5.082.308.608 | no aplica | Texto a pagina de manuscrito historico sueco con etiquetas ALTO/PAGE | Apache 2.0 | Hugging Face (96 descargas, 1 like) |
| MOSS-Image-Base (OpenMOSS-Team) | no disponible | no aplica | Texto a imagen generica | no disponible en la informacion | Hugging Face |
| Alternativas especificas de sintesis de manuscritos | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks ni de otros modelos especializados comparables en la informacion proporcionada; la comparacion con MOSS-Image-Base es de dependencia (es su modelo base y aporta codificador de texto, VAE y scheduler), no de rendimiento.

## Limitaciones y advertencias

- La muestra no fija la escritura: la model card indica explicitamente que la pagina de referencia condiciona papel, tinta y aspecto, pero no la mano que escribe.
- Defecto de entrenamiento documentado: un fallo en la construccion del conjunto (detectado el 11 de noviembre de 2026) ligo la forma de prompt "solo muestra" exclusivamente a ventanas de lineas, sin paginas completas; esto puede afectar a la calidad al generar paginas completas con esa forma de prompt.
- Ambito linguistico y temporal estrecho: solo sueco y registros de los siglos XVI a XIX; no es un modelo multilingue ni de proposito general.
- Solo se distribuye el DiT: requiere descargar MOSS-Image-Base en una revision concreta y usar el codigo de diffu para la inferencia; no es un pipeline autonomo de diffusers al uso.
- Riesgo de alucinacion: al ser un modelo generativo, el texto dibujado puede no coincidir exactamente con el solicitado; las etiquetas ALTO/PAGE se generan a partir de la maquetacion, por lo que conviene validar la fidelidad de la imagen antes de usarla como ground truth.
- Licencia Apache 2.0: permite uso comercial, pero deben respetarse las condiciones de la licencia del modelo base MOSS-Image-Base (no detalladas en la informacion disponible).
- Uso previsto acotado a generacion de datos sinteticos para HTR; no debe emplearse para generar documentos que puedan confundirse con registros reales.
- Requisitos de memoria no triviales (10,2 GB solo el DiT en bfloat16) y flujo de inferencia con multiples pasadas, lo que limita su uso en entornos con GPUs modestas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Gabriel/diffu-moss-r6b
- Modelo base MOSS-Image-Base: https://huggingface.co/OpenMOSS-Team/MOSS-Image-Base
- Repositorio diffu: https://github.com/Borg93/diffu2
- Documentacion de inferencia de diffu: docs/INFERENCE.md del repositorio diffu2 (secciones 5 y 13)
- Curvas de entrenamiento: carpeta `tensorboard/` del repositorio del modelo (pestana "Training metrics")
- No se han encontrado en la busqueda web otros enlaces relevantes (papers, blogs o demos) relacionados con este modelo.
