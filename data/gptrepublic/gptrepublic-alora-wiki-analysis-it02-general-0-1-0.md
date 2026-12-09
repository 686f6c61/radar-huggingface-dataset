# GPTrepublic/GPTrepublic-aLoRA-Wiki-Analysis-IT02-General-0.1.0

## Resumen

GPTrepublic aLoRA · Wikipedia Analisis matematica 0.1.0 es un adaptador PEFT de tipo Activated LoRA (aLoRA) desarrollado por GPTrepublic sobre una composicion de dos modelos: el modelo italiano `GPTrepublic-Instruct-IT-1.2B-0.2.0` (base congelada) y el modelo multilingue `GPTrepublic-General-Multilingual-IT02-0.1.0` (padre General congelado). El adaptador especializa el sistema en texto enciclopedico del dominio de analisis matematico extraido de una instantanea congelada de FineWiki (Wikipedia), en nueve idiomas. Se trata de un experimento de formacion completa de dominio, no de un modelo cualificado para produccion.

La relevancia tecnica del artefacto reside en su mecanismo de activacion: el adaptador no se aplica de forma permanente, sino que se activa a partir de una cadena de invocacion concreta (`<|im_start|>gptrepublic_analysis<|im_end|>`) que utiliza tokens ya existentes del vocabulario. Esto permite mantener el comportamiento del modelo padre intacto hasta el punto de activacion y reutilizar cache compartida solo antes de dicha activacion. El entrenamiento se ejecuto sobre 139.593.573 tokens objetivo durante una epoca, con 9.142.272 parametros entrenables y un tiempo activo de 2,778 horas en una NVIDIA GeForce RTX 5090.

El paquete es deliberadamente experimental y esta marcado como tal por el autor: no certifica correccion factual, calidad conversacional ni soporte homogeneo entre idiomas, y no es compatible con el cliente nativo de GPTrepublic (`native_client_compatible: false`). Su interes para desarrolladores e investigadores es el de un caso documentado de aLoRA multilingue con procedencia de datos trazable y verificacion de padres congelados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | PEFT Activated LoRA (aLoRA) sobre composicion de padres LFM2 (base italiana 1.2B + General multilingue); incluye convolucion recurrente LFM2 |
| Parametros totales | No disponible para el adaptador; parametros entrenables: 9.142.272 |
| Parametros activos | No aplica (no es MoE); el adaptador activa 9.142.272 parametros tras la invocacion |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el paquete se distribuye en safetensors; no se documentan conversiones GGUF) |
| Idiomas soportados | it, en, ar, zh, fr, de, ja, ko, es |
| Licencia | LFM Open License v1.0 (lfm1.0), etiquetada como "other"; texto fuente Wikipedia bajo CC BY-SA 4.0 / GFDL |
| Formato de pesos | safetensors (`adapter_model.safetensors`, 36,59 MB) + `adapter_config.json`; requiere cargador propio, no `AutoPeftModel.from_pretrained` |

## Arquitectura y entrenamiento

El adaptador es un aLoRA genuino sobre una composicion de dos padres congelados: el modelo italiano de 1.2B y el modelo General multilingue. La reconstruccion del padre exige aplicar el General ordinario en CPU FP32 con PEFT safe merge y despues convertir al dtype de ejecucion registrado; solo el especialista fue entrenado. El `adapter_config.json` contiene a proposito un centinela no apuntable a repositorio en lugar de referenciar silenciosamente solo al modelo italiano, de modo que un `AutoPeftModel.from_pretrained` estandar no reconstruye ambos padres y debe usarse el cargador incluido (`modeling.py` y `data_io.py`) con padres explicitos. El adaptador nunca debe fusionarse (merge).

La activacion se produce a partir de la cadena de invocacion `<|im_start|>gptrepublic_analysis<|im_end|>`, construida con tokens existentes del vocabulario. La cache compartida solo es valida antes de la activacion y unicamente para el mismo padre congelado exacto; ademas debe preservarse el estado de convolucion recurrente de LFM2. Se incluye una prueba arquitectonica minima que ejecuta un prefill completo seguido de decodificacion cacheada de un token, pero no cualifica la reutilizacion arbitraria de cache por sufijos en lote ni el runtime nativo de CPU de GPTrepublic.

El entrenamiento cubre una epoca sobre la particion completa de entrenamiento, con 139.593.573 tokens objetivo procesados y 2,778 horas de tiempo activo (configuracion, evaluacion y transferencias aparte). Se usaron todos los articulos de entrenamiento y todos los tokens de texto del dominio congelado de analisis en nueve idiomas; los articulos de validacion y test quedaron fuera. No se emplearon respuestas generadas por profesor ni ejercicios sinteticos. El autor advierte que los datasets derivados por categoria pueden incluir articulos fuera de tema y que la campana preserva los datasets congelados existentes sin re-curacion. El texto fuente procede de una instantanea congelada de FineWiki y la pertenencia a categorias de Wikimedia esta fijada por separado.

## Capacidades

- Generacion de texto enciclopedico especializado en el dominio de analisis matematico, en nueve idiomas (it, en, ar, zh, fr, de, ja, ko, es).
- Adaptacion activada bajo demanda: el comportamiento del padre se mantiene hasta la invocacion y el especialista se activa despues.
- Generacion condicionada por plantilla de chat (`apply_chat_template`) con prompt de generacion.
- Decodificacion determinista y con cache durante la inferencia (ejemplo oficial con `do_sample=False`, `use_cache=True`).
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Modo thinking, vision o audio: no disponible.
- Capacidades multilingues limitadas al dominio de analisis matematico; el autor no garantiza soporte igualmente fuerte en todos los idiomas.

## Casos de uso

- Exploracion de adaptacion de dominio en investigacion: el paquete permite reproducir el experimento de aLoRA sobre texto enciclopedico con procedencia trazable (`recipe.json`, `parent-lock.json`, `data-report.json`, `dataset-manifest.json`), util para estudiar como un adaptador activado afecta a un padre multilingue congelado.
- Generacion de explicaciones de conceptos matematicos en italiano: el ejemplo oficial de la model card pide explicar un concepto fundamental del ambito de analisis; el modelo responde en italiano con el especialista activado, adecuado para prototipos de contenido divulgativo.
- Evaluacion comparativa de perdidas por idioma: los informes de validacion y test ponderados por tokens por idioma (`training-report.json`) permiten analizar el comportamiento del adaptador en cada una de las nueve lenguas antes de plantear un uso real.
- Pruebas de aislamiento de activacion: el diseno de invocacion con tokens existentes y cache valida solo antes de la activacion sirve para validar mecanismos de activacion selectiva en pipelines de investigacion.
- Verificacion de reconstruccion de padres compuestos: el cargador incluido y la prueba arquitectonica de prefill mas decodificacion de un token permiten validar la integridad de la composicion de dos padres congelados en un pod GPU con Transformers/PEFT.
- Analisis de procedencia y licencias de corpus: los ficheros de procedencia (`article-provenance.jsonl.gz`, `sources.lock.json`) y las notas de licencia (CC BY-SA 4.0 / GFDL para el texto, LFM Open License v1.0 para el padre) son utiles para auditorias de cumplimiento en proyectos de datos enciclopedicos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica que las perdidas de validacion y test ponderadas por tokens por idioma, las comparaciones con baseline, los tiempos y las comprobaciones de aislamiento de activacion y de padres congelados estan en `training-report.json`, y que dichas perdidas no son porcentajes de respuestas correctas. Las respuestas cualitativas del informe de sondas son inspecciones manuales y no constituyen certificacion.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el adaptador pesa 36,59 MB y requiere cargar los dos padres congelados (base italiana de 1.2B y General multilingue), por lo que el consumo dominante es el de los padres, no el del adaptador.
- GPU empleada en el entrenamiento: NVIDIA GeForce RTX 5090, con 2,778 horas de tiempo activo de entrenamiento.
- GPU recomendadas: no disponible; el paquete se probo en un pod GPU con Transformers/PEFT.
- Compatibilidad con GPU de consumo: el entrenamiento se realizo en una RTX 5090, lo que sugiere viabilidad en hardware de consumo para este experimento, si bien no se documentan requisitos de VRAM para inferencia.
- Opciones de despliegue: Transformers/PEFT con el cargador propio (`modeling.py`, `data_io.py`) y padres explicitos; no usar `AutoPeftModel.from_pretrained`. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Conversion a GGUF: no realizada; el autor indica que cada nuevo especialista necesita una conversion GGUF verificada y un binding de catalogo antes de la activacion en red.
- Runtime nativo: `native_client_compatible: false`; GPTrepublic ya soporta la aritmetica aLoRA en su runtime nativo, pero este paquete no instala nada en nodos expertos ni modifica el catalogo del planificador.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GPTrepublic aLoRA Wiki Analysis IT02 General 0.1.0 | Adaptador de 9.142.272 parametros entrenables sobre padres 1.2B + General | No disponible | Sin benchmarks publicados; perdidas en `training-report.json` | LFM Open License v1.0 (other) | Hugging Face, 0 descargas, 0 likes |
| GPTrepublic-Instruct-IT-1.2B-0.2.0 (padre base) | 1.2B | No disponible | No disponible | LFM Open License v1.0 | Hugging Face |
| GPTrepublic-General-Multilingual-IT02-0.1.0 (padre General) | No disponible | No disponible | No disponible | No disponible | Hugging Face |

No se dispone de datos de benchmarks ni de especificaciones completas de los modelos comparables en la informacion proporcionada, por lo que la comparacion cuantitativa de rendimiento no esta disponible.

## Limitaciones y advertencias

- Modelo experimental: el autor lo describe como formacion completa de dominio experimental, no como cualificacion para produccion; no certifica correccion factual, calidad conversacional ni soporte igualmente fuerte en todos los idiomas.
- Datasets derivados por categoria: pueden incluir articulos fuera de tema; la campana preserva los datasets congelados sin re-curacion y no reclama que se hayan curado de nuevo.
- Carga no estandar: no debe usarse `AutoPeftModel.from_pretrained`, porque no reconstruiria ambos padres; el `adapter_config.json` contiene un centinela no apuntable a repositorio a proposito.
- Prohibicion de merge: el aLoRA nunca debe fusionarse; la composicion del General vive en memoria y no se sube una base fusionada.
- Cache compartida restringida: solo es valida antes de la activacion y unicamente para el mismo padre congelado exacto; debe preservarse el estado de convolucion recurrente de LFM2.
- Prueba arquitectonica limitada: la prueba incluida no cualifica la reutilizacion arbitraria de cache por sufijos en lote ni el runtime nativo de CPU de GPTrepublic.
- Despliegue nativo: `native_client_compatible: false`; no convierte el aLoRA a un LoRA GGUF ordinario, no cambia el catalogo del planificador, no reemplaza a General ni instala nada automaticamente en nodos expertos.
- Riesgo de alucinacion y sesgos: no documentados de forma especifica en la informacion disponible; al tratarse de un adaptador sobre texto enciclopedico, la fidelidad factual no esta certificada.
- Licencia: LFM Open License v1.0 para el padre, copiada sin cambios en `LICENSE.base`; el texto fuente de Wikipedia declara CC BY-SA 4.0 / GFDL. Deben revisarse las condiciones de uso comercial de la licencia LFM antes de cualquier despliegue.
- Idiomas: el soporte se declara para nueve idiomas, pero el autor no garantiza un rendimiento homogeneo entre ellos.
- Procedencia: el corpus bruto, credenciales, estado del optimizador y directorio personal de Drive no se publican; solo se distribuyen artefactos de procedencia y checksums.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/GPTrepublic/GPTrepublic-aLoRA-Wiki-Analysis-IT02-General-0.1.0
- Modelo base italiano: https://huggingface.co/GPTrepublic/GPTrepublic-Instruct-IT-1.2B-0.2.0
- Licencia del padre (LFM Open License v1.0): https://huggingface.co/GPTrepublic/GPTrepublic-Instruct-IT-1.2B-0.2.0/blob/c81bb158af48599710baaef8b03b9abc79a07a5e/LICENSE
- Modelo General multilingue: https://huggingface.co/GPTrepublic/GPTrepublic-General-Multilingual-IT02-0.1.0
- Licencia Creative Commons CC BY-SA 4.0 (texto fuente Wikipedia): https://creativecommons.org/licenses/by-sa/4.0/
