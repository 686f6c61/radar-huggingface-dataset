# ersinhf/nagme-turkish-tts

## Resumen

Nağme es un modelo de síntesis de voz (text-to-speech) en turco desarrollado por el usuario de Hugging Face ersinhf. Se trata de un modelo muy pequeno, de 6,55 millones de parametros y 26 MB en disco, entrenado desde cero sobre voz sintetica en lugar de grabaciones humanas. Genera audio a 24 kHz con una unica voz femenina disenada a partir de una descripcion textual, no clonada de una persona real.

El modelo resuelve el problema de disponer de TTS en turco ligero y desplegable sin GPU: funciona en CPU (aproximadamente 6 veces mas rapido que tiempo real en un solo nucleo, segun la medicion del autor) y tambien en navegador mediante un Space de Hugging Face. Su relevancia actual radica en que demuestra que un TTS utilizable para turco puede entrenarse con recursos modestos usando datos sinteticos generados con VoxCPM2 y una lista de frases de Common Voice (CC0).

La arquitectura no se detalla en la model card: se indica unicamente que el codigo se escribio desde cero y que sobre el modelo principal se anadio una pequena red de forma de onda. El modelo solo lee turco y no ofrece control de emocion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible en detalle; modelo principal con una pequena red de forma de onda anadida, codigo propio |
| Parametros totales | 6,55 millones |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de texto a voz; no se especifica ventana de texto) |
| Tipos de cuantizacion | No disponible; distribucion en un unico archivo PyTorch de 26 MB |
| Idiomas soportados | Turco (tr) |
| Licencia | Apache-2.0 |
| Formato de pesos | PyTorch (.pt); tambien ejecutable en navegador mediante el Space del autor |

## Arquitectura y entrenamiento

La model card no publica una descripcion tecnica detallada de la arquitectura. Indica que el codigo se reescribio desde cero y que sobre el modelo principal se anadio una pequena red de forma de onda. El modelo tiene 6,55 millones de parametros y un tamano de archivo de 26 MB, con una salida de audio a 24 kHz.

El entrenamiento se realizo integramente con voz sintetica: la voz se genero con VoxCPM2 (Apache-2.0) a partir de una descripcion textual, sin imitar a ninguna persona real. El corpus consta de 11,86 horas y 15.620 frases, compuestas por la lista de frases en turco de Moziila Common Voice (CC0) y plantillas propias de numeros, fechas y monedas. Las muestras se filtraron con Whisper y dos modelos de letras en turco para descartar las que no pasaban el control. No se mencionan tecnicas de RLHF ni DPO, ni datos sobre decodificacion especulativa.

## Capacidades

- Sintesis de voz en turco a 24 kHz con una unica voz femenina sintetica.
- Normalizacion de texto previa a la lectura: numeros, fechas, horas, moneda, telefonos, unidades, porcentajes, numeros romanos, abreviaturas frecuentes y direcciones web se convierten en texto hablado (por ejemplo, `14.30` se lee "on dört otuz").
- Control por parametros de velocidad (`--hiz`), tono (`--perde`) y entonacion (`--ezgi`).
- Inferencia en CPU sin GPU y ejecucion en navegador a traves del Space del autor, donde el texto no sale del dispositivo.
- No ofrece tool calling, razonamiento multi-paso, vision, audio de entrada ni control de emociones; la model card indica explicitamente que no hay ajuste de emocion.
- Un solo idioma: turco. Los nombres extranjeros se pronuncian tal y como estan escritos y suelen fallar.

## Casos de uso

- Lectura de notificaciones y alertas en aplicaciones turcas: el modelo cabe en 26 MB y funciona en CPU, por lo que se puede integrar en apps moviles o de escritorio para leer recordatorios, mensajes o estados sin depender de la nube.
- Accesibilidad web y lectura de articulos: el Space del autor demuestra que se puede ejecutar en navegador y que el texto no sale del dispositivo, adecuado para lectores de pantalla ligeros en turco.
- Locuciones automaticas de numeros y fechas: la normalizacion integrada convierte horas, importes y telefonos antes de leerlos, util en sistemas de informacion de voz (por ejemplo, consultas de horarios o precios).
- Prototipado de asistentes de voz en turco: su baja huella (6,55 millones de parametros) permite iterar rapido en entornos de desarrollo sin GPU.
- Generacion masiva de avisos en telefono o atencion al cliente: la velocidad de aproximadamente 6 veces tiempo real en un nucleo de CPU permitiria generar lotes de mensajes para campanas o recordatorios.
- Educacion y aprendizaje de turcos: disponible con licencia Apache-2.0, permite usarlo en materiales didacticos o ejercicios de pronunciacion, siempre que se etiquete el audio como generado por IA.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no requiere GPU; el modelo ejecuta en CPU. El archivo pesa 26 MB, de modo que puede cargarse en memoria de un equipo domestico.
- GPU recomendadas: no disponibles; la model card no recomienda ninguna y el autor indica que no necesita tarjeta grafica.
- Cabe en GPU de consumo: no aplica; su uso previsto es CPU y navegador.
- Opciones de despliegue: script Python del propio autor (`kod/seslendir.py`) con dependencias en `requirements.txt`; Space de Hugging Face para uso en navegador; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: aproximadamente 6 veces mas rapido que tiempo real en un solo nucleo de CPU (medicion del autor). El Space descarga unos 29 MB en la primera carga. No se publican cifras para GPU.

## Comparativa con modelos similares

La model card no incluye comparativas con otros modelos de TTS en turco. No se dispone de datos comparativos en la informacion proporcionada.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nağme (`ersinhf/nagme-turkish-tts`) | 6,55 M | No disponible | Sin benchmarks publicados; ~6x tiempo real en CPU | Apache-2.0 | Hugging Face y Space en navegador |
| Alternativas de TTS en turco | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Solo lee turco; los nombres extranjeros se pronuncian tal y como estan escritos y fallan con frecuencia.
- Se producen pequenas derivas en minusculas en palabras poco frecuentes (la model card cita "röportaj" como ejemplo).
- La voz es mas uniforme y mecanica que las grabaciones humanas del entrenamiento.
- Existe una unica voz y no hay control de emocion.
- Riesgo de alucinacion en la pronunciacion de palabras raras o fuera de dominio; no se han publicado evaluaciones cuantitativas de inteligibilidad.
- Sesgos conocidos: no se documentan sesgos especificos, pero el sesgo del corpus procede de la lista de frases de Common Voice y de plantillas propias.
- Licencia Apache-2.0: permite uso comercial y modificacion, siempre que se respeten las obligaciones de atribucion y se mantenga el aviso de licencia.
- El autor pide etiquetar el audio como generado por IA y prohibe su uso para suplantacion, fraude o informacion enganosa.
- Para produccion, conviene validar la pronunciacion de dominios especificos (nombres propios, siglas) y fijar la normalizacion de numeros, ya que no se indican mecanismos de ajuste fino.

## Enlaces

- Hugging Face: https://huggingface.co/ersinhf/nagme-turkish-tts
- Space de demostracion en navegador: https://huggingface.co/spaces/ersinhf/nagme-tts
- Codigo en GitHub: https://github.com/ersinhf/nagme-tts
- VoxCPM2 (modelo usado para generar la voz): https://huggingface.co/openbmb/VoxCPM2
- Common Voice (lista de frases turcas): https://commonvoice.mozilla.org
