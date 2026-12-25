# litert-community/CCORE-Web-Coder-4B

## Resumen
CCORE-Web-Coder-4B es un modelo de generacion de texto especializado en codigo web, desarrollado por CCORE como un fine-tune de Qwen/Qwen3.5-4B-Base. Su proposito concreto es transformar una breve descripcion en un unico fichero HTML con React: sitios web, presentaciones de diapositivas o infografias web. El modelo tiene 4.000 millones de parametros y una arquitectura hibrida de 24 capas Gated DeltaNet y 8 capas de atencion completa, lo que combina mecanismos de estado con atencion clasica.

Esta ficha corresponde a la conversion a LiteRT-LM publicada por la comunidad litert-community, pensada para ejecucion en dispositivo (edge) en Android y en CPU de ordenador. Los pesos se distribuyen en formato `.litertlm` cuantizados a int8, con dos variantes que difieren en la longitud de la cache KV: 16.384 tokens para moviles Android y 32.768 tokens para CPU de escritorio. Es relevante ahora porque permite ejecutar un generador de front-end React completamente local en telefonos de gama alta y portatiles, sin depender de APIs en la nube.

La model card indica que las respuestas completas, incluyendo razonamiento, suelen consumir alrededor de 20.000 tokens de salida, un dato clave para planificar la ventana de contexto y los costes de computo en inferencia local.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido con 24 capas Gated DeltaNet y 8 capas de atencion completa (decoder de texto) |
| Parametros totales | 4.000 millones (segun el nombre del modelo; no se detalla desglose en la model card) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 16.384 tokens (variante movil) / 32.768 tokens (variante escritorio) |
| Tipos de cuantizacion | int8 (pesos y cache KV) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.litertlm` (LiteRT-LM 0.20.0); modelo base en safetensors en ccore/CCORE-Web-Coder-4B |

## Arquitectura y entrenamiento
El modelo es un fine-tune de Qwen/Qwen3.5-4B-Base orientado a la generacion de apliaciones web de un solo fichero HTML con React. La arquitectura es hibrida: 24 capas Gated DeltaNet, un mecanismo de estado lineal recurrente, combinadas con 8 capas de atencion completa. Este diseno reduce el coste de atencion en secuencias largas, algo especialmente util dado que las respuestas completas pueden alcanzar unos 20.000 tokens de salida.

Los ficheros publicados en este repositorio contienen unicamente el decoder de texto del modelo base: entrada de texto, salida de texto, sin capacidad de vision ni audio. Los detalles del dataset de entrenamiento, el numero de tokens, la composicion de los datos y si hubo etapas de RLHF o DPO no estan disponibles en la informacion proporcionada.

La conversion a LiteRT-LM se realizo con litert-torch en el commit 7b614004 para la version 0.20.0 del runtime. Esta version es la primera estable que incluye LiteRT #11565, necesario para que la GPU gestione el layout channels-last del estado de convolucion de estos ficheros. El modelo declara soporte de modo de pensamiento (etiquetas think) con control mediante interruptor. La model card indica que, con `enable_thinking` desactivado, el template del conversor genera los mismos tokens de prompt que el template del modelo original sin pensamiento, terminando el bloque vacio con etiquetas think.

## Capacidades
- Generacion de texto especializada en codigo: produce un unico fichero HTML con React a partir de una descripcion textual.
- Creacion de sitios web, presentaciones de diapositivas e infografias web en un solo archivo.
- Modo de razonamiento con etiquetas think activable o desactivable mediante interruptor.
- Ejecucion en dispositivo (edge) en Android (CPU y GPU) y en CPU de macOS y escritorio.
- Decodificacion local con LiteRT-LM 0.20.0 e integracion con Python 3.10 o superior.
- No dispone de capacidades de vision ni audio segun la model card.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible.

## Casos de uso
- Generacion de landing pages en local desde un movil: en un telefono Android de gama alta con 12 GB de memoria, el usuario describe una pagina y el modelo produce el HTML con React sin salir del dispositivo, utiles para prototipado offline y demos.
- Prototipado rapido de interfaces web para desarrolladores: el modelo convierte un brief de diseno en una pagina compilable, acelerando la iteracion inicial antes de integrar la interfaz en un proyecto mayor.
- Creacion de infografias web para presentaciones comerciales: con una descripcion del contenido, se obtiene un fichero HTML autocontenido que puede mostrarse en navegador sin dependencias externas.
- Generacion de presentaciones tipo slide deck en HTML: se pueden producir decks navegables a partir de un esquema y desplegarlos desde cualquier navegador.
- Asistentes de codigo front-end sin conexion: integrado en aplicaciones Android con LiteRT-LM, permite sugerir fragmentos HTML/React cuando no hay conectividad.
- Generacion asistida de plantillas en pipelines de documentacion: en equipos que necesitan maquetar documentacion o demos tecnicas, el modelo puede producir plantillas base con estructura React.
- Experimentacion educativa en ambito edge: permite estudiar las diferencias entre decodificacion codiciosa con y sin modo de pensamiento en un modelo compacto int8 ejecutado localmente.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

Los unicos datos de rendimiento publicados son de velocidad de decodificacion: en la GPU de un Galaxy S26 (Snapdragon SM8850), el fichero movil decodifico 256 tokens a 12,734-12,861 tokens por segundo tras un prompt de 1.024 tokens (fecha 2026-11-30). La model card senala que la velocidad esta en proceso de optimizacion.

## Requisitos de hardware
- VRAM y memoria: cada fichero `.litertlm` ocupa 4.354.719.744 bytes (aproximadamente 4,35 GB). Se recomienda un telefono Android con al menos 12 GB de memoria para la variante movil int8_kv16384.
- GPU recomendadas en movil: Galaxy S26 con Snapdragon SM8850 y Pixel 11 Pro con GPU PowerVR (SoC Tensor G6), ambos con backend GPU validados. El backend CPU tambien esta validado en esos dispositivos.
- Escritorio: la variante int8_kv32768 se ha validado en CPU de Mac con Apple silicon y macOS 27.0.
- GPU de escritorio (A100, H100, RTX 4090): no disponible en la informacion proporcionada.
- Opciones de despliegue: LiteRT-LM 0.20.0, ejecutable el fichero con `litert-lm run` y backend cpu o gpu. El modelo base ccore/CCORE-Web-Coder-4B esta disponible en Transformers en formato float32.
- Latencia y throughput: aproximadamente 12,8 tok/s en GPU del Galaxy S26; el resto de plataformas no tiene cifras publicadas.

## Comparativa con modelos similares
No disponible. La informacion proporcionada no incluye datos de modelos comparables en la misma categoria (generacion de codigo web de 4B ejecutable en edge).

## Limitaciones y advertencias
- El repositorio contiene unicamente el decoder de texto; no soporta vision ni audio.
- La ventana de contexto util depende del fichero: 16.384 tokens en moviles y 32.768 en escritorio. Dado que las respuestas completas pueden consumir unos 20.000 tokens, la variante movil puede quedarse corta si se incluye razonamiento en la salida.
- El runtime requiere LiteRT-LM 0.20.0 o superior. La GPU necesita esa revision por el soporte channels-last de LiteRT #11565.
- La model card apunta que la velocidad esta en proceso de ajuste; conviene prever cambios en las conversiones publicadas.
- Requiere Python 3.10 o superior para el paquete `litert-lm`; en macOS 27.0 el python3 del sistema es 3.9.6 y pip falla.
- No hay informacion sobre sesgos, riesgos de alucinacion ni comportamiento multilingue en la informacion proporcionada.
- Licencia Apache 2.0 en el modelo original y en la conversion; no se indican restricciones adicionales de uso comercial, aunque el modelo base pudiera tener condiciones propias que no figuran en la informacion disponible.
- Uso en produccion: los ficheros se han validado con decodificacion codiciosa (top_k=1, temperature=0) y una sola ejecucion por dispositivo; no hay datos de estabilidad en produccion con muestreo.

## Enlaces
- Hugging Face (conversion LiteRT-LM): https://huggingface.co/litert-community/CCORE-Web-Coder-4B
- Modelo base: https://huggingface.co/ccore/CCORE-Web-Coder-4B
- Fichero movil: https://huggingface.co/litert-community/CCORE-Web-Coder-4B/blob/main/CCORE-Web-Coder-4B_int8_kv16384.litertlm
- Fichero escritorio: https://huggingface.co/litert-community/CCORE-Web-Coder-4B/blob/main/CCORE-Web-Coder-4B_int8_kv32768.litertlm
- Repositorio LiteRT-LM: https://github.com/google-ai-edge/LiteRT-LM
- Repositorio litert-torch: https://github.com/google-ai-edge/litert-torch
- Pull request LiteRT #11565: https://github.com/google-ai-edge/LiteRT/pull/11565
- Modelo base de referencia: https://huggingface.co/Qwen/Qwen3.5-4B-Base
