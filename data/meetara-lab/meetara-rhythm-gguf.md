# meetara-lab/meetara-rhythm-gguf

## Resumen
meeTARA Rhythm GGUF es un paquete de pesos derivados y cuantizados en formato GGUF de ACE Music v1 Flash, un modelo texto-a-audio orientado a generación de música y canciones con voces. Lo publica meetara-lab y no implica entrenamiento ni ajuste fino: la conversión parte de los pesos originales de ACE-Music/ACE-Music-V1-Flash y empaqueta en un único fichero el modelo de lenguaje, el estado de bucle, los codificadores de texto, el transformer de difusión y el decodificador a forma de onda. Está pensado para ejecutarse en el runtime audio.cpp.

El principal atractivo práctico es que ofrece tres niveles de cuantización (F16, Q8_0 y Q4_0) con tamaños de descarga de 9,59 GB, 6,45 GB y 4,66 GB, lo que permite generar audio musical de 48 kHz en estéreo en CPU mediante una CLI. El repositorio declara soporte para 30 idiomas, incluidos castellano, inglés, chino, japonés, coreano o hindi, y acepta texto descriptivo o texto más letra estructurada.

Resulta relevante ahora porque facilita inferencia local y reproducible de un modelo de generación musical derivado de una arquitectura de tipo looped-transformer, con hashes SHA-256 publicados por fichero. La licencia comunitaria de ACE Music impone obligaciones de atribución y restricciones para servicios alojados, por lo que debe revisarse antes de usos comerciales o públicos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Paquete GGUF derivado de ACE Music v1 Flash; el modelo base está etiquetado como looped-transformer e incluye LM, estado de bucle, codificadores de texto, transformer de difusión y decodificador de forma de onda |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | F16, Q8_0 y Q4_0 |
| Idiomas soportados | 30 idiomas declarados: en, zh, ja, ko, es, pt, fr, de, ru, it, th, vi, id, sv, pl, ms, uk, ro, tl, hu, tr, da, cs, hi, nl, sr, af, bg, no y el |
| Licencia | ACE Music v1 Flash Community License (`ace-music-v1-flash-community-license`) |
| Formato de pesos | GGUF (`meeTARA-rhythm-f16.gguf`, `meeTARA-rhythm-q8_0.gguf`, `meeTARA-rhythm-q4_0.gguf`) |

## Arquitectura y entrenamiento
El repositorio no contiene pesos entrenados desde cero ni ajuste fino: son pesos derivados de ACE-Music/ACE-Music-V1-Flash, convertidos y cuantizados para inferencia nativa con GGUF en audio.cpp. El paquete integra el modelo de lenguaje, el estado de bucle, los codificadores de texto, el transformer de difusión y el decodificador de forma de onda. La etiqueta del proyecto lo clasifica como looped-transformer, y la cita asociada lo titula como «Loop Is All You Need for SOTA Music Generation».

No se publican en la información disponible el número total de parámetros, el número de tokens de entrenamiento, la composición del dataset ni si el modelo base utilizó RLHF, DPO u otro esquema de alineamiento. Tampoco se detalla la técnica exacta de decodificación o difusión más allá de la presencia del transformer de difusión y del decodificador de onda, y de las opciones `duration_sec`, `lyrics`, semilla y profundidad de bucle expuestas por el runtime.

## Capacidades
- Generación de música instrumental a partir de una descripción textual en inglés, con salida WAV estéreo de 48 kHz.
- Generación de canciones con voz cuando se proporcionan letras mediante el parámetro `lyrics`.
- Control de duración mediante `duration_sec`; el ejemplo de la model card usa 30 segundos.
- Control de aleatoriedad mediante semilla (`--seed`) y ejecución determinista para pruebas reproducibles.
- Soporte declarado de 30 idiomas para el texto de entrada y las letras.
- Ejecución local en CPU con audio.cpp, sin necesidad de GPU según la validación publicada.
- Tres variantes de cuantización para equilibrar tamaño en disco, memoria y calidad: F16 como referencia, Q8_0 recomendada para letras y Q4_0 para menor uso de memoria.
- Inferencia por lotes o automatizada mediante la interfaz de línea de comandos `audiocpp_cli`.

## Casos de uso
- Prototipado local de música instrumental: ejecutar `audiocpp_cli` en un portátil o estación de trabajo CPU con Q4_0 o Q8_0 para generar piezas de 30 segundos a partir de una descripción textual y evaluar ideas antes de pasar a un producto.
- Generación de canciones con letra: usar el parámetro `lyrics` con secciones marcadas como `[Verse]` para crear maquetas vocales en castellano u otros idiomas soportados, aprovechando Q8_0 como cuantización recomendada para la cobertura de letra.
- Investigación reproducible sobre modelos de audio: los hashes SHA-256 de cada fichero y la semilla fija permiten repetir experimentos y comparar F16, Q8_0 y Q4_0 en las mismas condiciones.
- Integración en flujos de producción musical: generar pistas de fondo o bases instrumentales por línea de comandos dentro de un pipeline de postproducción, con control de duración y sin depender de una API externa.
- Desarrollo de aplicaciones de escritorio o servicios autoalojados de creación musical: el formato GGUF y el runtime audio.cpp permiten empaquetar la generación dentro de una aplicación local, siempre que se cumplan las obligaciones de atribución y las restricciones de la licencia.
- Evaluación comparativa de cuantizaciones: medir la degradación en letras y calidad audio entre F16, Q8_0 y Q4_0 para decidir el equilibrio entre 9,59 GB, 6,45 GB y 4,66 GB de descarga.
- Pruebas de rendimiento en CPU: replicar la validación publicada, que generó 1 segundo de audio instrumental con Q8_0, 1 paso de inferencia, profundidad de bucle 1 y semilla 42, con un tiempo hasta el primer audio de 71,298 segundos y un RSS pico de 7003 MB.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

La única medición objetiva del repositorio es una prueba de validación con Q8_0 en Windows CPU:

| Ajuste | Resultado |
|---|---|
| Runtime | audio.cpp en CPU |
| Paquete | `meeTARA-rhythm-q8_0.gguf` |
| Duración generada | 1 segundo |
| Pasos de inferencia | 1 |
| Profundidad de bucle | 1 |
| Semilla | 42 |
| TTFA | 71,298 segundos |
| RSS pico | 7003 MB |
| Huella pico del proceso | 13206 MB |
| Salida | WAV estéreo a 48 kHz |

## Requisitos de hardware
- VRAM estimada: no disponible de forma directa. Los tamaños en disco orientativos son 9,59 GB para F16, 6,45 GB para Q8_0 y 4,66 GB para Q4_0.
- La validación publicada se ejecutó en CPU, no en GPU, con un RSS pico de 7003 MB y una huella de proceso de 13206 MB usando Q8_0.
- GPU recomendadas: no disponibles en la información proporcionada.
- Compatibilidad con GPU de consumo: no confirmada por el autor; el caso validado es CPU.
- Opciones de despliegue: runtime audio.cpp mediante `audiocpp_cli`, con backend CPU y `--threads`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: con Q8_0 en CPU, 1 segundo de audio instrumental requirió 71,298 segundos hasta el primer audio con 1 paso de inferencia y profundidad de bucle 1. No hay datos para duraciones mayores ni para Q4_0 o F16.
- Almacenamiento: el repositorio ocupa 22,2 GB en total; cada usuario solo necesita descargar la variante elegida.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| meetara-lab/meetara-rhythm-gguf | Texto-a-audio y música, derivado de ACE Music v1 Flash | no disponible | no disponible | GGUF F16, Q8_0, Q4_0 | ACE Music v1 Flash Community License | Hugging Face, runtime audio.cpp |
| ACE-Music/ACE-Music-V1-Flash | Modelo base texto-a-audio y música | no disponible | no disponible | pesos originales | ACE Music v1 Flash Community License | Hugging Face |
| Otras alternativas de generación musical | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias
- Alucinaciones y calidad: no se documentan métricas de fidelidad musical ni de precisión de letras; Q4_0 se describe explícitamente como no recomendada para trabajo final sensible a la letra hasta validarla con los prompts propios.
- Rendimiento: el único dato publicado muestra un TTFA de 71,298 segundos para 1 segundo de audio en CPU, lo que limita el uso interactivo si no se dispone de hardware más rápido.
- Idiomas: se declaran 30 idiomas, pero no se aportan evaluaciones por idioma ni ejemplos en castellano.
- Sesgos: no hay información sobre sesgos del modelo base ni sobre el dataset de entrenamiento.
- Licencia: la ACE Music Community License obliga a incluir el acuerdo, el fichero `NOTICE.txt` y a mostrar «ACE Music» con enlace clicable en pantallas de creación, reproducción, créditos, descarga, repositorio y aplicación. Un servicio o API de generación musical alojado de forma independiente requiere permiso escrito separado. El uso comercial está permitido solo por debajo del umbral de ingresos anuales definido en la licencia.
- Uso responsable: no se permite suplantar artistas o intérpretes reales sin consentimiento; deben mantenerse salvaguardas de abuso y etiquetar la música generada como IA cuando sea posible.
- Producción: el repositorio es una repackage sin entrenamiento ni validación exhaustiva; solo hay una prueba de 1 segundo con Q8_0 en CPU. Antes de desplegar conviene validar duraciones reales, letras, latencia y calidad con los prompts objetivos.

## Enlaces
- Hugging Face: https://huggingface.co/meetara-lab/meetara-rhythm-gguf
- Modelo base ACE Music v1 Flash: https://huggingface.co/ACE-Music/ACE-Music-V1-Flash
- Licencia ACE Music: https://huggingface.co/ACE-Music/ACE-Music-V1-Flash/blob/main/LICENSE
- Proyecto ACE Music: https://acemusic.ai
- Runtime audio.cpp: https://github.com/0xShug0/audio.cpp
- Aplicación meeTARA: https://github.com/rbasina/meetara
- Space meeTARA: https://huggingface.co/spaces/meetara-lab/meetara
- Repositorio ACE Music v1 Flash citado: https://github.com/ACE-Music/ACE-Music-V1-Flash
