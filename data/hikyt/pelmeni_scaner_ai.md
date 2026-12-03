# HiKYT/PELMENI_SCANER_AI

## Resumen

PELMENI_SCANER_AI es un modelo publicado en Hugging Face por el usuario HiKYT bajo licencia AGPL-3.0. La informacion disponible es extremadamente limitada: la model card unicamente contiene el bloque de metadatos con la licencia, sin descripcion, sin arquitectura declarada, sin datos de entrenamiento ni ejemplos de uso. El repositorio ocupa 11,0 GB, lo que sugiere pesos de un modelo de escala media (probablemente en el rango de 7B a 14B parametros en precision completa o 16 bits), aunque no es posible confirmarlo con los datos proporcionados.

El nombre del repositorio ("PELMENI_SCANER_AI") no aporta informacion tecnica verificable sobre su proposito. No se declara pipeline, idiomas soportados, formato de pesos ni tarea principal. El modelo registra 0 descargas y 1 like en el momento de la consulta, lo que indica que es un lanzamiento reciente (creado y actualizado el 30 de noviembre de 2026) sin adopcion significativa en la comunidad.

Dada la ausencia de documentacion tecnica, esta ficha se limita a reflejar los pocos datos verificables del repositorio y marca explicitamente como "no disponible" todo aquello que no puede confirmarse. Cualquier evaluacion de capacidades, rendimiento o idoneidad para produccion requeriria inspeccionar directamente los archivos del repositorio y ejecutar pruebas de inferencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | no disponible (el tamano del repo es de 11,0 GB, lo que sugiere un modelo de escala media, sin confirmar) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | AGPL-3.0 |
| Formato de pesos | no disponible |

## Arquitectura y entrenamiento

No se ha publicado informacion sobre la arquitectura del modelo en la model card ni en los metadatos del repositorio. No consta si se trata de un transformer denso, un modelo de mezcla de expertos (MoE), una arquitectura hibrida o cualquier otra variante. Tampoco hay datos sobre el numero de parametros, la longitud de contexto nativa ni las innovaciones tecnicas empleadas (atencion lineal, decodificacion especulativa, modos de razonamiento, etc.).

Respecto al entrenamiento, no se dispone de informacion sobre el volumen de tokens, la composicion del dataset, el uso de tecnicas de alineacion como RLHF o DPO, ni sobre procesos de ajuste fino. El unico dato objetivo es el tamano del repositorio (11,0 GB), que podria corresponder a pesos en bfloat16 o float16 de un modelo de varios miles de millones de parametros, pero esta inferencia no puede confirmarse sin inspeccionar los archivos.

## Capacidades

- No se han documentado capacidades especificas en la informacion disponible.
- No consta soporte de tool calling ni function calling.
- No consta soporte de agentes ni de razonamiento multi-paso.
- No se declaran capacidades multilingues ni idiomas soportados.
- No se declaran capacidades especiales (modo thinking, vision, audio, etc.).
- No se ha publicado ninguna demostracion, ejemplo de uso ni evaluacion cualitativa.

## Casos de uso

No es posible recomendar casos de uso concretos sin informacion verificable sobre las capacidades del modelo. Los unicos escenarios que podrian plantearse son exploratorios:

- Evaluacion interna de modelos recientes: un equipo podria descargar el repositorio y ejecutar pruebas de inferencia basicas para determinar la arquitectura y el comportamiento real del modelo antes de considerarlo para cualquier uso.
- Investigacion sobre licencias copyleft en IA: el modelo sirve como caso de estudio de publicacion bajo AGPL-3.0, una licencia poco habitual en modelos de lenguaje y con implicaciones legales relevantes para despliegues en red.
- Auditoria de seguridad de artefactos de Hugging Face: dado que el repositorio no incluye documentacion, podria utilizarse como ejemplo en formacion sobre verificacion de procedencia y contenido de pesos antes de su carga.
- Analisis de formatos de pesos: inspeccionar los archivos del repositorio permitiria determinar el formato real (safetensors, bin, GGUF) y el tamano por tensor.
- Pruebas de carga en pipelines de inferencia: util para validar herramientas de despliegue (vLLM, llama.cpp, TGI) frente a artefactos sin metadatos declarados.
- Estudio de gobernanza de modelos: documentar la ausencia de model card como riesgo de cadena de suministro en el ecosistema open source.

En ningun caso estos escenarios implican que el modelo sea adecuado para produccion; se limitan a usos de inspeccion y evaluacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El tamano del repositorio (11,0 GB) sugiere que los pesos en precision de 16 bits ocuparian al menos esa cantidad, por lo que la inferencia en GPU requeriria previsiblemente mas de 11 GB de VRAM, sin poder confirmarlo.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no confirmada. Si el modelo tiene varios miles de millones de parametros, podria caber en GPUs de 16-24 GB (RTX 4080, RTX 4090) tras cuantizacion, pero no hay datos que lo verifiquen.
- Opciones de despliegue: no disponible. No se declara compatibilidad con vLLM, llama.cpp, Ollama, TGI ni ningun otro runtime.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. No es posible identificar modelos comparables sin conocer la arquitectura, el tamano y la tarea del modelo.

## Limitaciones y advertencias

- Ausencia total de model card: no hay descripcion, arquitectura, datos de entrenamiento ni evaluaciones, lo que impide valorar su idoneidad para cualquier uso.
- Riesgo de procedencia desconocida: al no documentarse el origen de los datos de entrenamiento, no puede descartarse la presencia de sesgos, material con derechos de autor o contenido problematico.
- Riesgo de alucinacion: no evaluable sin pruebas, pero debe asumirse como riesgo por defecto en cualquier modelo de lenguaje sin evaluacion publicada.
- Licencia AGPL-3.0: es una licencia copyleft fuerte. El uso comercial es posible, pero si el modelo se ofrece como servicio en red, la AGPL exige poner a disposicion el codigo fuente correspondiente, lo que puede ser incompatible con muchos despliegues SaaS propietarios. Requiere revision legal antes de cualquier uso en produccion.
- Sin adopcion ni validacion comunitaria: 0 descargas y 1 like indican ausencia de pruebas independientes.
- Idiomas y contexto desconocidos: no puede garantizarse un rendimiento aceptable en castellano ni en ninguna otra lengua.
- Fecha de publicacion futura en los metadatos (2026): conviene verificar la integridad y el contenido real del repositorio antes de su descarga y carga.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/HiKYT/PELMENI_SCANER_AI
- No se han encontrado papers, blogs, repositorios de codigo ni demos adicionales en la informacion disponible.
