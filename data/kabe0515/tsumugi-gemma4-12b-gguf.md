# kabe0515/tsumugi-gemma4-12b-gguf

## Resumen

tsumugi-gemma4-12b-gguf es una redistribución sin modificaciones (espejo) de los archivos GGUF del modelo TrevorJS/gemma-4-12B-it-uncensored, que a su vez deriva de google/gemma-4-12B-it. El repositorio lo mantiene kabe0515 y su propósito es reunir en un único lugar los dos ficheros que necesita el sistema de memoria a largo plazo «TSUMUGI» (紡), una aplicación de código abierto.

El modelo base tiene 11.907.350.576 parámetros según los metadatos del Hub y se distribuye en cuantización Q8_0 (12,67 GB) junto con un proyector multimodal mmproj en F16 de 122 MB, lo que indica soporte de entrada de imágenes. Está orientado a conversación y funciona en llama.cpp, con etiquetas de idioma japonés e inglés. Por ser un espejo, las capacidades y limitaciones son exactamente las del modelo base y no las del redistribuidor.

La relevancia es fundamentalmente práctica: ofrece pesos en GGUF cuantizados Q8_0 listos para ejecutar en local con llama.cpp, con hashes SHA-256 publicados, y separa explícitamente la licencia de los pesos (Apache 2.0) de la del código de la aplicación TSUMUGI (PolyForm Noncommercial 1.0.0). El repositorio no registra descargas ni «likes» en el momento de la consulta.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Gemma 4 12B, transformer; el repositorio no detalla variantes) |
| Parametros totales | 11.907.350.576 |
| Parametros activos | no disponible (no consta que el modelo base sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0 (fichero de pesos) y F16 (proyector mmproj) |
| Idiomas soportados | japonés (ja), inglés (en) |
| Licencia | Apache 2.0 (pesos) |
| Formato de pesos | GGUF (llama.cpp) + mmproj GGUF F16 para visión |
| Tamano del repositorio | 12,8 GB |
| Fichero principal | trevorjs-gemma4-12b-q8_0.gguf (12.669.645.792 bytes) |
| Proyector multimodal | trevorjs-gemma4-12b-mmproj-f16.gguf (122.031.488 bytes) |
| Pipeline | no disponible |

## Arquitectura y entrenamiento

El repositorio no aporta información sobre la arquitectura interna, el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO. Lo único documentado es que los pesos proceden de TrevorJS/gemma-4-12B-it-uncensored, un ajuste «uncensored» de google/gemma-4-12B-it, y que el autor declara explícitamente que no ha modificado los pesos: la operación consiste en rehostear dos ficheros concretos (Q8_0 y mmproj F16) necesarios para TSUMUGI.

La cuantización Q8_0 es de 8 bits por peso con escala por bloque, lo que para 11,9 mil millones de parámetros explica los 12,67 GB del fichero. La presencia de un proyector mmproj F16 indica que el modelo base incorpora un encoder visual y que llama.cpp puede procesar imágenes con el soporte multimodal correspondiente. No hay innovaciones técnicas propias del redistribuidor.

## Capacidades

- Generación de texto conversacional en japonés e inglés (etiqueta «conversational»).
- Procesamiento de imágenes mediante el proyector mmproj en formato GGUF F16.
- Ejecución local con llama.cpp y compatibilidad con endpoints compatibles en el Hub.
- No se documenta soporte de tool calling, function calling ni uso como agente.
- No se documenta modo thinking ni etiquetas think.
- No se documenta soporte de audio.
- El modelo base se describe como «uncensored», lo que implica filtros de seguridad reducidos respecto al modelo original de Google.

## Casos de uso

- Memoria a largo plazo en TSUMUGI: es el uso previsto y documentado del repositorio; los ficheros Q8_0 y mmproj están seleccionados para encajar en la aplicación de memoria del proyecto.
- Inferencia local en llama.cpp: ejecución de un modelo de 12B cuantizado a 8 bits sin depender de un servicio en la nube, con ficheros de tamaño conocido y hash verificable.
- Asistente conversacional en japonés: el modelo está etiquetado para ja y en, por lo que sirve para atención conversacional en ambos idiomas.
- Descripción de imágenes en entornos aislados: con el mmproj F16 se puede hacer analysis visual de documentos o capturas sin salida de datos.
- Entornos corporativos con requisito de licencia permisiva: al distribuirse bajo Apache 2.0, los pesos pueden desplegarse comercialmente, siempre que no se reutilice el código de TSUMUGI (PolyForm Noncommercial).
- Evaluación con peticiones sin filtros: útil en investigación sobre modelos de seguridad y sesgos, dado que el modelo base es la variante «uncensored».
- Base para cuantizaciones adicionales: al estar en GGUF, se pueden generar versiones Q4, Q5 o Q6 a partir del modelo original para reducir memoria.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: unos 13-14 GB con Q8_0 (fichero de 12,67 GB más overhead de contexto y KV cache), aproximadamente 13 GB adicionales en F16 equivalente completo; con cuantizaciones menores del modelo base (Q4_K_M) bajaría a unos 7-8 GB.
- GPU recomendadas: A100, H100 o L40S para servicio concurrente; RTX 4090 y RTX 3090 (24 GB) para Q8_0 en una sola tarjeta.
- GPU de consumo: Q8_0 no cabe en tarjetas de 8-12 GB; en RTX 4070 Ti o 4080 (16 GB) encaja justo, con riesgo de offload al host. Para 8-12 GB sería necesario re-cuantizar a Q4 o Q5.
- Opciones de despliegue: llama.cpp, server de llama.cpp con soporte mmproj, y cualquier runner compatible con GGUF; Ollama o vLLM no aparecen documentados para este repositorio.
- Latencia y throughput: no disponible. No hay mediciones publicadas en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| kabe0515/tsumugi-gemma4-12b-gguf | 11,9B | no disponible | Apache 2.0 | GGUF Q8_0 + mmproj F16 | Espejo sin cambios de Gemma 4 12B |
| TrevorJS/gemma-4-12B-it-uncensored | no disponible | no disponible | no disponible | no disponible | Modelo base directo; versión sin filtros |
| google/gemma-4-12B-it | 12B | no disponible | Apache 2.0 (según la model card) | no disponible | Modelo original de Google, con filtros |

Las comparaciones de rendimiento con alternativas no están disponibles porque no hay benchmarks publicados.

## Limitaciones y advertencias

- Al ser una variante «uncensored», el modelo base puede producir contenido que el modelo original de Google rechazaría; requiere filtros propios en producción.
- Riesgo de alucinación: no hay evaluaciones publicadas que cuantifiquen la tasa de errores factuales.
- Idiomas: solo japonés e inglés documentados; el rendimiento en castellano no está verificado.
- Longitud de contexto: no disponible; no se garantiza el manejo de ventanas largas.
- Licencias: los pesos son Apache 2.0, pero el código y los «gates» de TSUMUGI en https://github.com/kabedayo/tsumugi-llamacpp se publican bajo PolyForm Noncommercial 1.0.0, lo que impide uso comercial de esa parte.
- El repositorio se limita a dos ficheros; no incluye cuantizaciones menores, tokens de chat ni configuración de prompt, por lo que hay que obtener esos datos del modelo base.
- El repositorio tiene 0 descargas y 0 «likes» en el momento de la consulta; no hay evidencia de la comunidad de que los ficheros hayan sido verificados por terceros, más allá de los SHA-256 publicados.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/kabe0515/tsumugi-gemma4-12b-gguf
- Modelo base «uncensored»: https://huggingface.co/TrevorJS/gemma-4-12B-it-uncensored
- Modelo original: https://huggingface.co/google/gemma-4-12B-it
- Código y gates de TSUMUGI (PolyForm Noncommercial): https://github.com/kabedayo/tsumugi-llamacpp
- Texto de la licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
