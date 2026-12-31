# hletrd/NemoChonk-Flash-422B-A24B-Preview-Uncensored-GGUF

## Resumen

NemoChonk-Flash-422B-A24B-Preview-Uncensored-GGUF es una cuantizacion en formato GGUF del modelo mistralai/NemoChonk-Flash-422B-A24B-Preview, un modelo de lenguaje de tipo mixture-of-experts (MoE) con 422.234.747.987 parametros totales y 24B activos por token, segun el sufijo A24B del identificador. La publica el usuario hletrd, no el desarrollador original, y aplica tecnicas de "abliteration" (eliminacion de rechazos aprendidos) para producir una variante sin censura.

El modelo esta pensado para ejecutarse con llama.cpp y motores compatibles, con cuantizacion MXFP4 y calibrado mediante imatrix, lo que reduce el peso del repositorio a 1061,4 GB frente a los cientos de miles de millones de parametros en precision completa. Es relevante ahora porque permite evaluar un MoE de escala frontier en hardware de consumo o semiprofesional, aunque con restricciones importantes de acceso y de licencia.

El acceso al repositorio esta restringido (gated): hay que aceptar las condiciones en Hugging Face antes de descargar. El modelo se publica bajo la licencia mistral-5-ecosystem-open-weight-license, con restricciones adicionales de uso derivadas de la modificacion abliterated.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de tipo mixture-of-experts (MoE); inferida del identificador y de la familia Mistral, sin confirmacion oficial en la informacion disponible |
| Parametros totales | 422.234.747.987 |
| Parametros activos | 24B (indicado en el identificador A24B) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | MXFP4 con calibrado imatrix; formato GGUF para llama.cpp |
| Idiomas soportados | No disponible |
| Licencia | mistral-5-ecosystem-open-weight-license (categoria license:other) |
| Formato de pesos | GGUF (imatrix), compatible con endpoints |
| Tamano del repositorio | 1061,4 GB |
| Modelo base | mistralai/NemoChonk-Flash-422B-A24B-Preview |
| Acceso | Restringido (gated) |
| Etiquetas relevantes | gguf, uncensored, abliterated, llama.cpp, mistral, nemochonk, text-generation, conversational |

## Arquitectura y entrenamiento

La ficha se apoya en el identificador y en los metadatos del repositorio: se trata de un MoE de la familia Mistral con 422B parametros totales y 24B activos, lo que implica enrutamiento disperso y un coste de inferencia por token mucho menor que el de un modelo denso de mismo tamano. No hay informacion disponible sobre la arquitectura exacta de atencion (por ejemplo, si usa attention lineal o hibrida), sobre el numero de expertos, ni sobre la estrategia de enrutamiento.

Respecto al entrenamiento, no se dispone de datos del checkpoint original ni de esta derivada: se desconocen el numero de tokens, la composicion del dataset, si hubo RLHF, DPO o una fase de razonamiento. Lo unico confirmado es que esta version aplica abliteration y cuantizacion MXFP4 con imatrix, un metodo de calibracion que ajusta los factores de cuantizacion con estadisticas de activaciones para reducir la perdida de calidad en precision muy baja (4 bits con bloques de exponente compartido, segun la convencion MXFP4). No hay informacion sobre decodificacion especulativa ni sobre tecnicas de aceleracion implementadas.

## Capacidades

- Generacion de texto y conversacion multi-turno (tags text-generation y conversational).
- Razonamiento y generacion de codigo: capacidades esperables en un MoE de esta escala, aunque no verificadas en la informacion disponible.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible; los idiomas del repositorio no estan declarados.
- Modo "sin censura": derivada abliterated que reduce los rechazos del modelo base; no implica capacidades adicionales, solo un cambio en el comportamiento ante peticiones sensibles.
- Capacidad de vision o audio: no disponible en la informacion proporcionada.

## Casos de uso

- Investigacion sobre alineacion y abliteration: el modelo permite comparar el comportamiento del checkpoint original frente a la variante sin censura en conjuntos de prompts sensibles, para estudiar como la ablacion de direcciones de rechazo afecta a la calidad general y a la seguridad.
- Prototipado en local con llama.cpp: al estar en GGUF y con cuantizacion MXFP4, se puede cargar en estaciones con GPU consumer o en servidores con multiples GPU para pruebas de generacion de texto sin depender de una API.
- Evaluacion de calidad de cuantizacion: al ser un MoE grande cuantizado agresivamente, sirve para medir la degradacion de perplejidad y de rendimiento en tareas de razonamiento comparando con el modelo base no cuantizado.
- Despliegue en entornos air-gapped o con requisitos de privacidad: la ejecucion local via llama.cpp evita enviar datos a terceros, siempre que se cumplan las restricciones de la licencia.
- Generacion de texto libre en aplicaciones conversacionales sin filtros corporativos, donde el equipo asume la responsabilidad del filtrado posterior (moderacion en postprocesado).
- Benchmarking de throughput y memoria de MoE con 24B activos en GPUs de gama alta, para dimensionar infraestructura antes de invertir en despliegues mayores.
- Datos sinteticos para entrenamiento: generacion de corpus a gran escala con un modelo sin rechazos, con revision humana posterior dado el riesgo de contenido inapropiado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 1061,4 GB, por lo que la cuantizacion MXFP4 completa requiere del orden de 1 TB de memoria entre pesos mas overhead de contexto y cache KV. Con 24B parametros activos, la memoria de computo y la cache KV asociada al contexto son mucho menores que las de un modelo denso de 422B, pero el total de pesos cargados sigue siendo el factor dominante.
- GPU recomendadas: no hay datos especificos; para soportar el peso completo se necesitan configuraciones multi-GPU de centro de datos (por ejemplo bloques de A100/H100 de 80 GB o similar), o bien cargas parciales con offload a CPU en llama.cpp.
- GPU consumer: no cabe integramente en una RTX 4090 (24 GB) ni en ninguna GPU de consumo actual; solo es viable con offloading masivo a RAM y penalizacion severa de latencia, o con una seleccion de capas en GPU.
- Opciones de despliegue: llama.cpp (formato nativo GGUF), y derivados compatibles como Ollama o servidores basados en llama.cpp; vLLM y TGI requieren, en general, pesos safetensors y no consumen GGUF directamente, aunque existen rutas de conversion no confirmadas para este modelo.
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| NemoChonk-Flash-422B-A24B-Preview-Uncensored-GGUF | 422B totales / 24B activos | No disponible | mistral-5-ecosystem-open-weight-license | Gated en HF | Derivada abliterated en GGUF MXFP4 |
| mistralai/NemoChonk-Flash-422B-A24B-Preview | 422B totales / 24B activos | No disponible | mistral-5-ecosystem-open-weight-license | Gated en HF | Modelo base oficial, sin modificaciones de censura |
| Otros GGUF abliterados de la familia Mistral | No disponible | No disponible | No disponible | No disponible | No hay datos concretos en la informacion proporcionada |

No se dispone de datos de rendimiento para establecer una comparativa cuantitativa con alternativas.

## Limitaciones y advertencias

- La abliteration puede degradar capacidades del modelo base y aumentar la probabilidad de respuestas inseguras o sin filtros; no es una variante recomendada para productos orientados al publico general sin moderacion adicional.
- Riesgo de alucinacion no cuantificado: no hay benchmarks publicados que permitan estimar la calidad tras la cuantizacion MXFP4 y la ablacion.
- La cuantizacion MXFP4 de un MoE de 422B parametros puede provocar perdida de precision apreciable; se desaconseja usarla como referencia de calidad del modelo original.
- Licencia mistral-5-ecosystem-open-weight-license: contiene condiciones especificas de uso comercial y de redistribucion que deben revisarse antes de cualquier despliegue; la categoria license:other indica que no es una licencia permisiva estandar.
- Acceso gated: requiere aceptar condiciones en Hugging Face y, en su caso, autorizacion del titular.
- No se declaran idiomas soportados, por lo que el comportamiento en castellano no esta verificado.
- No hay informacion sobre longitud de contexto, tool calling, agentes ni multimodalidad; no deben asumirse.
- El tamano de 1061,4 GB hace inviable su ejecucion en la mayoria de infraestructuras; conviene verificar el espacio de disco y la RAM disponibles antes de descargar.
- El autor del repositorio (hletrd) no es el desarrollador original del modelo; no hay garantia de mantenimiento ni de soporte.

## Enlaces

- Repositorio GGUF: https://huggingface.co/hletrd/NemoChonk-Flash-422B-A24B-Preview-Uncensored-GGUF
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Flash-422B-A24B-Preview
- Licencia: https://huggingface.co/hletrd/NemoChonk-Flash-422B-A24B-Preview-Uncensored-GGUF/blob/main/LICENSE (ruta no confirmada)
- Paper, blog, demo o repositorio adicionales: no disponibles en la informacion proporcionada.
