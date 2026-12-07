# linkf-64/Project-Sentinel

## Resumen

Project-Sentinel es un ajuste fino (fine-tune) del modelo Qwen3.5 9B en su variante abliterated (Huihui-Qwen3.5-9B-abliterated), desarrollado por el usuario linkf-64. Se trata de un modelo de generacion de texto orientado a ciberseguridad ofensiva, pentesting, retos CTF y asistencia de seguridad en entornos Kali Linux, entrenado mediante LoRA con la libreria Unsloth sobre el dataset PentesterFlow/OffsecCyber. El modelo forma parte de una aplicacion mas amplia, tambien llamada Project Sentinel, que es un asistente de seguridad local y controlado por voz que opera de forma offline.

El modelo resuelve el problema de disponer de un asistente de seguridad que funcione en local, sin dependencia de APIs en la nube, con capacidad de tool calling y orientado a tareas de reconocimiento, explotacion en laboratorio y consulta de notas propias. Con 8.953.803.264 parametros (aproximadamente 9B) y un tamano de repositorio de 11,4 GB, se distribuye principalmente en formato GGUF para su uso con Ollama, lo que facilita el despliegue en equipos de sobremesa.

Es relevante ahora porque combina tres tendencias: modelos abliterated (sin las capas de rechazo habituales), despliegue local mediante Ollama y especializacion vertical en ciberseguridad ofensiva. La licencia Apache 2.0 permite uso comercial, aunque el propio autor restringe el uso previsto a sistemas propios o con permiso escrito.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.5 9B, ajustada con LoRA) |
| Parametros totales | 8.953.803.264 (~9B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (archivos de 5,7 GB, probablemente Q4_K_M o similar; no se especifica el nivel exacto) |
| Idiomas soportados | Ingles (segun la model card: `language: en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (sentinel-ft.gguf y sentinel-ft-heretic.gguf); safetensors disponible en el repo (peso real declarado) |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura transformer de Qwen3.5 en su variante de 9B, sobre la que se aplico un ajuste fino mediante LoRA utilizando la libreria Unsloth. El modelo base es huihui-ai/Huihui-Qwen3.5-9B-abliterated, una version abliterated que elimina las capas de rechazo del modelo original. El dataset de entrenamiento es PentesterFlow/OffsecCyber, orientado a contenido de ciberseguridad ofensiva. No se especifica el numero de tokens de entrenamiento ni la composicion detallada del dataset.

Se distribuyen dos variantes: `sentinel-ft` (el ajuste fino directo) y `sentinel-ft-heretic` (el mismo ajuste fino abliterated mediante la tecnica Heretic). Ambas tienen un tamano de 5,7 GB en formato GGUF. No se documentan innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal; el valor diferencial reside en la especializacion del dataset y en la integracion con el ecosistema Ollama y la aplicacion Sentinel.

## Capacidades

- Generacion de texto especializada en ciberseguridad ofensiva: pentesting, reconocimiento, explotacion en laboratorio y retos CTF.
- Soporte de tool calling / function calling, segun los tags del modelo.
- Integracion con agentes: la aplicacion Sentinel ejecuta herramientas de seguridad en un contenedor Kali Linux aislado y registra cada accion en un log de auditoria.
- Capacidades de asistente de voz: la aplicacion transcribe voz (push-to-talk) y responde por sintesis de voz, aunque esto corresponde a la aplicacion, no al modelo en si.
- Busqueda en notas propias con citas (funcionalidad de la aplicacion Sentinel).
- Capacidades multilingues: la model card declara unicamente ingles.
- Modo abliterated disponible en la variante heretic, sin capas de rechazo.

## Casos de uso

- Pentesting autorizado en laboratorio: el modelo puede guiar pasos de reconocimiento, enumeracion y explotacion sobre maquinas propias o con permiso escrito, aprovechando su entrenamiento en OffsecCyber.
- Resolucion de retos CTF: asistencia en la identificacion de vulnerabilidades, construccion de payloads y analisis de resultados en entornos de competicion.
- Asistente de voz para operaciones de seguridad: integrado en la aplicacion Sentinel, permite dictar comandos y recibir respuestas habladas mientras se opera en una terminal, con las manos ocupadas.
- Consulta de notas y documentacion propia: el sistema indexa notas del usuario y el modelo responde con citas, util para recuperar procedimientos o hallazgos previos.
- Automatizacion de tareas repetitivas en Kali Linux: mediante tool calling, el modelo puede invocar herramientas del contenedor y encadenar acciones con confirmacion y registro de auditoria.
- Formacion y practica en ciberseguridad: entorno controlado y offline para que estudiantes practiquen tecnicas ofensivas sin riesgo de afectar sistemas reales.
- Analisis de alcance y cumplimiento: la aplicacion obliga a que toda accion de red pase por `scope.yaml`, lo que permite usar el modelo en flujos donde se requiere trazabilidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: los GGUF de 5,7 GB sugieren que el modelo cabe en GPUs con 8 GB de VRAM en cuantizacion de 4 bits; no se especifica el nivel exacto de cuantizacion.
- RAM minima indicada por el autor: 16 GB (12 GB asignados a WSL2 en Windows).
- Espacio en disco: 35 GB libres (dos modelos de 11,4 GB, imagen Kali de 5,7 GB, imagenes de laboratorio de 4 GB, voz de 0,4 GB y margen para una descarga).
- GPU recomendadas: no se especifican modelos concretos. En Windows con WSL2, Ollama usa la GPU solo con drivers NVIDIA; Intel y AMD ejecutan en CPU.
- Cabe en GPU de consumo: si, segun el tamano de los GGUF, aunque no se confirma oficialmente.
- Opciones de despliegue: Ollama (metodo principal documentado), con Modelfile incluido en el repositorio; tambien compatible con llama.cpp al ser GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Formato |
|---|---|---|---|---|---|
| Project-Sentinel (este) | ~9B | no disponible | Ciberseguridad ofensiva, tool calling | Apache 2.0 | GGUF, safetensors |
| Huihui-Qwen3.5-9B-abliterated (base) | ~9B | no disponible | Generalista abliterated | no disponible | safetensors |
| Qwen3.5 9B (original) | ~9B | no disponible | Generalista | no disponible | safetensors |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada. La comparativa se limita a parametros, licencia y formato.

## Limitaciones y advertencias

- Uso previsto restringido por el autor: solo sistemas propios o con permiso escrito, CTFs y practica en laboratorio. El uso contra otros sistemas queda prohibido por el autor, aunque la licencia Apache 2.0 no impone esa restriccion legalmente.
- Riesgo de alucinacion: como todo modelo de lenguaje, puede generar comandos o procedimientos incorrectos; en ciberseguridad esto puede tener consecuencias graves.
- Idiomas: la model card declara unicamente ingles; el rendimiento en castellano no esta garantizado.
- Variante abliterated: la version heretic elimina las capas de rechazo, lo que aumenta el riesgo de generar contenido danino sin filtros.
- Contexto: no se especifica la longitud de contexto soportada.
- macOS no esta soportado por la aplicacion; Windows solo mediante WSL2.
- La aplicacion requiere microfono y auriculares; sin auriculares el microfono puede captar la propia voz del asistente.
- No se documentan sesgos conocidos ni evaluaciones de seguridad del modelo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/linkf-64/Project-Sentinel
- GGUF principal: https://huggingface.co/linkf-64/Project-Sentinel/blob/main/gguf/sentinel-ft.gguf
- GGUF heretic: https://huggingface.co/linkf-64/Project-Sentinel/blob/main/gguf/sentinel-ft-heretic.gguf
- Modelo base: https://huggingface.co/huihui-ai/Huihui-Qwen3.5-9B-abliterated
- Dataset de entrenamiento: https://huggingface.co/datasets/PentesterFlow/OffsecCyber
