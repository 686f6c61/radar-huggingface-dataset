# Juangalle/oculi-models

## Resumen

Oculi Models & Offline Core Pack es un repositorio de artefactos de modelos y mapas offline para Oculi (`gallelab/oculi`), una guia de campo offline para Cali y el Valle del Cauca (Colombia). No se trata de un modelo de lenguaje generativo, sino de un paquete de recursos empaquetados en formato ONNX junto con mapas y otros artefactos, orientados a su ejecucion en dispositivos Android sin conexion a red.

El repositorio lo publica el usuario Juangalle y esta etiquetado con las categorias biology, biodiversity, onnx, android y colombia, lo que indica un enfoque de vision por computador o clasificacion biologica aplicada a la identificacion de especies en campo. El tamano del repositorio es de 1,3 GB, coherente con la inclusion de pesos ONNX y teselas de mapas offline.

La relevancia actual del paquete reside en su caracter verificable e inmutable: los artefactos estan verificados mediante SHA-256, lo que permite garantizar la integridad de los modelos y mapas distribuidos en entornos sin conectividad. No se dispone de informacion publica sobre arquitectura, parametros, contexto ni datos de entrenamiento en la model card proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | other (ver LICENSE y NOTICE del repositorio) |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

No se han publicado detalles sobre la arquitectura del modelo en la informacion disponible. El unico dato tecnico confirmado es que los pesos se distribuyen en formato ONNX, lo que sugiere un diseno orientado a la inferencia en dispositivos moviles o entornos de ejecucion ligeros, probablemente mediante ONNX Runtime en Android.

Tampoco se dispone de informacion sobre el volumen de datos de entrenamiento, la composicion del dataset, ni sobre si se aplicaron tecnicas de ajuste como RLHF o DPO. El paquete incluye mapas offline y artefactos auxiliares verificados por SHA-256, pero no se detalla su proceso de generacion ni las fuentes cartograficas empleadas.

## Capacidades

- Ejecucion offline en dispositivos Android, segun las etiquetas del repositorio.
- Procesamiento de artefactos en formato ONNX, presumiblemente para tareas de vision o clasificacion biologica.
- Verificacion de integridad de modelos y mapas mediante SHA-256.
- Incluye mapas offline de Cali y el Valle del Cauca (Colombia).
- No se confirma soporte de generacion de texto, tool calling, agentes ni capacidades multilingues.
- No se confirma soporte de vision, audio ni modo de razonamiento explicito mas alla de lo que implique la etiqueta biology.

## Casos de uso

- Guia de campo offline para biodiversidad: el paquete permite desplegar una aplicacion Android que identifique especies o consulte informacion biologica sin conexion, usando los modelos ONNX y los mapas incluidos.
- Identificacion de especies en zonas rurales del Valle del Cauca: al no requerir red, resulta adecuado para entornos con conectividad limitada donde un biologo o aficionado necesita asistencia en campo.
- Cartografia offline de Cali y su departamento: los mapas empaquetados permiten navegacion y consulta geografica local sin depender de servicios en la nube.
- Distribucion verificable de modelos en produccion: el uso de SHA-256 permite auditar que los artefactos desplegados en dispositivos no han sido alterados.
- Educacion ambiental: la aplicacion puede servir como recurso didactico para reconocer flora y fauna local en escuelas o talleres sin infraestructura de red.
- Investigacion de campo con recogida de datos: los modelos pueden integrarse en flujos de trabajo moviles para clasificar observaciones y asociarlas a ubicaciones del mapa offline.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el formato ONNX sugiere ejecucion en CPU o aceleradores moviles mas que en GPU de escritorio.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no confirmada; el enfoque Android apunta a ejecucion en el propio dispositivo.
- Opciones de despliegue: ONNX Runtime es la opcion coherente con el formato de pesos; no se confirman vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. No se han identificado en la informacion proporcionada modelos comparables de la misma categoria (guias de campo offline con modelos ONNX para biodiversidad).

## Limitaciones y advertencias

- La model card es extremadamente escueta y no documenta arquitectura, entrenamiento ni evaluacion, lo que dificulta valorar su calidad tecnica.
- La licencia es "other": es imprescindible revisar LICENSE y NOTICE antes de cualquier uso comercial o redistribucion.
- No se especifican los idiomas soportados ni el ambito geografico exacto mas alla de Cali y el Valle del Cauca.
- Al tratarse de un paquete de artefactos para una aplicacion concreta (`gallelab/oculi`), su reutilizacion fuera de ese contexto no esta documentada.
- No hay informacion sobre sesgos, tasas de alucinacion o errores de clasificacion; en un contexto de biodiversidad, una identificacion erronea de especies puede tener consecuencias relevantes.
- El repositorio registra 0 descargas y 0 likes, por lo que no existe validacion comunitaria publica.
- La fecha de creacion indicada (2026-12-01) es posterior a la fecha actual, lo que conviene verificar antes de tomar el paquete como estable.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Juangalle/oculi-models
- Aplicacion de referencia: `gallelab/oculi` (mencionada en la model card; no se proporciona URL directa)
- Licencia y atribuciones: archivos LICENSE y NOTICE dentro del repositorio
