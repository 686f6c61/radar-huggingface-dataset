# GPTrepublic/GPTrepublic-aLoRA-Wiki-Geometry-IT02-General-0.1.0

## Resumen

GPTrepublic aLoRA Wiki Geometry IT02 General 0.1.0 es un adaptador PEFT de tipo Activated LoRA (aLoRA) desarrollado por GPTrepublic, entrenado sobre un dominio enciclopedico congelado de geometria y trigonometria en nueve idiomas (italiano, ingles, arabe, chino, frances, aleman, japones, coreano y espanol). No es un modelo autonomo: es un adaptador especialista que se activa mediante una cadena de invocacion concreta (`<|im_start|>gptrepublic_geometry<|im_end|>`) sobre una composicion de dos modelos padre, el base italiano `GPTrepublic-Instruct-IT-1.2B-0.2.0` y el modelo congelado `GPTrepublic-General-Multilingual-IT02-0.1.0`.

El adaptador entrena 9.142.272 parametros sobre 158.573.332 tokens de entrenamiento en una unica epoca, con un fichero resultante de 36,59 MB. La campana se ejecuto en una NVIDIA GeForce RTX 5090 con un tiempo activo de 3,243 horas. El autor lo describe explicitamente como un experimento de formacion de dominio completo y no como una cualificacion de produccion.

Su relevancia es metodologica: demuestra el patron aLoRA aplicado a modelos LFM2 (que incluyen estado de convolucion recurrente) con padres congelados y activacion por token de invocacion. La limitacion practica es que no es compatible con el cliente nativo (`native_client_compatible: false`) y requiere un cargador propio que reconstruya ambos padres en memoria antes de aplicar el adaptador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | PEFT Activated LoRA (aLoRA) sobre padres LFM2 (modelo base con estado recurrente) |
| Parametros totales | 9.142.272 parametros entrenables en el adaptador; total del modelo compuesto no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; no se documentan conversiones GGUF para este paquete) |
| Idiomas soportados | it, en, ar, zh, fr, de, ja, ko, es |
| Licencia | lfm1.0 (LFM Open License v1.0, copiada sin cambios a `LICENSE.base`); textos fuente de Wikipedia bajo CC BY-SA 4.0 / GFDL |
| Formato de pesos | safetensors (PEFT), fichero `adapter_model.safetensors` de 36,59 MB |

## Arquitectura y entrenamiento

El adaptador es un Activated LoRA genuino: solo se activa a partir de la cadena de invocacion `<|im_start|>gptrepublic_geometry<|im_end|>`, construida con tokens existentes del vocabulario. La composicion requiere dos padres: primero se aplica el General congelado en CPU FP32 mediante PEFT safe merge y despues se convierte al dtype de ejecucion registrado. El adaptador especialista nunca debe fusionarse (merge) con el base, ya que la composicion vive en memoria y no se publica ningun base fusionado.

El entrenamiento cubre la totalidad del split de entrenamiento del dominio congelado de geometria y trigonometria exportado desde Drive, con validacion y test reservados. No se emplean respuestas generadas por profesor ni ejercicios sinteticos. Los datos provienen de la instantanea congelada de FineWiki identificada en el source lock, con la pertenencia a categorias de Wikimedia fijada por separado. El autor advierte que los datasets derivados de categorias pueden incluir articulos fuera de tema y que no se han recolectado de nuevo para este experimento. Se procesaron 158.573.332 tokens objetivo en 1 epoca sobre una RTX 5090.

Una innovacion tecnica destacable es la gestion del estado de convolucion recurrente de LFM2: la cache compartida solo es valida antes de la activacion y para el mismo padre congelado exacto, y el estado recurrente debe preservarse. El paquete incluye una prueba arquitectonica minima que ejercita un prefill completo seguido de decodificacion con cache de un token.

## Capacidades

- Generacion de texto enciclopedico sobre geometria y trigonometria, con adaptacion al registro de articulo de Wikipedia.
- Multilingue en nueve idiomas: italiano, ingles, arabe, chino, frances, aleman, japones, coreano y espanol.
- Activacion selectiva por cadena de invocacion, lo que permite mantener el comportamiento del modelo General fuera del dominio especialista.
- Compatibilidad con el pipeline de text-generation de Transformers/PEFT mediante el cargador incluido (`load_specialist`).
- Soporte de decodificacion con cache tras el prefill, preservando el estado recurrente de LFM2.
- Soporte de tool calling y function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades de vision o audio: no disponible.
- Modo thinking: no disponible.

## Casos de uso

- Generacion de contenido enciclopedico sobre geometria para una wiki o base de conocimiento interna: el adaptador se invoca con la cadena de dominio y produce texto en el registro de articulo, adecuado para borradores que luego pasan revision humana.
- Traduccion asistida de material didactico de geometria entre los nueve idiomas soportados: al estar entrenado sobre el mismo dominio en varios idiomas, mantiene terminologia coherente entre versiones linguisticas.
- Enriquecimiento de articulos de Wikipedia o wikis tematicas: el adaptador puede redactar secciones introductorias sobre conceptos geometricos a partir de un titulo o un esquema breve.
- Experimentacion academica con aLoRA: sirve como caso de referencia para estudiar activacion selectiva, aislamiento de adaptadores y preservacion de estado recurrente en modelos LFM2.
- Construccion de un pipeline de especialistas por dominio: el patron de invocacion permite encadenar varios adaptadores aLoRA sobre el mismo padre General, activando cada uno segun la consulta.
- Evaluacion de tecnicas de formacion sobre corpus congelados: los ficheros `training-report.json`, `data-report.json` y `article-provenance.jsonl.gz` permiten reproducir y auditar el experimento.
- Prototipado de asistentes educativos en geometria: integrado en un servicio de generacion con el cargador incluido, puede responder preguntas conceptuales del dominio con contexto de conversacion gestionado por la aplicacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. El autor remite a `training-report.json` para las perdidas de validacion y test ponderadas por tokens y por idioma, las comparaciones con baseline, los tiempos y las comprobaciones de aislamiento de activacion y de padres congelados. Esas perdidas no son porcentajes de respuestas correctas, y las respuestas cualitativas del informe de sondas son inspecciones manuales, no una certificacion.

| Metrica de entrenamiento | Valor |
|---|---|
| Parametros entrenables | 9.142.272 |
| Epocas sobre el split completo | 1 |
| Tokens objetivo procesados | 158.573.332 |
| Tiempo activo de entrenamiento | 3,243 horas |
| Tamano del adaptador | 36,59 MB |
| GPU utilizada | NVIDIA GeForce RTX 5090 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; depende del modelo compuesto (base italiano de 1,2B mas General) y del dtype de ejecucion registrado.
- GPU recomendadas: el autor documento el entrenamiento en una NVIDIA GeForce RTX 5090; para inferencia se requiere una GPU compatible con Transformers/PEFT, sin lista publicada.
- Cabe en GPU de consumo: el entrenamiento se realizo en una RTX 5090, por lo que la inferencia del compuesto es viable en hardware de consumo de gama alta; no se documentan requisitos minimos.
- Opciones de despliegue: Transformers/PEFT con el cargador incluido (`modeling.py` y `data_io.py`); no se soporta `AutoPeftModel.from_pretrained` porque no reconstruye ambos padres. No hay conversion GGUF verificada para este paquete.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Estado |
|---|---|---|---|---|
| GPTrepublic aLoRA Wiki Geometry IT02 General 0.1.0 | 9,14 M entrenables (adaptador) | no disponible | lfm1.0 | Adaptador experimental, 0 descargas |
| GPTrepublic General-Multilingual-IT02-0.1.0 | no disponible | no disponible | lfm1.0 | Padre congelado requerido |
| GPTrepublic Instruct-IT-1.2B-0.2.0 | 1,2 B (por el nombre) | no disponible | lfm1.0 | Padre base italiano requerido |

No se dispone de datos de rendimiento comparables entre estos modelos en la informacion proporcionada. No se identifican adaptadores aLoRA publicos equivalentes de otros autores para establecer una comparativa externa.

## Limitaciones y advertencias

- El propio autor lo declara un experimento de formacion de dominio completo y no una cualificacion de produccion.
- Los datasets derivados de categorias pueden incluir articulos fuera de tema; no se han curado de nuevo para este experimento.
- No certifica correccion factual, calidad conversacional ni soporte igualmente solido en todos los idiomas.
- No debe fusionarse (merge) con el base: la composicion de padres vive en memoria y no se publica ningun base fusionado.
- No es compatible con `AutoPeftModel.from_pretrained`; requiere el cargador incluido con padres explicitos.
- `native_client_compatible: false`: no convierte el aLoRA a GGUF LoRA ordinario, no modifica el catalogo del planificador ni se instala automaticamente en nodos expertos.
- La cache compartida solo es valida antes de la activacion y para el mismo padre congelado exacto; el estado de convolucion recurrente de LFM2 debe preservarse.
- La prueba arquitectonica incluida no cualifica la reutilizacion arbitraria de cache por sufijos en lotes ni el runtime nativo de CPU de GPTrepublic.
- Riesgo de alucinacion: no documentado de forma especifica, pero inherente a un modelo de generacion de texto de 1,2B sin certificacion factual.
- Sesgos conocidos: no disponibles.
- Licencia lfm1.0 (LFM Open License v1.0) con condiciones que deben revisarse antes de uso comercial; los textos fuente de Wikipedia estan bajo CC BY-SA 4.0 / GFDL y conservan sus avisos originales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/GPTrepublic/GPTrepublic-aLoRA-Wiki-Geometry-IT02-General-0.1.0
- Modelo base italiano: https://huggingface.co/GPTrepublic/GPTrepublic-Instruct-IT-1.2B-0.2.0
- Modelo General congelado: https://huggingface.co/GPTrepublic/GPTrepublic-General-Multilingual-IT02-0.1.0
- Licencia LFM Open License v1.0: https://huggingface.co/GPTrepublic/GPTrepublic-Instruct-IT-1.2B-0.2.0/blob/c81bb158af48599710baaef8b03b9abc79a07a5e/LICENSE
- Licencia CC BY-SA 4.0: https://creativecommons.org/licenses/by-sa/4.0/
