# ghostwriter-app/cleanup-1-gguf

## Resumen

Spokenly Cleanup 1 es un modelo de lenguaje pequeno (596 millones de parametros) especializado en la limpieza de texto dictado. Lo desarrolla Spokenly, una aplicacion de dictado, y su funcion es transformar transcripciones orales en texto escrito correcto: elimina muletillas, anade puntuacion, corrige mayusculas y normaliza cifras y fechas. Este repositorio concreto (`ghostwriter-app/cleanup-1-gguf`) es la distribucion en formato GGUF del modelo original, pensada para ejecutarse con llama.cpp en Windows y Linux dentro de la aplicacion Spokenly.

El modelo parte de Qwen3-0.6B-Base y se ha afinado con LoRA (rango 32) en todas las capas, con los pesos fusionados en el modelo final. La relevancia practica esta en su perfil de despliegue: cabe en unos 650 MB de memoria, funciona en CPU sin GPU y procesa una o dos frases dictadas en aproximadamente 0,3 segundos. Es, por tanto, un modelo de post-procesado on-device, no un asistente conversacional general.

La ventana de contexto es de 4096 tokens compartidos entre prompt y respuesta, y la decodificacion recomendada es greedy (temperatura 0). El repositorio incluye un unico archivo con pesos de 8 bits (Q8_0) de 639 MB, con el tokenizador embebido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivado de Qwen3-0.6B-Base) |
| Parametros totales | 596.049.920 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 4096 tokens (prompt y respuesta juntos) |
| Tipos de cuantizacion | Q8_0 (8 bits); unico archivo publicado |
| Idiomas soportados | en, de, es, fr, zh, ru, ja |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); tokenizador embebido en el archivo |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only denso basado en Qwen3-0.6B-Base, con 0,6 mil millones de parametros. El ajuste se realizo mediante LoRA de rango 32 aplicado a todas las capas, con posterior fusion de los adaptadores en los pesos base. El resultado se distribuye en GGUF con pesos Q8_0 para inferencia en llama.cpp.

La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de alineacion como RLHF o DPO. La tarea esta acotada a la limpieza de texto dictado: el prompt se pasa como texto plano con el prefijo `text:` y el modelo devuelve la version limpia tras `out:`. La decodificacion es greedy y se espera que el modelo emita el token de fin de texto al terminar. No se documentan innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Limpieza de texto dictado: eliminacion de muletillas y repeticiones, insercion de puntuacion y correccion de mayusculas.
- Normalizacion de expresiones orales: convierte "friday at three pm" en "Friday at 3 pm".
- Generacion de texto breve condicionada a una tarea de transformacion (texto de entrada a texto limpio).
- Soporte multilingue para ingles, aleman, espanol, frances, chino, ruso y japones.
- Ejecucion on-device en CPU mediante llama.cpp.
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Limpieza de dictado en aplicaciones de escritorio: integrado en Spokenly para Windows y Linux, el modelo recibe la transcripcion bruta del reconocimiento de voz y devuelve texto con puntuacion y mayusculas correctas, con una latencia de unos 0,3 segundos por frase.
- Post-procesado en pipelines de transcripcion propios: cualquier desarrollador puede invocar el GGUF con llama.cpp y aplicar la misma transformacion a las salidas de un motor ASR antes de almacenarlas o mostrarlas.
- Notas de reunion en tiempo real: al procesar cada intervencion dictada con baja latencia, permite generar actas legibles sin depender de la nube.
- Aplicaciones de accesibilidad: usuarios que dictan en lugar de teclear obtienen texto con formato correcto en local, sin enviar audio ni transcripciones a servidores externos.
- Procesamiento por lotes de transcripciones: al ser un modelo pequeno y rapido en CPU, puede limpiar grandes volumenes de transcripciones archivadas en un servidor sin GPU.
- Entornos con requisitos de privacidad: al ejecutarse en el dispositivo con unos 650 MB de memoria, encaja en escenarios donde los datos no pueden salir del equipo, como entornos sanitarios o juridicos.
- Prototipado de asistentes de escritura por voz: sirve como componente de post-procesado en aplicaciones de toma de notas o correo dictado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

Los unicos datos de rendimiento facilitados por el autor son operativos: aproximadamente 120 tokens por segundo en CPU, medido en un Intel Core i5-12400F de 6 nucleos, y unos 0,3 segundos para limpiar un dictado de una o dos frases.

## Requisitos de hardware

- VRAM: no requiere GPU; el modelo esta pensado para CPU.
- Memoria RAM: unos 650 MB con el modelo cargado y hasta 1,1 GB para los textos mas largos.
- CPU: en Windows/Linux con procesador Intel o AMD se requiere soporte AVX2.
- GPU recomendadas: no aplica; no se documenta uso de GPU. Cualquier GPU compatible con llama.cpp podria ejecutarlo, pero no es el escenario previsto.
- Cabe en cualquier equipo de consumo: el archivo pesa 639 MB y la huella en memoria es inferior a 1,1 GB.
- Opciones de despliegue: llama.cpp (herramienta `llama-completion`), integrado en la aplicacion Spokenly; en macOS la app usa la version Core ML (`spokenly/cleanup-1-coreml`).
- Latencia y throughput: aproximadamente 120 tokens/s en CPU (i5-12400F) y 0,3 s por dictado de una o dos frases.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Enfoque |
|---|---|---|---|---|---|
| Spokenly Cleanup 1 (este repo) | 596 M | 4096 | GGUF Q8_0 | Apache 2.0 | Limpieza de dictado on-device |
| Qwen3-0.6B-Base | 0,6 B | no disponible en la informacion | safetensors y derivados | Apache 2.0 | Modelo base generalista |
| spokenly/cleanup-1 (original) | 596 M | 4096 | safetensors | Apache 2.0 | Limpieza de dictado, formato original |
| spokenly/cleanup-1-coreml | 596 M | 4096 | Core ML | Apache 2.0 | Limpieza de dictado en macOS |

La comparacion con modelos de proposito general no resulta directamente aplicable, ya que Cleanup 1 esta especializado en una unica tarea de transformacion de texto. No se dispone de datos de benchmarks que permitan comparar su calidad frente a alternativas.

## Limitaciones y advertencias

- Modelo especializado: no es un asistente general; fuera de la tarea de limpieza de dictado su comportamiento no esta garantizado.
- Ventana de contexto limitada a 4096 tokens compartidos entre entrada y salida, lo que restringe la longitud de los textos procesables.
- Decodificacion greedy recomendada; no se documenta comportamiento con muestreo aleatorio.
- Riesgo de alucinacion o de alterar el contenido original al reescribir el texto, especialmente en entradas ambiguas o muy ruidosas.
- Solo se publica cuantizacion Q8_0; no hay variantes de menor precision en este repositorio.
- Requiere CPU con AVX2 en Windows y Linux para el uso dentro de Spokenly.
- La model card no detalla sesgos conocidos, composicion del dataset de entrenamiento ni evaluaciones de calidad por idioma.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones del modelo base Qwen3-0.6B-Base.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de adopcion ni de validacion por terceros.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ghostwriter-app/cleanup-1-gguf
- Modelo original: https://huggingface.co/spokenly/cleanup-1
- Version Core ML: https://huggingface.co/spokenly/cleanup-1-coreml
- Documentacion de Local Model Cleanup: https://spokenly.app/docs/local-model-cleanup
- Aplicacion Spokenly: https://spokenly.app
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- llama.cpp: https://github.com/ggml-org/llama.cpp
