# Kyloe18/matte-hatter-beta

## Resumen

Matte Hatter es una herramienta de matting y rotoscoping asistido por IA que se ejecuta como instalador dentro de Nuke, el conocido software de composicion digital de Foundry, y esta diseñada especificamente para Macs con Apple Silicon. La desarrolla Gavin Whittaker (usuario Kyloe18 en Hugging Face) y se distribuye en fase beta publica. El repositorio de Hugging Face actua unicamente como host de descarga del instalador, no como alojamiento de pesos de un modelo entrenado.

El artefacto publicado es un archivo DMG de 4,5 GB, firmado y notarizado por Apple, que corresponde a la version 0.4.4-beta para Apple Silicon. Su funcion es generar mattes (canales alfa) de personas y objetos directamente en el flujo de trabajo de Nuke, sustituyendo parte del trabajo manual de rotoscopia por inferencia automatica.

La relevancia de esta ficha es limitada desde el punto de vista de la evaluacion de modelos: no se publican pesos, arquitectura, parametros ni datos de entrenamiento. Se trata de un producto de software cerrado con licencia propia (`matte-hatter-beta-terms`) que permite uso gratuito incluso en trabajos remunerados, pero cuya informacion tecnica sobre el modelo subyacente no esta disponible publicamente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | matte-hatter-beta-terms (licencia propia, uso gratuito incluido trabajo remunerado) |
| Formato de pesos | no disponible (se distribuye un instalador DMG, no pesos) |

## Arquitectura y entrenamiento

No se ha publicado informacion sobre la arquitectura del modelo subyacente, el volumen o composicion de los datos de entrenamiento, ni si se emplearon tecnicas de ajuste como RLHF o DPO. La model card solo describe el producto como "AI mattes of people and objects inside Nuke" y remite a las instrucciones de instalacion del repositorio de GitHub.

El unico dato tecnico verificable es el del artefacto de distribucion: un instalador `Matte-Hatter-0.4.4-beta-AppleSilicon.dmg` de 4,5 GB, firmado y notarizado por Apple, con hash SHA-256 `951abf89c6e509eec4e7bb1fa36ae2dec743a66bb1d722cae5d55fbf839ba57a`. El tamaño del DMG sugiere la inclusion de pesos y dependencias de inferencia, pero no permite inferir la arquitectura ni el numero de parametros.

## Capacidades

- Generacion de mattes (canales alfa) de personas y objetos en imagenes o secuencias dentro de Nuke.
- Integracion como herramienta nativa del flujo de composicion digital en Nuke.
- Orientado a tareas de rotoscoping y extraccion de primer plano.
- Ejecucion local en Macs con Apple Silicon.
- No se documentan capacidades de generacion de texto, razonamiento, codigo, matematicas, vision general, tool calling ni agentes.

## Casos de uso

- Rotoscopia de personajes en postproduccion audiovisual: el instalador permite generar mattes de actores dentro de Nuke sin salir de la aplicacion, reduciendo el trabajo manual de fotograma a fotograma.
- Extraccion de primer plano en publicidad: para separar productos o modelos del fondo en planos rodados, el matte generado se usa como punto de partida y se refina con las herramientas de Nuke.
- Limpieza y composicion de VFX: los mattes de objetos permiten aislar elementos para integrarlos en nuevas placas o eliminarlos de un plano.
- Previsualizacion rapida en produccion: al ejecutarse localmente en Apple Silicon, permite iterar sobre mattes sin depender de servicios en la nube ni de enviar material a terceros.
- Trabajo en estudios con flujos macOS: equipos que ya trabajan en Mac con Nuke pueden incorporar la herramienta sin cambiar de plataforma.
- Proyectos con presupuesto limitado: la licencia permite uso gratuito incluso en trabajos remunerados, lo que la hace adecuada para producciones pequenas o freelance.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Plataforma: exclusivamente Macs con Apple Silicon (segun el nombre del instalador y la model card).
- VRAM estimada: no disponible.
- GPU recomendadas: no disponible; el producto esta atado al hardware Apple Silicon.
- Compatibilidad con GPU consumer (NVIDIA/AMD): no disponible; el instalador es solo para macOS Apple Silicon.
- Opciones de despliegue: instalacion del DMG en macOS; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se han proporcionado datos de arquitectura, parametros ni rendimiento que permitan comparar con otras herramientas de matting o rotoscopia asistida por IA.

## Limitaciones y advertencias

- No se publican pesos ni arquitectura; es un producto de software cerrado distribuido como instalador.
- La informacion tecnica sobre el modelo subyacente es practicamente inexistente, lo que impide evaluar sesgos, alucinacion o robustez.
- Plataforma restringida a macOS con Apple Silicon; no hay version para Windows ni Linux.
- Requiere Nuke para su uso previsto.
- La licencia es propia (`matte-hatter-beta-terms`) y debe consultarse en el enlace indicado antes de su uso en produccion; aunque la model card afirma que es gratuita incluso para trabajo remunerado, conviene verificar los terminos completos.
- Al ser una beta publica (version 0.4.4), cabe esperar inestabilidad y cambios de comportamiento entre versiones.
- No se documentan idiomas soportados ni capacidades multilingues.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Kyloe18/matte-hatter-beta
- Instrucciones de instalacion y repositorio del proyecto: https://github.com/gavdalf/matte-hatter-beta
- Terminos de licencia: https://github.com/gavdalf/matte-hatter-beta/blob/main/LICENSE.md
