# addiesam/Qwen3.5-2B_qvb8_1e-3_mobile

## Resumen

Qwen3.5-2B_qvb8_1e-3_mobile es un paquete de inferencia en dispositivo (on-device) del modelo base Qwen3.5-2B, comprimido mediante el paradigma qvb8 de compresión certificada (tau = 1e-3) y empaquetado en un unico fichero `.qvbm` de 1,50 GB (1.501.408.115 bytes) para el motor de inferencia qvb8 desarrollado por Addie Sam (Sam, Chi Ngai). El paquete esta pensado para ejecutarse en la CPU de un telefono Android de forma totalmente offline, incluyendo chat, un servidor de API compatible con OpenAI y traduccion en tiempo real con ASR y TTS opcionales.

La propuesta tecnica es una cuantizacion con cota de error garantizada: cada fila de pesos se codifica en una banda virtual de modo que todo peso no escapado cumple |error| <= tau, y los valores atipicos se almacenan como escapes exactos. El formato resultante (`qvb8p`) ocupa aproximadamente 6,16 bits por peso (un 38 % del tamano en bf16) y conserva 78.766 escapes exactos. Es relevante porque demuestra una via alternativa a GGUF/llama.cpp para llevar modelos de 2B a moviles de gama media sin GPU, con un contrato de error verificable.

La contrapartida es la portabilidad: el paquete solo carga en el motor qvb8 y no funciona en transformers, llama.cpp/GGUF ni SGLang. La licencia es Apache-2.0, heredada del modelo base Qwen3.5-2B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base Qwen3.5-2B; detalles de capas no disponibles) |
| Parametros totales | 2B (modelo base Qwen3.5-2B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | qvb8 certificada con tau = 1e-3; formato `qvb8p` con filas empaquetadas a 4-8 bits segun necesidad, ~6,16 bits por peso, escapes exactos y cabecera MTP incluida |
| Idiomas soportados | en, zh, ja, ko |
| Licencia | Apache-2.0 |
| Formato de pesos | `.qvbm` (un unico fichero mapeado en memoria, 1,50 GB); no compatible con safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen3.5-2B, un transformer de 2.000 millones de parametros del equipo Qwen, con cabecera MTP (multi-token prediction) incluida en el paquete. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplico RLHF o DPO en el modelo base.

La innovacion principal de este paquete no esta en el entrenamiento sino en la compresion. qvb8 es un paradigma de compresion certificada: cada fila de pesos se codifica en una banda virtual definida por `min_s = row_min + tau`, `tau_s = 2 * tau` e `id = floor((w - row_min) / tau_s)`, de modo que todo peso no escapado satisface |error| <= tau. Los pesos cuya reconstruccion excederia tau se guardan como escapes exactos (pares columna, delta) y las filas que requieren mas de 8 bits se conservan enteras. El proceso de conversion (`qv_band pack_model` seguido de `tools/convert.py --pack --bits packed`) calibra cada tensor del checkpoint bf16 fila a fila, certifica la restauracion en fp16 y bf16, y empaqueta cada fila al ancho que necesita (4-8 bits), descomprimiendola al vuelo a int8 para el kernel ARM `sdot`. No hay recuantizacion en el paso de empaquetado y cada fila se restaura de forma bit-identica respecto al diseno de un byte.

## Capacidades

- Generacion de texto y conversacion multi-turno en ingles, chino, japones y coreano.
- Traduccion en tiempo real (escucha-traduccion) dentro de la app Android, con ASR offline y TTS opcional.
- Razonamiento y conocimiento general heredados del modelo base Qwen3.5-2B (sin datos especificos de evaluacion en la informacion disponible).
- Servidor de API compatible con OpenAI en la red local (`http://PHONE-IP:8080/v1`, cualquier clave de API), lo que permite usar el telefono como backend de inferencia para otros dispositivos.
- Ejecucion completamente offline en CPU de telefono, sin dependencia de GPU.
- Cabecera MTP incluida en el fichero, lo que habilita decodificacion especulativa en el motor (modo `spec = auto` en la app).
- No se documentan capacidades de vision, audio nativo ni tool calling en la informacion disponible.

## Casos de uso

- Traduccion de clases y subtitulos en directo: la app ejecuta ASR, traduccion y TTS offline sobre la CPU del telefono. Con unos 6 tok/s en un Snapdragon 4 Gen 1 y piezas traducidas de 20-30 tokens, el modelo entrega una pieza cada 4-5 segundos, suficiente para conferencias y hablantes pausados.
- Traduccion de mayor calidad que el paquete de 0.8B: al ser el paquete "de calidad" de la familia qvb8, se recomienda cuando prima la fidelidad de la traduccion sobre la latencia, aceptando aproximadamente la mitad de velocidad que el 0.8B.
- Backend de inferencia en red local: el servidor compatible con OpenAI permite que portatiles, gadgets o un router `ai_engine` usen el telefono como replica de inferencia sin salir de la LAN.
- Asistente conversacional offline en movilidad: chat multi-turno sin conexion para entornos con conectividad intermitente o requisitos de privacidad, ya que ningun dato sale del dispositivo.
- Evaluacion de compresion certificada: investigadores que necesiten reproducir el contrato |error| <= tau pueden cargar el `.qvbm` en el motor qvb8 y comparar la salida frente al checkpoint bf16 original.
- Distribucion de modelos en entornos restringidos: un unico fichero de 1,50 GB con SHA-256 en `models.json` simplifica la verificacion de integridad y la descarga con reanudacion en despliegues gestionados.
- Prototipado de traduccion multilingue EN/ZH/JA/KO en dispositivos de campo (ventas, soporte tecnico, viajes) donde no se permite dependencia de la nube.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Los unicos datos de rendimiento son de velocidad:

| Plataforma | Prompt | Decode | Notas |
|---|---|---|---|
| Redmi Note 12 5G (Snapdragon 4 Gen 1), CPU pura | no disponible | ~6 tok/s | Dato reportado por el autor; no es una ejecucion completa de benchmark |
| Host GB10 (aarch64, 8 hilos, greedy) | ~190 tok/s | 45-58 tok/s | Referencia de host |

## Requisitos de hardware

- VRAM: no aplica en el caso objetivo; el diseno es CPU pura en Android. El fichero ocupa 1,50 GB en almacenamiento y se mapea en memoria.
- GPU recomendadas: no se requieren; la configuracion recomendada en telefono de gama media es GPU desactivada, hilos en automatico (nucleos rapidos) y `spec = auto`.
- Cabida en GPU de consumo: no disponible; el paquete no carga en motores que esperen pesos densos (transformers, llama.cpp/GGUF, SGLang).
- Despliegue: exclusivamente en el motor qvb8. En Android, mediante la app qvb8 (version 1.6.25 o posterior, obligatoria para leer el formato `qvb8p`) o colocando el `.qvbm` en `Android/data/com.addiesam.qvb8engine/files/models/`. En host, mediante el repositorio del motor en GitHub.
- Latencia y throughput: ~6 tok/s de decodificacion en Snapdragon 4 Gen 1 (CPU pura); 45-58 tok/s en GB10 con 8 hilos y decodificacion greedy. Una pieza traducida de 20-30 tokens supone 4-5 s en el telefono.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / motor | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen3.5-2B_qvb8_1e-3_mobile (este) | 2B | no disponible | `.qvbm` / qvb8 | Apache-2.0 | Paquete de calidad; ~6 tok/s en Snapdragon 4 Gen 1 |
| Qwen3.5-0.8B_qvb8_1e-3_mobile | 0.8B | no disponible | `.qvbm` / qvb8 | Apache-2.0 | Mas rapido; recomendado para traduccion en directo y subtitulos |
| Qwen3.5-2B_qvb8_2e-3_mobile | 2B | no disponible | `.qvbm` / qvb8 | Apache-2.0 | Mismo tamano y velocidad que 1e-3, pero con cota de error mas laxa (tau = 2e-3) |
| Qwen3.5-2B (modelo base) | 2B | no disponible | bf16 / transformers | Apache-2.0 | Referencia sin comprimir; no ejecutable en el motor qvb8 en este formato |

## Limitaciones y advertencias

- Dependencia total del motor qvb8: el paquete no se carga en transformers, llama.cpp/GGUF ni SGLang, lo que limita su integracion en stacks convencionales.
- Requiere la app qvb8 1.6.25 o posterior; versiones anteriores no pueden leer el formato `qvb8p`.
- La cota de error |error| <= tau = 1e-3 es una garantia por peso, no una garantia de calidad de salida; no se han publicado evaluaciones de calidad (perplejidad, MMLU, traduccion) en la informacion disponible.
- El dato de ~6 tok/s procede del autor y no de una ejecucion completa de benchmark; el rendimiento real dependera del telefono y de los ajustes de hilos.
- En conversacion rapida (programas de entrevistas, habla acelerada) el paquete de 0.8B mantiene mejor el ritmo que este de 2B.
- Idiomas soportados limitados a en, zh, ja y ko; no se declara soporte de espanol.
- Riesgo de alucinacion y sesgos propios del modelo base Qwen3.5-2B, no evaluados en esta ficha por falta de datos.
- La licencia Apache-2.0 permite uso comercial, pero el modelo base y el motor tienen autores y condiciones propias que conviene revisar antes de un despliegue en produccion.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta; se trata de un paquete reciente y poco validado por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/addiesam/Qwen3.5-2B_qvb8_1e-3_mobile
- Paquete hermano 0.8B: https://huggingface.co/addiesam/Qwen3.5-0.8B_qvb8_1e-3_mobile
- Paquete hermano 2B con tau = 2e-3: https://huggingface.co/addiesam/Qwen3.5-2B_qvb8_2e-3_mobile
- Motor qvb8: https://github.com/addiesam/qvb8
- Cita: Sam, Chi Ngai. *Certified L∞-Bounded Compression for AI Models* I & II. Zenodo. doi:10.5281/zenodo.23815007 y doi:10.5281/zenodo.23816044
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
