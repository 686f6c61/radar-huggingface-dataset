# AmanoShizukikun/NSLM-2-300M-1224-ONNX

## Resumen

NSLM-2-300M-1224-ONNX es la exportacion a formato ONNX del modelo de lenguaje NSLM-2-300M-1224, un transformer causal de 300 millones de parametros desarrollado por AmanoShizukikun. El objetivo de esta variante es doble: ejecutar la inferencia en CPU de escritorio sin dependencias de PyTorch y permitir su despliegue directamente en navegador mediante onnxruntime-web, con soporte de WebGPU cuando esta disponible y respaldo en WebAssembly.

El paquete ofrece tres niveles de precision (int8 en la raiz, fp32 en `fp32/` y fp16 en `web-fp16/`) junto con grafos separados de prefill (`model.onnx`) y de decodificacion token a token (`decode.onnx`), lo que permite optimizar el compromiso entre huella en disco, memoria y velocidad. La arquitectura y los datos de entrenamiento son los de NSLM-2-300M-1224, que la model card remite al repositorio original.

La relevancia actual de esta ficha esta en que muestra un caso completo de distribucion de un SLM de 300M con un runtime ligero propio, cuantizacion verificada token a token frente a fp32 (93,8 % de coincidencia en int8) y cache KV dinamica configurable de 4.096 a 65.536 tokens. La licencia Apache-2.0 facilita su integracion en aplicaciones derivadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer autoregresivo causal (detalles de la arquitectura en el modelo base; no disponibles en esta ficha) |
| Parametros totales | 300M (segun nombre y modelo base NSLM-2-300M-1224) |
| Parametros activos | No aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | Cache KV dinamica: 4.096 por defecto, hasta 65.536. En el grafo WebAssembly del navegador, las capas locales conservan solo los ultimos 512 tokens de KV |
| Tipos de cuantizacion | int8 (cuantizacion por canal de pesos, 7 bits), float32, float16 |
| Idiomas soportados | Chino (zh), ingles (en), japones (ja); tag adicional `traditional-chinese` (chino tradicional) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX: `model.onnx` (prefill) y `decode.onnx` (decodificacion); en `web-fp16/` tambien `model.gpu.onnx` y `decode.gpu.onnx` para WebGPU, con `model.onnx.data` compartido |

Tamano de los artefactos por directorio:

| Ubicacion | Precision | Tamano | Coincidencia de siguiente token frente a fp32 |
|---|---|---|---|
| Raiz | int8 (7 bits, por canal) | 443 MB + grafo decode de 457 MB | 93,8 % |
| `fp32/` | float32 | 1.356 MB + grafo decode de 17 MB | 100 % (identico a PyTorch) |
| `web-fp16/` | float16 | 619 MB (pesos compartidos por los cuatro grafos) | CPU 100 %, WebGPU 98,1 % |

El repositorio completo ocupa 2,9 GB. Los archivos auxiliares `ns_export.json` (descripcion de entradas, salidas y tensores de estado), `ns_web.json` (formato `ns-onnx-web/3` para onnxruntime-web) y `capabilities.json` (tabla de herramientas aprendida por el modelo) acompanen a los grafos.

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna del modelo base, por lo que no se puede confirmar si se trata de un transformer denso convencional, de atencion con mejoras locales/globales o de una variante hibrida. Si es visible en el diseno de los grafos ONNX que el modelo distingue capas locales (las que en el runtime WebAssembly limitan el KV a los ultimos 512 tokens) de otras capas con memoria mas larga, un patron compatible con atencion mixta local-global, aunque el autor no lo explicita.

Tampoco se publican en esta ficha el numero de tokens de entrenamiento, la composicion del dataset ni si hubo etapas de RLHF, DPO o SFT; toda esa informacion se remite al repositorio del modelo original NSLM-2-300M-1224. Lo que si esta documentado son las mediciones de fidelidad de la exportacion: la coincidencia se midio posicion a posicion frente a fp32 sobre 384 tokens procedentes de 12 conversaciones para int8 y sobre 161 posiciones de 6 conversaciones para `web-fp16/`. Se separan los grafos de prefill y decode: `model.onnx` procesa el prompt y `decode.onnx` genera token a token, con una cache KV compartida y de longitud dinamica.

## Capacidades

- Generacion de texto y conversation multi-turno: el modelo esta etiquetado como `conversational` y `text-generation`, y su grafo de decodificacion admite estados KV persistentes de hasta 65.536 tokens.
- Multilinguee limitado: chino (con enfasis en chino tradicional), ingles y japones.
- Soporte de herramientas: el repositorio incluye `capabilities.json`, que documenta la tabla de herramientas que el modelo ha aprendido, lo cual indica que existe algun uso de tool calling, aunque la ficha no especifica el esquema ni los resultados.
- Ejecucion en navegador: `web-fp16/` esta preparado para onnxruntime-web con backend WebGPU y respaldo WebAssembly; la aplicacion de demostracion alterna automaticamente entre GPU y CPU.
- Ejecucion en Android y Windows mediante la NS-LM App, que descarga los archivos int8 y verifica el hash de integridad.
- Ejecucion en servidor mediante `scripts/deploy/nslm_server.py` y carga en Python con `nslm.runtime.engine.load_engine(<carpeta>, backend="onnx")`.
- Modo de vision, audio, razonamiento extendido o etiquetas think: no disponibles segun la informacion proporcionada.

## Casos de uso

- Chat de demostracion sin instalacion en pagina web: cargando `web-fp16/` con onnxruntime-web, el modelo responde en el navegador usando WebGPU si el dispositivo la expone y cayendo a WebAssembly en caso contrario. Es adecuado porque el paquete de 619 MB comparte pesos entre los cuatro grafos y no requiere backend server-side.
- Asistente conversacional embebido en aplicacion de escritorio (Windows) o movil (Android): la NS-LM App consume los archivos int8 de la raiz (443 MB mas grafo decode de 457 MB) y verifica el hash de los mismos, lo que evita servidor y reduce el consumo de red.
- Inferencia en servidor de CPU sin GPU: usando `fp32/` con el runtime ONNX, el modelo mantiene coincidencia exacta con la salida de PyTorch (100 %) y permite desplegar instancias puramente CPU con la cache KV por defecto de 4.096 tokens.
- Generacion de texto en chino tradicional para aplicaciones locales de edicion o completado: el tag `traditional-chinese` indica un entrenamiento orientado a ese registro, util en herramientas de escritura donde no se quiere enviar texto a la nube.
- Procesamiento de dialogos largos en servidor: ajustando la cache KV hasta 65.536 tokens, se pueden mantener conversaciones o documentos extensos siempre que la memoria disponible lo permita; es la opcion adecuada para transcripciones, actas o historiales.
- Prototipado de aplicaciones de agentes con llamadas a herramientas: `capabilities.json` documenta el catalogo de herramientas aprendido y el grafo de decodificacion soporta generacion token a token con estado, lo que facilita iterar sobre esquemas de function calling ligeros.
- Despliegue en entornos con restricciones de red (intranet, kioscos): al ser Apache-2.0 y funcionar con onnxruntime sin dependencias de PyTorch, se puede integrar en contenedores o aplicaciones de escritorio con dependencias minimas.
- Evaluacion de tecnicas de cuantizacion: la comparativa int8/fp32/fp16 con porcentajes de coincidencia por posicion sirve como referencia reproducible para medir el impacto de la cuantizacion en modelos pequenos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Lo unico presente son las metricas de fidelidad de la exportacion frente a fp32, resumidas en la siguiente tabla:

| Variante | Precision | Tamano | Coincidencia siguiente token vs fp32 | Muestra de evaluacion |
|---|---|---|---|---|
| Raiz | int8 (7 bits, por canal) | 443 MB + 457 MB decode | 93,8 % | 384 posiciones, 12 conversaciones |
| `fp32/` | float32 | 1.356 MB + 17 MB decode | 100 % | Referencia (identico a PyTorch) |
| `web-fp16/` | float16 | 619 MB (compartido) | CPU 100 %, WebGPU 98,1 % | 161 posiciones, 6 conversaciones vs PyTorch fp32 |

## Requisitos de hardware

- VRAM/RAM para inferencia: el modelo cabe en memoria de CPU. Con int8, los tensores de pesos ocupan 443 MB y el grafo decode anade 457 MB en disco; con fp32, 1.356 MB de pesos y 17 MB de grafo decode; con fp16 en navegador, 619 MB compartidos. A esto hay que sumar la memoria de la cache KV, proporcional a contexto y numero de capas, que puede crecer hasta los 65.536 tokens si se configura el maximo.
- GPU recomendadas: no se especifican en la model card. El backend WebGPU de `web-fp16/` es generico (cualquier navegador con WebGPU, por ejemplo Chrome o Edge actuales), y el uso en CPU no requiere GPU.
- Cabe en GPU de consumo y en dispositivos sin GPU: si, por diseno; el caso principal es CPU de escritorio y movil. No se publican requisitos especificos para RTX 4090, A100 o H100.
- Opciones de despliegue: onnxruntime (Python, via `nslm.runtime.engine.load_engine` con `backend="onnx"`), onnxruntime-web (navegador, WebGPU o WebAssembly), la NS-LM App para Android y Windows, y un servidor de inferencia propio en `scripts/deploy/nslm_server.py`. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI en esta ficha.
- Latencia y throughput: no disponibles. El autor solo indica que el grafo `decode.onnx` es opcional y acelera la generacion a costa de mas disco y memoria.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la informacion proporcionada. Como orientacion de categoria, se compara aqui con otros SLM de tamano proximo, indicando explicitamente los campos de los que no ha habido informacion en la busqueda:

| Modelo | Parametros | Contexto | Formato nativo | Licencia | Notas |
|---|---|---|---|---|---|
| NSLM-2-300M-1224-ONNX | 300M | 4.096 por defecto, hasta 65.536 | ONNX (int8/fp32/fp16) | Apache-2.0 | Ejecucion en CPU y navegador con runtime propio; datos de benchmarks no disponibles |
| Otros SLM de 300M-500M | no disponible en la informacion | no disponible | no disponible | no disponible | Sin datos verificados en esta busqueda |

## Limitaciones y advertencias

- Riesgo de alucinacion: al ser un modelo de 300M de parametros, la generacion de hechos puede ser poco fiable; no se han publicado evaluaciones de factualidad.
- Idiomas: solo zh (chino tradicional y simplificado), en y ja; el espanol no figura entre los idiomas declarados, por lo que su calidad en castellano no esta garantizada.
- Etiqueta `not-for-all-audiences`: la model card incluye esta marca, que advierte de contenido potencialmente inapropiado; conviene filtrar o moderar las salidas en produccion.
- Restricciones de licencia: Apache-2.0 permite uso comercial con atribucion y avisos de cambios; no hay clausulas adicionales documentadas, pero el modelo base debe respetarse igualmente.
- Diferencia de fidelidad de la cuantizacion: int8 pierde un 6,2 % de coincidencia de siguiente token frente a fp32 en la muestra evaluada; para tareas sensibles a la exactitud se recomienda `fp32/`.
- Limitacion de contexto en navegador: en el grafo WebAssembly, las capas locales conservan solo los ultimos 512 tokens de KV, de modo que en sesiones largas la memoria efectiva en esas capas es menor de lo que sugiere el limite global.
- Rendimiento no documentado: no hay mediciones de latencia ni throughput, ni en CPU ni en WebGPU; la idoneidad para produccion de baja latencia no se puede afirmar con los datos disponibles.
- Tamano del repositorio: 2,9 GB en total; descargar la variante adecuada (por ejemplo, solo `web-fp16/` o solo la raiz int8) evita consumir espacio innecesario.
- El modelo deriva de NSLM-2-300M-1224 y comparte sus limitaciones, que no se reproducen aqui; deben consultarse en el repositorio original.

## Enlaces

- Hugging Face: https://huggingface.co/AmanoShizukikun/NSLM-2-300M-1224-ONNX
- Modelo base: https://huggingface.co/AmanoShizukikun/NSLM-2-300M-1224
- Demo en navegador: https://amanoshizukikun.github.io/apps/sakura-chat/
- Repositorio GitHub: https://github.com/AmanoShizukikun/NSLM-2
