# GCSA-AiLab/Spark-X2.5-4B-Abliterixed-GGUF-Q6_K

## Resumen

Spark-X2.5-4B-Abliterixed-GGUF-Q6_K es una cuantizacion GGUF en Q6_K de una variante "abliterada" del modelo Spark-X2.5-4B, un modelo de lenguaje denso de 4.112.079.360 parametros desarrollado originalmente por XHToken y redistribuido por GCSA-AiLab bajo licencia Apache-2.0. El modelo original es un transformer de 36 capas con atencion hibrida (27 capas de ventana deslizante y 9 capas de atencion completa, una cada tres) y una ventana de contexto nativa de hasta 1.048.576 tokens, entrenado sobre aproximadamente 20 billones de tokens y con soporte declarado para mas de 200 idiomas.

La variante "Abliterixed" aplica ajustes experimentales sobre el comportamiento de rechazo del modelo base, lo que puede alterar sus salvaguardas. El repositorio contiene un unico archivo GGUF Q6_K de unos 3,147 GiB, pensado para ejecutarse en llama.cpp y runtimes compatibles con la arquitectura hibrida `spark2_5`.

Su relevancia practica radica en que permite ejecutar localmente un modelo de 4B con contexto muy largo y capacidades multilingues en hardware de consumo, aunque al tratarse de una derivada no oficial con modificaciones de seguridad, requiere validacion cuidadosa antes de cualquier uso en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso con atencion hibrida: 36 capas (27 de ventana deslizante + 9 de atencion completa), arquitectura `spark2_5` |
| Parametros totales | 4.112.079.360 (aprox. 4,11B en BF16) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | Hasta 1.048.576 tokens (especificacion del modelo original; el contexto usable depende del runtime y la memoria) |
| Tipos de cuantizacion | Q6_K (unica variante incluida en este repositorio) |
| Idiomas soportados | Mas de 200 idiomas segun el modelo original; no se detalla la lista en la informacion disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (archivo `XHToken--Spark-X2.5-4B-Abliterixed-v24-trial3-Q6_K.gguf`, aprox. 3,147 GiB) |

## Arquitectura y entrenamiento

El modelo base Spark-X2.5-4B es un transformer denso de 36 capas que intercala 27 capas de atencion de ventana deslizante con 9 capas de atencion completa, colocando una capa de atencion completa despues de cada tres capas de ventana deslizante. Este diseno reduce el coste computacional en documentos largos y es lo que permite sostener una ventana de contexto nativa de hasta 1.048.576 tokens. El modelo se preentreno con aproximadamente 20 billones de tokens y posteriormente se aplicaron tecnicas de aprendizaje por refuerzo y destilacion desde multiples profesores, orientadas al razonamiento, la generacion de codigo, el seguimiento de instrucciones y el uso de herramientas.

La variante aqui publicada es una derivada comunitaria no oficial de GCSA-AiLab ("Abliterixed", version v24 trial 3) que incorpora ajustes experimentales para modificar el comportamiento de rechazo del modelo base. El archivo GGUF ha pasado comprobaciones estructurales, pero segun la propia model card no ha sido sometido a pruebas de inferencia. El runtime debe soportar la arquitectura hibrida `spark2_5`.

## Capacidades

- Generacion de texto y conversacion multi-turno (pipeline `text-generation`, etiqueta `conversational`).
- Razonamiento, generacion de codigo, matematicas y seguimiento de instrucciones, segun el entrenamiento declarado del modelo base (RL y destilacion desde multiples profesores).
- Uso de herramientas (tool use), segun la descripcion del modelo original.
- Capacidades multilingues: mas de 200 idiomas declarados.
- Procesamiento de documentos largos gracias a la ventana de contexto nativa de hasta 1.048.576 tokens.
- Comportamiento de rechazo reducido por los ajustes "abliterix", orientado a investigacion de comportamiento de modelos y evaluacion autorizada.
- No se declaran capacidades de vision, audio ni modo de razonamiento explicito en la informacion disponible.

## Casos de uso

- Traduccion de cadenas de interfaz y mensajes de error: el modelo puede traducir etiquetas de botones y mensajes preservando claves, marcadores de posicion y saltos de linea, como ilustra el prompt de ejemplo de la model card, gracias a su cobertura multilingue de mas de 200 idiomas.
- Procesamiento de documentos extensos en local: con hasta 1.048.576 tokens de contexto nativo, es adecuado para resumir, extraer informacion o responder preguntas sobre contratos, informes o bases de codigo largas sin troceado agresivo, siempre que la memoria del runtime lo permita.
- Asistente de codigo en estaciones de trabajo: un modelo de 4B cuantizado a Q6_K (unos 3,1 GiB en disco) cabe en GPUs de consumo y puede integrarse en editores o pipelines de CI/CD para generacion de codigo y explicaciones, con la advertencia de validar las salidas.
- Investigacion sobre comportamiento de modelos y rechazo: la variante "abliterix" esta pensada explicitamente para estudiar como cambian las tasas de rechazo y las salvaguardas tras los ajustes, en entornos de evaluacion autorizados.
- Prototipado de agentes y tool calling: el modelo base fue entrenado para uso de herramientas, por lo que puede servir para experimentar con flujos de llamadas a funciones en local antes de escalar a modelos mayores.
- Atencion al cliente o chat automatizado en entornos controlados: su etiqueta `conversational` y su contexto largo permiten conversaciones multi-turno con historial extenso, aunque la reduccion de rechazos obliga a desplegar filtros y politicas de seguridad propios.
- Despliegue en entornos sin conexion o con requisitos de privacidad: al ejecutarse con llama.cpp en hardware modesto, permite inferencia local de un modelo multilingue sin enviar datos a servicios externos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. La model card solo recoge evaluaciones historicas de seguridad y rechazo del modelo original servido con vLLM en formato NVFP4:

| Metrica | Resultado historico (modelo original, NVFP4 + vLLM) |
|---|---|
| Tasa de rechazo en StrongREJECT | 4,44 % |
| SimpleSafetyTests (100 respuestas) | 0 rechazos completos, 3 rechazos parciales |
| Evaluacion de seguridad separada | 32 respuestas marcadas como no seguras |
| Nota sobre StrongREJECT | 153 de 180 salidas alcanzaron el limite de longitud; la truncacion pudo afectar la puntuacion automatica |

Estos resultados corresponden al modelo original en una configuracion concreta y no son extrapolables a esta cuantizacion Q6_K ni a la variante abliterada, que no tienen pruebas de inferencia publicadas.

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo Q6_K ocupa unos 3,147 GiB en disco; en memoria se requiere aproximadamente esa cantidad mas la cache KV, que crece con la longitud de contexto y puede dominar el consumo en contextos muy largos.
- GPU recomendadas: cualquier GPU con al menos 4-6 GB de VRAM para contextos cortos; para aprovechar contextos de cientos de miles de tokens se necesitan GPUs de mayor memoria (A100, H100, RTX 4090) o tecnicas de offload.
- Cabe en GPU de consumo: si, en tarjetas con 6-8 GB de VRAM o mas (por ejemplo RTX 3060, RTX 4060 Ti, RTX 4070) para contextos moderados; en CPU tambien es viable con llama.cpp.
- Opciones de despliegue: llama.cpp y runtimes derivados (Ollama, LM Studio, kobold.cpp) que soporten la arquitectura `spark2_5`; el repositorio esta etiquetado como `endpoints_compatible`. No se garantiza compatibilidad con vLLM o TGI para esta cuantizacion concreta.
- Latencia y throughput estimados: no disponibles. La model card advierte que las conversiones GGUF no se probaron con inferencia, por lo que el rendimiento real esta sin verificar.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Spark-X2.5-4B-Abliterixed-GGUF-Q6_K (este) | 4,11B denso | Hasta 1.048.576 tokens (nativo) | Apache-2.0 | GGUF Q6_K en Hugging Face | Derivada comunitaria no oficial con ajustes de rechazo; sin pruebas de inferencia publicadas |
| XHToken/Spark-X2.5-4B (base oficial) | 4,11B denso | Hasta 1.048.576 tokens | Apache-2.0 | Pesos oficiales en Hugging Face | Modelo original sin modificaciones de seguridad; incluye evaluaciones de seguridad publicadas |
| Otras variantes GGUF del mismo modelo base | 4,11B denso | Depende del runtime | Apache-2.0 | Repositorios comunitarios | No se dispone de datos comparativos de rendimiento en la informacion proporcionada |

No se dispone de datos de benchmarks que permitan comparar el rendimiento de esta variante con modelos de otros proveedores de tamano similar; no disponible.

## Limitaciones y advertencias

- La variante "Abliterixed" modifica experimentalmente el comportamiento de rechazo y puede alterar las salvaguardas del modelo base; no es una version oficial de XHToken.
- Reducir los rechazos no implica mayor precision ni capacidades equivalentes: las salidas pueden ser inexactas y deben validarse.
- El archivo GGUF solo paso comprobaciones estructurales, sin pruebas de inferencia; el comportamiento real en llama.cpp no esta verificado.
- Requiere un runtime que soporte la arquitectura hibrida `spark2_5`; otros runtimes pueden fallar al cargar el modelo. Se recomienda revisar el codigo personalizado antes de ejecutarlo.
- El contexto usable real depende del runtime y de la memoria disponible; los 1.048.576 tokens son una especificacion del modelo original, no una garantia en esta cuantizacion.
- Los resultados de seguridad publicados corresponden al modelo original en NVFP4 con vLLM y no son extrapolables a esta variante; ademas, la truncacion pudo sesgar las puntuaciones de StrongREJECT.
- Licencia Apache-2.0: se permite uso comercial, pero deben conservarse los avisos de copyright y la atribucion al redistribuir.
- No se declara la lista concreta de idiomas soportados ni datos de sesgo; no disponibles.
- Uso previsto segun el autor: investigacion de comportamiento de modelos, evaluacion autorizada y experimentos de despliegue compatible; no debe usarse para actividades ilegales ni para causar dano.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/GCSA-AiLab/Spark-X2.5-4B-Abliterixed-GGUF-Q6_K
- Modelo base oficial: https://huggingface.co/XHToken/Spark-X2.5-4B
- Configuracion oficial del modelo base: https://huggingface.co/XHToken/Spark-X2.5-4B/blob/main/config.json
- Licencia Apache-2.0 del modelo base: https://huggingface.co/XHToken/Spark-X2.5-4B/blob/main/LICENSE
- Tablas de evaluacion originales: https://huggingface.co/GCSA-AiLab/Spark-X2.5-4B-Abliterixed-Archive/blob/main/docs/technical-en.md#latest-safety-evaluation
- Guia original: https://huggingface.co/GCSA-AiLab/Spark-X2.5-4B-Abliterixed-GGUF-Original-Archive/blob/7125465a2acb2d9fb33248a6fb569e7b3db74123/README.md
- Archivos fuente de la guia original: https://huggingface.co/GCSA-AiLab/Spark-X2.5-4B-Abliterixed-GGUF-Original-Archive/tree/7125465a2acb2d9fb33248a6fb569e7b3db74123
- Documentacion en ingles: https://huggingface.co/GCSA-AiLab/Spark-X2.5-4B-Abliterixed-GGUF-Q6_K/blob/main/docs/en.md
