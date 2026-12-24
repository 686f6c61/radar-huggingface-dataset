# joanfabregat/parakeet-quill

## Resumen

Parakeet Quill es un ajuste fino parcial de Parakeet Ultra (de Moondream), un modelo de reconocimiento automático del habla (ASR) orientado a dictado. Lo desarrolla joanfabregat como parte de SpillQuill, una aplicación de dictado, y su objetivo es aplicar estilos de escritura al texto transcrito. El primer estilo disponible, denominado "Casual", transforma las transcripciones para que se parezcan a mensajes escritos informalmente: elimina el punto final en frases cortas, conserva los signos de interrogación y suprime algunas comas.

El repositorio no contiene un modelo completo: solo incluye las partes que generan el texto (el decoder y el joint, junto con el `encoder_projector`), con un total de 36 MB, mientras que el encoder que procesa el audio permanece sin cambios y debe obtenerse de Parakeet Ultra. El modelo base es `nvidia/parakeet-tdt-0.6b-v3`, un modelo TDT de 0,6 mil millones de parámetros, y el ajuste se realizó sobre grabaciones en inglés y francés del conjunto YODAS-Granary. La relevancia actual reside en que demuestra un enfoque de personalización de la puntuación y el estilo de transcripción sin reentrenar el encoder, con una conversión a Core ML pensada para inferencia local en macOS.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TDT (token-and-duration transducer) heredada de Parakeet Ultra / parakeet-tdt-0.6b-v3 |
| Parametros totales | No disponible (el ajuste fino del repositorio ocupa 36 MB; el modelo base se denomina parakeet-tdt-0.6b-v3) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible (las grabaciones largas se probaron en fragmentos de hasta 30 segundos) |
| Tipos de cuantizacion | Core ML en numeros de 16 bits; safetensors sin cuantizar |
| Idiomas soportados | Ingles y frances (entrenado y probado); el modelo base Parakeet Ultra soporta 25 idiomas europeos, pero el comportamiento del estilo en los demas es desconocido |
| Licencia | CC BY 4.0 |
| Formato de pesos | Core ML (`Decoder.mlmodelc`, `JointDecisionv3.mlmodelc`) y safetensors (`weights/casual.safetensors`) |

## Arquitectura y entrenamiento

Parakeet Quill parte de la arquitectura TDT de Parakeet Ultra, que a su vez deriva de `nvidia/parakeet-tdt-0.6b-v3`. El ajuste fino afecta solo a las partes encargadas de emitir el texto: el `encoder_projector` (la capa posterior al encoder), el decoder y el joint. El encoder, que realiza el reconocimiento acústico, no se modifica, por lo que el repositorio debe combinarse con el encoder de Parakeet Ultra (ya sea la versión Core ML `joanfabregat/parakeet-ultra-coreml` o los pesos originales `moondream/parakeet-ultra`).

Los datos de entrenamiento provienen del conjunto YODAS-Granary en inglés y francés. Se seleccionaron grabaciones en las que Parakeet Ultra coincide con el texto publicado y se reescribieron las transcripciones en el estilo casual mediante reglas simples, usadas unicamente para preparar los datos. Las grabaciones de prueba se emplearon para elegir entre varias versiones entrenadas, lo que puede producir resultados ligeramente inferiores en audio distinto. La conversion a Core ML se realizó con ayuda de möbius (`github.com/FluidInference/mobius`).

## Capacidades

- Reconocimiento automatico del habla en ingles y frances sobre la base de Parakeet Ultra.
- Aplicacion de estilo de escritura "Casual" integrada en el decoder: elimina el punto final de frases cortas, conserva los signos de interrogacion, suprime algunas comas (por ejemplo, tras "yeah") y mantiene la puntuacion en textos largos.
- La transformacion se realiza dentro del propio modelo, sin postprocesado del texto.
- Dictado de mensajes cortos con formato informal.
- Transcripcion de grabaciones largas procesadas por fragmentos de hasta 30 segundos.
- Conversion a Core ML para inferencia local en plataformas Apple.
- Sin capacidad de tool calling, function calling, agentes ni vision (modelo exclusivamente ASR).

## Casos de uso

- Dictado de mensajes informales en aplicaciones de mensajeria: el estilo Casual elimina el punto final de frases cortas y conserva los signos de interrogacion, lo que reduce la edicion manual en mensajes de una linea.
- Aplicaciones de dictado nativas en macOS: gracias a la conversion a Core ML con pesos de 16 bits, el modelo puede ejecutarse en local dentro de apps como SpillQuill sin depender de servicios en la nube.
- Notas rapidas y recordatorios: en grabaciones cortas de hasta 20 palabras, el texto resultante se ajusta al formato de escritura informal que se usa en notas y recordatorios.
- Entrada de texto por voz en entornos con poca privacidad o sin conexion: el despliegue local en Core ML permite transcribir sin enviar audio a servidores externos.
- Investigacion sobre personalizacion de la puntuacion en modelos ASR: el enfoque de reentrenar solo decoder, joint y encoder_projector, manteniendo el encoder intacto, sirve como referencia para otros estilos de escritura.
- Integracion en el pipeline de SpillQuill: el modelo se sustituye por los archivos `Decoder.mlmodelc` y `JointDecisionv3.mlmodelc` en la version Core ML de Parakeet Ultra para obtener el estilo Casual.

## Benchmarks y rendimiento

Las medidas que proporciona el autor se realizaron con el motor de SpillQuill en un Mac con chip M6. "Standard" corresponde a Parakeet Ultra sin estilo.

Voces sinteticas, ingles y frances:

| Metrica | Standard | Casual |
|---|---:|---:|
| Frases cortas que terminan en punto | 52 de 56 | 0 de 56 |
| Preguntas cortas que conservan el signo de interrogacion | 16 de 16 | 15 de 16 |
| Grabaciones largas que terminan en punto | 88 de 88 | 87 de 88 |
| Grabaciones largas de 45 palabras o mas sin signo de puntuacion | 2 de 88 | 1 de 88 |
| Errores de palabra, 100 grabaciones (algunas con ruido) | 4,1 % | 3,9 % |
| Errores de palabra, 88 grabaciones largas en ingles | 2,7 % | 2,6 % |
| Errores de palabra, 88 grabaciones largas en frances | 4,6 % | 4,6 % |
| Errores de palabra, mensajes muy cortos en frances | 14,6 % | 15,9 % |

Habla real, 1.200 grabaciones de YODAS-Granary excluidas del entrenamiento, en dos conjuntos de 600:

| Metrica | Standard | Casual |
|---|---:|---:|
| Frases sueltas de hasta 20 palabras que terminan en punto | 451 de 452 | 39 de 452 |
| Errores de palabra, primer conjunto, ingles / frances | 0,4 % / 1,2 % | 0,7 % / 1,7 % |
| Errores de palabra, segundo conjunto, ingles / frances | 0,6 % / 0,6 % | 1,3 % / 1,1 % |

Los errores de palabra en habla real se contabilizan respecto al texto que produce Parakeet Ultra, no respecto a una transcripcion revisada por personas, por lo que solo indican cuanto cambia la salida. El autor fija un limite de 0,5 puntos sobre Standard y reconoce que el ingles del segundo conjunto (0,7) supera ese limite, aunque acepto el resultado por tratarse de omisiones de muletillas o variantes de escritura de nombres.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; los pesos ajustados ocupan 36 MB y el resto del modelo debe proceder de Parakeet Ultra.
- GPU recomendadas: no disponible (el modelo esta orientado a inferencia en Apple Silicon; las pruebas se hicieron en un Mac con chip M6).
- Cabe en GPU de consumo: no disponible como dato concreto; el tamaño de 36 MB de los archivos ajustados sugiere que es ligero, pero falta el encoder.
- Opciones de despliegue: Core ML (formato principal, orientado al motor de SpillQuill) y pesos safetensors para el stack de Parakeet Ultra. vLLM, llama.cpp, Ollama y TGI no son formatos aplicables segun la informacion disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|
| Parakeet Quill | Ajuste de decoder, joint y encoder_projector con estilo Casual; requiere el encoder de Parakeet Ultra | CC BY 4.0 | Hugging Face (`joanfabregat/parakeet-quill`) |
| Parakeet Ultra | Modelo ASR completo de Moondream en el que se basa, con salida estandar sin estilo | CC BY 4.0 | Hugging Face (`moondream/parakeet-ultra`) |
| parakeet-tdt-0.6b-v3 | Modelo base TDT de NVIDIA, 0,6 B de parametros, 25 idiomas europeos | CC BY 4.0 | Hugging Face (`nvidia/parakeet-tdt-0.6b-v3`) |

Los tres comparten la misma arquitectura TDT y licencia CC BY 4.0. Parakeet Quill se diferencia unicamente en la adopcion del estilo Casual sobre el decoder, y no es un modelo utilizable por si solo, a diferencia de Parakeet Ultra y de parakeet-tdt-0.6b-v3. No se dispone de datos de otros modelos comparables con los que contrastar resultados.

## Limitaciones y advertencias

- El repositorio no contiene un modelo completo: faltan el encoder y el resto de componentes de Parakeet Ultra, que deben obtenerse de `joanfabregat/parakeet-ultra-coreml` o `moondream/parakeet-ultra`.
- Los archivos Core ML estan preparados para el motor de SpillQuill; otros programas que ejecutan Parakeet en Core ML podrian no aceptarlos.
- Aproximadamente el 9 % de los mensajes cortos en habla real aun conservan el punto final.
- Algunas preguntas cortas pierden el signo de interrogacion; las exclamaciones cortas no reciben signo de exclamacion con Casual ni con Parakeet Ultra (0 de 8 en las pruebas).
- Solo se entreno y probo en ingles y frances; el comportamiento en los 25 idiomas europeos de Parakeet Ultra es desconocido.
- El estilo modifica la puntuacion, no la calidad del reconocimiento: los nombres propios y las palabras poco frecuentes presentan la misma dificultad que antes.
- Las grabaciones largas se probaron en fragmentos de hasta 30 segundos, segun el corte de SpillQuill.
- Los conjuntos de prueba se usaron para seleccionar versiones del modelo, por lo que los resultados en audio distinto seran ligeramente inferiores.
- Los errores de palabra medidos en habla real son relativos a la salida de Parakeet Ultra y no a transcripciones revisadas por personas; el ingles del segundo conjunto supera el limite de 0,5 puntos fijado por el autor.
- La licencia CC BY 4.0 permite uso comercial siempre que se reconozca la autoria. Parakeet Quill es un proyecto independiente no respaldado por NVIDIA ni por Moondream.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/joanfabregat/parakeet-quill
- Modelo base (Moondream): https://huggingface.co/moondream/parakeet-ultra
- Version Core ML de Parakeet Ultra: https://huggingface.co/joanfabregat/parakeet-ultra-coreml
- Modelo origen de NVIDIA: https://huggingface.co/nvidia/parakeet-tdt-0.6b-v3
- Aplicacion SpillQuill: https://github.com/joanfabregat/spillquill
- Conjunto de datos YODAS-Granary: https://huggingface.co/datasets/espnet/yodas-granary
- Herramienta de conversion mobius: https://github.com/FluidInference/mobius
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
- Licencia CC BY 3.0 (YODAS-Granary): https://creativecommons.org/licenses/by/3.0/
