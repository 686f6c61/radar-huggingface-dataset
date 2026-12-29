# MaxiWb/HiReMRI-PC96

## Resumen
HiReMRI-PC96 es un códec neuronal de compresion de imagen medica desarrollado por AliSajedifar y publicado en el Hub bajo el usuario MaxiWb. Comprime de forma conjunta cuatro contrastes de resonancia magnetica cerebral (t1n, t1c, t2w y t2f) alineados entre si sobre volumenes NIfTI-1 3D de 240 × 240 × 155, en lugar de tratar cada contraste por separado.

La aproximacion combina un modelo de hiperprior 3D que reconstruye un volumen base con dos transformadas residuales que corrigen el error a escalas sucesivamente mas finas, mas una cabeza condicional que predice la probabilidad del segundo residual. Es relevante porque los volumenes de RM multimodales son muy voluminosos y la compresion conjunta de contrastes co-registrados explota la redundancia cruzada, algo que los codecs genericos de imagen no aprovechan.

El peso publicado contiene 11.442.228 parametros aprendidos mas 206.855 elementos en 12 buffers persistentes (11.649.083 valores en total), ocupa unos 46,6 MB en `model.safetensors` y se distribuye junto a un fichero de tablas estaticas de 33.106 bytes. Es un modelo de inferencia, no generativo de proposito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Codec neuronal de imagen 3D con hiperprior, dos transformadas residuales y cabeza de probabilidad condicional (bloques `parent.`, `side4.`, `side2.` y `head.`) |
| Parametros totales | 11.442.228 aprendidos (11.649.083 valores contando 206.855 elementos en 12 buffers persistentes) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de compresion, sin contexto de texto); entrada de 1 × 4 × 32 × 32 × 32 en el ejemplo sintetico y volumenes objetivo de 240 × 240 × 155 |
| Tipos de cuantizacion | No disponible; los pesos se almacenan y ejecutan en FP32 segun el ejemplo de CPU |
| Idiomas soportados | No disponible (no es un modelo linguistico) |
| Licencia | No disponible en la informacion proporcionada |
| Formato de pesos | safetensors (`model.safetensors`, 46.604.892 bytes) mas tablas binarias `pc96-tables-v1.bin` (33.106 bytes) |

Desglose de parametros por prefijo segun la model card:

| Prefijo | Rol | Parametros |
|---|---|---:|
| `parent.` | Analisis conjunto, hiperprior, modelos de entropia y sintesis | 11.243.652 |
| `side4.` | Primera correccion en rejilla latente a cuarto de resolucion | 43.328 |
| `side2.` | Segunda correccion en rejilla latente a media resolucion | 29.376 |
| `head.` | Prediccion de probabilidad condicional del segundo residual | 125.872 |

## Arquitectura y entrenamiento
La arquitectura sigue el esquema de compresion aprendida con hiperprior, adaptado a volumenes 3D multicanal. El modulo `parent.` realiza el analisis conjunto de los cuatro contrastes, modela el prior latente (hiperprior), estima la probabilidad para la codificacion aritmetica y sintetiza la reconstruccion base. Sobre ella actuan dos transformadas residuales, `side4.` sobre una rejilla latente a cuarto de resolucion y `side2.` a media resolucion, y una cabeza `head.` que predice la distribucion condicional del segundo residual. El ejemplo de CPU ejecuta la base con cuantizacion dura sobre un tensor sintetico no nulo de dimensiones 1 × 4 × 32 × 32 × 32 y aplica ambos codificadores y decodificadores residuales con latentes continuos, ademas de ejercitar `head.` con un contexto de 113 canales en la primera pasada de codificacion.

El codec opera sobre volumenes NIfTI-1 XYZ de 240 × 240 × 155 en milimetros, registrados y finitos, en el orden de canales t1n, t1c, t2w, t2f. La cabecera publica v1 sustituye los enlaces historicos de estudio por geometria local, informacion de decodificacion y comprobaciones de integridad. Los cuatro factores de tasa 1.25, 1.125, 1.0 y 0.8 comparten los mismos pesos, y la tasa exacta depende de la entrada. El fichero `pc96-tables-v1.bin` contiene cinco secciones consecutivas con centroides de canal y pasos finos para SIDE4 y SIDE2 (132 bytes cada una), asignacion unity (104 bytes), banco checkerboard (16.432 bytes) y banco de medias fraccionales (16.298 bytes). No se ha publicado informacion sobre el conjunto de entrenamiento, el numero de tokens o de cortes, la composicion del dataset ni el uso de tecnicas de ajuste como RLHF o DPO.

## Capacidades
- Compresion y descompresion conjunta de cuatro contrastes de RM cerebral (t1n, t1c, t2w, t2f) en un unico flujo codificado.
- Codificacion de volumenes NIfTI-1 3D de 240 × 240 × 155 con geometria en milimetros.
- Soporte de cuatro factores de tasa (1.25, 1.125, 1.0, 0.8) con los mismos pesos.
- Reconstruccion en dos etapas con refinamiento residual a cuarto y media resolucion del latente.
- Modelado probabilista de latentes mediante hiperprior y modelo de entropia, compatible con compresion aritmetica.
- Verificacion de integridad mediante SHA-256 de fichero completo y de seccion, con cabecera v1 autodescriptiva.
- Ejecucion en CPU; la model card indica que la cuantizacion y los kernels estan pensados para funcionar en x86-64 con glibc 2.34 o superior y AVX-512 en el host del ejemplo en GPU L4.
- No ofrece generacion de texto, razonamiento, codigo, tool calling, capacidades de agentes ni soporte multilingue.

## Casos de uso
- Archivo hospitalario a largo plazo: los volumenes de RM multimodal se almacenan comprimidos con una tasa controlable (factores 1.25 a 0.8) y se pueden descomprimir sin conexion, lo que encaja con requisitos de retencion prolongada de imagen radiologica.
- Investigacion multitcentro: la compresion conjunta de los cuatro contrastes reduce el coste de transferencia de cohortes en estudios colaborativos, manteniendo la geometria local y las comprobaciones de integridad en la cabecera.
- Integracion en pipelines PACS: el codec acepta NIfTI-1 en milimetros y expone un formato v1 con informacion de decodificacion, lo que permite encapsularlo como paso de archivo antes de almacenar en sistemas de informacion de imagen.
- Reduccion de costes de almacenamiento en modelos de IA medica: antes de entrenar o realizar inferencia sobre grandes colecciones de RM cerebral, la compresion reduce el volumen en disco y el ancho de banda de lectura, con reconstruccion posterior para preprocesado.
- Validacion de calidad de reconstruccion: el cuaderno de ejemplo compara la rebanada original, su reconstruccion y el error absoluto, lo que sirve para auditorias de distorsion antes de liberar datos comprimidos a terceros.
- Experimentos de codificacion aprendida: investigadores de compresion neuronal pueden reutilizar los cuatro modulos y las tablas binarias para evaluar variantes de hiperprior o de refinamiento residual sobre datos sinteticos, sin necesidad de disponer de RM real.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion proporcionada.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible de forma explicita; con 11,44 M de parametros y un ejemplo cuantizado sobre un tensor de 1 × 4 × 32 × 32 × 32, la huella es muy inferior a la de un modelo de lenguaje de tamano equivalente, pero el volumen objetivo de 240 × 240 × 155 eleva la memoria de activaciones.
- GPU recomendadas: NVIDIA L4 es la mencionada en el cuaderno de ejemplo para la ida y vuelta sintetica completa con host AVX-512.
- Cabida en GPU de consumo: no confirmada en la documentacion; por tamano de pesos (46,6 MB) y estructura CNN 3D es probable que quepa en GPU de consumo con 8 GB o mas, aunque no hay datos verificados.
- Opciones de despliegue: el paquete Linux `hiremri` con `hiremri fetch --output weights` y el ejemplo de Python 3.12 con PyTorch 2.9.1+cpu, torchvision 0.24.1+cpu, numpy 1.26.4, compressai 1.2.8 y safetensors 0.8.0. No hay soporte de vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo de lenguaje.
- Latencia y throughput: no disponibles. El repositorio menciona kernels compilados y un flujo compatible con CPU x86-64.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto / resolucion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| HiReMRI-PC96 | Codec neuronal 3D con hiperprior para 4 contrastes de RM | 11,44 M aprendidos | Volumen 240 × 240 × 155 | No disponible | Hub de Hugging Face y repositorio GitHub |
| CompressAI (referencia de la dependencia) | Libreria de codecs neuronales 2D | Variable segun codec | Imagenes 2D | No disponible en esta informacion | Publica en GitHub/PyPI |
| Codecs clasicos de imagen (JPEG 2000, JPEG-LS) | Compresion sin perdida o con perdida no aprendida | No aplica | Imagen 2D, requiere apilar volumenes | Estancia segun implementacion | Ampliamente disponible |

No se dispone de informacion detallada sobre licencias ni sobre metricas comparativas (PSNR, MS-SSIM, tasa tasa-distorcion) de HiReMRI-PC96 frente a alternativas, por lo que no se pueden dar cifras comparativas fiables.

## Limitaciones y advertencias
- La model card no declara licencia; el uso comercial debe consultarse con el autor antes de incorporar el modelo o las tablas binarias a un producto.
- Solo se admite la geometria 240 × 240 × 155 en NIfTI-1 con unidades en milimetros y los cuatro contrastes en el orden exacto t1n, t1c, t2w, t2f; entradas fuera de ese formato no estan soportadas de forma documentada.
- El modelo esta marcado como `inference: false` en su model card, lo que indica que no se distribuye el codigo de entrenamiento; los pesos no son reentrenables con lo publicado.
- La cuantizacion descrita es dura sobre la base y continua en los latentes residuales; no hay informacion sobre cuantizacion a int8 o fp16 ni sobre estabilidad en dichos regimenes.
- Los ficheros codificados contienen informacion derivada de datos clinicos y deben protegerse con las mismas medidas que los datos originales, segun advierte el autor.
- El repositorio y las tablas dependen de un revision fijada con hashes SHA-256; usar revisiones no verificadas puede romper la compatibilidad del flujo v1.
- No es un modelo de lenguaje: no ofrece contexto conversacional, razonamiento, tool calling, agentes ni capacidades multilingues.
- No hay datos publicados de evaluacion (PSNR, tasa media) ni de sesgos; el rendimiento real sobre volumenes clinicos no esta documentado.
- Riesgo de alucinacion en reconstruccion asistida: en un codec con perdida, los detalles finos pueden generarse de forma plausible pero inexacta, lo que exige revision radiologica si el uso es diagnostico.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/MaxiWb/HiReMRI-PC96
- Peso `model.safetensors`: https://huggingface.co/MaxiWb/HiReMRI-PC96/resolve/8d7e10cdde2bcf68036526d1a7b012237aedec06/model.safetensors
- Tablas `pc96-tables-v1.bin`: https://huggingface.co/MaxiWb/HiReMRI-PC96/resolve/8d7e10cdde2bcf68036526d1a7b012237aedec06/pc96-tables-v1.bin
- Configuracion del componente neural: https://huggingface.co/MaxiWb/HiReMRI-PC96/blob/05db64b16fa8fbd027ca8316c71d8eafcdc2b8c3/config.json
- Ejemplo de CPU: https://huggingface.co/MaxiWb/HiReMRI-PC96/blob/05db64b16fa8fbd027ca8316c71d8eafcdc2b8c3/example.py
- Cuaderno de Colab: https://colab.research.google.com/github/AliSajedifar/HiReMRI/blob/v0.2.0/examples/HiReMRI_PC96.ipynb
- Repositorio GitHub: https://github.com/AliSajedifar/HiReMRI
- Guia de inicio rapido: https://github.com/AliSajedifar/HiReMRI/blob/923965963ab3c255e84bd1b2e6c86ab67ea0f3d0/docs/QUICKSTART.md
- Notas de metodo y formato: https://github.com/AliSajedifar/HiReMRI/blob/923965963ab3c255e84bd1b2e6c86ab67ea0f3d0/docs/METHOD.md#pc96-public-v1-stream
- Manifiesto de assets de la v0.2.0: https://github.com/AliSajedifar/HiReMRI/blob/v0.2.0/src/hiremri/assets.json
- Release v0.2.0: https://github.com/AliSajedifar/HiReMRI/releases/tag/v0.2.0
