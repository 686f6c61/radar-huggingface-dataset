# leok7v/gemma-4-31b-it-qat

## Resumen

gemma-4-31b-it-qat es un empaquetado en un unico archivo GGUF (con extension propietaria `.ggxf`) del modelo Gemma 4 31B instruct de Google, en su variante entrenada con cuantizacion consciente (QAT) a Q4_0. Lo publica el usuario leok7v y esta pensado para ejecutarse en macOS con su runtime ChatOKF. El archivo integra en un solo contenedor los pesos cuantizados del modelo de lenguaje, la torre de vision (ViT de 27 capas) y la cabeza borrador (draft head) de 4 capas que Google usa para decodificacion especulativa, ademas del tokenizador y la plantilla de chat.

Se trata del mayor modelo denso de la familia Gemma 4: 60 capas, dimension oculta de 5376, atencion hibrida con 50 capas de ventana deslizante (1024 tokens) y 10 de atencion completa, y una ventana de contexto de 262 144 tokens. Acepta entrada de texto e imagen, sin soporte de audio. Su relevancia practica radica en que permite ejecutar un modelo multimodal de 31B en equipos de consumo con un unico archivo de 19,07 GB, sin necesidad de volver a cuantizar los pesos.

El repo tiene 19,1 GB, 0 descargas y 0 likes en el momento de la consulta, y se distribuye bajo licencia Apache 2.0 heredada del modelo base. Es un artefacto de nicho: solo carga en ChatOKF, no en lectores GGUF genericos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso multimodal con atencion hibrida (sliding-window + full attention) y torre de vision ViT |
| Parametros totales | 31B (denominacion del modelo; desglose exacto no disponible) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 262 144 tokens |
| Tipos de cuantizacion | Q4_0 y Q6_K (pesos QAT de Google, no recuantizados) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF v3 con extension `.ggxf` (alineacion de tensores de 16384 bytes) |

Detalles estructurales adicionales del modelo base:

| Propiedad | Valor |
|---|---|
| Capas | 60 (50 sliding-window + 10 full attention) |
| Hidden size | 5376 |
| Feed-forward | 21504, GELU con compuerta |
| Cabezas de atencion | 32 query; 16 key-value sliding, 4 full |
| Ancho de cabeza | 256 (sliding), 512 (full) |
| Ventana deslizante | 1024 |
| Vision | ViT de 27 capas, ancho 1152, parches de 16 pixeles |
| Draft head | Cabeza asistente de 4 capas de Google |

## Arquitectura y entrenamiento

El modelo es un transformer denso de 60 capas con atencion hibrida: la mayoria de capas (50) usan atencion de ventana deslizante de 1024 tokens, mientras que 10 capas emplean atencion completa. Esta combinacion reduce el coste computacional en contextos largos sin perder acceso global a la informacion. El feed-forward tiene dimension 21504 con activacion GELU con compuerta. La torre de vision es un ViT de 27 capas y ancho 1152 que procesa parches de 16 pixeles, lo que habilita la entrada image-text-to-text.

El entrenamiento subyacente es el de Google para Gemma 4 31B instruct con QAT a Q4_0: los pesos ya estan optimizados para cuantizacion de 4 bits, de modo que esta distribucion no aplica una cuantizacion posterior. El empaquetado de leok7v realiza dos cambios respecto a los ficheros originales de Google: almacena las normas en BF16 donde la fuente usaba F32, y rellena con ceros las matrices de vision hasta un multiplo de 32. La draft head se reempaqueta desde el checkpoint unquantized-assistant de Google, lo que permite decodificacion especulativa dentro del mismo archivo. No se dispone de datos sobre el numero de tokens de entrenamiento, composicion del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto en modalidad instruct (it) con plantilla de chat incluida en el archivo.
- Razonamiento y respuesta a instrucciones complejas en contextos de hasta 262 144 tokens.
- Comprension de imagenes (image-text-to-text) mediante torre ViT integrada.
- Decodificacion especulativa acelerada gracias a la draft head de 4 capas incluida en el mismo contenedor.
- Generacion de codigo y matematicas (capacidad esperable en la familia Gemma 4; sin datos de benchmark en la informacion disponible).
- Soporte multilingue: no disponible en la informacion proporcionada.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Sin entrada de audio.

## Casos de uso

- Asistente local multimodal en macOS: el modelo se carga con ChatOKF en un unico archivo de 19,07 GB y permite conversar sobre imagenes y texto sin conexion, aprovechando la torre ViT integrada y la plantilla de chat embebida.
- Analisis de documentos largos: con 262 144 tokens de contexto y atencion hibrida, es adecuado para resumir o consultar contratos, informes o bases de codigo extensas en una sola pasada.
- Generacion de codigo asistida en escritorio: al ser un modelo instruct de 31B, puede usarse en editores o terminales locales para autocompletado y explicacion de codigo, con la ventaja de no enviar datos a la nube.
- Procesamiento de capturas y diagramas: la entrada image-text-to-text permite extraer texto de capturas de pantalla, describir diagramas tecnicos o transcribir tablas fotografiadas.
- Prototipado de pipelines de vision-lenguaje: investigadores pueden evaluar un modelo Q4_0 de 31B en un solo fichero para experimentos de VQA o captioning sin gestionar multiples checkpoints.
- Inferencia acelerada con decodificacion especulativa: la draft head incluida permite reducir la latencia de generacion en el runtime ChatOKF, util para aplicaciones interactivas en tiempo real.
- Evaluacion de cuantizacion QAT: sirve como referencia para comparar la calidad de pesos Q4_0/Q6_K frente a cuantizaciones posteriores en tareas de texto e imagen.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo pesa 19,07 GB; se necesita al menos ese espacio en memoria unificada o VRAM, mas overhead de contexto KV (que crece con la ventana de 262 144 tokens).
- GPU recomendadas: no disponible en la informacion proporcionada; el empaquetado esta orientado a macOS con memoria unificada (Apple Silicon), segun la model card.
- Cabe en GPU de consumo: no disponible de forma explicita; 19,07 GB encaja en GPUs con 24 GB o mas, pero el formato `.ggxf` solo carga en ChatOKF.
- Opciones de despliegue: ChatOKF (unico runtime soportado). Para otros lectores GGUF, la model card remite a la version oficial de Google en `google/gemma-4-31B-it-qat-q4_0-gguf`.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / disponibilidad |
|---|---|---|---|---|
| leok7v/gemma-4-31b-it-qat (este) | 31B denso | 262 144 | Apache 2.0 | `.ggxf`, solo ChatOKF |
| google/gemma-4-31B-it-qat-q4_0-gguf | 31B denso | 262 144 | Apache 2.0 | GGUF estandar de Google |
| google/gemma-4-31B-it-qat-q4_0-unquantized | 31B denso | 262 144 | Apache 2.0 | Pesos sin cuantizar (BF16/F32) |
| google/gemma-4-31B-it | 31B denso | 262 144 | Apache 2.0 | Modelo base instruct |

El modelo de este repo es funcionalmente equivalente a la version GGUF oficial de Google, con la diferencia de que integra vision y draft head en un solo fichero y aplica dos ajustes de almacenamiento (normas en BF16 y padding de matrices de vision). Rendimiento comparativo: no disponible.

## Limitaciones y advertencias

- Compatibilidad restringida: el formato `.ggxf` solo carga en ChatOKF; no se espera que funcione en otros lectores GGUF como llama.cpp u Ollama.
- Requiere que el prompt empiece por el token BOS (id 2); omitirlo puede degradar la generacion.
- Parametros de muestreo recomendados por Google: temperatura 1.0, top_p 0.95, top_k 64.
- Los sesgos y limitaciones del modelo base de Google se heredan; la model card recomienda verificar respuestas importantes con una fuente fiable.
- Riesgo de alucinacion propio de un modelo de lenguaje de 31B; no hay datos especificos de mitigacion.
- Idiomas soportados no documentados en este repo.
- Licencia Apache 2.0 heredada, pero debe consultarse la licencia de Gemma 4 de Google para condiciones adicionales de uso.
- Repo con 0 descargas y 0 likes: sin validacion comunitaria ni mantenimiento demostrado.
- Sin soporte de audio.

## Enlaces

- Repo en Hugging Face: https://huggingface.co/leok7v/gemma-4-31b-it-qat
- Modelo base: https://huggingface.co/google/gemma-4-31B-it-qat-q4_0-unquantized
- GGUF oficial de Google: https://huggingface.co/google/gemma-4-31B-it-qat-q4_0-gguf
- Draft head original: https://huggingface.co/google/gemma-4-31B-it-qat-q4_0-unquantized-assistant
- Modelo base instruct: https://huggingface.co/google/gemma-4-31B-it
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Runtime ChatOKF: https://github.com/leok7v/ChatOKF
