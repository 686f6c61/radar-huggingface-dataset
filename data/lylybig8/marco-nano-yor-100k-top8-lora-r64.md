# lylybig8/Marco-Nano-yor-100k-top8-lora-r64

## Resumen

Marco-Nano-yor-100k-top8-lora-r64 es un checkpoint de entrenamiento (adaptador LoRA de rango 64) derivado del modelo base lylybig8/Marco-Nano-Base, publicado por el usuario lylybig8 en Hugging Face. El nombre sugiere un ajuste fino orientado al idioma yoruba ("yor") sobre un conjunto de aproximadamente 100.000 muestras ("100k"), con una configuración de mezcla de expertos con top-8 expertos activados por token ("top8") y un LoRA de rango 64. La model card, sin embargo, no confirma ninguno de estos extremos y se limita a describir el repositorio como un volcado auditado de ficheros de origen, incluyendo pesos finales, checkpoints intermedios y estados de optimizador.

El repositorio ocupa 3,7 GB y contiene pesos en formato safetensors, además de un manifiesto (UPLOAD_MANIFEST.json) que mapea los ficheros originales. La model card advierte explícitamente de que los directorios de checkpoint sin ficheros de pesos no deben considerarse reanudables, y de que los adaptadores pueden conservar rutas de servidor originales, por lo que es necesario cargar explícitamente el repositorio Base público correspondiente.

Por su naturaleza, no se trata de un modelo listo para producción, sino de un artefacto de investigación y reproducibilidad: un checkpoint intermedio de un pipeline de ajuste fino sobre un modelo base de arquitectura MoE multilingüe. La información pública disponible es muy limitada (0 descargas, 0 likes, sin licencia declarada, sin idiomas declarados y sin resultados de benchmarks), lo que condiciona toda evaluación posterior.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) segun tags; detalles no disponibles |
| Parametros totales | no disponible |
| Parametros activos | no disponible (tag "top8" sugiere 8 expertos activos por token, sin confirmar) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizaciones GGUF/AWQ no publicadas) |
| Idiomas soportados | no disponible (tag "multilingual"; el sufijo "yor" sugiere yoruba, sin confirmar) |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptador LoRA r64 y estados de entrenamiento) |

## Arquitectura y entrenamiento

La informacion disponible indica que el modelo es un adaptador LoRA de rango 64 sobre el modelo base lylybig8/Marco-Nano-Base, que a su vez se etiqueta como mixture-of-experts y multilingue. El sufijo "top8" apunta a una configuracion de enrutamiento con 8 expertos activos por token, pero no se especifica el numero total de expertos, la dimension oculta, el numero de capas ni el vocabulario. Tampoco se detalla el numero de tokens de entrenamiento: "100k" podria referirse a muestras, pasos o tokens, sin que la model card lo aclare.

El repositorio se describe como un volcado auditado de ficheros de origen que incluye pesos finales, checkpoints intermedios retenidos y estados de optimizador/entrenador cuando estaban presentes. Se conservan metadatos originales (model cards y atributos Git) bajo `original_metadata/` cuando existen. No hay informacion sobre la composicion del dataset, el uso de RLHF/DPO, la funcion de perdida ni innovaciones tecnicas como atencion lineal o decodificacion especulativa. La advertencia sobre rutas de servidor originales en las configuraciones de adaptador sugiere que el entrenamiento se realizo en una infraestructura privada no documentada publicamente.

## Capacidades

- Generacion de texto multilingue: el tag "multilingual" sugiere cobertura de varios idiomas, aunque no se enumeran.
- Posible especializacion en yoruba: el sufijo "yor" del nombre indica un ajuste orientado a ese idioma, sin confirmacion en la model card.
- Razonamiento y generacion condicionada por el modelo base: al ser un adaptador LoRA, hereda las capacidades de Marco-Nano-Base, que no estan documentadas.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades especiales (modo thinking, vision, audio): no disponible.
- Reanudacion de entrenamiento: solo en directorios de checkpoint que incluyan ficheros de pesos y estados de optimizador; la model card advierte que no debe asumirse.

## Casos de uso

- Reproducibilidad de experimentos: el repositorio conserva checkpoints intermedios y estados de optimizador, lo que permite auditar y reproducir el pipeline de ajuste fino sobre Marco-Nano-Base.
- Investigacion sobre adaptadores LoRA en MoE: el rango 64 y la configuracion top-8 permiten estudiar el efecto del ajuste de bajo rango en el enrutamiento de expertos, comparando checkpoints intermedios.
- Estudio de multilingüismo de bajo recurso: si el ajuste se orienta a yoruba, sirve como base para analizar la transferencia desde un modelo base multilingue a un idioma con pocos datos.
- Punto de partida para ajustes posteriores: al ser un adaptador sobre un base publico, puede fusionarse o continuar entrenandose para tareas concretas, siempre cargando explicitamente el repositorio Base.
- Analisis de artefactos de entrenamiento: los estados de optimizador y el manifiesto UPLOAD_MANIFEST.json permiten estudiar la trazabilidad de un pipeline real de entrenamiento.
- Docencia y formacion: sirve como ejemplo practico de estructura de repositorio de checkpoints, conservacion de metadatos originales y advertencias de reanudacion.
- Evaluacion comparativa de adaptadores: permite contrastar el rendimiento del adaptador frente al modelo base en tareas multilingues, una vez definida una bateria de evaluacion propia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; depende del tamano del modelo base Marco-Nano-Base, que no se especifica. El repositorio de 3,7 GB incluye pesos del adaptador, checkpoints y estados de optimizador, por lo que no refleja el tamano de inferencia.
- GPU recomendadas: no disponible al desconocerse el numero de parametros del base.
- Compatibilidad con GPU de consumo: no determinable sin conocer el tamano del modelo base.
- Opciones de despliegue: al ser un adaptador LoRA en safetensors, es compatible con frameworks que soporten PEFT (transformers + peft, vLLM con adaptadores, TGI con adaptadores). No se han publicado ficheros GGUF para llama.cpp u Ollama.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se han identificado en la informacion proporcionada modelos comparables de la misma categoria (adaptadores LoRA multilingues sobre MoE) con datos verificables de parametros, contexto o rendimiento.

## Limitaciones y advertencias

- Ausencia total de licencia declarada: no se puede asumir uso comercial ni redistribucion; es imprescindible contactar con el autor antes de cualquier uso productivo.
- Model card minima: no documenta idiomas, contexto, dataset ni hiperparametros, lo que impide evaluar sesgos y calidad.
- Riesgo de alucinacion: inherente a los modelos generativos; sin benchmarks ni evaluacion publicada no puede cuantificarse.
- Sesgos conocidos: no documentados; al ser un ajuste sobre un base multilingue, puede heredar sesgos del corpus original, especialmente en idiomas de bajo recurso como el yoruba.
- Checkpoints no reanudables: la model card advierte que los directorios sin ficheros de pesos no deben tratarse como reanudables.
- Rutas de servidor originales: las configuraciones de adaptador pueden conservar rutas privadas; es necesario cargar explicitamente el repositorio Base publico.
- Cero adopcion (0 descargas, 0 likes): no hay evidencia de uso en produccion ni validacion por terceros.
- Fecha de creacion futura (2026-12-14): metadato anomalo que sugiere posible manipulacion o error en el registro; conviene verificar la integridad de los ficheros antes de usarlos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/lylybig8/Marco-Nano-yor-100k-top8-lora-r64
- Modelo base: https://huggingface.co/lylybig8/Marco-Nano-Base
- Indice completo del repositorio: https://huggingface.co/lylybig8/Multilingual-MoE-historical-files
- Manifiesto de subida: UPLOAD_MANIFEST.json (dentro del repositorio)
- Paper, blog, repositorio de codigo o demo: no disponible
