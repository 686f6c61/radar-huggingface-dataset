# infosave/Hy4.1-flash-cmf

## Resumen
Hy4.1-flash-cmf es una distribucion cuantizada de Hy4.1-flash, un modelo multimodal de tipo image-text-to-text desarrollado por tencent. El repositorio, publicado por el usuario infosave, empaqueta los pesos en ficheros CMF unicos para el motor de inferencia cortiq, y tiene como modelo base tencent/Hy4.1-flash (relacion: quantized). Es, por tanto, un artefacto de despliegue mas que un entrenamiento nuevo: su relevancia radica en ofrecer los pesos cuantizados listos para ejecutarse en cortiq, no en una arquitectura propia.

El modelo aparece como recien creado (24 de diciembre de 2026), con 0 descargas y 0 likes, y la propia model card indica que los ficheros se estan subiendo y verificando, y que la release del motor que los ejecuta y la pagina completa aun no estan publicadas. No se dispone de datos de parametros, contexto, idiomas ni benchmarks.

La licencia indicada es tencent-hy-license (licencia "other"), heredada del modelo base; cualquier uso comercial debe evaluarse contra los terminos de esa licencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base: tencent/Hy4.1-flash; relacion: cuantizado) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (los ficheros se distribuyen en formato CMF de cortiq) |
| Idiomas soportados | no disponible |
| Licencia | tencent-hy-license (licencia "other") |
| Formato de pesos | CMF (ficheros unicos para cortiq) |

## Arquitectura y entrenamiento
No se ha publicado informacion sobre la arquitectura del modelo base Hy4.1-flash en la informacion disponible. Se sabe que es un modelo `image-text-to-text` de tencent (entrada de imagen y texto, salida de texto) y que los pesos de este repositorio se obtienen mediante cuantizacion a partir de tencent/Hy4.1-flash, pero no hay datos sobre tipo de backbone (transformer denso, MoE, hibrido), numero de parametros, tokens de entrenamiento ni metodos de alineacion (RLHF, DPO).

El aporte del repositorio Hy4.1-flash-cmf es el formato CMF de cortiq: ficheros unicos que encapsulan el modelo cuantizado para su carga por ese motor. La model card advierte explicitamente que la release del motor que los ejecuta aun estaba pendiente en el momento de la creacion, por lo que no puede confirmarse compatibilidad operativa.

## Capacidades
- Generacion de texto condicionada a imagen y texto (pipeline `image-text-to-text`).
- Capacidades de razonamiento, codigo, matematicas, tool calling, funcionamiento como agente o soporte multilingue: no disponible.
- Modo de pensamiento o capacidades especiales (vision, audio, decodificacion especulativa): no disponible.

## Casos de uso
- Descripcion y etiquetado de imagenes a escala: el modelo puede recibir una imagen y texto como entrada para generar descripciones o atributos; es el uso natural de un pipeline image-text-to-text, aunque las capacidades concretas no estan documentadas.
- VQA (visual question answering) interno: para preguntas sobre contenido visual en entornos controlados donde se tolere la falta de benchmarks publicados.
- Prototipado de interfaces multimodales con cortiq: este repositorio es el punto de partida para probar la integracion de Hy4.1-flash en el motor cortiq una vez exista su release.
- Extraccion de informacion de documentos con imagen (facturas, tickets): como candidato, unicamente tras validar calidad con datos propios.
- Cumplimiento de licencia y trazabilidad: al estar etiquetado con licencia tencent-hy-license, se puede usar en auditorias internas de conformidad para inventariar pesos derivados del modelo base.
- Evaluacion de cuantizacion frente al modelo original: comparando la salida de esta version CMF cuantizada con el checkpoints tencent/Hy4.1-flash en tareas propias para medir degradacion.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada: no disponible (depende del tamano desconocido del modelo base y de la cuantizacion aplicada).
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: motor cortiq (libreria `cortiq`); no se indica compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares
No disponible: la informacion no permite situar Hy4.1-flash frente a alternativas de su categoria en parametros, contexto o rendimiento, y el modelo base tampoco esta documentado en la ficha.

| Modelo | Parametros | Contexto | Licencia | Estado del repo |
|---|---|---|---|---|
| infosave/Hy4.1-flash-cmf | no disponible | no disponible | tencent-hy-license | pesos CMF cuantizados, subida pendiente |
| tencent/Hy4.1-flash | no disponible | no disponible | tencent-hy-license | modelo base oficial |
| Alternativas multimodales | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias
- Los ficheros CMF se estaban subiendo y verificando en el momento de la creacion del repositorio; puede tratarse de una publicacion incompleta.
- La release del motor cortiq que ejecuta estos ficheros no estaba publicada, por lo que no hay garantia de que el modelo sea cargable hoy.
- Al ser una version cuantizada, cabe esperar cierta degradacion de calidad frente al modelo base; no hay medidas publicadas que la cuantifiquen.
- Licencia tencent-hy-license ("other"): es imprescindible revisar el texto de LICENSE antes de cualquier uso comercial o redistribucion.
- Sin datos de sesgos, idiomas, contexto maximo ni riesgo de alucinacion documentados; 0 descargas y 0 likes implican ausencia de validacion por la comunidad.
- No se debe asumir ninguna capacidad (vision, tool calling, multilenguaje) mas alla del tag `image-text-to-text`.

## Enlaces
- Hugging Face: https://huggingface.co/infosave/Hy4.1-flash-cmf
- Modelo base: https://huggingface.co/tencent/Hy4.1-flash
- Motor CMF / cortiq: https://github.com/infosave2007/cmf
