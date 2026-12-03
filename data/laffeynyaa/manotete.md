# LaffeyNyaa/manotete

## Resumen

Manotete es un repositorio espejo (mirror no oficial) publicado por el usuario LaffeyNyaa que agrupa los ficheros GGUF empleados por la aplicacion Manotete para sintesis de voz y traduccion en local. No se trata de un modelo entrenado por el autor, sino de una recopilacion de pesos cuantizados de dos modelos upstream: Qwen3-TTS-12Hz-0.6B-Base de Qwen (text-to-speech) y Hy-MT2-1.8B de Tencent (traduccion automatica). El repositorio existe para facilitar la descarga de los binarios exactos que consume dicha aplicacion.

El pipeline declarado en Hugging Face es "translation", aunque el contenido real combina dos tareas distintas: sintesis de voz y traduccion. El peso total de los parametros en safetensors es de 1.791.080.448 (aproximadamente 1,8 mil millones), lo que corresponde al modelo de traduccion Hy-MT2-1.8B, mientras que el modelo TTS de 0,6B se distribuye como GGUF cuantizado junto con su fichero mmproj (proyector multimodal).

La relevancia de este repositorio es practica: ofrece los artefactos listos para inferencia local en formato GGUF con cuantizacion Q4_K_M, bajo licencia Apache-2.0, lo que permite desplegar un pipeline de traduccion con salida de voz sin depender de servicios en la nube. No obstante, la informacion tecnica detallada (arquitectura, datos de entrenamiento, benchmarks) no esta incluida en el repositorio y remite a las model cards upstream.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (hereda de los modelos upstream: Qwen3-TTS-12Hz-0.6B-Base y Hy-MT2-1.8B) |
| Parametros totales | 1.791.080.448 (safetensors); el componente TTS es de 0,6B y el de traduccion de 1,8B |
| Parametros activos | no disponible (no se declara que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (GGUF) |
| Idiomas soportados | no disponible (la model card no los detalla) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (Qwen3-TTS-12Hz-0.6B-Base-Q4_K_M.gguf, mmproj-Qwen3-TTS-12Hz-0.6B-Base-Q4_K_M.gguf, Hy-MT2-1.8B-Q4_K_M.gguf) |

## Arquitectura y entrenamiento

El repositorio no documenta arquitectura ni proceso de entrenamiento propios: es un espejo de artefactos. El componente de sintesis de voz proviene de Qwen3-TTS-12Hz-0.6B-Base, un modelo TTS de Qwen con un tamano de 0,6B y una tasa de muestreo de 12 Hz en la representacion de audio; se distribuye junto a un fichero mmproj, lo que sugiere un proyector multimodal para alinear representaciones de texto y audio. El componente de traduccion proviene de tencent/Hy-MT2-1.8B-GGUF, un modelo de traduccion automatica de Tencent de 1,8B parametros.

No se dispone en la informacion proporcionada de datos sobre numero de tokens de entrenamiento, composicion del dataset, tecnicas de alineacion (RLHF/DPO) ni innovaciones tecnicas especificas. Cualquier detalle de este tipo debe consultarse en las model cards upstream enlazadas por el autor.

## Capacidades

- Sintesis de voz (text-to-speech) mediante el componente Qwen3-TTS-12Hz-0.6B-Base, con representacion de audio a 12 Hz.
- Traduccion automatica de texto mediante el componente Hy-MT2-1.8B.
- Integracion de ambas tareas en un pipeline local de traduccion con salida hablada, que es el proposito declarado de la aplicacion Manotete.
- Inferencia local en formato GGUF, compatible con runtimes de cuantizacion tipo llama.cpp.
- Etiqueta "endpoints_compatible" en Hugging Face, lo que indica compatibilidad con el sistema de endpoints de la plataforma.
- Etiqueta "conversational" en los metadatos, aunque no se detalla el soporte conversacional concreto.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles en la documentacion del repositorio (dependen del modelo Hy-MT2 upstream).

## Casos de uso

- Traduccion de documentos con locucion: se encadena Hy-MT2-1.8B para traducir el texto y Qwen3-TTS para generar el audio traducido, lo que permite producir versiones habladas de articulos o manuales sin salir del equipo local.
- Subtitulado y doblaje de videos: el pipeline puede tomar transcripciones, traducirlas y sintetizar la voz en el idioma destino, util para creadores que necesitan versiones multilingues de su contenido sin servicios cloud.
- Asistentes de voz para aplicaciones de escritorio: la aplicacion Manotete ya consume estos GGUF, de modo que un desarrollador puede reutilizarlos para dotar a su propia herramienta de lectura en voz alta con traduccion integrada.
- Accesibilidad: conversion de texto a voz para personas con discapacidad visual o dificultades de lectura, con la posibilidad de traducir el material antes de la locucion.
- Aprendizaje de idiomas: generacion de audio en el idioma meta a partir de texto en el idioma origen, con cuantizacion Q4_K_M que reduce los requisitos de memoria para ejecucion en portatiles.
- Prototipado de productos de traduccion: al ser Apache-2.0 y formato GGUF, sirve para validar rapidamente una idea de producto de traduccion con voz antes de invertir en modelos mayores o en APIs comerciales.
- Procesamiento por lotes en servidores sin GPU dedicada: el tamano de 1,8 GB del repositorio y la cuantizacion Q4_K_M permiten ejecutar el pipeline en CPU con requisitos modestos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 1,8 GB en total; el componente de traduccion Q4_K_M ronda 1,1-1,3 GB y el TTS Q4_K_M junto con su mmproj anade varios cientos de MB. En la practica, la inferencia completa puede caber en 2-3 GB de VRAM o incluso ejecutarse en CPU.
- GPU recomendadas: no se especifican en la informacion disponible. Por tamano, cualquier GPU consumer con 4 GB o mas de VRAM (GTX 1650, RTX 3050, RTX 4060) deberia ser suficiente; GPU de datacenter como A100 o H100 no son necesarias.
- Cabe en GPU consumer: si, previsiblemente en la mayoria de tarjetas con 4 GB o mas de VRAM.
- Opciones de despliegue: llama.cpp y derivados (Ollama, LM Studio) por el formato GGUF; la etiqueta endpoints_compatible sugiere tambien el uso a traves de los endpoints de Hugging Face.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Manotete (este repo) | 1,8B (traduccion) + 0,6B (TTS) | no disponible | Traduccion + TTS | Apache-2.0 | GGUF en Hugging Face |
| Qwen/Qwen3-TTS-12Hz-0.6B-Base | 0,6B | no disponible | TTS | no disponible en esta ficha | Hugging Face (upstream) |
| tencent/Hy-MT2-1.8B-GGUF | 1,8B | no disponible | Traduccion | no disponible en esta ficha | Hugging Face (upstream) |

La comparativa con alternativas de terceros no esta disponible en la informacion proporcionada; los unicos terminos de comparacion documentados son los propios modelos upstream que componen el repositorio.

## Limitaciones y advertencias

- No es un modelo original: es un espejo no oficial, por lo que la calidad, el mantenimiento y la actualizacion dependen del autor del repositorio y de los modelos upstream.
- La model card no documenta sesgos, tasas de alucinacion ni evaluaciones de calidad; no hay garantias empiricas sobre el rendimiento en produccion.
- La lista de idiomas soportados no esta disponible en el repositorio; debe verificarse en las model cards de Qwen3-TTS y Hy-MT2.
- La cuantizacion Q4_K_M introduce perdida de precision respecto a los pesos originales, con posible degradacion en la naturalidad de la voz y en la fidelidad de la traduccion.
- El pipeline declarado es "translation", pero el repositorio contiene dos tareas; quien lo integre debe orquestar ambos componentes por separado.
- Aunque la licencia declarada es Apache-2.0, conviene revisar el fichero NOTICE.md y las licencias upstream para confirmar las condiciones de uso comercial de cada componente.
- No se documentan requisitos de hardware, latencia ni throughput, lo que dificulta planificar un despliegue en produccion sin pruebas propias.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/LaffeyNyaa/manotete
- Repositorio de la aplicacion Manotete: https://github.com/LaffeyNyaa/manotete
- Modelo TTS upstream: https://huggingface.co/Qwen/Qwen3-TTS-12Hz-0.6B-Base
- Modelo de traduccion upstream: https://huggingface.co/tencent/Hy-MT2-1.8B-GGUF
- Licencia del repositorio: https://huggingface.co/LaffeyNyaa/manotete/blob/main/LICENSE.txt
- Aviso legal del repositorio: https://huggingface.co/LaffeyNyaa/manotete/blob/main/NOTICE.md
