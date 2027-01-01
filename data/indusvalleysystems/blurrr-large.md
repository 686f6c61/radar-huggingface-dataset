# IndusValleySystems/blurrr-large

## Resumen

blurrr Large es un modelo experimental de investigación para la redacción local de texto (redaction) con 23,19 MB de pesos aprendidos, desarrollado por IndusValleySystems. Su objetivo es detectar y enmascarar información personal identificable (PII) en texto, devolviendo rangos en UTF-16, lo que facilita su integración en aplicaciones JavaScript. El paquete incluye, además de los pesos, un runner de inferencia en JavaScript que se ejecuta en Node.js 20+ o directamente en el navegador sirviendo los ficheros en local.

La relevancia del proyecto reside en su enfoque de privacidad por diseño: la detección se realiza íntegramente en local, sin depender de servicios en la nube, lo que permite redactar contraseñas, secretos y datos personales antes de que salgan del entorno del usuario. Se distribuye bajo licencia Apache 2.0 y está etiquetado para inglés y alemán, aunque el propio autor advierte de que es un modelo experimental que puede pasar por alto secretos o enmascarar texto público.

El repositorio tiene un tamaño de 0,0 GB (los pesos ocupan 23,19 MB), cero descargas y cero likes en el momento de la consulta, y el repositorio de producto en GitHub figura como privado. Los datos disponibles sobre arquitectura, parámetros y entrenamiento son escasos, por lo que varias especificaciones se marcan como no disponibles.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parámetros totales | no disponible (23,19 MB de pesos aprendidos) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | en, de |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible (el paquete incluye un runner de inferencia en JavaScript) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo ni el proceso de entrenamiento. La model card solo indica que se trata de un modelo de investigación con 23,19 MB de pesos aprendidos y que la inferencia se realiza mediante un runner en JavaScript (fichero `index.mjs`) que expone una función `load()` y un detector que devuelve rangos en UTF-16.

No se han publicado datos sobre el número de tokens de entrenamiento, la composición del dataset, el uso de RLHF o DPO, ni sobre innovaciones técnicas como decodificación especulativa o mecanismos de atención. El único dato operativo relevante es el requisito de ejecución: Node.js 20 o superior, o servir los ficheros en local para su uso en navegador. El autor recomienda evaluar con datos ficticios y advierte de que el modelo puede fallar en la detección de secretos o enmascarar contenido público.

## Capacidades

- Detección de PII y secretos en texto, con devolución de rangos UTF-16 para su posterior enmascarado o redacción.
- Ejemplo verificable en la model card: el detector procesa la cadena `Password: Tulip-A7!`, lo que indica capacidad para localizar credenciales en texto libre.
- Ejecución local en JavaScript: Node.js 20+ o navegador sirviendo los ficheros en local.
- Soporte de idiomas inglés (en) y alemán (de).
- No se documentan capacidades de generación de texto, razonamiento general, código, matemáticas, visión, tool calling, agentes ni modo de pensamiento (thinking); el modelo está orientado exclusivamente a la tarea de redacción/detección.

## Casos de uso

- Redacción de credenciales en formularios web: el detector identificaría cadenas del tipo `Password: ...` antes de enviar los datos a un backend, gracias a su devolución de rangos UTF-16 que permite sustituir solo el fragmento sensible.
- Sanitización de logs antes de su envío a sistemas de monitorización: el modelo se ejecutaría en local sobre las líneas de log para enmascarar PII (nombres, correos, contraseñas) y evitar fugas hacia herramientas de terceros.
- Cumplimiento de privacidad en interfaces de navegador: al poder servirse los ficheros en local, el modelo permite redactar texto introducido por el usuario sin que este abandone el dispositivo, lo que encaja con requisitos de minimización de datos.
- Preprocesado de textos para investigación con datos ficticios: el autor recomienda usar datos ficticios para evaluación, por lo que el modelo sirve como banco de pruebas de pipelines de anonimización.
- Integración en herramientas internas de desarrolladores en Node.js: el runner `index.mjs` permite cargar el detector en scripts de CI/CD o utilidades de línea de comandos para revisar documentación o ficheros de configuración antes de su publicación.
- Filtrado de secretos en texto alemán e inglés: los dos idiomas declarados cubren documentación técnica y comunicaciones bilingües, con la advertencia de que el modelo aún es experimental y puede cometer errores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no aplica en el sentido habitual, ya que el paquete incluye un runner en JavaScript y los pesos ocupan 23,19 MB; puede ejecutarse en CPU sin GPU dedicada.
- GPU recomendadas: no disponible; no se requiere GPU para la inferencia en JavaScript.
- Cabe en GPU de consumo y en equipos sin GPU: sí, por el tamaño reducido del paquete y su ejecución en Node.js 20+ o en navegador.
- Opciones de despliegue: runner JavaScript incluido (`index.mjs`) en Node.js 20+; uso en navegador sirviendo los ficheros en local. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| blurrr Large | no disponible (23,19 MB de pesos) | no disponible | en, de | Apache 2.0 | Hugging Face; repo GitHub privado |
| Alternativas de detección de PII locales | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información sobre modelos comparables en la documentación proporcionada.

## Limitaciones y advertencias

- Modelo experimental: el propio autor advierte de que puede pasar por alto secretos o enmascarar texto público.
- Sesgos conocidos: no disponibles.
- Riesgo de alucinación: aplicable en la medida en que el detector puede producir falsos negativos (secretos no detectados) o falsos positivos (texto público enmascarado); no hay tasas publicadas.
- Cobertura de idiomas limitada a inglés y alemán; el resto de idiomas no está soportado según las etiquetas.
- Licencia Apache 2.0: permite uso comercial con atribución, pero deben revisarse `NOTICE.md` y `MODEL-CARDS.md` del paquete para conocer las condiciones concretas.
- El repositorio de producto en GitHub está en estado privado, lo que limita la trazabilidad y la reproducibilidad del entrenamiento.
- El modelo devuelve rangos UTF-16, por lo que la integración debe gestionar correctamente la índices de cadenas UTF-16 frente a Unicode extendido.
- Uso previsto para evaluación con datos ficticios; no se recomienda su uso en producción sin una validación adicional.
- Sin descargas ni likes registrados en el momento de la consulta, lo que indica ausencia de validación por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/IndusValleySystems/blurrr-large
- Repositorio GitHub (actualmente privado): https://github.com/alankritsharma/blurrr
