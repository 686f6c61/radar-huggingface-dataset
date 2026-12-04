# gatilin/granite-docling-v2-2b-visual

## Resumen

Granite Docling v2 2B visual components es un repositorio derivado del modelo ibm-granite/granite-docling-v2-2b publicado por el usuario gatilin. No se trata de un modelo completo, sino de una extraccion parcial de pesos: contiene unicamente la torre de vision (vision tower) y sus proyecciones conectoras y DeepStack, manteniendo los nombres de tensor originales. El modelo base del que procede esta disenado por IBM para comprension de documentos (document understanding).

El interes de este repositorio es acotado: sirve como componente reutilizable para quien quiera integrar el codificador visual de Docling v2 en un pipeline propio sin descargar el modelo completo. Sin embargo, al carecer del modelo de lenguaje y del pipeline de documentos completo, no es funcional de forma autonoma para tareas de generacion o extraccion de contenido.

El total de parametros declarado en los safetensors es de 468.110.832 (aproximadamente 468 millones), muy por debajo de los 2B que sugiere el nombre del modelo base, lo que confirma que se trata solo del subconjunto visual. La licencia es Apache-2.0 y el unico idioma declarado es ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Torre de vision (vision tower) con conector y proyecciones DeepStack, extraida de un transformer multimodal |
| Parametros totales | 468.110.832 (solo componentes visuales) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El repositorio contiene exclusivamente la torre de vision del modelo ibm-granite/granite-docling-v2-2b, junto con su conector y las proyecciones DeepStack, extraidos en la revision `a1b4c952511c391036c850cf755bded552734f4d`. La torre espera teselas de imagen normalizadas de 512 x 512 pixeles y devuelve caracteristicas visuales y caracteristicas DeepStack; para el componente de 500M, un router puntua los estados de tesela codificados. El preprocesamiento oficial y el esquema de teselado se documentan en el `processor_config.json` del modelo fuente.

No se proporciona informacion sobre el entrenamiento (numero de tokens, composicion del dataset, fases de RLHF o DPO) ni sobre innovaciones de atencion o decodificacion. La validacion realizada por el autor consistio en comprobar que los 463 tensores coincidian estrictamente con la implementacion oficial de Transformers y en un smoke test con dos fotografias COCO128 redimensionadas a 512x512, verificando que las salidas visuales y del conector eran finitas. El propio autor aclara que esto no constituye un benchmark de precision documental ni una prueba de equivalencia extremo a extremo.

## Capacidades

- Extraccion de caracteristicas visuales a partir de teselas de imagen de 512 x 512 normalizadas.
- Generacion de caracteristicas DeepStack para integracion en arquitecturas multimodales.
- Puntuacion de estados de tesela codificados mediante el router incluido (componente de 500M).
- No incluye generacion de texto, razonamiento, codigo ni matematicas: el modelo de lenguaje no forma parte del repositorio.
- No incluye pipeline completo de documentos ni capacidad de OCR o layout parsing de extremo a extremo.
- No soporta tool calling ni function calling de forma nativa.
- No soporta agentes ni razonamiento multi-paso.
- Capacidades multilingues: solo se declara ingles.
- No dispone de modo thinking, audio ni otras capacidades especiales.

## Casos de uso

- Integracion del codificador visual en un pipeline propio: un equipo que ya disponga del modelo de lenguaje de Docling v2 puede cargar esta torre de vision para reconstruir el pipeline completo sin descargar pesos redundantes.
- Investigacion sobre representaciones visuales de documentos: util para estudiar las caracteristicas DeepStack y el enrutado de teselas en tareas de comprension documental.
- Prototipado de sistemas de retrieval multimodal: las caracteristicas visuales extraidas pueden indexarse para busqueda sobre imagenes de documentos.
- Evaluacion de componentes aislados: permite comparar la salida de la torre de vision con otras implementaciones o versiones del modelo base.
- Fine-tuning de cabezas visuales: al conservar los nombres de tensor originales, facilita el ajuste de modulos downstream sobre las caracteristicas extraidas.
- Auditoria y verificacion de provenance: el repositorio incluye `validation.json`, `extraction.json` y `tensor_mapping.json`, utiles para reproducir y verificar la extraccion de pesos en entornos con requisitos de trazabilidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica validacion reportada es un smoke test con dos imagenes COCO128 que comprueba que las salidas son finitas y que los tensores coinciden con la implementacion oficial; no se aportan metricas de precision, latencia ni throughput.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; con 468 millones de parametros en precision completa (fp32) el peso ronda 1,9 GB, y en fp16 aproximadamente 0,9 GB, aunque estas cifras son estimaciones a partir del recuento de parametros y no datos publicados.
- GPU recomendadas: no disponible; por tamano, cualquier GPU consumer moderna con al menos 4 GB de VRAM deberia poder alojar los pesos, pero no se confirma.
- Cabe en GPU consumer: probablemente si, dado el tamano del repositorio (0,9 GB) y el recuento de parametros, aunque no hay confirmacion oficial.
- Opciones de despliegue: el autor proporciona un modulo `component.py` con la funcion `load_components`; no se menciona soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| gatilin/granite-docling-v2-2b-visual | 468.110.832 (solo vision) | no disponible | apache-2.0 | Hugging Face |
| ibm-granite/granite-docling-v2-2b | no disponible (modelo completo) | no disponible | no disponible | Hugging Face |
| Otros componentes visuales de modelos documentales | no disponible | no disponible | no disponible | no disponible |

No se dispone de informacion suficiente para comparar rendimiento con alternativas de la misma categoria.

## Limitaciones y advertencias

- El repositorio no contiene el modelo de lenguaje ni el pipeline completo de documentos; no es utilizable de forma autonoma para tareas de generacion o extraccion.
- La validacion es un smoke test, no un benchmark de precision documental ni una prueba de equivalencia extremo a extremo.
- Solo se declara soporte de ingles.
- No se han publicado datos sobre sesgos, riesgo de alucinacion ni comportamiento en produccion.
- El autor indica que el safetensors fuente se leyo por rangos desde un espejo de ModelScope y que el shard completo no se descargo ni se verifico de forma independiente; la integridad se apoya en la coincidencia de metadatos LFS y en la verificacion de los rangos descargados.
- La licencia Apache-2.0 se declara segun la model card upstream; el texto de licencia incluido se aporta por comodidad.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia de uso en produccion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/gatilin/granite-docling-v2-2b-visual
- Modelo base: https://huggingface.co/ibm-granite/granite-docling-v2-2b
- Revision de origen: `a1b4c952511c391036c850cf755bded552734f4d`
- Archivos de validacion y provenance incluidos en el repo: `validation.json`, `extraction.json`, `tensor_mapping.json`, `requirements.txt`, `component.py`
