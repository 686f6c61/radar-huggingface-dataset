# jlabs1729/SARA-Desktop

## Resumen

SARA Desktop es una aplicacion de escritorio de espacio de trabajo con IA privada que se ejecuta integramente en el ordenador del usuario, sin depender de modelos en la nube. La desarrolla J1729 Labs y se distribuye a traves del repositorio de Hugging Face jlabs1729/SARA-Desktop. Mas que un modelo de lenguaje, este repositorio contiene los instaladores de la aplicacion (macOS Apple Silicon y Windows x64/ARM64, version 1.5.6) junto con el runtime que orquesta un modelo local.

La aplicacion incorpora el modelo SARA MathCore 8B en formato GGUF, servido mediante un runtime de Ollama empaquetado. Durante la instalacion inicial descarga aproximadamente 5 GB del modelo desde su repositorio hermano; a partir de ahi funciona sin conexion. El enfoque del producto es la privacidad: ninguna conversacion ni archivo del usuario se envia a un modelo en la nube.

La version 1.5.6 introduce un mecanismo de verificacion de respuestas web basado en un kernel de logica determinista que clasifica cada frase como implicada, contradicha o indecidida respecto a las fuentes, con un coste de unos 12 segundos por frase (hasta 8 frases). El producto esta en acceso anticipado, con instaladores sin firma de codigo y builds de Windows probadas solo en maquinas virtuales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (aplicacion de escritorio; modelo subyacente SARA MathCore 8B servido via Ollama) |
| Parametros totales | 8B (modelo subyacente SARA MathCore 8B) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF (cuantizacion concreta no disponible) |
| Idiomas soportados | No disponible |
| Licencia | sara-desktop-eula (EULA propia, enlazada a sara-ai.site/terms) |
| Formato de pesos | GGUF (modelo subyacente); instaladores .dmg, .exe y .msi para la aplicacion |

## Arquitectura y entrenamiento

No se proporciona informacion sobre la arquitectura del modelo subyacente SARA MathCore 8B mas alla de su tamano (8B parametros) y su formato GGUF. El repositorio SARA-Desktop no contiene pesos de modelo, sino instaladores de la aplicacion de escritorio y el runtime que orquesta el modelo. No hay datos sobre composicion del dataset de entrenamiento, numero de tokens, tecnicas de alineacion (RLHF/DPO) ni innovaciones de atencion.

La innovacion tecnica documentada pertenece a la capa de aplicacion, no al modelo: en la version 1.5.6, cada frase de una respuesta web se convierte en la pregunta que responde, se consulta a las fuentes con esa misma pregunta y un kernel de logica determinista decide si la frase queda implicada (se conserva), contradicha (se reescriben las palabras erroneas a partir de las fuentes, con verificacion de que la reescritura tambien queda implicada) o indecidida (se marca como no resuelta por las fuentes). Segun la model card, en una prueba de 40 frases contra articulos reales de Wikipedia ninguna frase verdadera se clasifico como falsa.

## Capacidades

- Generacion de texto y conversacion multi-turno mediante el modelo local SARA MathCore 8B.
- Verificacion de respuestas web: contraste frase a frase contra fuentes, con pie que muestra que afirmaciones quedaron respaldadas.
- Base de conocimiento privada: indexacion local de archivos del usuario con pseudonimizacion previa de informacion personal.
- DevSpace: revision y reparacion de codigo funcion a funcion.
- CoworkSpace: agente que opera aplicaciones y mensajeros, solicitando confirmacion antes de cada accion.
- PaperSpace: generacion de informes y documentos exportables a archivo.
- NullGuard: congelacion de cambios masivos de archivos similares a ransomware y boveda de recuperacion.
- Busqueda web con fuentes verificadas y citas depuradas (elimina citas de fuentes que no estan en la lista).
- Marcado de nombres no obtenidos de las fuentes y aviso explicito cuando un hecho no pudo confirmarse.
- Preguntas remotas desde sara-ai.site/chat con "Answer from my computer", respondidas por el runtime completo del equipo local (macOS desde 1.5.4, Windows desde 1.5.5).
- Soporte de tool calling, function calling, agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.

## Casos de uso

- Asistente de escritorio con privacidad estricta: profesionales que manejan documentos sensibles (legal, salud, finanzas) pueden consultar y resumir archivos sin que salgan del equipo, gracias a la base de conocimiento local con pseudonimizacion.
- Investigacion web con verificacion de afirmaciones: periodistas y analistas obtienen respuestas web cuyas frases se contrastan contra las fuentes mediante el kernel de logica, con pie de verificacion y eliminacion de citas invalidas.
- Revision de codigo en local: DevSpace permite revision y reparacion funcion a funcion sin enviar el codigo a servicios externos, adecuado para repositorios con clausulas de confidencialidad.
- Automatizacion de tareas ofimaticas: CoworkSpace opera aplicaciones y mensajeros con confirmacion previa de cada accion, util para flujos repetitivos en escritorio.
- Generacion de informes y documentos: PaperSpace produce informes exportables a archivo a partir de la base de conocimiento y las conversaciones, sin salida a la nube.
- Proteccion frente a ransomware: NullGuard congela cambios masivos de archivos y mantiene una boveda de recuperacion, relevante en estaciones de trabajo con datos criticos.
- Despliegue en entornos con conectividad restringida: tras la descarga inicial de 5 GB, la aplicacion funciona sin conexion, lo que encaja en redes aisladas o con requisitos de soberania del dato.
- Consulta remota desde navegador: el usuario envia preguntas desde sara-ai.site/chat y las responde su propio equipo con el runtime completo, manteniendo el procesamiento en local.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- RAM: 16 GB recomendados, 8 GB minimos.
- Disco: aproximadamente 10 GB libres (incluye la descarga inicial de unos 5 GB del modelo).
- macOS: solo Apple Silicon (build arm64, .dmg de 30 MB).
- Windows: x64 (Intel/AMD) y ARM64 en acceso anticipado, con instaladores .exe (66 MB x64, 59 MB ARM64) y .msi para despliegue IT (94 MB x64, 81 MB ARM64).
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible de forma explicita; el modelo subyacente es de 8B en GGUF, lo que en general permite ejecucion en GPU de consumo, pero la informacion proporcionada no lo confirma.
- Opciones de despliegue: aplicacion de escritorio con runtime de Ollama empaquetado; no se documentan vLLM, llama.cpp, TGI ni otros backends alternativos.
- Latencia y throughput: no disponibles; el unico dato de latencia es el de la verificacion de respuestas web, aproximadamente 12 segundos por frase (hasta 8 frases).

## Comparativa con modelos similares

| Aspecto | SARA Desktop (SARA MathCore 8B) | Alternativas de escritorio con LLM local | Modelos 8B abiertos (p. ej. Llama 3.1 8B, Qwen2.5 7B) |
|---|---|---|---|
| Tipo de producto | Aplicacion de escritorio completa con runtime y modelo | Aplicaciones de escritorio con LLM local | Pesos de modelo |
| Parametros | 8B | Variable | 7-8B |
| Contexto | No disponible | Variable | No disponible en esta ficha |
| Licencia | EULA propia (sara-desktop-eula) | Variable | Licencias abiertas habituales |
| Verificacion de respuestas | Si, con kernel de logica determinista | No habitual | No aplica |
| Formatos | GGUF via Ollama empaquetado | Variable | Safetensors, GGUF |
| Datos de benchmark | No disponibles | No disponibles | No disponibles en esta ficha |

No se dispone de datos de rendimiento que permitan una comparacion cuantitativa con alternativas concretas.

## Limitaciones y advertencias

- Acceso anticipado: las builds de Windows se han probado en maquinas virtuales, no en una amplia variedad de equipos.
- Instaladores sin firma de codigo: Windows SmartScreen muestra "Windows protected your PC" (hay que usar Mas informacion > Ejecutar de todas formas) y en macOS la app no esta notarizada (requiere clic derecho > Abrir o autorizacion en Ajustes del sistema).
- Verificacion de descargas: conviene comparar el SHA-256 con 1.5.6/SHA256SUMS.txt antes de instalar.
- Windows ARM64: el enlace de telefono (emparejamiento por LAN) no esta disponible en esta build.
- Licencia EULA propia: las condiciones de uso comercial deben revisarse en sara-ai.site/terms; no es una licencia de codigo abierto.
- Coste de la verificacion: aproximadamente 12 segundos por frase, con un maximo de 8 frases, lo que penaliza la latencia en respuestas web largas.
- Sesgos conocidos, riesgo de alucinacion y limitaciones de contexto o idioma: no disponibles en la informacion proporcionada.
- No se documentan capacidades de tool calling, function calling ni agentes multi-paso a nivel de modelo; la automatizacion descrita (CoworkSpace) es una funcion de la aplicacion con confirmacion del usuario.
- El repositorio no contiene los pesos del modelo; quien necesite los pesos debe acudir al repositorio SARA-MathCore-8B-GGUF.

## Enlaces

- Repositorio de la aplicacion: https://huggingface.co/jlabs1729/SARA-Desktop
- Modelo subyacente: https://huggingface.co/jlabs1729/SARA-MathCore-8B-GGUF
- Sitio oficial: https://sara-ai.site
- Chat remoto: https://sara-ai.site/chat
- Privacidad: https://sara-ai.site/privacy
- Terminos y EULA: https://sara-ai.site/terms
- Sumas SHA-256: https://huggingface.co/jlabs1729/SARA-Desktop/blob/main/1.5.6/SHA256SUMS.txt
- Contacto: director@j1729labs.online
