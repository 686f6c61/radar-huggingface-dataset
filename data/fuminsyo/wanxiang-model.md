# fuminsyo/wanxiang-model

## Resumen
`fuminsyo/wanxiang-model` no es un modelo de lenguaje neural, sino un espejo de un fichero de gramática para el motor de entrada RIME: concretamente una copia sin modificar de `wanxiang-lts-zh-hans.gram`, un fichero de idioma de entrada (LMDG, Language Model Data for Grammar) orientado al chino mandarín simplificado. Lo publica el usuario `fuminsyo` y el autor original del fichero es `amzxyz`, con origen en las releases del repositorio GitHub `amzxyz/RIME-LMDG` (etiqueta `LTS`, fichero con fecha 2026-12-22).

El objetivo es preservar una versión concreta del fichero, ya que el proyecto upstream lo sustituye *in place* sin mantener histórico de versiones. El repo ocupa 0,4 GB, lo que es coherente con un fichero de n-gramas de gramática china y no con un modelo transformer. No se publican pesos, arquitectura, parámetros ni contexto, y no hay relación con un modelo de propósito general tipo LLM.

Es relevante para desarrolladores que integran el método de entrada RIME en sistemas Linux, macOS, Windows o móviles y necesitan una versión reproducible y verificable (SHA-256 `f524299e...0a742b`) de la gramática china simplificada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (fichero de gramática/n-gramas para RIME, no un modelo neural) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | chino (zh), variante hans según el nombre del fichero (`zh-hans`) |
| Licencia | CC BY 4.0 |
| Formato de pesos | fichero `.gram` de RIME (no safetensors, no GGUF) |

Otros datos del repo: tamaño 0,4 GB, 0 descargas, 1 like, sin pipeline declarado, región `us`, creado el 2027-01-01T14:33:59Z y actualizado el 2027-01-01T14:35:53Z.

## Arquitectura y entrenamiento
No hay información sobre arquitectura de red neuronal ni sobre entrenamiento. La model card describe el artefacto como una copia sin modificar de `wanxiang-lts-zh-hans.gram`, un fichero de gramática para el método de entrada RIME. Este tipo de fichero `.gram` en RIME se usa como almacén de datos de lenguaje (n-gramas y pesos asociados) para desambiguar y ordenar candidatos de tecleo en pinyin.

Tampoco se documentan datos de entrenamiento, composición de dataset, RLHF, DPO, ni innovaciones técnicas como decodificación especulativa o atención lineal. El único dato reproducible es el SHA-256 del fichero original: `f524299e34277883f36068ec2cd036bac91d16656c39f66279c91408aa0a742b`, y la fecha upstream del fichero (2026-12-22).

## Capacidades
- Soporte de gramática de idioma para el método de entrada RIME en chino mandarín simplificado (`zh-hans`).
- Mejora de la ordenación y desambiguación de candidatos de tecleo pinyin en RIME, siempre que el usuario instale además el diccionario y el esquema correspondientes.
- No es un modelo de generación de texto: no realiza razonamiento, código, matemáticas ni visión.
- No soporta tool calling, function calling ni agentes.
- No tiene capacidades multilingües más allá del chino declarado.
- No dispone de modo thinking ni etiquetas think.
- Su utilidad es la de un recurso de datos estático para un IME, no la de una API de inferencia.

## Casos de uso
- Integración en RIME en escritorio Linux: copiar el `.gram` en el directorio de usuario de RIME y seleccionarlo en el esquema para mejorar la predicción y el ranking de candidatos en chino simplificado.
- Reproducibilidad en pipelines de configuración: fijar una versión concreta mediante el SHA-256 publicado para evitar que una actualización de upstream cambie el comportamiento del IME.
- Distribuciones y sistemas embebidos: empaquetar el fichero en imágenes personalizadas de Linux o en configuraciones de escritorio para garantizar un IME chino consistente sin depender de descargas en tiempo de ejecución.
- Archivado y auditoría: mantener una copia versionada que permita comparar el comportamiento de RIME entre dos fechas de gramática.
- Desarrollo de esquemas RIME personalizados: usar el `.gram` como referencia para ajustar pesos o combinarlo con diccionarios propios orientados a dominios concretos (por ejemplo, terminología técnica).
- Verificación de integridad en entornos con requisitos de cadena de suministro: comprobar el hash antes de desplegar el fichero en equipos de usuarios.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- No requiere GPU: es un fichero de datos consumido por RIME en CPU.
- VRAM estimada para inferencia: no aplica.
- GPU recomendadas: no aplica.
- Uso en GPU de consumo: no aplica.
- Despliegue: mediante el motor de entrada RIME y sus librerías (librime) en Linux, macOS, Windows y distribuciones móviles compatibles; no se despliega con vLLM, llama.cpp, Ollama ni TGI.
- Almacenamiento: el repo ocupa aproximadamente 0,4 GB; conviene reservar ese espacio más la memoria que RIME cargue del fichero en tiempo de ejecución.
- Latencia y throughput: no disponibles de forma pública; dependen del motor RIME y del hardware de la máquina del usuario.

## Comparativa con modelos similares
No disponible. No se han identificado en la información proporcionada otros ficheros `.gram` de RIME comparables con los que contrastar parámetros, contexto, licencia o rendimiento.

## Limitaciones y advertencias
- No es un modelo de lenguaje: no genera texto ni responde a prompts; cualquier expectativa de uso como LLM es incorrecta.
- Solo cubre chino simplificado (`zh-hans`) según la información disponible; el comportamiento en chino tradicional u otros idiomas no está documentado.
- El fichero es una copia no modificada de upstream; cualquier corrección o mejora debe llegar desde `amzxyz/RIME-LMDG`, no desde este repo.
- Licencia CC BY 4.0: permite uso comercial y modificación, pero exige atribución al autor original (`amzxyz`) y a la fuente, e indicar si se han hecho cambios.
- El repo tiene 0 descargas y 1 like, por lo que no existe evidencia comunitaria de uso ni de validación independiente del hash más allá de lo declarado.
- Riesgo de alucinación sesgos conocidos: no aplica en el sentido habitual de un LLM, pero sí puede haber sesgos en los n-gramas del corpus original, que no se documentan.
- Si upstream cambia el fichero `wanxiang-lts-zh-hans.gram`, esta copia quedará desactualizada; conviene fijar siempre el SHA-256 publicado.
- No se indica pipeline ni compatibilidad con versiones concretas de librime; debe validarse antes de desplegar en producción.

## Enlaces
- Hugging Face: https://huggingface.co/fuminsyo/wanxiang-model
- Repositorio upstream (releases LTS): https://github.com/amzxyz/RIME-LMDG/releases/tag/LTS
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
