# Gabriel/diffu-htr-page-prep

## Resumen

`Gabriel/diffu-htr-page-prep` es un paquete de modelos auxiliares para el preprocesado de escaneos de archivo manuscritos, publicado por el usuario Gabriel en Hugging Face. No es un modelo generativo: es una cadena de clasificadores y detectores que preparan una imagen de escaneo antes de pasarla a un lector de reconocimiento de texto manuscrito (HTR), en concreto al lector del mismo autor `Gabriel/diffu-nemotron-parse-htr`, entrenado solo con paginas individuales.

El paquete resuelve tres problemas concretos: decidir que es cada escaneo (una pagina, una doble pagina o un objeto), localizar la linea de pliegue (gutter) para cortar aperturas en paginas individuales y determinar la orientacion de cada pagina. Ademas, incluye clasificadores opcionales para identificar el tipo de pagina. Todo ello entrenado con escaneos del Archivo Nacional de Suecia (Riksarkivet) de los siglos XVII a XX, con etiquetas en sueco.

Es relevante porque el preprocesado afecta directamente al error del lector: segun el autor, leer una apertura sin cortar da un 7,80 % de CER frente al 3,45 % al leer sus dos paginas por separado (7 aperturas con verdad humana), y un 14,1 % frente a un 4,4 % cuando el texto corre en un registro unico a ambos lados del pliegue (27 aperturas). El modelo fue actualizado el 22 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cadena de modelos: CNN de 0,90 M parametros (deteccion de pliegue) sobre miniatura 512 x 384 en gris; CNN de 0,87 M parametros (orientacion) sobre miniatura 512 x 512 en gris; encoder TIPSv2-L/14 (304 M parametros) para tipo de pagina; cabezas de regresion logistica sobre vectores DINOv3 y TIPSv2 para clasificacion opcional |
| Parametros totales | No disponible como cifra unica; componentes: 0,90 M + 0,87 M + 304 M (y backbones externos DINOv3/TIPSv2 para los clasificadores) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible (modelos de vision, no de lenguaje) |
| Tipos de cuantizacion | No disponible; pesos en safetensors (y `heads/*.npz` para las cabezas de regresion logistica) |
| Idiomas soportados | Sueco (`sv`) |
| Licencia | no disponible |
| Formato de pesos | safetensors (`.safetensors`), `heads/*.npz`, repo de 0,6 GB |

## Arquitectura y entrenamiento

El paquete combina cuatro piezas independientes. La deteccion de pliegue usa una CNN de 0,90 M parametros que opera sobre una miniatura en gris de 512 x 384 junto con la forma del escaneo, y decide si el escaneo es una apertura (`gutter_score`) y donde esta el pliegue (`gutter_x`, como fraccion del ancho). La orientacion usa una CNN de 0,87 M parametros sobre una miniatura en gris de 512 x 512 que predice giros de 0, 90, 180 o 270 grados con su probabilidad (`turn_p`). Ambas corren en CPU.

El clasificador opcional de tipo de escaneo usa cabezas de regresion logistica sobre vectores de DINOv3 y TIPSv2 (`table.npz`, `kind.npz`, `layout.npz`, 0,2 MB). El identificador de tipo de pagina usa un encoder TIPSv2-L/14 (304 M parametros, 608 MB) entrenado adicionalmente sobre 75.528 paginas. Segun la model card, las redes nuevas de diciembre de 2026 se entrenaron con 20.300 escaneos y 9.400 paginas juzgadas manualmente una a una, seleccionadas en su mayoria donde las redes anteriores mostraban inseguridad. No se indica numero de tokens ni uso de RLHF/DPO (no aplica a un modelo de vision).

## Capacidades

- Clasificacion de escaneos de archivo: distingue `two` (dos paginas), `account` (un titulo sobre ambas paginas, cada una con sus filas), `across` (tabla que cruza de izquierda a derecha), `loose` (hoja suelta sobre el pliegue), `one` (pagina u hoja unica) y `card` (portada, lomo, tarjeta de titulo o de objetivo).
- Deteccion de la linea de pliegue en aperturas y corte automatico en dos paginas individuales.
- Deteccion de orientacion con giros de 0, 90, 180 y 270 grados, aplicando el giro solo a partir de `--turn-from` (0,9 por defecto).
- Clasificacion opcional del contenido: tipo de tabla (`table`), tipo de escritura (`kind`) y disposicion (`layout`).
- Identificacion del tipo de pagina entre once clases (`page_kind`) y probabilidad de que la pagina contenga lista, rejilla o tabla pequena (`page_table_p`).
- Salida en JSON por pagina y en imagenes JPEG recortadas y enderezadas.
- API en Python (`Gutter`, `Orientation`, `PageKinds`, `Classifier`, `prepare`) y pipeline distribuido con Ray Data hasta un servidor vLLM del lector.

## Casos de uso

- Digitalizacion masiva de fondos de archivo: el pipeline corta aperturas en dos paginas y las endereza antes de pasarlas al lector HTR, reduciendo el CER de forma medible (7,80 % a 3,45 % en aperturas leidas sin cortar frente a cortadas).
- Procesado por lotes sobre tablas Lance: `ray_pipeline.py` encadena clasificacion, preparacion y lectura desde una tabla de escaneos a una tabla de paginas, con commit cada N paginas, util para fondos de decenas de miles de imagenes.
- Filtrado previo de calidad en proyectos de transcripcion: los campos `scan_kind` y `page_kind` permiten descartar o derivar tarjetas, portadas y hojas sueltas antes de gastar GPU en el lector.
- Reconstruccion de tablas que cruzan de pagina: las clases `across` y `account` avisan de que las dos mitades deben leerse por separado y unirse despues, evitando transcripciones partidas.
- Normalizacion de orientacion en escaneos historicos: corrige giros de 90, 180 o 270 grados con umbral configurable para evitar giros erroneos.
- Clasificacion de contenido archivistico: las cabezas sobre DINOv3 y TIPSv2 etiquetan tipo de tabla, tipo de escritura y disposicion de la apertura, utiles para catalogacion y busqueda.
- Integracion en servidores de inferencia existentes: el pipeline con Ray Data enlaza con servidores vLLM que sirven el lector, de modo que la preparacion se ejecuta en CPU sin competir por GPU con el reconocimiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo aporta medidas de error del lector con y sin preparacion: 7,80 % de CER sin cortar frente a 3,45 % cortada (7 aperturas con verdad humana) y 14,1 % frente a 4,4 % cuando el texto corre en un registro unico sobre ambas paginas (27 aperturas).

## Requisitos de hardware

- Deteccion de pliegue y orientacion: CPU; los pesos ocupan 3,6 MB y 3,5 MB respectivamente.
- Clasificador opcional (cabezas sobre DINOv3 y TIPSv2): en la practica requiere GPU por los dos backbones; las cabezas suman 0,2 MB. DINOv3 esta restringido (gated) y se necesita acceso a `facebook/dinov3-vitl16-pretrain-lvd1689m`.
- Identificador de tipo de pagina (TIPSv2-L/14, 304 M parametros, 608 MB): en la practica GPU; ejecuta el codigo de `google/tipsv2-l14` fijado a una revision.
- Repo completo: 0,6 GB en disco.
- Despliegue: script `page_prep.py` en linea de comandos, API de Python y `ray_pipeline.py` con Ray Data 2.59.0, lance-ray 0.5.0, pylance 13.0.0 y servidores vLLM para el lector.
- Latencia y throughput: no disponibles en la informacion proporcionada; el coste dominante en el modo completo son los backbones DINOv3 y TIPSv2 en GPU.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de preprocesado de escaneos historicos con los que contrastar parametros, contexto, rendimiento o licencia.

## Limitaciones y advertencias

- Dominio restringido: entrenado con escaneos del Archivo Nacional de Suecia de los siglos XVII a XX; el comportamiento fuera de ese tipo de material no esta documentado.
- Idioma: las etiquetas y el ambito son en sueco; no hay soporte declarado para otros idiomas.
- Licencia no disponible: no se puede confirmar el uso comercial; conviene consultar al autor antes de produccion.
- Dependencias con restricciones: el clasificador opcional requiere acceso a un modelo gated de DINOv3 y ejecuta codigo de TIPSv2 fijado a una revision concreta.
- Umbrales: el giro solo se aplica desde `turn_p` de 0,9 por defecto y la lectura de tablas se recomienda desde `page_table_p` de 0,3; valores mal ajustados producen giros o derivaciones erroneas.
- Riesgo de clasificacion erronea en los tipos minoritarios (`card`, `loose`, `across`, `account`); las probabilidades se exponen en la salida para permitir revision.
- Las mitades de `across` y `account` deben unirse tras la lectura; no hacerlo produce transcripciones incompletas.
- Repositorio recien creado (16 de diciembre de 2026) con 0 descargas y 0 likes: sin validacion externa publica.

## Enlaces

- Hugging Face: https://huggingface.co/Gabriel/diffu-htr-page-prep
- Lector al que precede: https://huggingface.co/Gabriel/diffu-nemotron-parse-htr
- Backbone DINOv3 (acceso restringido): https://huggingface.co/facebook/dinov3-vitl16-pretrain-lvd1689m
- Encoder TIPSv2: https://huggingface.co/google/tipsv2-l14
