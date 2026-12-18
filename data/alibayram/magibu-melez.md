# alibayram/magibu-melez

## Resumen

Magibu Melez es un modelo multimodal de tipo imagen-texto-a-texto desarrollado por el usuario alibayram y publicado en Hugging Face bajo licencia Apache 2.0. Con aproximadamente 34.300 millones de parametros, emplea una arquitectura hibrida basada en Mamba (concretamente Mamba-3) combinada con componentes de transformer, lo que lo situa en la categoria de modelos de estado espacio (SSM) hibridos orientados a generacion de texto conversacional con entrada de imagenes.

El modelo esta disenado para tareas de generacion de texto, razonamiento multimodal y tool calling, con soporte declarado para turco e ingles. Su relevancia actual radica en explorar arquitecturas SSM hibridas como alternativa a los transformers puros para modelos de gran escala, reduciendo potencialmente el coste computacional en secuencias largas. El acceso al modelo esta restringido (gated) en Hugging Face, por lo que requiere aceptar condiciones antes de su descarga.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida Mamba-3 + transformer (SSM hibrido) |
| Parametros totales | 34.294.245.932 (~34,3 mil millones) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Turco (tr), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Pipeline | image-text-to-text |
| Tamano del repositorio | 68,6 GB |
| Requiere codigo personalizado | Si (custom_code) |
| Acceso | Restringido (gated) |

## Arquitectura y entrenamiento

La arquitectura es hibrida, combinando Mamba-3 (un modelo de espacio de estados) con componentes de transformer. Los tags del repositorio indican explicitamente "mamba", "mamba-3", "hybrid" y "multimodal", lo que confirma que el modelo integra un backbone SSM con capacidad de procesamiento de imagenes y texto. La inclusion de "image-text-to-text" en el pipeline y en los tags indica que acepta imagenes como entrada junto con texto y genera texto como salida.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF, DPO o instruccion supervisada. Tampoco se detallan innovaciones tecnicas especificas mas alla de la propia arquitectura hibrida Mamba-3. El modelo requiere codigo personalizado (custom_code) para su carga en transformers, lo que sugiere implementaciones no estandar de las capas Mamba.

## Capacidades

- Generacion de texto conversacional en turco e ingles.
- Procesamiento multimodal de imagen y texto (image-text-to-text): acepta imagenes como entrada y genera respuestas textuales.
- Soporte de tool calling / function calling, segun los tags del repositorio.
- Capacidad de razonamiento multi-paso orientada a agentes, inferida del tag "conversational" y "tool-calling".
- Capacidades multilingues limitadas a turco e ingles.
- No se menciona modo de razonamiento explicito (etiquetas think) ni capacidades de audio.
- No se detallan capacidades especificas de codigo o matematicas en la informacion disponible.

## Casos de uso

- Atencion al cliente multimodal en turco: el modelo puede gestionar conversaciones multi-turno donde el usuario adjunta imagenes (capturas de pantalla, fotos de productos) y recibe respuestas textuales en turco o ingles, aprovechando su pipeline image-text-to-text.
- Asistentes de accesibilidad: descripcion de imagenes y respuesta a preguntas sobre el contenido visual en turco, util para usuarios con discapacidad visual en entornos de habla turca.
- Automatizacion de soporte tecnico con tool calling: integracion en pipelines donde el modelo invoca funciones externas (consulta de estado de pedidos, busqueda en bases de datos) a partir de una imagen o texto del usuario.
- Analisis de documentos con imagenes: extraccion de informacion de capturas, formularios o fotos de documentos en turco, con salida estructurada mediante function calling.
- Prototipado de agentes conversacionales hibridos: investigacion sobre arquitecturas SSM en produccion, evaluando el rendimiento de Mamba-3 frente a transformers en tareas de dialogo multimodal.
- Clasificacion y enrutamiento de solicitudes: uso del modelo como primer eslabon en un pipeline de agentes que interpreta imagenes y texto y decide la accion siguiente mediante tool calling.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (FP16/BF16): aproximadamente 68-70 GB para los 34,3 mil millones de parametros, lo que requiere GPU de clase A100 80GB o H100 80GB.
- En cuantizacion de 8 bits: aproximadamente 34-36 GB de VRAM, viable en A100 40GB o dos RTX 4090.
- En cuantizacion de 4 bits (si estuviera disponible, aunque no se documenta): aproximadamente 17-20 GB, potencialmente viable en una RTX 4090 de 24 GB.
- No cabe en GPU de consumo en precision completa; en cuantizacion agresiva podria caber en RTX 4090 o RTX 3090, pero no se confirman formatos GGUF ni soporte en llama.cpp.
- Opciones de despliegue: transformers con custom_code (requerido). No se documenta soporte para vLLM, TGI, Ollama ni llama.cpp.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Arquitectura | Licencia | Multimodal |
|---|---|---|---|---|---|
| Magibu Melez | ~34,3 B | no disponible | Mamba-3 + transformer hibrido | Apache 2.0 | Si (imagen-texto) |
| Mamba-2.8B | 2,8 B | 2K-16K segun config | Mamba-2 (SSM puro) | Apache 2.0 | No |
| Falcon Mamba 7B | 7 B | no disponible | Mamba (SSM puro) | TII Falcon License | No |
| Jamba 1.5 | 52 B (12 B activos) | 256K | Mamba + transformer MoE hibrido | Apache 2.0 | No |

Magibu Melez se distingue por ser uno de los pocos modelos hibridos Mamba-3 con capacidad multimodal y soporte de tool calling, aunque con un enfoque linguistico limitado a turco e ingles. Frente a Jamba 1.5, tiene menos parametros totales pero anade vision. Frente a Falcon Mamba 7B y Mamba-2.8B, es significativamente mayor y multimodal, aunque no se dispone de datos de rendimiento comparativo.

## Limitaciones y advertencias

- Acceso restringido (gated): es necesario aceptar condiciones en Hugging Face antes de descargar el modelo, lo que puede limitar su uso en entornos automatizados.
- Requiere codigo personalizado (custom_code) para cargarse en transformers, lo que complica el despliegue en frameworks estandar como vLLM o TGI si no hay soporte especifico.
- Soporte linguistico limitado a turco e ingles; el rendimiento en castellano no esta garantizado ni documentado.
- No se han publicado benchmarks, por lo que no hay evidencia publica de su calidad frente a alternativas.
- Riesgo de alucinacion inherente a los modelos generativos de este tamano, agravado por la ausencia de evaluaciones publicas.
- No se documentan sesgos conocidos ni datos de entrenamiento, lo que impide evaluar su composicion y posibles sesgos.
- El tamano del repositorio (68,6 GB) y los 34,3 mil millones de parametros implican requisitos de hardware elevados para inferencia en precision completa.
- La licencia Apache 2.0 permite uso comercial, pero el acceso gated puede anadir condiciones adicionales que deben revisarse.
- No se confirma soporte para cuantizacion GGUF ni despliegue en llama.cpp u Ollama.

## Enlaces

- Hugging Face: https://huggingface.co/alibayram/magibu-melez
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la informacion proporcionada.
