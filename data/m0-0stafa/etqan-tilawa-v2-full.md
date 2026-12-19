# m0-0stafa/etqan-tilawa-v2-full

## Resumen

Etqan Tilawa v2 full es un espejo (mirror) no modificado del modelo `tilawa-v2-full-c16-l128-int8@1`, un modelo de reconocimiento fonemico en streaming para recitacion del Coran desarrollado por el proyecto Tilawa (yazinsai). El modelo se distribuye en formato ONNX con cuantizacion int8 y un tamano de fichero de 67.805.289 bytes (aproximadamente 64,7 MiB). Este repositorio de Hugging Face existe unicamente como fuente de descarga de respaldo para la aplicacion Etqan, de modo que si el servidor original tilawa.dev cae o cambia, la aplicacion pueda seguir descargando la version de mayor precision en lugar de degradar a una variante mas ligera.

El modelo resuelve un problema especifico: la evaluacion automatica de la recitacion del Coran (tajwid y pronunciacion) mediante reconocimiento de fonemas en tiempo real. La relevancia de este repositorio es de infraestructura mas que de investigacion: garantiza la disponibilidad de los pesos bajo licencia CC BY 4.0 con un SHA-256 fijado que la aplicacion verifica antes de aceptar el fichero. No se dispone de informacion sobre arquitectura interna, numero de parametros, longitud de contexto ni idiomas soportados mas alla de lo indicado en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de reconocimiento de fonemas en streaming; detalles internos no publicados) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int8 (según el identificador `int8` del modelo original) |
| Idiomas soportados | no disponible (orientado a recitacion del Coran en arabe) |
| Licencia | CC BY 4.0 (pesos); MIT para el codigo del proyecto original |
| Formato de pesos | ONNX (`model.onnx`, 67.805.289 bytes, sha256 `755f72bd74d7a1867823ad1a5849c04439454a0fbf571713a49168a01c157f8a`) |

## Arquitectura y entrenamiento

No se han publicado detalles de arquitectura en la informacion disponible. El identificador del modelo (`tilawa-v2-full-c16-l128-int8`) sugiere una configuracion con dos parametros de dimension (`c16`, `l128`, probablemente canales y capas o longitud) y cuantizacion int8, pero no se confirma su significado. El modelo se describe como un modelo de fonemas en streaming para recitacion del Coran, lo que implica procesamiento incremental de audio.

Tampoco se dispone de informacion sobre el numero de tokens o horas de audio de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de ajuste como RLHF o DPO. El fichero `NOTICE.md` del proyecto original, copiado sin cambios en este repositorio, lista las fuentes de datos de entrenamiento y sus condiciones de atribucion, que aplican a cualquier redistribucion del modelo.

## Capacidades

- Reconocimiento de fonemas en streaming para recitacion del Coran.
- Evaluacion de recitacion (tajwid y pronunciacion) integrada en la aplicacion Etqan.
- Ejecucion en formato ONNX con cuantizacion int8, orientada a despliegue ligero (aproximadamente 65 MiB).
- Verificacion de integridad mediante SHA-256 fijado, que la aplicacion comprueba antes de aceptar el fichero.
- No se dispone de informacion sobre soporte de tool calling, agentes, razonamiento multi-paso, vision, audio general ni capacidades multilingues.

## Casos de uso

- Evaluacion automatica de recitacion del Coran en la aplicacion Etqan: el modelo recibe audio de la recitacion y devuelve fonemas para comparar con la pronunciacion esperada, permitiendo correcciones de tajwid en tiempo real.
- Descarga de respaldo en produccion: la aplicacion Etqan configura una lista de URLs (`full.urls`) y prueba la siguiente si la primera falla por red, 404 o SHA incorrecto; este repositorio actua como segunda fuente.
- Distribucion verificable: al fijar el SHA-256 de `model.onnx`, cualquier integrador puede comprobar que los pesos no han sido alterados antes de cargarlos.
- Uso offline en dispositivos con recursos limitados: el tamano de 65 MiB y la cuantizacion int8 permiten ejecutar el modelo en moviles o navegadores mediante runtime ONNX.
- Integracion en pipelines de evaluacion de recitacion: el modelo puede servir como componente de un sistema mayor que alinee fonemas detectados con el texto canonico.
- Reutilizacion bajo CC BY 4.0: terceros pueden redistribuir los pesos en sus propias aplicaciones siempre que mantengan la atribucion al proyecto Tilawa y la licencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible; el fichero ONNX ocupa aproximadamente 65 MiB en disco, por lo que la huella en memoria es reducida.
- GPU recomendadas: no disponible; el modelo esta pensado para ejecucion ligera y no se especifican requisitos de GPU.
- Compatibilidad con GPU de consumo: previsiblemente si, dado el tamano del fichero, aunque no se confirma en la informacion disponible.
- Opciones de despliegue: runtime ONNX (ONNX Runtime) en movil, escritorio o navegador; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se han identificado en la informacion proporcionada modelos comparables de reconocimiento fonemico para recitacion del Coran.

## Limitaciones y advertencias

- El repositorio es un espejo no modificado; no debe alterarse `model.onnx` ni su SHA-256, ya que la aplicacion rechaza el fichero si cambia.
- La licencia CC BY 4.0 exige atribucion al proyecto Tilawa y mantiene las condiciones de atribucion de las fuentes de datos descritas en `NOTICE.md`.
- No se dispone de informacion sobre sesgos, riesgo de alucinacion, limitaciones de contexto o cobertura idiomatica.
- El modelo esta especializado en recitacion del Coran; no hay evidencia de que funcione en otros dominios de audio.
- No se dispone de datos de rendimiento ni de evaluaciones publicadas que permitan estimar su precision en produccion.
- El repositorio no incluye pipeline declarado en Hugging Face ni idiomas declarados, lo que limita su descubrimiento y uso automatico.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/m0-0stafa/etqan-tilawa-v2-full
- Fuente original del modelo: https://tilawa.dev/v2/models/tilawa-v2-full-c16-l128-int8/1/model.onnx
- Proyecto Tilawa: https://tilawa.dev
- Repositorio GitHub de Tilawa: https://github.com/yazinsai/tilawa
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
