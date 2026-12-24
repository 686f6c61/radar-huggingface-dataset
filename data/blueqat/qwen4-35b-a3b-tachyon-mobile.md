# blueqat/Qwen4-35B-A3B-Tachyon-Mobile

## Resumen

Qwen4-35B-A3B-Tachyon-Mobile es una version cuantizada y reempaquetada del modelo MoE Qwen4-35B-A3B (35.000 millones de parametros totales, 3.000 millones activos), publicada por blueqat Inc. el 16 de diciembre de 2026. Su objetivo es ejecutar un modelo de 35B en un telefono Android con 8 GB de RAM, de forma totalmente local, mediante el motor de inferencia propietario Tachyon Mobile y la aplicacion poqet mobile.

No es una publicacion oficial de Qwen: se trata de una modificacion (cuantizacion) del modelo original de Alibaba Cloud, con licencia Apache-2.0. Los pesos se almacenan en un formato propio (`.tm`) que no puede cargarse con llama.cpp, MLX ni transformers, lo que limita su uso exclusivamente al ecosistema de blueqat.

La relevancia practica radica en la estrategia de memoria: solo los pesos densos (aproximadamente 1,9 GB en la version v4) residen en RAM de forma permanente, mientras que los expertos y la tabla de embeddings n-gram se leen desde almacenamiento bajo demanda. Con esto, un MoE de 35B puede operar en un dispositivo movil, a costa de un throughput muy inferior al de una GPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mezcla de expertos) con DeltaNet y hyper-connections, 256 expertos por capa |
| Parametros totales | 35.000 millones (35B) |
| Parametros activos | 3.000 millones (3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Mixta: expertos top-64 en 4-bit y resto en 2-bit; matrices densas 4-bit (v4: atencion y DeltaNet in_proj_z/out_proj en 8-bit); embeddings n-gram en 2-bit; router en bf16; norm/conv/A_log/dt_bias en f32 |
| Idiomas soportados | japones (ja), ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | `.tm` (propietario de Tachyon Mobile); no compatible con GGUF, safetensors ni MLX |

## Arquitectura y entrenamiento

El modelo deriva de Qwen4-35B-A3B, un transformer MoE con 35B de parametros totales y 3B activos por token, que incorpora DeltaNet (atencion lineal) y hyper-connections junto a la atencion clasica. blueqat no ha realizado entrenamiento adicional: el proceso ha consistido unicamente en cuantizacion ponderada por importancia, calibrada con texto en japones. La cuantizacion mantiene los 256 expertos por capa sin podar; los 64 expertos mas usados en japones se almacenan en 4-bit y los 192 restantes en 2-bit. En la version v4, los expertos de 23 capas en 2-bit provienen directamente de los pesos Q2_K de GSQ-RCO (ISTA-DASLab), reempaquetados sin perdida adicional.

La cuantizacion se midio frente al original en BF16 sobre 9 textos de referencia: la v4 alcanza una coincidencia del 92,5 % en el token siguiente de mayor probabilidad y un KL de aproximadamente 0,100, frente al 90,4 % y KL 0,141 de la v3. En una evaluacion interna de 30 preguntas en japones, ambas versiones obtuvieron puntuaciones equivalentes dentro del ruido de evaluacion (las respuestas se puntuaron de 0 a 10 con otro modelo).

## Capacidades

- Generacion de texto en japones e ingles, con especial ajuste del pipeline de decoding para evitar mezcla de caracteres chinos y palabras en ingles en minúsculas durante respuestas en japones.
- Razonamiento multi-paso y generacion de codigo heredados del modelo base Qwen4-35B-A3B (no cuantificados especificamente en la model card).
- Modo de razonamiento (etiquetas think) disponible en el modelo base, aunque la aplicacion lo desactiva por defecto.
- Ejecucion local en dispositivo Android de 64 bits con 8 GB de RAM o mas, sin conexion a red.
- Carga bajo demanda de expertos y embeddings n-gram desde almacenamiento.
- No se documentan capacidades de vision, audio, tool calling ni function calling en la informacion disponible.

## Casos de uso

- Asistencia en japones totalmente offline en movil: el modelo mantiene el idioma y evita contaminacion con caracteres chinos mediante los ajustes de decoding de la aplicacion, lo que lo hace adecuado para usuarios que necesitan privacidad sin conexion.
- Redaccion y correccion de textos en japones en el propio telefono: la cuantizacion esta calibrada con texto japones, por lo que la fidelidad en ese idioma es mayor que en otros.
- Traduccion asistida japones-ingles en contexto sin red: los dos idiomas soportados cubren el par mas habitual para usuarios japoneses.
- Educacion y aprendizaje de idiomas: generacion de ejercicios y explicaciones en japones desde el dispositivo, sin enviar datos a la nube.
- Prototipado de aplicaciones moviles de IA on-device: desarrolladores que integren Tachyon Mobile o poqet mobile pueden usar este checkpoint como referencia de uso de RAM y almacenamiento.
- Evaluacion de estrategias de cuantizacion extrema en MoE: los datos publicados (top-1 agreement 92,5 %, KL 0,100) sirven de linea base para comparar metodos de cuantizacion combinados 4-bit/2-bit.
- Laboratorio de investigacion en decodificacion especulativa o lectura por demanda: el diseno de carga de expertos desde disco es un caso de estudio para sistemas de inferencia con memoria limitada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La model card unicamente reporta metricas internas de fidelidad frente al modelo original en BF16 y una evaluacion subjetiva de 30 preguntas en japones.

| Metrica | v4 | v3 | Referencia (BF16) |
|---|---|---|---|
| Coincidencia top-1 en siguiente token (9 textos de referencia) | 92,5 % | 90,4 % | 100 % |
| Divergencia KL frente a BF16 | ~0,100 | 0,141 | 0 |
| Evaluacion de 30 preguntas en japones (0-10, puntuadas por modelo) | equivalente a v3 | equivalente a v4 | no medida |

## Requisitos de hardware

- Dispositivo objetivo: telefono Android de 64 bits con al menos 8 GB de RAM.
- RAM residente para pesos densos: aproximadamente 1,6 GB en la v3 y 1,9 GB en la v4; el resto de pesos y la tabla de embeddings n-gram se leen desde almacenamiento.
- Almacenamiento necesario: 20.277.735.945 bytes (v4) o 19.901.886.985 bytes (v3), es decir, unos 20 GB.
- GPU: no se recomienda ni se documenta ejecucion en GPU; el formato `.tm` solo lo carga Tachyon Mobile.
- Opciones de despliegue: exclusivamente la aplicacion poqet mobile (app 0.3.7 o posterior para la v4) sobre el motor Tachyon Mobile.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (base, BF16) | 35B totales / 3B activos | no disponible | safetensors | Apache-2.0 | oficial en Hugging Face |
| Qwen4-35B-A3B-Tachyon-Mobile v4 (este) | 35B totales / 3B activos | no disponible | `.tm` propietario | Apache-2.0 | Hugging Face (0 descargas, 0 likes) |
| ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF (Q2_K) | 35B totales / 3B activos | no disponible | GGUF | Apache-2.0 | Hugging Face |

La diferencia clave entre este modelo y el Q2_K GGUF de ISTA-DASLab es el formato: el GGUF puede ejecutarse con llama.cpp en portatil, mientras que el checkpoint de blueqat solo puede ejecutarse en dispositivos Android mediante Tachyon Mobile. Para usuarios fuera de Android o sin Tachyon Mobile, la alternativa GGUF cubre el mismo caso de uso con un ecosistema mas amplio.

## Limitaciones y advertencias

- Formato cerrado: los pesos `.tm` no son conformes con GGUF, safetensors ni MLX y no pueden cargarse en llama.cpp, transformers ni MLX. La dependencia de Tachyon Mobile y de la aplicacion poqet mobile es total.
- Versionado de aplicacion: la v4 requiere la aplicacion 0.3.7 o posterior; las versiones anteriores dimensionan la cache de RAM para la v3, por lo que usarian mal la v4. La v3 se conserva para compatibilidad con versiones antiguas.
- Idiomas limitados a japones e ingles. Los ajustes de decoding del pipeline penalizan caracteres propios del chino y palabras en ingles en minusculas, lo que puede degradar la salida si el usuario espera mezcla natural de idiomas o codigo con identificadores en minusculas.
- Cuantizacion agresiva: los expertos en 2-bit y la tabla n-gram en 2-bit pueden introducir errores en razonamiento largo o dominios tecnicos; los datos de fidelidad (92,5 % top-1, KL 0,100) son mediciones internas sobre 9 textos, no una evaluacion publica amplia.
- Riesgo de alucinacion no cuantificado en benchmarks estandar: no hay cifras de MMLU, HumanEval ni GSM8K.
- Diferencia de decoding respecto a la recomendacion oficial: presence_penalty 0 (frente a 1,5 en el oficial), temperatura maxima 0,3 en respuestas japonesas y penalizacion de caracteres chinos. No se ha medido el impacto de quitar presence_penalty en el dispositivo.
- El modelo no es una publicacion oficial de Qwen; su reputacion para produccion depende de la estabilidad del motor Tachyon Mobile.
- Adopcion incipiente: 0 descargas y 0 likes en el momento de la consulta; la aplicacion poqet mobile estaba marcada como "de proxima publicacion".
- Uso comercial permitido bajo Apache-2.0, pero debe conservarse el aviso NOTICE de blueqat y de Alibaba Cloud (equipo Qwen).

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/blueqat/Qwen4-35B-A3B-Tachyon-Mobile
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- GGUF GSQ-RCO de ISTA-DASLab (fuente de los expertos 2-bit de la v4): https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF
