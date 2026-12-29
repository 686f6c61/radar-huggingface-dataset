# meetara-lab/meetara-rhythm-gguf

## Resumen

meeTARA Rhythm GGUF es un paquete de pesos cuantizados en formato GGUF derivado de ACE Music v1 Flash, un modelo text-to-audio orientado a la generacion de musica y canciones con letra. Lo publica meetara-lab (repositorio https://huggingface.co/meetara-lab/meetara-rhythm-gguf) sobre el modelo base ACE-Music/ACE-Music-V1-Flash, y esta pensado para ejecutarse de forma local con el runtime audio.cpp (https://github.com/0xShug0/audio.cpp), sin fine-tuning ni entrenamiento adicional por parte del repackager.

El paquete incluye, segun la model card, el modelo de lenguaje, el estado de bucle (loop state), los codificadores de texto, el transformer de difusion y el decodificador de forma de onda, empaquetados y/o cuantizados para inferencia nativa en GGUF. Es relevante ahora porque permite generar audio musical en hardware CPU —con latencia moderada pero viable, segun la validacion publicada— mediante un CLI sencillo, y se ofrece en tres niveles de cuantizacion (F16, Q8_0 y Q4_0) que abarcan desde 9,59 GB hasta 4,66 GB de descarga.

El modelo tiene funcion texto-a-audio, admite 30 idiomas listados en la model card, y trabaja con prompts textuales y letras opcionales en formato de etiquetas de seccion (`[Verse]`, etc.). No hay datos publicados sobre el numero de parametros, longitud de contexto ni presupuesto de entrenamiento en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Loop arquitectura "looped transformer" (segun tag del repo), con modelo de lenguaje, estado de bucle, codificadores de texto, transformer de difusion y decodificador de forma de onda |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no se describe como MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | F16, Q8_0, Q4_0 |
| Idiomas soportados | en, zh, ja, ko, es, pt, fr, de, ru, it, th, vi, id, sv, pl, ms, uk, ro, tl, hu, tr, da, cs, hi, nl, sr, af, bg, no, el (30 idiomas) |
| Licencia | ace-music-v1-flash-community-license (licencia "other" del modelo base) |
| Formato de pesos | GGUF (`meeTARA-rhythm-f16.gguf`, `meeTARA-rhythm-q8_0.gguf`, `meeTARA-rhythm-q4_0.gguf`) |

Paquetes y tamanos de descarga publicados:

| Archivo | Cuantizacion | Tamano |
|---|---|---:|
| `meeTARA-rhythm-f16.gguf` | F16 | 9,59 GB |
| `meeTARA-rhythm-q8_0.gguf` | Q8_0 | 6,45 GB |
| `meeTARA-rhythm-q4_0.gguf` | Q4_0 | 4,66 GB |

## Arquitectura y entrenamiento

La arquitectura descrita en la model card combina un modelo de lenguaje, un estado de bucle (loop state), codificadores de texto, un transformer de difusion y un decodificador de forma de onda. El titulo del trabajo citado por los autores, "ACE Music v1 Flash: Loop Is All You Need for SOTA Music Generation", indica que el mecanismo de bucle (looped transformer) es el componente central de la innovacion. El pipeline declarado es text-to-audio.

No se dispone de informacion sobre el volumen de datos de entrenamiento, composicion del dataset, ni sobre si se emplearon RLHF o DPO. Tampoco se detalla la configuracion de inferencia (pasos de difusion, depth de bucle) mas alla de los parametros expuestos en la validacion. El repackage por meetara-lab no incluye fine-tuning ni entrenamiento: los pesos derivan directamente del commit `24af681c6be59f85cca8213a898de2e0b854ea04` del modelo base y fueron convertidos con audio.cpp.

## Capacidades

- Generacion de musica instrumental a partir de descripciones textuales ("An instrumental piano trio with warm upright bass and brushed drums").
- Generacion de canciones con letra, proporcionando letras con etiquetas de seccion (`[Verse]`, etc.).
- Salida en WAV estéreo a 48 kHz.
- Control de duracion mediante la opcion `duration_sec` (ejemplo publicado: 30 segundos; validacion minima con 1 segundo).
- Control de semilla (`--seed`) para reproducibilidad.
- Inferencia en CPU mediante el CLI `audiocpp_cli` del runtime audio.cpp (backend `cpu`, `--threads`).
- Soporte multilingue de prompts y letras segun la lista de 30 idiomas de la model card.
- Etiquetas y metadatos para uso en aplicaciones de creacion musical (meeTARA), con obligacion de atribucion a ACE Music.

## Casos de uso

- Prototipado musical local sin GPU: el paquete Q8_0 o Q4_0 permite generar pistas instrumentales en CPU con `audiocpp_cli`, lo que encaja en portatiles o estaciones de trabajo sin acelerador dedicado; la validacion publicada reporta 71,3 segundos de TTFA para 1 segundo de audio en CPU.
- Composicion de canciones con letra en distintos idiomas: el modelo admite letras con etiquetas de seccion y cubre 30 idiomas, por lo que sirve para maquetas de canciones en espanol, chino, japones, coreano, ingles, etc. antes de una produccion profesional.
- Generacion de pistas para video y podcasts: prompts descriptivos y `duration_sec` permiten obtener camas musicales de 30 segundos o mas para intros, fondos o transiciones, integrables en pipelines de edicion.
- Integracion en aplicaciones de creacion musical: el runtime audio.cpp y el CLI permiten llamar al modelo desde flujos automatizados (por ejemplo, scripts que generan varias variantes con semillas distintas para comparar).
- Investigacion en generacion musical: disponer de pesos en GGUF con tres cuantizaciones y hashes SHA-256 publicados facilita reproducir experimentos y estudiar el efecto de la cuantizacion en la calidad musical y la cobertura de letra.
- Evaluacion de calidad en entornos corporativos: con los paquetes F16 (referencia) y Q8_0 (recomendado para calidad y cobertura de letra), se pueden comparar resultados y decidir configuraciones de despliegue antes de integrar el modelo en un producto.
- Generacion de demos y pruebas de concepto: el modelo puede ejecutarse en el Space de meeTARA o localmente para validar la viabilidad de un caso de uso sin depender de servicios en la nube.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica medicion publicada es la validacion de inferencia con el paquete Q8_0:

| Ajuste | Resultado |
|---|---|
| Runtime | audio.cpp en CPU |
| Paquete | `meeTARA-rhythm-q8_0.gguf` |
| Duracion de salida | 1 segundo |
| Pasos de inferencia | 1 |
| Profundidad de bucle | 1 |
| Semilla | 42 |
| TTFA (tiempo hasta primer audio) | 71,298 segundos |
| RSS pico | 7003 MB |
| Huella maxima del proceso | 13206 MB |
| Salida | WAV estereo 48 kHz |

## Requisitos de hardware

- Huella de memoria observada: aproximadamente 7 GB de RSS pico y 13,2 GB de huella maxima del proceso con Q8_0 en CPU, segun la validacion publicada.
- F16 (9,59 GB en disco): requiere mas memoria que Q8_0 y Q4_0; no se proporciona una estimacion de VRAM especifica.
- Q8_0 (6,45 GB en disco): recomendado por el autor para cobertura de letra y calidad; viable en CPU con ~7 GB de RSS pico.
- Q4_0 (4,66 GB en disco): menor uso de memoria, pero el autor no lo recomienda para trabajo final sensible a letras hasta validarlo con los prompts de cada usuario.
- GPU recomendadas: no disponible (la unica validacion publicada usa backend CPU).
- Cabe en GPU de consumo: no se dispone de datos que lo confirmen; por tamano de archivo, seria necesario disponer de GPU con al menos el tamanho del paquete en memoria, pero no hay verificacion publicada.
- Opciones de despliegue: runtime audio.cpp (CLI `audiocpp_cli`), y el Space de meeTARA en Hugging Face. No se mencionan vLLM, llama.cpp ni TGI (el modelo es text-to-audio con difusion y decodificador de onda, no un modelo de texto puro).
- Latencia y throughput: TTFA de 71,298 segundos para 1 segundo de audio en un entorno CPU de validacion (8 hilos segun el ejemplo de CLI). No se publica throughput para duraciones mayores.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye datos de otros modelos text-to-audio con los que comparar parametros, contexto, rendimiento o licencia.

## Limitaciones y advertencias

- La validacion publicada es minima (1 segundo de audio, 1 paso de inferencia, 1 de profundidad de bucle); el rendimiento y la calidad a 30 segundos o con letras complejas no estan documentados.
- Q4_0 tiene menor uso de memoria pero el autor advierte que no es recomendable para trabajo final sensible a letras sin validar previamente los prompts.
- Licencia: ACE Music Community License aplica a los pesos derivados. Incluye obligaciones de atribucion (incluir el acuerdo de ACE Music y `NOTICE.txt`, mostrar "ACE Music" con enlace en pantallas de creacion, reproduccion, creditos, descarga, repositorio y aplicacion). Un servicio o API de generacion musical alojado de forma independiente requiere permiso escrito adicional. El uso comercial esta permitido por debajo del umbral de ingresos anuales establecido en la licencia.
- Debe cumplirse la Acceptable Use Policy de ACE Music y las restricciones de imitacion de voz/artistas; no se permite suplantar artistas reales sin consentimiento.
- Riesgo de derechos: aunque se etiquete la musica como generada por IA, conviene revisar derechos de copyright, letras y composicion.
- No hay datos publicados sobre sesgos, tasas de alucinacion, limites efectivos de longitud de contexto ni rendimiento en idiomas distintos de los de la lista de la model card.
- El repackage no aporta entrenamiento ni ajuste adicional: los sesgos y limitaciones del modelo ACE Music v1 Flash se heredan intactos.
- Como modelo de generacion musical, no es un modelo de codigo, agentes ni razonamiento textual; las etiquetas de la model card se refieren a musica/texto, no a tareas de codigo.

## Enlaces

- Hugging Face: https://huggingface.co/meetara-lab/meetara-rhythm-gguf
- Modelo base ACE Music v1 Flash: https://huggingface.co/ACE-Music/ACE-Music-V1-Flash
- Proyecto ACE Music: https://acemusic.ai
- Runtime audio.cpp: https://github.com/0xShug0/audio.cpp
- Aplicacion meeTARA: https://github.com/rbasina/meetara
- Space de meeTARA: https://huggingface.co/spaces/meetara-lab/meetara
- Licencia ACE Music: https://huggingface.co/ACE-Music/ACE-Music-V1-Flash/blob/main/LICENSE
- Muestra de audio de validacion: https://huggingface.co/meetara-lab/meetara-rhythm-gguf/resolve/main/test-q8-1s.wav
- Commit del modelo base: `24af681c6be59f85cca8213a898de2e0b854ea04`
