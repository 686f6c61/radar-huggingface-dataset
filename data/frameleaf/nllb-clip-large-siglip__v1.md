# frameleaf/nllb-clip-large-siglip__v1

## Resumen

`frameleaf/nllb-clip-large-siglip__v1` es un repositorio de pesos en formato ONNX publicado por frameleaf que empaqueta el modelo NLLB-CLIP Large SigLIP, un modelo multimodal de vision-lenguaje desarrollado originalmente por Alexander Visheratin y exportado a ONNX por el proyecto Immich. Combina el codificador de vision SigLIP con el codificador de texto de NLLB (No Language Left Behind) para alinear imagenes y texto en un espacio comun, lo que permite tareas de recuperacion y clasificacion multilingue de imagenes.

El repositorio ocupa 14,9 GB y esta etiquetado unicamente con `onnx` y `region:us`. No incluye pipeline declarado, ni lista de idiomas, ni datos de rendimiento o uso. La model card es minima y se limita a atribuir la autoria y la licencia CC-BY-NC-4.0. Su relevancia practica radica en que ofrece una version ONNX lista para despliegue en entornos de inferencia que no pueden ejecutar pesos PyTorch nativos, como aplicaciones de gestion de fotos o servicios de indexacion de imagenes.

La ficha se redacta a partir de la informacion disponible; los datos no documentados se indican explicitamente como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Multimodal vision-lenguaje: codificador de vision SigLIP + codificador de texto NLLB (NLLB-CLIP) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles (NLLB cubre multitud de idiomas, pero el repositorio no los enumera) |
| Licencia | CC-BY-NC-4.0 |
| Formato de pesos | ONNX |
| Tamano del repositorio | 14,9 GB |
| Pipeline declarado | no disponible |
| Autor del repositorio | frameleaf |
| Autoria original | Alexander Visheratin (NLLB-CLIP Large SigLIP) |
| Exportacion a ONNX | Proyecto Immich |

## Arquitectura y entrenamiento

El modelo sigue el esquema NLLB-CLIP, que acopla un codificador de vision SigLIP y un codificador de texto basado en NLLB mediante un objetivo contrastivo de tipo CLIP. La combinacion busca que incrustaciones de imagen y de texto de distintos idiomas queden alineadas en un mismo espacio, habilitando recuperacion imagen-texto y texto-imagen multilingue con un unico modelo.

No se dispone de informacion sobre el numero exacto de parametros, el volumen de datos de entrenamiento, la composicion del dataset, el uso de tecnicas de ajuste como RLHF o DPO, ni innovaciones especificas mas alla de la exportacion a ONNX realizada por Immich. Los detalles tecnicos del entrenamiento deben consultarse en la documentacion del modelo original de NLLB-CLIP.

## Capacidades

- Recuperacion imagen-texto y texto-imagen en un espacio de incrustaciones compartido.
- Procesamiento conjunto de imagenes y texto mediante dos codificadores especializados (SigLIP y NLLB).
- Potencial multilingue heredado del codificador NLLB, aunque el repositorio no detalla los idiomas cubiertos.
- Ejecucion optimizada mediante ONNX Runtime en entornos de produccion.
- No consta soporte de tool calling, agentes, modo thinking, vision generativa ni capacidades de audio.
- No se especifican tareas generativas; el modelo es de tipo encoder/contrastivo.

## Casos de uso

- Indexacion semantica de imagenes en aplicaciones de galerias fotograficas: las incrustaciones de imagen y texto permiten buscar fotos mediante consultas en lenguaje natural, aprovechando la exportacion ONNX para ejecutarse en servidores sin dependencias de PyTorch.
- Etiquetado y clasificacion automatica de imagenes: se comparan incrustaciones de imagen con descripciones candidatas para asignar etiquetas o categorias en pipelines de gestion documental.
- Recuperacion multimodal en sistemas de gestion de activos digitales (DAM): el modelo permite asociar automaticamente descripciones textuales a imagenes almacenadas, facilitando la busqueda posterior.
- Moderacion o filtrado de contenido visual: mediante consultas textuales sobre conceptos concretos, se pueden identificar imagenes que coincidan con criterios definidos.
- Implementacion en aplicaciones autohospedadas similares a Immich: la version ONNX encaja en servicios de almacenamiento de fotos que requieren inferencia local sin acceso a la nube.
- Prototipado de busqueda visual multilingue: equipos que necesitan buscar imagenes con consultas en distintos idiomas pueden benefiarse del codificador NLLB, siempre que la disponibilidad de idiomas se verifique en la documentacion del modelo original.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible con precision; el repositorio ocupa 14,9 GB en disco, por lo que se necesita memoria suficiente para cargar los pesos ONNX en RAM o VRAM.
- GPU recomendadas: no disponibles; por el tamano del modelo, es probable que requiera GPU con al menos 16-24 GB para la version de precision completa, pero no hay datos confirmados.
- Compatibilidad con GPU de consumo: no confirmada; una RTX 4090 (24 GB) podria alojarlo en precision completa, sujeto a verificacion.
- Opciones de despliegue: ONNX Runtime, con posible integracion en servidores personalizados o frameworks que acepten ONNX; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| frameleaf/nllb-clip-large-siglip__v1 | no disponible | no disponible | CC-BY-NC-4.0 | ONNX | Repositorio Hugging Face |
| NLLB-CLIP Large SigLIP (original, Alexander Visheratin) | no disponible | no disponible | CC-BY-NC-4.0 | pesos originales | Repositorio del autor |
| CLIP estandar de OpenAI | no disponible | no disponible | No comercial (segun version) | PyTorch | Ampliamente disponible |
| SigLIP de Google | no disponible | no disponible | Apache 2.0 (segun variante) | PyTorch | Ampliamente disponible |

No se dispone de datos cuantitativos para comparar rendimiento entre estas opciones.

## Limitaciones y advertencias

- La licencia CC-BY-NC-4.0 prohibe el uso comercial; cualquier despliegue en produccion con fines lucrativos requerira permiso explicito del autor.
- No se especifican sesgos conocidos, pero los modelos contrastivos heredan sesgos de sus datos de entrenamiento.
- Riesgo de alucinacion o emparejamiento incorrecto en recuperacion semantica: las incrustaciones no garantizan precision absoluta.
- La lista de idiomas no esta documentada en el repositorio; debe confirmarse antes de asumir cobertura multilingue.
- El repositorio no declara pipeline, lo que implica que el usuario debe implementar el pre y postprocesado manualmente.
- El tamano de 14,9 GB puede dificultar el despliegue en entornos con recursos limitados.
- No hay informacion sobre cuantizaciones disponibles ni sobre el impacto de precision reducida en el rendimiento.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/frameleaf/nllb-clip-large-siglip__v1
- Sitio de Frameleaf: https://frameleaf.app
- Proyecto Immich (exportacion ONNX): https://github.com/immich-app/immich
- Modelo original NLLB-CLIP Large SigLIP de Alexander Visheratin: no disponible en la informacion proporcionada.
