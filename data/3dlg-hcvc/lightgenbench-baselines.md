# 3dlg-hcvc/LightgenBench-baselines

## Resumen

LightGenBench-baselines es un repositorio de checkpoints publicado por 3dlg-hcvc (grupo de investigacion en vision y graficos 3D de la Simon Fraser University) que reune los pesos y configuraciones de entrenamiento de las cuatro lineas base del benchmark LightGenBench, presentado en 3DV 2027. No es un unico modelo generativo de texto, sino un conjunto de modelos de generacion 3D orientados a la prediccion de propiedades de emision de superficie, es decir, la generacion de activos 3D con materiales emisivos.

El repositorio se organiza en cuatro directorios, uno por linea base: TEXGen-Emission, TRELLIS.2-Emission, SegviGen-Emission y Hunyuan3D-Emission. Cada uno deriva de un modelo de generacion 3D existente adaptado a la tarea de emision, e incluye sus pesos junto a la configuracion de entrenamiento correspondiente. El tamano total del repositorio es de 27,4 GB.

Su interes radica en que permite reproducir la comparativa del benchmark LightGenBench de forma aislada, descargando unicamente la carpeta del metodo que interese. La model card y los propios archivos repartidos por carpetas remiten a los repositorios de codigo de cada metodo para las instrucciones de inferencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (cuatro lineas base 3D independientes, una por carpeta) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | other, por carpeta (cada directorio tiene su propio LICENSE.md) |
| Formato de pesos | no disponible |

## Arquitectura y entrenamiento

El repositorio encapsula cuatro arquitecturas distintas, una por linea base, cada una heredada de su metodo de origen: TEXGen-Emission, TRELLIS.2-Emission, SegviGen-Emission y Hunyuan3D-Emission. Cada directorio contiene los pesos del modelo y su configuracion de entrenamiento, lo que permite reproducir la adaptacion descrita en cada implementacion. No se publica en el repositorio informacion sobre arquitectura interna, numero de parametros, volumen de datos de entrenamiento, composicion del dataset ni metodos de ajuste como RLHF o DPO.

El dataset asociado es 3dlg-hcvc/LightgenBench, definido para la evaluacion de generacion de emision 3D. Tampoco se documentan en la model card datos ttécnicos sobre el proceso de entrenamiento de las lineas base, fuera de la referencia al codigo de cada carpeta.

## Capacidades

- Generacion 3D de activos con propiedades de emision de superficie (la tarea LightGenBench).
- Cuatro metodos de generacion 3D comparables bajo un mismo benchmark: TEXGen-Emission, TRELLIS.2-Emission, SegviGen-Emission y Hunyuan3D-Emission.
- Uso como referencia para evaluacion y reproduccion de resultados en 3DV 2027.
- Descarga selectiva de una sola linea base mediante el filtro `--include` de `hf download`.
- Soporte de tool calling: no disponible.
- Capacidades de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Capacidad especial: generacion de emision en 3D.

## Casos de uso

- Reproduccion de resultados del benchmark: descargar una o varias carpetas con `hf download` y evaluar el conjunto de checkpoints junto al dataset LightgenBench para verificar las cifras publicadas.
- Comparativa de metodos 3D: usar las cuatro lineas base con la misma configuracion de evaluacion para aislar diferencias entre TEXGen, TRELLIS.2, SegviGen y Hunyuan3D en la tarea de emision.
- Investigacion en renderizado y graficos: partir de un modelo preentrenado de generacion 3D y adaptarlo a escenas con elementos emisivos, como neon, pantallas o iluminacion volumetrica.
- Desarrollo de herramientas de diseno 3D: los checkpoints pueden servir como punto de partida en pipelines que generen activos 3D con materiales emisivos para estudios de juego, visualizacion arquitectonica o simulacion de iluminacion.
- Produccion de contenido para visores y entornos 3D: generar activos con emision para integrarlos en plataformas de visualizacion antes de render final.
- Estudio academicos: cita y extension de la configuracion del benchmark para publicaciones que comparen nuevas arquitecturas 3D frente a las lineas base de LightGenBench.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: no disponible para inferencia directa; el repositorio remite a los repositorios de codigo de cada metodo para el procedimiento de ejecucion.
- Latencia y throughput estimados: no disponible.
- Espacio en disco: 27,4 GB para el repositorio completo; se puede reducir descargando una unica carpeta con `--include`.

## Comparativa con modelos similares

| Linea base | Origen / codigo | Carpeta en el repositorio | Licencia | Disponibilidad |
|---|---|---|---|---|
| TEXGen-Emission | dongchen-yang/TEXGen-Emission | TEXGen-Emission/ | per-folder | Publicada |
| TRELLIS.2-Emission | 3dlg-hcvc/TRELLIS.2-Emission | TRELLIS.2-Emission/ | per-folder | Publicada |
| SegviGen-Emission | 3dlg-hcvc/SegviGen-Emission | SegviGen-Emission/ | per-folder | Publicada |
| Hunyuan3D-Emission | dongchen-yang/Hunyuan3D-Emission | Hunyuan3D-Emission/ | per-folder | Publicada |

No se dispone de cifras de rendimiento ni de otros modelos comparables fuera de estas cuatro lineas base, por lo que la comparativa se limita a los datos disponibles en la model card.

## Limitaciones y advertencias

- La licencia es `other` y se aplica por carpeta: cada linea base tiene su propio LICENSE.md, por lo que las condiciones de uso comercial pueden diferir entre metodos y deben revisarse una a una.
- No hay informacion sobre sesgos, datos de entrenamiento ni composicion del dataset en la model card.
- No hay informacion sobre calidad de generacion, alucinacion geometrica o artefactos en los activos 3D producidos.
- No se especifican idiomas ni capacidades de texto: es un repositorio de modelos 3D, no un modelo de lenguaje.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia publica de uso en produccion.
- La reproducion requiere consultar los repositorios de codigo de cada metodo (enlaces en la seccion de enlaces) para conocer el procedimiento de inferencia y las dependencias.
- Los datos de parametros, cuantizacion y formato de pesos no aparecen en la model card y deben obtenerse de cada carpeta o repositorio de origen.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/3dlg-hcvc/LightgenBench-baselines
- Dataset asociado: https://huggingface.co/datasets/3dlg-hcvc/LightgenBench
- Repositorio del benchmark: https://github.com/3dlg-hcvc/lightgenbench
- TEXGen-Emission: https://github.com/dongchen-yang/TEXGen-Emission
- TRELLIS.2-Emission: https://github.com/3dlg-hcvc/TRELLIS.2-Emission
- SegviGen-Emission: https://github.com/3dlg-hcvc/SegviGen-Emission
- Hunyuan3D-Emission: https://github.com/dongchen-yang/Hunyuan3D-Emission
- Licencia: https://huggingface.co/3dlg-hcvc/LightgenBench-baselines#license
