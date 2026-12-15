# addiesam/Qwen3.5-0.8B_qvb8_1e-3_mobile

## Resumen

Qwen3.5-0.8B_qvb8_1e-3_mobile es un paquete de pesos cuantizado en formato propietario `.qvbm` para el motor de inferencia qvb8, desarrollado por Addie Sam (Chi Ngai Sam). Se trata de una compresión del modelo base Qwen3.5-0.8B (equipo Qwen) orientada a ejecución completamente offline en CPU de telefonos Android, con un tamano de 826 MB y un parametro de tolerancia tau de 1e-3. El paquete incluye un drafter DeepONet para decodificacion especulativa.

La relevancia de este paquete reside en su paradigma de compresion certificada: cada fila de pesos se codifica en una banda virtual de modo que toda ponderacion no escapada garantiza un error acotado |error| <= tau, con escapes exactos para los valores que excederian la tolerancia. Esto permite inferencia en dispositivo sin expandir los pesos a fp16 denso, con un kernel que sigue la forma propia del paquete (decodificacion de identificadores al vuelo, producto punto factorizado y operaciones compatibles con shift-add).

El modelo no es cargable en transformers, llama.cpp/GGUF ni SGLang: solo funciona en el motor qvb8 y su aplicacion Android asociada, que expone chat, un servidor compatible con la API de OpenAI y traduccion en tiempo real con ASR offline y TTS opcional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base Qwen3.5-0.8B); pesos comprimidos en formato qvb8 con bandas virtuales certificadas |
| Parametros totales | 0.8B (modelo base Qwen3.5-0.8B) |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | qvb8 con tau = 1e-3 (compresion certificada L-infinito acotada; escapes exactos para pesos con error > tau) |
| Idiomas soportados | en, zh, ja, ko |
| Licencia | Apache-2.0 |
| Formato de pesos | `.qvbm` (formato propietario del motor qvb8; no compatible con GGUF ni safetensors) |

## Arquitectura y entrenamiento

El modelo base es Qwen3.5-0.8B, un transformer de 0.8B de parametros del equipo Qwen. Sobre el se aplica una compresion certificada qvb8: cada fila de pesos se representa mediante `min_s = row_min + tau`, `tau_s = 2 * tau` e `id = floor((w - row_min) / tau_s)`, de modo que todo peso no escapado cumple |error| <= tau. Los pesos cuya reconstruccion excederia tau se almacenan como escapes exactos. El kernel opera directamente sobre la representacion comprimida (decodificacion de identificadores al vuelo, producto punto factorizado, operaciones shift-add friendly) en lugar de reconstruir fp16 denso.

El paquete de 0.8B incorpora un drafter DeepONet para decodificacion especulativa, que acelera la generacion en texto repetitivo. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si el modelo base empleo RLHF o DPO. La innovacion tecnica destacable es el propio paradigma de compresion certificada, documentado en dos articulos del autor en Zenodo.

## Capacidades

- Generacion de texto en ingles, chino, japones y coreano.
- Traduccion en tiempo real con ASR offline y TTS opcional (funcion de escucha-traduccion en la app Android).
- Decodificacion especulativa mediante drafter DeepONet y n-gram, con aceleracion en texto repetitivo.
- Servidor local compatible con la API de OpenAI en `http://PHONE-IP:8080/v1`, lo que permite usar el telefono como backend de inferencia para otros dispositivos.
- Ejecucion completamente offline en CPU de telefono.
- Soporte de tool calling, function calling, agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades de vision o audio nativas: no disponible (el ASR y TTS son componentes de la app, no del modelo de lenguaje).

## Casos de uso

- Traduccion en tiempo real en el telefono: el paquete 0.8B es el recomendado por el autor para escucha-traduccion y subtitulos de conferencias, gracias a su tamano de 826 MB y a la decodificacion especulativa que alcanza unos 22 tok/s en texto repetitivo.
- Subtitulado de clases y reuniones offline: con ASR offline y traduccion integrada en la app, el modelo procesa audio en directo sin conexion a internet, adecuado para entornos sin red o con requisitos de privacidad.
- Asistente de chat local en Android: la app ofrece chat multi-turno completamente offline, util para usuarios que no quieren enviar datos a servicios en la nube.
- Backend de inferencia en red local: el servidor OpenAI-compatible permite que otros dispositivos y gadgets consuman el telefono como endpoint de inferencia, por ejemplo para prototipos de agentes o automatizaciones en una red domestica.
- Pruebas de compresion certificada: investigadores pueden evaluar el paradigma qvb8 y su garantia |error| <= tau en un modelo de 0.8B, comparando calidad frente al base Qwen3.5-0.8B en fp16.
- Despliegue en dispositivos de gama media: el paquete esta optimizado para telefonos con CPU de gama media como el Snapdragon 4 Gen 1, lo que facilita distribucion en hardware de bajo coste.
- Evaluacion de decodificacion especulativa: el drafter DeepONet incluido permite medir el impacto de la decodificacion especulativa en latencia y throughput en CPU movil.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Los unicos datos de rendimiento son mediciones de inferencia en un Redmi Note 12 5G (Snapdragon 4 Gen 1, Adreno 619) con el paquete 0.8B en CPU pura:

| Metrica | Valor medido |
|---|---|
| Lectura de memoria (1 hilo) | ~12.6 GB/s (decode limitado por ancho de banda) |
| Decode (2 hilos, nucleos rapidos) | 14.5 tok/s |
| Decode (8 hilos) | 11.8 tok/s |
| Decodificacion especulativa (n-gram + DeepONet) | hasta ~22 tok/s en texto repetitivo |
| Prompt (CPU) | ~47.7 tok/s |
| Prompt (Vulkan) | mas lento en esta GPU; copia el archivo del modelo a RAM |

## Requisitos de hardware

- VRAM/RAM: el paquete 0.8B ocupa 826 MB en disco; el paquete hermano de 2B requiere aproximadamente 2.3 GB de conjunto de trabajo. Para el 0.8B no se especifica el conjunto de trabajo exacto, pero se ejecuta en RAM de telefono.
- GPU recomendadas: no aplica para el caso de uso principal; el autor recomienda CPU-only en telefonos de gama media. En el dispositivo medido, Vulkan resulta mas lento y copia el modelo a RAM.
- Cabe en GPU consumer: no disponible (el formato `.qvbm` solo lo carga el motor qvb8; no hay soporte para CUDA, ROCm ni Vulkan optimizado documentado).
- Opciones de despliegue: exclusivamente el motor qvb8 y la app Android `com.addiesam.qvb8engine`; no es compatible con vLLM, llama.cpp, Ollama, TGI ni transformers.
- Latencia y throughput estimados: 14.5 tok/s de decode a 2 hilos y ~47.7 tok/s de prompt en Snapdragon 4 Gen 1; hasta ~22 tok/s con decodificacion especulativa en texto repetitivo.
- Configuracion recomendada en telefono de gama media: threads = auto (nucleos rapidos), GPU = off, spec = auto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-0.8B_qvb8_1e-3_mobile | 0.8B | no disponible | `.qvbm` (solo motor qvb8) | Apache-2.0 | Hugging Face (repo de 0.9 GB) |
| Qwen3.5-0.8B (base, fp16) | 0.8B | no disponible | safetensors (estandar) | Apache-2.0 | Hugging Face (equipo Qwen) |
| Qwen3.5-2B_qvb8_2e-3_mobile | 2B | no disponible | `.qvbm` (solo motor qvb8) | Apache-2.0 | Mismo repo, 1.97 GB, con cabeza MTP |

La comparativa con alternativas fuera del ecosistema qvb8 (por ejemplo, modelos de 0.8B en GGUF para llama.cpp) no esta disponible en la informacion proporcionada; la diferencia clave es que este paquete solo se ejecuta en el motor qvb8, mientras que el base Qwen3.5-0.8B en safetensors es portable a transformers y otras herramientas.

## Limitaciones y advertencias

- Compatibilidad restringida: el paquete `.qvbm` no carga en transformers, llama.cpp/GGUF ni SGLang; requiere el motor qvb8 y, en la practica, la app Android del autor.
- Sin datos de calidad: no hay benchmarks publicados que permitan evaluar la perdida de calidad frente al modelo base en fp16 con tau = 1e-3.
- Riesgo de alucinacion: no evaluado en la informacion disponible; es un modelo de 0.8B, por lo que cabe esperar limitaciones propias de su escala.
- Idiomas: solo en, zh, ja y ko; no hay soporte declarado de castellano.
- Contexto: la longitud de contexto no esta disponible, lo que impide planificar casos de uso con ventanas largas.
- Licencia: Apache-2.0, permisiva para uso comercial, pero el formato propietario y la dependencia del motor qvb8 condicionan el despliegue real.
- Adopcion: el repositorio registra 0 descargas y 0 likes en el momento de la consulta; el ecosistema y la documentacion del motor son limitados.
- Rendimiento en GPU: en el dispositivo medido, Vulkan es mas lento que CPU y copia el archivo del modelo a RAM; no hay datos de rendimiento en GPU de escritorio.
- Reproducibilidad: las mediciones provienen de un unico telefono (Snapdragon 4 Gen 1) y no se han replicado en otros dispositivos.

## Enlaces

- Hugging Face: https://huggingface.co/addiesam/Qwen3.5-0.8B_qvb8_1e-3_mobile
- Motor qvb8 (GitHub): https://github.com/addiesam/qvb8
- Articulo I (Zenodo): doi:10.5281/zenodo.23815007 — Sam, Chi Ngai. *Certified L-infinito-Bounded Compression for AI Models* I
- Articulo II (Zenodo): doi:10.5281/zenodo.23816044 — Sam, Chi Ngai. *Certified L-infinito-Bounded Compression for AI Models* II
