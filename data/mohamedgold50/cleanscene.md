# MohamedGold50/CleanScene

## Resumen

CleanScene 3.0 es una aplicación de escritorio para Windows, publicada en Hugging Face por el usuario MohamedGold50 (Mohamed Tarek Ahmed AbdelMageed), que elimina escenas consideradas inapropiadas de películas y series tanto en imagen como en sonido, y silencia palabras malsonantes. Se distribuye como un archivo comprimido de aproximadamente 3,7 GB (`CleanScene-3.0.zip`) que contiene el ejecutable `CleanScene.exe` y funciona completamente sin conexión a internet.

No se trata de un modelo de lenguaje al uso, sino de un paquete de software empaquetado en un repositorio de Hugging Face con la etiqueta de idiomas árabe e inglés. La model card no documenta arquitectura, número de parámetros, ventana de contexto ni proceso de entrenamiento, por lo que la ficha se limita a los datos verificables de la publicación: identificador, autor, licencia, idiomas declarados y tamaño del repositorio.

Su relevancia es acotada: se publica bajo una licencia propia denominada `cleanscene-free-for-personal-use`, restringida al uso personal, y en el momento de redactar esta ficha registra 0 descargas y 0 likes. No hay pipeline declarado ni documentación técnica que permita evaluar el modelo subyacente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible |
| Parametros totales | No disponible |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Arabe (ar) e ingles (en) |
| Licencia | `cleanscene-free-for-personal-use` (licencia personalizada, categorizada como `other` en Hugging Face) |
| Formato de pesos | Paquete comprimido `.zip` con ejecutable de Windows (`CleanScene.exe`); no se distribuyen pesos en safetensors ni GGUF |

Datos adicionales de la publicacion:

| Parametro | Valor |
|---|---|
| Identificador | MohamedGold50/CleanScene |
| Autor | MohamedGold50 |
| Tamano del repositorio | 3,7 GB |
| Fecha de creacion | 2026-12-26 |
| Ultima actualizacion | 2026-12-26 |
| Descargas | 0 |
| Likes | 0 |
| Pipeline | No disponible |

## Arquitectura y entrenamiento

La informacion disponible no incluye ningun detalle sobre la arquitectura del modelo ni sobre el proceso de entrenamiento. El repositorio no publica configuracion de modelo, arquitectura de red, datos de entrenamiento, número de tokens, técnicas de ajuste como RLHF o DPO, ni innovaciones técnicas.

La única descripción funcional que proporciona el autor indica que el software detecta y recorta escenas y silencia palabras malsonantes en películas y series, tanto en la pista de vídeo como en la de audio, ejecutándose de forma local y sin conexión. No se especifica qué modelos de visión, audio o lenguaje se utilizan internamente, ni si el autor ha entrenado componentes propios o ha integrado componentes de terceros. La model card advierte de que los componentes de terceros conservan sus propias licencias, lo que sugiere que el paquete incorpora software o modelos ajenos sin detallarlos.

## Capacidades

- Filtrado de contenido audiovisual: elimina escenas en películas y series aplicando cambios tanto en imagen como en sonido, según la descripción del autor.
- Silenciado de palabras malsonantes en las pistas de audio.
- Funcionamiento completamente sin conexión: no requiere internet en tiempo de ejecución.
- Distribución como aplicación de escritorio para Windows con ejecutable propio (`CleanScene.exe`).
- No se documenta soporte de tool calling, razonamiento multi-paso, modo de pensamiento, generacion de texto, codigo o matematicas.
- Idiomas declarados: árabe e inglés; la documentación de la model card está redactada en ambos idiomas.

## Casos de uso

- Visionado familiar de películas y series: el usuario ejecuta `CleanScene.exe` sobre un archivo de vídeo y el software recorta las escenas marcadas como inapropiadas en imagen y audio, lo que permite un visionado conjunto con menores sin necesidad de revisar el material previamente.
- Uso educativo o en centros con normativa de contenido: el filtrado de audio de palabras malsonantes y el corte de escenas permite adaptar material audiovisual a normas internas de contenido antes de proyectarlo.
- Edición doméstica de una biblioteca de medios: un usuario puede pasar por la aplicación varios episodios de una serie para obtener versiones limpias sin conexión y sin subir el material a servicios externos.
- Entornos con conectividad limitada o requisitos de privacidad: al funcionar offline, el procesamiento de vídeo no exige enviar archivos a una API, lo que encaja en contextos sin acceso a internet.
- Preparación de material para reproducción en pantallas compartidas: en salas de espera, espacios comunitarios o locales, el filtrado reduce el riesgo de emitir audio o imágenes no apropiadas.
- Control de audio en reproducción en segundo plano: el silenciado de palabras malsonantes puede resultar útil cuando solo interesa la pista de sonido, por ejemplo en audiodescripciones o reproducción en espacios donde se penaliza el lenguaje vulgar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- No se publican requisitos de VRAM ni de memoria RAM en la información disponible.
- El paquete descargable ocupa aproximadamente 3,7 GB; se requiere espacio en disco equivalente o superior para descomprimirlo.
- El autor indica únicamente compatibilidad con Windows (`CleanScene.exe`), sin especificar versión mínima del sistema operativo.
- No se documentan GPU recomendadas ni soporte acelerado por hardware.
- No se documentan opciones de despliegue en servidores, ni compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- No se publican datos de latencia ni de throughput.

## Comparativa con modelos similares

No se conocen modelos comparables con datos verificables en la información disponible para establecer una comparativa de parámetros, contexto, rendimiento y licencia. CleanScene se distribuye como aplicación de escritorio empaquetada y no como pesos de modelo reutilizables, por lo que la comparación directa con modelos de lenguaje no resulta aplicable.

| Criterio | CleanScene 3.0 | Alternativas |
|---|---|---|
| Tipo de producto | Aplicacion de escritorio empaquetada | No disponible |
| Parametros | No disponible | No disponible |
| Contexto | No disponible | No disponible |
| Licencia | Personal, sin venta ni redistribucion | No disponible |
| Descargas registradas | 0 | No disponible |

## Limitaciones y advertencias

- No existe documentación técnica sobre la arquitectura, los modelos internos ni la precisión del filtrado, por lo que no es posible evaluar su calidad ni su tasa de falsos positivos en escenas.
- La licencia `cleanscene-free-for-personal-use` prohíbe vender el software, modificarlo o publicarlo bajo otro nombre sin permiso escrito del titular, lo que impide su uso comercial y su redistribución.
- Los componentes de terceros incluidos conservan sus propias licencias, que no se enumeran en la model card.
- El repositorio registra 0 descargas y 0 likes, y el ejecutable `CleanScene.exe` se distribuye sin firma ni análisis de seguridad documentado, por lo que el usuario debe evaluar el riesgo de ejecutar binarios de origen desconocido.
- Solo se declara compatibilidad con Windows y con los idiomas árabe e inglés; no se documenta soporte para otros sistemas operativos ni para contenido en otros idiomas.
- No hay información sobre sesgos, riesgo de alucinación o comportamiento en producción distinta de la descrita en la model card.
- La identificación del contenido a recortar se delega al software sin explicar los criterios aplicados, lo que dificulta su auditoría.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/MohamedGold50/CleanScene
- Descarga directa del paquete: https://huggingface.co/MohamedGold50/CleanScene/resolve/main/CleanScene-3.0.zip?download=true
- Sitio web del proyecto: https://cleanscene-app.github.io/
