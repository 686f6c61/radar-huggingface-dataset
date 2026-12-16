# GCSA-AiLab/Spark-X2.5-4B-Abliterixed-GGUF-Q6_K

## Resumen
Spark-X2.5-4B-Abliterixed-GGUF-Q6_K es una cuantizacion GGUF en formato Q6_K de un modelo derivado no oficial del modelo base XHToken/Spark-X2.5-4B, publicado por GCSA-AiLab. El modelo emplea una arquitectura de texto personalizada denominada `spark2_5` y cuenta con 4.112.079.360 parametros totales (aproximadamente 4,1 mil millones). El repositorio contiene unicamente el archivo GGUF cuantizado, con un tamano de descarga de unos 3,147 GiB y un tamano total de repo de 3,4 GB.

La variante "Abliterixed" incorpora ajustes experimentales sobre el comportamiento de rechazo del modelo base, lo que puede alterar sus salvaguardas originales. Se distribuye bajo licencia Apache-2.0 y esta pensada para investigacion de comportamiento de modelos, evaluacion autorizada y experimentos de despliegue compatible. Es relevante ahora porque permite ejecutar un modelo de ~4B en entornos con llama.cpp y hardware modesto, aunque requiere un runtime que soporte la arquitectura personalizada `spark2_5`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de texto con arquitectura personalizada `spark2_5` (detalles internos no disponibles) |
| Parametros totales | 4.112.079.360 (~4,1B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q6_K (unica variante en este repositorio) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento
El modelo base XHToken/Spark-X2.5-4B utiliza una arquitectura de texto personalizada identificada como `spark2_5`. La model card advierte explicitamente que el export "Abliterix v24 trial 3" requiere un runtime capaz de soportar esta arquitectura personalizada y recomienda revisar cualquier codigo personalizado antes de cargarlo. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

La derivacion "Abliterixed" introduce ajustes experimentales en el comportamiento de rechazo (refusal-related behavior), lo que puede modificar las salvaguardas del modelo base. Esta modificacion no garantiza una mayor precision ni capacidades equivalentes; la propia model card indica que una reduccion del rechazo no implica mejor exactitud ni capacidades sin cambios. El proceso de cuantizacion a Q6_K se realizo sobre el checkpoint `Abliterixed-v24-trial3`.

## Capacidades
- Generacion de texto conversacional (pipeline `text-generation`, tag `conversational`).
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- Ejecucion mediante llama.cpp en formato GGUF.
- Capacidades de razonamiento, codigo o matematicas: no disponibles en la informacion proporcionada.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles (idiomas no especificados; la model card ofrece documentacion en varios idiomas, pero no indica capacidades linguisticas del modelo).
- Capacidades especiales (modo thinking, vision, audio): no disponibles.

## Casos de uso
- Investigacion de comportamiento de modelos: el modelo permite estudiar el efecto de los ajustes "abliterix" sobre el comportamiento de rechazo en un modelo de ~4B, comparando respuestas frente al modelo base en entornos controlados.
- Evaluacion autorizada de salvaguardas: util para equipos de seguridad que necesitan analizar como cambian los filtros y rechazos tras la modificacion, con validacion previa de las medidas de seguridad necesarias.
- Experimentos de despliegue con llama.cpp: al ser un GGUF Q6_K de ~3,1 GiB, puede cargarse en backends compatibles con llama.cpp para pruebas de integracion y latencia en hardware de consumo.
- Prototipado de asistentes conversacionales: el tag `conversational` y la compatibilidad con endpoints permiten integrarlo en prototipos de chat multi-turno, siempre que el runtime soporte la arquitectura `spark2_5`.
- Pruebas de cuantizacion y calidad: sirve para evaluar el impacto de Q6_K sobre el modelo base en tareas de generacion de texto, midiendo degradacion frente a pesos sin cuantizar.
- Despliegue en entornos con recursos limitados: su tamano reducido permite ejecutarlo en GPU de consumo o CPU con llama.cpp, adecuado para demos locales y entornos de desarrollo sin infraestructura de servidor dedicada.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: el archivo Q6_K ocupa unos 3,147 GiB en disco; en memoria se requiere aproximadamente esa cantidad mas overhead de contexto y runtime (estimacion orientativa de 4-5 GB de VRAM para contexto moderado, no confirmada por el autor).
- GPU recomendadas: no disponibles en la informacion proporcionada; por tamano, cabe en GPU de consumo como RTX 3060 12 GB, RTX 4060 Ti 16 GB o RTX 4090, y en GPUs de datacenter como A100 o H100.
- Cabe en consumer GPU: si, por el tamano del archivo (~3,1 GiB) es viable en GPUs de consumo con al menos 6-8 GB de VRAM, sujeto a la longitud de contexto elegida.
- Opciones de despliegue: llama.cpp (libreria declarada) y backends compatibles con GGUF; la model card menciona oMLX como cliente de descarga. Otros backends (vLLM, TGI, Ollama) no estan confirmados y dependen del soporte a la arquitectura `spark2_5`.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares
No se dispone de datos de rendimiento del modelo ni de comparativas publicadas en la informacion proporcionada. A continuacion se comparan solo aspectos estructurales conocidos:

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Spark-X2.5-4B-Abliterixed-GGUF-Q6_K | ~4,1B | no disponible | GGUF Q6_K | Apache-2.0 | Derivado no oficial con ajustes de rechazo; requiere runtime con soporte `spark2_5` |
| XHToken/Spark-X2.5-4B (base) | ~4,1B | no disponible | no disponible | Apache-2.0 | Modelo base oficial del que deriva esta cuantizacion |
| Alternativas de ~4B en GGUF | no disponible | no disponible | GGUF | variable | No se han identificado alternativas concretas en la informacion proporcionada |

## Limitaciones y advertencias
- Derivado no oficial: no es un lanzamiento oficial del proveedor del modelo base; su comportamiento y calidad no estan garantizados por el autor original.
- Ajustes de rechazo experimentales: la variante "abliterix" altera las salvaguardas del modelo base; es necesario validar las salidas y aplicar medidas de seguridad en el entorno de uso.
- Riesgo de alucinacion: la model card advierte que las salidas pueden ser inexactas y que reducir el rechazo no implica mayor precision.
- Arquitectura personalizada: requiere un runtime que soporte `spark2_5`; la mayoria de backends estandar pueden no cargarlo sin soporte especifico.
- Idiomas y contexto: no se especifican idiomas soportados ni longitud de contexto, lo que limita la planificacion de despliegues multilingues o de contexto largo.
- Licencia: Apache-2.0 permite uso comercial, pero exige conservar avisos de copyright y atribucion al redistribuir; las dependencias de inferencia tienen sus propias condiciones.
- Uso prohibido: no debe emplearse para actividades ilegales ni para causar dano a terceros.
- Estado del repositorio: 0 descargas y 0 likes en el momento de la consulta; sin evidencia de validacion comunitaria.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/GCSA-AiLab/Spark-X2.5-4B-Abliterixed-GGUF-Q6_K
- Modelo base: https://huggingface.co/XHToken/Spark-X2.5-4B
- Licencia Apache-2.0 del modelo base: https://huggingface.co/XHToken/Spark-X2.5-4B/blob/main/LICENSE
- Guia original (README): https://huggingface.co/GCSA-AiLab/Spark-X2.5-4B-Abliterixed-GGUF/blob/7125465a2acb2d9fb33248a6fb569e7b3db74123/README.md
- Archivos fuente (revision 7125465a): https://huggingface.co/GCSA-AiLab/Spark-X2.5-4B-Abliterixed-GGUF/tree/7125465a2acb2d9fb33248a6fb569e7b3db74123
- Documentacion en ingles: https://huggingface.co/GCSA-AiLab/Spark-X2.5-4B-Abliterixed-GGUF-Q6_K/blob/main/docs/en.md
- Documentacion en chino simplificado: https://huggingface.co/GCSA-AiLab/Spark-X2.5-4B-Abliterixed-GGUF-Q6_K/blob/main/docs/zh-CN.md
- Documentacion en chino tradicional: https://huggingface.co/GCSA-AiLab/Spark-X2.5-4B-Abliterixed-GGUF-Q6_K/blob/main/docs/zh-TW.md
- Documentacion en japones: https://huggingface.co/GCSA-AiLab/Spark-X2.5-4B-Abliterixed-GGUF-Q6_K/blob/main/docs/ja.md
- Documentacion en coreano: https://huggingface.co/GCSA-AiLab/Spark-X2.5-4B-Abliterixed-GGUF-Q6_K/blob/main/docs/ko.md
- Documentacion en frances: https://huggingface.co/GCSA-AiLab/Spark-X2.5-4B-Abliterixed-GGUF-Q6_K/blob/main/docs/fr.md
- Documentacion en portugues: https://huggingface.co/GCSA-AiLab/Spark-X2.5-4B-Abliterixed-GGUF-Q6_K/blob/main/docs/pt.md
