# islamII3620/NeighborAGI

## Resumen

NeighborAGI es una aplicacion de escritorio para Windows 10 y 11 (64 bits) distribuida a traves de Hugging Face por el usuario islamII3620. No se trata de un modelo de lenguaje con pesos publicos, sino de un asistente de escritorio empaquetado como instalador ejecutable (`NeighborAGI-Setup-x64.exe`) que se presenta como "un personaje vivo en tu pantalla" con memoria, ajustes y conversaciones almacenadas localmente en el equipo del usuario. El repositorio ocupa 9,5 GB y contiene exclusivamente las releases publicadas del producto.

El producto se posiciona como un asistente conversacional multimodal que responde por voz o texto, lee la pantalla, escribe codigo y ejecuta tareas junto al usuario, con un modo "focused" (Ctrl + Espacio) orientado a trabajo serio. Declara soporte para ingles, arabe y ruso, actualizaciones firmadas con Ed25519 de aproximadamente 15 MB y un modelo de activacion mediante cuenta de usuario vinculada al equipo. La licencia es propietaria (EULA mostrada durante la instalacion) y el codigo fuente no es publico.

Es relevante ahora como caso de estudio de distribucion de asistentes de IA en formato binario cerrado a traves de un hub de modelos abiertos: no hay informacion publica sobre arquitectura, parametros, contexto, datos de entrenamiento ni benchmarks, lo que impide evaluarlo tecnicamente como modelo y obliga a tratarlo como software de escritorio. La ficha siguiente documenta lo que si es verificable y marca explicitamente como "no disponible" todo lo que la model card no declara.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Ingles, arabe, ruso (segun la model card y los tags) |
| Licencia | Propietaria (NeighborAGI End User License Agreement); componentes open source con sus propias licencias |
| Formato de pesos | no disponible (el repositorio contiene un instalador `.exe` para Windows x64, no pesos de modelo) |

## Arquitectura y entrenamiento

No se ha publicado informacion sobre la arquitectura del modelo subyacente: la model card no menciona si se trata de un transformer, MoE, SSM o un sistema hibrido, ni el numero de parametros, capas o dimensiones ocultas. Tampoco se indica la longitud de contexto soportada, el esquema de cuantizacion utilizado en el binario distribuido ni el formato de los pesos internos.

Respecto al entrenamiento, la documentacion disponible no detalla el volumen de tokens, la composicion del dataset, ni si se aplicaron tecnicas de alineacion como RLHF, DPO o instruccion supervisada. Lo unico verificable es el mecanismo de distribucion: releases firmadas con Ed25519, verificacion de SHA-256 antes de instalar y actualizaciones incrementales de unos 15 MB, lo que sugiere un empaquetado con componentes actualizables de forma independiente, pero sin transparencia sobre el stack de inferencia.

## Capacidades

- Generacion de texto conversacional por voz o texto, segun la descripcion del producto.
- Lectura de pantalla ("reads your screen") como entrada contextual, sin detalle tecnico sobre el metodo (OCR, captura de ventanas, accesibilidad de Windows).
- Escritura y generacion de codigo ("writes, codes"), sin especificar lenguajes ni benchmarks.
- Ejecucion de tareas en el escritorio ("gets things done with you"), sin documentar el mecanismo de automatizacion ni permisos requeridos.
- Memoria persistente local de ajustes y conversaciones, con la promesa de que los datos no salen del equipo salvo envio explicito.
- Modo "focused" activable con Ctrl + Espacio, descrito como respuestas mas profundas para trabajo real; no se documenta si implica un modelo distinto o un prompt de sistema diferente.
- Soporte multilingue declarado para ingles, arabe y ruso; no se indica cobertura de otros idiomas.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, vision estructurada, audio nativo ni modo de razonamiento explicito con etiquetas think.

## Casos de uso

- Asistencia de escritorio integrada: el usuario invoca al asistente con Ctrl + B o Ctrl + Espacio sobre cualquier aplicacion de Windows, lo que encaja en flujos de trabajo ofimaticos donde se necesita consultar o redactar sin cambiar de ventana.
- Redaccion y edicion de texto sobre la marcha: al leer la pantalla y aceptar entrada por voz, resulta adecuado para dictado y correccion de documentos en entornos con acceso limitado al teclado.
- Apoyo a programacion en el puesto de trabajo: la capacidad declarada de "escribir y programar" permite usarlo como copiloto local en un IDE de Windows, aunque sin datos publicos de calidad sobre HumanEval o similares.
- Uso en entornos con requisitos de privacidad: al mantener memoria y conversaciones en el equipo y no requerir administrador para instalarse, encaja en equipos corporativos con restricciones de instalacion y donde no se permite enviar datos a la nube por defecto.
- Atencion en idiomas arabe y ruso: el soporte declarado de estas lenguas lo hace candidato para usuarios que necesitan asistencia conversacional en esos idiomas en un escritorio Windows, si bien no hay evaluacion publica de calidad.
- Despliegue en equipos de bajos privilegios: la instalacion sin derechos de administrador y las actualizaciones firmadas de 15 MB facilitan el mantenimiento en parques de equipos gestionados por terceros.
- Verificacion de integridad en distribuciones internas: el esquema `latest.json` + firma Ed25519 permite a un equipo de TI auditar cada release antes de desplegarla, lo que sirve como caso de uso de cadena de suministro controlada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el producto se distribuye como aplicacion de escritorio y no se especifica si la inferencia es local, remota o hibrida.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Sistema operativo: Windows 10 (version 1809) o Windows 11, 64 bits; no se menciona soporte de Linux ni macOS.
- Espacio en disco: el repositorio de releases ocupa 9,5 GB, aunque el instalador y las actualizaciones son de tamano mucho menor (actualizaciones de unos 15 MB); no se detalla el espacio requerido tras la instalacion.
- Opciones de despliegue: instalador `.exe` propio con actualizaciones firmadas; no se menciona compatibilidad con vLLM, llama.cpp, Ollama, TGI ni otros runners.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Producto | Tipo | Parametros | Contexto | Licencia | Distribucion |
|---|---|---|---|---|---|
| NeighborAGI | Asistente de escritorio Windows | no disponible | no disponible | Propietaria (EULA) | Instalador `.exe` en Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de informacion suficiente para establecer una comparativa tecnica con otros asistentes de escritorio o modelos de la misma categoria, ya que no se publican parametros, contexto ni resultados de evaluacion del producto.

## Limitaciones y advertencias

- Ausencia total de transparencia tecnica: no se publican arquitectura, parametros, contexto, dataset ni benchmarks, lo que impide una evaluacion independiente de calidad y seguridad.
- Licencia propietaria: el uso esta sujeto al EULA mostrado durante la instalacion; no se permite inspeccionar ni modificar el codigo, y las condiciones de uso comercial deben verificarse en dicho acuerdo.
- Requiere crear una cuenta en un sitio web externo y vincularla al equipo para activar el producto, lo que introduce dependencia de un servicio de terceros y de un dominio alojado en un subdominio de Cloudflare Workers.
- Acceso a la pantalla y capacidad de "actuar" en el escritorio: implican permisos sensibles sobre la sesion del usuario; no se documenta el alcance exacto, el sandboxing ni las garantias de aislamiento.
- Afirmacion de privacidad no verificable: la model card asegura que los datos no salen del equipo, pero al ser software cerrado no es posible auditarlo.
- Riesgo de alucinacion: inherente a cualquier asistente generativo; sin benchmarks ni documentacion de alineacion no se puede estimar su magnitud.
- Cobertura limitada de idiomas declarada (ingles, arabe, ruso); el espanol no figura entre los idiomas soportados.
- Superficie de cadena de suministro: aunque las releases se firman con Ed25519 y se verifica SHA-256, el binario se ejecuta con los privilegios del usuario y no se publica el codigo fuente.
- Cero traccion verificable en el hub: 0 descargas y 0 likes en el momento de la consulta, sin issues ni discusion publica que permita contrastar experiencias.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/islamII3620/NeighborAGI
- Archivos del repositorio: https://huggingface.co/islamII3620/NeighborAGI/tree/main
- Instalador para Windows: https://huggingface.co/islamII3620/NeighborAGI/resolve/main/NeighborAGI-Setup-x64.exe
- Manifiesto de release: https://huggingface.co/islamII3620/NeighborAGI/blob/main/latest.json
- Firma del manifiesto: https://huggingface.co/islamII3620/NeighborAGI/blob/main/latest.json.sig
- Sitio web del producto: https://neighboragi-web.karmenluna937.workers.dev
- Registro de cuenta: https://neighboragi-web.karmenluna937.workers.dev/signup
