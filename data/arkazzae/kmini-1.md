# Arkazzae/KMINI-1

## Resumen

KMINI-1 (tambien conocido como KMINI 2.4M) es un modelo de clasificacion de intenciones y seleccion de acciones disenado para ejecutarse en microcontroladores, en concreto en un ESP8266EX. Lo desarrolla Arkazzae y se publica bajo licencia MIT. Su funcion es recibir una peticion corta en ingles junto con una lista de etiquetas candidatas, puntuar cada etiqueta y decidir si alguna encaja o si debe abstenerse; las opciones pueden cambiar en cada peticion.

El modelo tiene 2.399.011 parametros y se distribuye como un fichero INT8 de 2.547.200 bytes que el runtime en C lee por bloques desde la flash. En un ESP8266EX a 160 MHz, el buffer de trabajo ocupa 32.688 bytes y el tiempo medio de inferencia con 2 a 6 opciones es de 1,04 s (percentil 95 de 1,45 s; 3,1 s en una prueba aparte con 20 opciones). Es relevante porque demuestra inferencia de un transformer comprimido completamente offline en hardware de menos de 100 KB de RAM util, sin dependencias de red.

Ademas de la seleccion de etiquetas, el proyecto aporta un umbral de aceptacion calibrable (`act`), un instalador por USB para ESP8266EX con 4 MiB de flash y comparativas publicadas frente a modelos de embeddings mucho mayores (Potion Base 2M/8M, MiniLM-L6) sobre el conjunto HINT3 v2.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder con features hasheadas de palabra y caracter, una capa convolucional y una capa de self-attention |
| Parametros totales | 2.399.011 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Hasta 24 palabras por peticion y 8 palabras por etiqueta (limite del runtime) |
| Tipos de cuantizacion | INT8 (fichero de 2.547.200 bytes) |
| Idiomas soportados | Ingles (solo caracteres ASCII, letras y digitos) |
| Licencia | MIT |
| Formato de pesos | Binario propio (`kmini1.bin`), no safetensors ni GGUF |
| Tarea | Zero-shot classification / intent classification / action selection |
| Tamano del repo | 0,0 GB (pesos alojados en el repositorio KMINI-2.4M) |

## Arquitectura y entrenamiento

El encoder combina caracteristicas hasheadas a nivel de palabra y de caracter con una capa convolucional y una unica capa de self-attention; sobre esa representacion se calculan las puntuaciones de cada etiqueta candidata, lo que permite anadir o quitar etiquetas sin reentrenar. El runtime en C carga el fichero INT8 en bloques desde la flash, de modo que el pico de memoria de trabajo se mantiene en torno a 32 KB en el ESP8266EX.

El entrenamiento se hizo en dos fases. En la primera, el modelo aprendio de 4,5 millones de textos cortos en ingles procedentes de GooAQ y C4, ajustandose contra los embeddings de MiniLM-L6. En la segunda, de tarea, se usaron 17.267 peticiones filtradas de CLINC150 y HWU64, 54.487 peticiones sinteticas y un profesor cross-encoder de 33M parametros (destilacion de conocimiento). El fichero de pesos incorpora un umbral de aceptacion almacenado de aproximadamente 0,3938.

## Capacidades

- Clasificacion zero-shot de una peticion corta entre 2 y 32 etiquetas en el firmware liberado (hasta 55 etiquetas en la comparativa de escritorio, que requiere ampliar el limite de array).
- Seleccion de accion con abtencion: devuelve el indice de la mejor opcion (`best`), la probabilidad normalizada de cada etiqueta, la probabilidad de "ningun match" (`none`) y un flag de aceptacion (`act`).
- Rechazo explicito de la lista completa cuando ninguna etiqueta encaja, con umbral ajustable.
- Cambio dinamico del conjunto de etiquetas en cada peticion, sin reentrenamiento.
- Inferencia 100% offline en microcontrolador, sin red ni coprocesador.
- No soporta: extraccion de argumentos (numeros, horas, entidades), peticiones indirectas implicitas, JSON con argumentos tipados, ni tool calling/function calling. Para llamadas JSON con argumentos tipados el autor remite a KMINI-40M.
- Multilingue: no; unicamente ingles en ASCII.

## Casos de uso

- Domotica doméstica offline: un ESP8266 recibe frases como "turn the heating down a bit" y selecciona una accion entre un menu de comandos (bajar temperatura, encender luces, poner temporizador). Encaja porque el modelo cabe en 4 MiB de flash y resuelve la decision en torno a 1 s con 2 a 6 opciones.
- Mandos por voz o texto sin conectividad: integrado tras un ASR ligero o un boton con texto preestablecido, permite que un dispositivo sin Wi-Fi decida la accion localmente; la latencia de 1,04 s de media es compatible con interacciones de una sola orden.
- Clasificacion de tickets o formularios en el borde: en un gateway industrial o un formulario embebido se asignan categorias (por ejemplo, incidencia electrica, fontaneria, acceso) sin enviar el texto a la nube, lo que reduce exposicion de datos.
- Triaje de menus amplios en backend con CPU: con 20 etiquetas el modelo tarda 3,1 s en ESP8266, pero en un servidor modesto se usa para enrutado de intenciones de bajo coste sobre 1.021 peticiones del tipo HINT3, donde obtiene un 50,5% de top-1 frente al 50,3% de MiniLM-L6 (diferencia que el autor considera no concluyente).
- Enrutado con abtencion para acciones sensibles: el flag `act` permite enviar a revision humana o pedir confirmacion cuando la confianza no supera 0,3938 o cuando se sube el umbral a 0,692/0,783 para reducir aceptaciones falsas del 17,10% al 5,08% / 3,03%.
- Prototipado de interfaces conversacionales en hardware educativo: al disponer de runtime en C para host y para ESP8266, sirve para ensenar destilacion, cuantizacion INT8 y despliegue en microcontroladores en un entorno reproducible.
- Filtro previo en microcontroladores conectados a sensores: usar la salida del selector como condicion para despertar un modulo de radio o activar un actuador solo cuando la etiqueta aceptada coincide con una clase autorizada.

## Benchmarks y rendimiento

Resultados publicados por el autor:

| Prueba | Metrica | KMINI-1 INT8 | Potion Base 2M | Potion Base 8M | MiniLM-L6 | Static Retrieval MRL |
|---|---|---:|---:|---:|---:|---:|
| HINT3 v2 (1.021 peticiones, menus de 20 a 55 etiquetas) | Top-1 exacto | 516 (50,5%) | 417 (40,8%) | 493 (48,3%) | 514 (50,3%) | 42,8% |
| Evaluacion propia, menus cortos (16.218 decisiones) | Decision correcta | 14.196 (87,53%) | no disponible | no disponible | no disponible | no disponible |
| Menus sin opcion valida (7.990 casos) | Aceptacion falsa | 1.366 (17,10%) con umbral 0,3938 | no disponible | no disponible | no disponible | no disponible |

Comportamiento segun umbral (evaluacion propia):

| Umbral | Seleccion correcta cuando existe opcion | Aceptacion falsa cuando no existe |
|---:|---:|---:|
| 0,3938 (por defecto) | 92,03% | 17,10% |
| 0,692 | 81,62% | 5,08% |
| 0,783 | 75,72% | 3,03% |

En la comparativa HINT3 el autor advierte que la diferencia de dos peticiones frente a MiniLM-L6 es demasiado pequena para ser concluyente. De las 1.366 aceptaciones falsas, 910 corresponden al dominio bancario.

## Requisitos de hardware

- ESP8266EX a 160 MHz: buffer de trabajo de 32.688 bytes excluyendo pila y firmware; requiere 4 MiB de flash y cristal de 26 MHz. El instalador USB sobrescribe la flash.
- Latencia medida en ESP8266EX: 1,04 s de media y 1,45 s en el percentil 95 con 2 a 6 opciones; 3,1 s con 20 opciones; 0,7 s de verificacion del fichero al arranque.
- PC/host: compilador de C (por ejemplo `cc -O2`), Git y curl; sin GPU. Se recomienda compilar con `-O2`; no hay datos de throughput en CPU.
- Opciones de despliegue: runtime propio en C para host y query sobre el firmware completo, y un instalador web por USB descrito en el proyecto. No hay soporte publicado para vLLM, llama.cpp, Ollama ni TGI, ya que el formato `kmini1.bin` no es estandar.
- No se publican requisitos de VRAM ni soporte para GPU; el modelo esta pensado para microcontroladores y CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento en HINT3 (top-1) | Licencia | Despliegue en MCU |
|---|---|---:|---:|---|---|
| KMINI-1 (2.4M) | 2,4M | 24 palabras por peticion, 8 por etiqueta | 50,5% (516/1.021) | MIT | Si (ESP8266, INT8, runtime C) |
| Potion Base 2M | no disponible | no disponible | 40,8% (417/1.021) | no disponible en la informacion | No publicado |
| Potion Base 8M | no disponible | no disponible | 48,3% (493/1.021) | no disponible en la informacion | No publicado |
| MiniLM-L6 | no disponible | no disponible | 50,3% (514/1.021) | no disponible en la informacion | No publicado |
| Static Retrieval MRL | no disponible | no disponible | 42,8% | no disponible en la informacion | No publicado |

Los modelos de comparacion son modelos de embeddings; la comparativa usa la primera opcion elegida en cada peticion, incluidas aquellas en las que KMINI se abstendria. El menu de 55 etiquetas de PowerPlay11 requirio ampliar el limite de array de la version de escritorio.

## Limitaciones y advertencias

- Solo ingles ASCII: el runtime lee letras y digitos, por lo que textos con acentos, otros alfabetos o emojis no son procesables.
- Limite de entrada: hasta 24 palabras por peticion y 8 por etiqueta; las etiquetas multiples se evaluan por separado.
- No extrae argumentos (numeros, horarios, entidades); la aplicacion debe gestionarlos aparte.
- Peticiones indirectas como "my room feels like a sauna" pueden quedarse sin respuesta.
- Riesgo alto de aceptacion falsa con el umbral por defecto: 17,10% en menus sin opcion valida del conjunto interno, con 910 de 1.366 casos en dominio bancario. El autor recomienda probar el umbral con menus propios y exigir confirmacion en acciones con consecuencias.
- La salida `best` puede devolver un indice aunque `act` indique rechazo: hay que comprobar siempre `act` antes de actuar.
- El firmware liberado admite hasta 32 etiquetas; los menus mas amplios requieren modificar la version de escritorio.
- La muestra HINT3 (1.021 casos) no permite distinguir con fiabilidad a KMINI de un modelo de embeddings de 22M como MiniLM-L6; la ventaja principal es el despliegue en microcontrolador, no la precision.
- Licencia MIT, permisiva para uso comercial, pero el instalador USB sobrescribe la flash del dispositivo: hacer copia de seguridad y verificar antes de instalar.
- La ficha del repositorio tiene 0 descargas y 0 likes en el momento de la consulta; es un proyecto muy reciente (creado el 21 de diciembre de 2026) con validacion limitada fuera del propio autor.

## Enlaces

- Pagina del modelo en Hugging Face: https://huggingface.co/Arkazzae/KMINI-1
- Pesos del modelo (KMINI-2.4M): https://huggingface.co/Arkazzae/KMINI-2.4M/resolve/main/kmini1.bin
- Repositorio de referencia KMINI-40M: https://huggingface.co/Arkazzae/KMINI-40M
- Coleccion KMINI: https://huggingface.co/collections/Arkazzae/kmini-6b353faa421cdd0b89d0387b
- Instalador USB: https://arkazzae.github.io/KMINI/#install
- Runtime C y entrenamiento: https://github.com/Arkazzae/KMINI/tree/main/models/kmini-2.4m
- Receta de entrenamiento: https://github.com/Arkazzae/KMINI/tree/main/models/kmini-2.4m/training
- Paper (PDF): https://arkazzae.github.io/KMINI/KMINI.pdf
- Fuente LaTeX del paper: https://github.com/Arkazzae/KMINI/tree/main/paper
- Licencia MIT: https://github.com/Arkazzae/KMINI/blob/main/LICENSE
- Documentacion de instalacion: https://github.com/Arkazzae/KMINI/blob/main/docs/README.md#install-and-test-over-usb
- Runtime y API en C y serie: https://github.com/Arkazzae/KMINI/blob/main/docs/runtime.md
- Reproduccion comparativa de intenciones: https://github.com/Arkazzae/KMINI/tree/main/comparisons/intent
- Resultados HINT3 en CSV: https://github.com/Arkazzae/KMINI/blob/main/comparisons/intent/hint3.csv
- Recuentos de evaluacion de umbrales: https://github.com/Arkazzae/KMINI/blob/main/paper/thresholds.csv
- Dataset C4: https://huggingface.co/datasets/allenai/c4
- GooAQ: https://github.com/allenai/gooaq
- CLINC150: https://github.com/clinc/oos-eval
- HWU64 (NLU Evaluation Data): https://github.com/xliuhw/NLU-Evaluation-Data
- HINT3 v2: https://github.com/hellohaptik/HINT3/tree/99965c892ea9a6801a87083d3861b0b04c91a4e7/dataset/v2/test
