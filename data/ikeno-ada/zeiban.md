# ikeno-ada/zeiban

## Resumen
zeiban (税番) es un modelo pequeno de clasificacion de texto que predice codigos arancelarios a partir de la descripcion de un producto (nombre, material, categorias, descripcion). Lo desarrolla el autor ikeno-ada y se publica en Hugging Face bajo el identificador `ikeno-ada/zeiban`. No es un modelo generativo: su tarea es la clasificacion arancelaria y se apoya en `google/embeddinggemma-2` como modelo base.

El diseno separa el nucleo de los datos por pais: un nucleo compartido predice los 6 primeros digitos (la subpartida del Sistema Armonizado, comun internacionalmente) y los digitos 8 y 10 provienen de un paquete arancelario por pais. Existen dos paquetes publicados, el Harmonized Tariff Schedule de EE. UU. (HTS, 10 digitos) y el arancel de la UE (CN 8 digitos, TARIC 10 digitos). El sistema esta pensado para ejecutarse solo en CPU, sin LLM y sin acceso a red durante la inferencia.

Su relevancia practica esta en el coste y el consumo: el nucleo ocupa 71,1 MB y, junto con los paquetes, el pico de memoria residente ronda los 148 MB, con una mediana de 0,12 s por item en CPU x86-64 con AVX2. La version actual es la `v0.13.0`, entrenada con sentencias aduaneras reales adicionales (rulings del CBP de EE. UU. e informacion arancelaria vinculante de la UE).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Lector de 24 capas mixtas 2/4 bits sobre las 24 capas de texto de `google/embeddinggemma-2` (oculto 512, 4 cabezas); capas 0-4, 6, 10, 14, 15 y 23 en 4 bits, las otras 14 en 2 bits en formato `k128_v1` |
| Parametros totales | no disponible (el recuento de parametros del repositorio figura sin verificar) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits y 2 bits mixtos (`k128_v1`) en el nucleo; runtime Rust `int8` |
| Idiomas soportados | en, ja |
| Licencia | apache-2.0 |
| Formato de pesos | no disponible en la informacion proporcionada; el modelo se distribuye como nucleo binario `zeiban.bin` (71,1 MB) y paquetes arancelarios binarios, con runtime Rust nativo, build WebAssembly SIMD128 (`zeiban.wasm`) y paquetes pip/npm |

## Arquitectura y entrenamiento
El modelo reutiliza las 24 capas de texto de `google/embeddinggemma-2` con dimension oculta 512 y 4 cabezas de atencion, cuantizadas de forma mixta: 10 capas en 4 bits y 14 capas en 2 bits bajo el formato `k128_v1`. Sobre ese lector se anaden, desde la version `v0.12.0`, unas tablas de palabras pequenas que puntuan codigos directamente a partir de los terminos del texto y se suman a las puntuaciones del lector. La prediccion final combina el nucleo (6 digitos) con un paquete de arancel por pais (8 y 10 digitos) y, opcionalmente, con un paquete de vision de 36,2 MB que incorpora una foto del producto.

El entrenamiento de la version `v0.13.0` amplia el ajuste con muchas mas resoluciones aduaneras reales: la coleccion del CBP de EE. UU. y las informaciones arancelarias vinculantes de la UE. La model card no detalla el numero de tokens, la composicion exacta del dataset ni si se empleo RLHF o DPO. Tampoco se describe una innovacion de atencion especifica; las innovaciones declaradas son el reparto nucleo/paquete por pais, las tablas de palabras y el modo guiado de preguntas bilingues (`guided`, por defecto, o `prefix`), con hasta 5 opciones por pregunta y opcion explicita "none of these". Las revisiones arancelarias se fijan por pais (EE. UU. `2026HTSRev24`, UE `XI-20261221`) y solo requieren reconstruir el paquete afectado, sin reentrenar.

## Capacidades
- Clasificacion de texto a codigo arancelario: 6 digitos del Sistema Armonizado y, con paquete, 8 digitos (CN) y 10 digitos (HTS o TARIC).
- Seleccion de pais mediante el campo `tariff` (`"us"`, `"eu"` o una lista para devolver ambos en una sola llamada).
- Soporte bilingue de entrada ingles y japones con un unico lector multilingue; los 6 digitos son identicos para todos los paises.
- Nombres de producto en japones hasta 6 digitos (`descriptionJa`, `labelJa`, `diffLabelJa`) con la redaccion oficial del anexo de la ley arancelaria japonesa, sin traduccion automatica; las lineas de 8 y 10 digitos permanecen en ingles.
- Preguntas guiadas bilingues (EN/JA) con flujo atributo → partida de 6 digitos → hoja de 10 digitos (en la UE, 8 digitos y despues 10), hasta 5 opciones por pregunta.
- Puntuacion de confianza (`confidenceScore`, `sixDigitConfidence`) y listas de alternativas.
- Uso opcional de fotografia del producto junto al texto con el paquete `vision` (solo en el binario nativo; el runtime Python `zeiban.py` no lee fotos).
- Companion opcional de busqueda BM25 offline sobre rulings del CBP y notas legales de la USITC (`zeiban-ref.sqlite`, unos 22 MB).
- Ejecucion en CPU sin LLM y sin red en inferencia; metadato `htsRelease` en cada respuesta.
- No soporta tool calling ni capacidades de agente generativas descritas en la informacion disponible.

## Casos de uso
- Clasificacion previa de mercancias en comercio electronico: enviar nombre, material y descripcion al nucleo para obtener los 6 digitos del SA y, con el paquete del destino, la linea de 8 o 10 digitos. El coste de memoria (~148 MB) permite ejecutarlo por proceso en servidores modestos.
- Triaje en declaraciones aduaneras de EE. UU.: usar los 6 digitos, la confianza calibrada y las alternativas como primera propuesta del despachante, y resolver los ultimos digitos con las preguntas guiadas antes de la revision humana.
- Asistencia a importadores de la UE: obtener la subpartida CN/TARIC y activar el modo guiado para los digitos 8 y 10, que segun la model card siguen pensados para resolverse mediante preguntas.
- Busqueda offline de antecedentes: consultar `zeiban-ref.sqlite` con BM25 sobre rulings del CBP anteriores al 2025-10-01 y 117 notas legales de la USITC sin conexion a red.
- Integracion en catalogos y fichas de producto: enriquecer automaticamente miles de referencias con codigo de 6 digitos, confianza y etiquetas JA/EN, usando el runtime WebAssembly o el paquete npm en el navegador o en Node.
- Clasificacion de productos japoneses con salida en japones oficial: emplear `descriptionJa` y `labelJa` (redaccion del anexo de la ley arancelaria de Japon) hasta 6 digitos para fichas y formularios en japones.
- Filtrado con imagen opcional: en el binario nativo, combinar una foto del producto con un nombre corto; la model card reporta 6 digitos en 650 productos de comercio electronico retenidos de 0,402 a 0,495 con foto, y de 0,540 a 0,560 cuando ya hay descripcion (sin ganancia clara).
- Actualizacion periodica de aranceles: al cambiar una revision (por ejemplo `2026HTSRev24` o `XI-20261221`), reconstruir solo el paquete del pais afectado y mantener el resto del sistema sin reentrenar.

## Benchmarks y rendimiento
Los datos publicados en la model card se refieren a exactitud de clasificacion, no a benchmarks academicos estandar. Se resumen a continuacion tal como aparecen:

| Escenario | Resultado |
|---|---|
| Rulings del Reino Unido retenidos, sin preguntas (top-1) | 67,1 % a 8 digitos (84,5 % en top-5); 65,5 % a 10 digitos (83,8 % en top-5); 76,3 % a 6 digitos |
| Rulings de la UE posteriores a los datos de entrenamiento (68 items), sin preguntas | 51,5 % a 8 digitos; 51,1 % a 10 digitos; 63,2 % a 6 digitos |
| Preguntas guiadas tras los 6 digitos en la UE | Alcanza los 10 digitos con 1,1 preguntas de media y 4 como maximo |
| Exactitud principal en EE. UU. con el flujo guiado (ingles) | 40,6 % → 77,0 % a 10 digitos en 3 turnos o menos, con unas 4,4 opciones por turno |
| Confianza `sixDigitConfidence >= 0,9` | Asignada a 143 de 720 items de test, correcta el 94,4 % de las veces |
| Confianza `confidenceScore >= 0,9` a 10 digitos | Asignada a 15 de 622 items, correcta el 93,3 % de las veces |
| Paquete de vision, productos de comercio electronico retenidos (650) | 6 digitos: 0,402 → 0,495 sin descripcion; 0,540 → 0,560 con descripcion |

No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. La model card advierte de que parte de los items retenidos del Reino Unido se parecen mucho a rulings usados en entrenamiento.

## Requisitos de hardware
- Inferencia solo en CPU, sin GPU y sin red. El repositorio ocupa 1,1 GB, pero el nucleo operativo es `zeiban.bin` (71.147.573 bytes, unos 71,1 MB) mas los paquetes US (4,2 MB) y EU (3,4 MB), o el paquete de vision (36,2 MB).
- Memoria: pico residente (`VmHWM`) de unos 148 MB.
- Latencia declarada: mediana 0,12 s y p95 0,42 s por item en CPU x86-64 con AVX2; unos 0,3 s en ARM64 con NEON, con el runtime Rust `int8`.
- Cualquier CPU x86-64 con AVX2 o ARM64 con NEON es suficiente; no se detallan modelos concretos de GPU porque el sistema no las utiliza en inferencia. Cabe en equipos de consumo y en contenedores pequenos.
- Despliegue: paquete `pip install zeiban` (binario nativo y nucleo, sin PyTorch), extras `zeiban[us]`, `zeiban[eu]` y `zeiban[vision]`; paquete `npm install zeiban` (binario nativo o WebAssembly `zeiban.wasm` SIMD128) con `zeiban-tariff-us`, `zeiban-tariff-eu` y `zeiban-vision`; runtime Python `zeiban.py` solo texto.
- El repositorio declara `transformers`, pero el sistema descrito no depende de PyTorch. No se proporcionan cifras de throughput agregado (items por segundo).

## Comparativa con modelos similares
No se dispone de datos de modelos comparables en la informacion proporcionada. Como referencia de contexto, la model card cita `google/embeddinggemma-2` unicamente como modelo base, sin comparar prestaciones con otros sistemas de clasificacion arancelaria.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| zeiban (v0.13.0) | no disponible | no disponible | 66-67 % top-1 a 10 digitos sin preguntas; 77,0 % con flujo guiado (EE. UU.) | apache-2.0 | Hugging Face y GitHub; pip/npm |
| Alternativas | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias
- La exactitud top-1 a 10 digitos no basta para presentar una declaracion aduanera tal cual, ni siquiera en EE. UU. Deben usarse los 6 digitos, la confianza, las alternativas y las preguntas guiadas.
- Los digitos 8 y 10 de la UE estan pensados para resolverse con preguntas; en rulings de la UE posteriores al entrenamiento, el top-1 sin preguntas cae al 51,5 % (8 digitos) y 51,1 % (10 digitos).
- La confianza solo tiene buena calibracion a 6 digitos; a 10 digitos solo 15 de 622 items alcanzan `confidenceScore >= 0,9`, por lo que la cobertura alta es escasa.
- El paquete de la UE no incluye tipos impositivos ni unidades de medida.
- Los tipos arancelarios de EE. UU. son las columnas basicas del arancel y no incluyen cargos adicionales.
- Solo entradas y salidas basadas en ingles y japones; las lineas de 8 y 10 digitos permanecen en ingles aunque la entrada sea japonesa.
- El runtime Python `zeiban.py` no lee fotografias; la vision solo esta en el binario nativo y su ganancia es nula o dudosa cuando existe descripcion.
- La busqueda BM25 del companion offline cubre rulings del CBP anteriores al 2025-10-01 y 117 notas de la USITC, no el universo completo.
- No aisla la salida de un responsable humano: la model card aclara que no es asesoramiento legal ni una resolucion aduanera.
- La informacion disponible no detalla sesgos conocidos, longitud de contexto efectiva ni comportamiento fuera de los paises cubiertos (US y EU).
- La licencia apache-2.0 permite uso comercial, pero la model card no añade garantias de exactitud en produccion.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/ikeno-ada/zeiban
- Repositorio en GitHub: https://github.com/ikenokazuki/zeiban
- README en ingles: https://github.com/ikenokazuki/zeiban/blob/main/README.en.md
- Changelog: https://github.com/ikenokazuki/zeiban/blob/main/CHANGELOG.en.md
- Arquitectura: https://github.com/ikenokazuki/zeiban/blob/main/docs/architecture.en.md
- Añadir una foto: https://github.com/ikenokazuki/zeiban/blob/main/README.en.md#adding-a-photo
- Modelo base: https://huggingface.co/google/embeddinggemma-2
