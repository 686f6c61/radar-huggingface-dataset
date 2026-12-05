# fdfsde/krea2-lora-mirror

## Resumen

Krea 2 LoRA mirror es un repositorio espejo alojado en Hugging Face por el usuario fdfsde que replica un conjunto de adaptadores LoRA publicados originalmente en Civitai bajo el identificador 2801881, titulado "krea2 sex" y atribuido a EasonnLi. No se trata de un modelo base, sino de una coleccion de 34 ficheros safetensors que actuan como LoRAs sobre un modelo de difusion denominado Krea 2, orientados a la generacion de imagenes de contenido adulto explicito (NSFW) con control de posturas y actos concretos mediante palabras de activacion especificas.

El repositorio no incluye model card tecnica del modelo base, no documenta arquitectura, numero de parametros, longitud de contexto ni proceso de entrenamiento. La informacion disponible se limita a la tabla de ficheros con sus hashes SHA256, la version de Civitai de la que provienen y la primera palabra de activacion (trigger) de cada uno. El tamano total del repositorio es de 9,1 GB repartidos entre los 34 adaptadores.

Por su naturaleza (LoRA de difusion para contenido adulto), este repositorio queda fuera del ambito de los modelos de lenguaje y de las fichas de evaluacion convencionales para desarrolladores e investigadores. La ficha que sigue documenta lo que se puede verificar y marca explicitamente como no disponible todo aquello que la fuente no proporciona.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre un modelo de difusion denominado Krea 2; arquitectura del modelo base no disponible |
| Parametros totales | no disponible (depende del modelo base y del rango del adaptador, no documentado) |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje) |
| Tipos de cuantizacion | no disponible; los pesos se distribuyen en safetensors (precision original del adaptador) |
| Idiomas soportados | no disponible; las palabras de activacion estan en ingles |
| Licencia | no disponible (la model card remite a la pagina original de Civitai) |
| Formato de pesos | safetensors (34 ficheros) |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura del modelo base Krea 2 ni sobre el proceso de entrenamiento de los adaptadores. Por la naturaleza del artefacto (ficheros safetensors de tipo LoRA y la etiqueta `lora` del repositorio) se trata de adaptadores de bajo rango pensados para inyectarse sobre un modelo de difusion preentrenado, pero no se documentan rango, dimensiones de las matrices, dataset de entrenamiento, numero de pasos, learning rate ni tecnicas de regularizacion.

La unica informacion tecnica verificable es la tabla de ficheros: cada adaptador corresponde a una version concreta de Civitai, tiene un SHA256 publicado y una palabra de activacion asociada (por ejemplo `blowjob`, `spooning fuck`, `doggy style`, `krea2cum`, `kreamissionary`). Algunos ficheros no declaran trigger en la tabla (el caso de `krea2pose_leg.safetensors`). No se documenta si los adaptadores se entrenaron de forma independiente o como variantes de un mismo entrenamiento.

## Capacidades

- Generacion de imagenes de contenido adulto explicito (NSFW) sobre el modelo base Krea 2, mediante la inyeccion de los adaptadores LoRA.
- Control de posturas y actos especificos mediante palabras de activacion dedicadas (una por fichero, segun la tabla de la model card).
- Compatibilidad esperada con el ecosistema de difusion que cargue LoRAs en formato safetensors (no confirmado en la fuente).
- No se documentan capacidades de generacion de texto, razonamiento, codigo, matematicas, vision, tool calling, agentes ni multilingues; el artefacto no es un modelo de lenguaje.
- No se documenta modo thinking, audio ni ninguna capacidad multimodal mas alla de la generacion de imagen del modelo base.

## Casos de uso

- Investigacion sobre adaptadores LoRA en difusion: el repositorio permite estudiar como se estructuran 34 adaptadores independientes con triggers distintos y hashes verificables, util para analisis de procedencia y trazabilidad de artefactos.
- Verificacion de integridad de artefactos: los SHA256 publicados permiten comprobar la correspondencia entre el espejo de Hugging Face y las versiones originales de Civitai, util en pipelines de auditoria de modelos.
- Experimentacion con control de postura en generacion de imagen: cada LoRA asocia una palabra de activacion a una postura concreta, lo que permite probar tecnicas de composicion de adaptadores y pesos de mezcla.
- Estudio de casos de contenido NSFW y moderacion: el repositorio sirve como ejemplo de artefacto que requiere filtrado y politicas de acceso en plataformas de distribucion de modelos.
- Docencia sobre licencias y atribucion: la model card remite explicitamente a la licencia y credito de la pagina original de Civitai, lo que ilustra practicas de espejado y atribucion.
- Analisis de sesgos y representacion en modelos de difusion: permite examinar que posturas y actos se codifican como categorias discretas y con que vocabulario de activacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; depende del modelo base Krea 2, que no se documenta en la fuente.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: no disponible; los adaptadores estan en safetensors y requeririan el runtime del modelo base de difusion correspondiente, no confirmado.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria (LoRAs de difusion para contenido adulto) con parametros, contexto, rendimiento o licencia verificables.

## Limitaciones y advertencias

- Contenido adulto explicito (NSFW): el repositorio esta etiquetado como `not-for-all-audiences` y su uso esta restringido a mayores de edad y a entornos con las politicas de contenido adecuadas.
- Licencia no disponible: la model card delega en la pagina original de Civitai; no se puede confirmar si el uso comercial esta permitido, por lo que debe verificarse antes de cualquier despliegue en produccion.
- Falta total de documentacion tecnica: no hay arquitectura del modelo base, parametros, contexto, dataset ni proceso de entrenamiento, lo que impide evaluar calidad, sesgos o robustez de forma rigurosa.
- Procedencia: se trata de un espejo no oficial de artefactos de Civitai; la autoria y los derechos corresponden al autor original (EasonnLi) y a la plataforma de origen.
- Riesgo de contenido no consentido o de representaciones daninas: los modelos de difusion NSFW pueden generar contenido problematico; se recomienda moderacion y revision humana en cualquier uso.
- Idiomas: las palabras de activacion estan en ingles; no se documenta soporte para otros idiomas.
- Alucinacion y fidelidad: no aplica en el sentido de modelos de lenguaje, pero si en cuanto a la fidelidad de la postura generada respecto al trigger, que no esta cuantificada en la fuente.
- Sin senales de adopcion: 0 descargas y 0 likes en el momento de la consulta, lo que sugiere ausencia de validacion por parte de la comunidad.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/fdfsde/krea2-lora-mirror
- Modelo original en Civitai: https://civitai.com/models/2801881
