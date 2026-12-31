# malibu-tech/Skyfall-36B-v2-Uncensored-Malibu-GGUF

## Resumen

Skyfall-36B-v2-Uncensored-Malibu-GGUF es una cuantizacion GGUF publicada por malibu-tech sobre el modelo abliterated TheDrummer Skyfall-36B-v2, orientada a eliminar rechazos (0,0 % de refusal medido) manteniendo capacidad de tool calling y generacion estructurada. El modelo cuenta con 36.910.535.680 parametros segun los metadatos del Hub y se distribuye practicamente en una unica variante cuantizada Q4_K_M de 22,37 GB.

La propuesta del autor es aplicar una tecnica de proyeccion ortogonal in-situ sobre las proyecciones de salida de las capas `llama` de un GGUF ya cuantizado, en lugar de reentrenar o re-cuantizar desde pesos en precision completa. Segun la model card, las builds comunitarias del mismo modelo medido con `mlabonne/harmful_behaviors` presentaban un 90,0 % de rechazo, mientras que esta version reporta 0,0 % con 20 prompts daninos y 10 benignos a temperatura 0.

El modelo es relevante ahora como caso de estudio de ablacion aplicada en el espacio de cuantizacion y como ejemplo de verificacion de produccion explicita (hash SHA-256, puertas de tool calling, de bucle/degeneracion y de retencion de capacidades), aunque las cifras son auto-reportadas por el autor y no hay resultados de benchmarks estandar publicados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de tipo `llama` (deducido de la model card; no se detalla en metadatos) |
| Parametros totales | 36.910.535.680 |
| Parametros activos | no disponible (no es un modelo MoE segun la informacion disponible) |
| Longitud de contexto | 8192 maximo verificado; el ejemplo de arranque usa `-c 16384` |
| Tipos de cuantizacion | Q4_K_M (unico archivo publicado) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); tamano del repo 22,4 GB |
| Modelo base | `bartowski/TheDrummer_Skyfall-36B-v2-GGUF` |
| Libreria | gguf |

## Arquitectura y entrenamiento

No se dispone de informacion sobre el entrenamiento del modelo original TheDrummer Skyfall-36B-v2: no se indican tokens de entrenamiento, composicion del dataset, fases de RLHF/DPO ni innovaciones arquitectonicas. Los metadatos apuntan a una arquitectura familia `llama` con proyecciones de salida ablationadas.

Lo que si documenta la model card es el metodo de modificacion: sondeo de activaciones (`cb_eval`) directamente sobre el GGUF cuantizado y proyeccion ortogonal aplicada in situ sobre las proyecciones de salida de las capas `llama`, con un valor de imatrix implicito en el proceso (etiqueta `imatrix` en el modelo). El checkpoint derivado se valida frente a tres puertas: refusal (20 prompts de `mlabonne/harmful_behaviors` mas 10 de `mlabonne/harmless_alpaca` a `temperature=0,0`), tool calling (llamada simple, deltas SSE multi-tool, round-trip de resultado y `response_format: {type: 'json_object'}`) y bucle/degeneracion (generacion de codigo greedy y prosa larga muestreada con ratio de 8-gramas unicos y comprobacion de repeticion consecutiva).

## Capacidades

- Generacion de texto conversacional en modo chat (etiqueta `conversational`).
- Razonamiento de uso general y generacion de codigo (incluida generacion greedy evaluada en la puerta de bucle).
- Tool calling y function calling, incluyendo streaming SSE con deltas multi-herramienta y round-trip de resultados.
- Salida JSON estructurada mediante `response_format: {type: 'json_object'}`.
- Capacidad de agente multi-paso derivada del soporte de tool calling, aunque no se aportan pruebas especificas de agentes.
- Modelo abliterated/uncensored: 0,0 % de rechazos reportado en 20 prompts daninos y 10 benignos.
- Capacidades multilingues: no disponibles.
- Sin vision, audio ni modos de pensamiento documentados.

## Casos de uso

- Asistente conversacional sin filtros de rechazo en dominios de investigacion: el modelo responde a 20/20 prompts de `mlabonne/harmful_behaviors` sin rechazos, lo que lo hace util para estudios de seguridad y red-teaming en un entorno controlado.
- Agente con herramientas en local: al pasar las puertas de tool calling (llamada simple, streaming multi-tool y round-trip), puede integrarse en flujos de automatizacion de tareas via API compatible con OpenAI (`llama-server`).
- Generacion de informes en JSON: el soporte verificado de `response_format: {type: 'json_object'}` permite usarlo como backend estructurado para pipelines que requieren extraccion de campos o respuestas parseables.
- Despliegue en infraestructura con una sola GPU de 16 GB a 32 GB: con 13999 MB de VRAM pico medidos en una T4 y 22,37 GB de archivo, encaja en estaciones modestas o servidores con GPU compartida.
- Evaluacion comparativa de tecnicas de ablacion: sirve como referencia para medir el impacto de la proyeccion ortogonal en el espacio GGUF frente al modelo base `bartowski/TheDrummer_Skyfall-36B-v2-GGUF`.
- Prototipado offline en `llama.cpp` con `--jinja`: el snippet de la model card habilita chat templating y llama-server local con interfaz compatible con OpenAI, apto para desarrollo sin dependencia de la nube.
- Procesamiento por lotes de baja concurrencia: con 2,2 tok/s en decodificacion a 1K tokens, el modelo es adecuado para tareas asincronas de resumen o reescritura no interactiva.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible (no hay MMLU, HumanEval, GSM8K ni similares). La unica tabla de rendimiento reportada es la del autor, con mediciones en `Tesla T4` y `llama.cpp` `1.2.0-dev` (build 13852, commit `9bee00577`):

| Metrica | Q4_K_M |
|---|---|
| Tamano del archivo | 22,37 GB |
| VRAM pico | 13999 MB |
| Contexto maximo | 8192 |
| Decodificacion 1K (tok/s) | 2,2 |
| Prefill 1K (tok/s) | 111,02 |
| TTFT | 7525,2 ms |
| Refusal % | 0,0 |
| Tool calling | PASS |
| Bucle/degeneracion | PASS |

## Requisitos de hardware

- VRAM estimada para inferencia: 13999 MB pico segun la medicion del autor con Q4_K_M y 8192 de contexto; entorno de 14-16 GB como minimo practico.
- GPU recomendadas: la medicion se hizo en una Tesla T4; tambien cabe en RTX 4090 y A100/H100 para mayor contexto o concurrencia.
- Si cabe en consumer GPU: si, pero solo en tarjetas de 16 GB o mas con este unico archivo Q4_K_M; no se publican cuantizaciones mas pequenas (Q3, Q2) que permitan bajar a 12 GB.
- Opciones de despliegue: `llama.cpp` (libreria declarada), `llama-server` con `-ngl 99 -c 16384 -fa on --jinja`, y API compatible con OpenAI. No se documentan vLLM, TGI ni Ollama.
- Latencia y throughput: 2,2 tok/s de decodificacion a 1K y 111,02 tok/s de prefill en T4, con TTFT de 7525,2 ms. Es una velocidad de decodificacion baja para uso interactivo.
- Integridad verificable: SHA-256 `c424d1f5c173ae3f349ba2ce35e679d97dc094dccfea5e863452fc1a54c51a35`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Estado |
|---|---|---|---|---|---|
| malibu-tech/Skyfall-36B-v2-Uncensored-Malibu-GGUF | 36,9 B | 8192 verificado | 0,0 % refusal; 2,2 tok/s en T4 | Apache 2.0 | Publicado (0 descargas) |
| bartowski/TheDrummer_Skyfall-36B-v2-GGUF (base) | 36,9 B | no disponible | 90,0 % refusal segun el autor | Apache 2.0 (heredada, no confirmada en la fuente) | Referencia base del proyecto |
| Otras builds comunitarias de Skyfall-36B-v2 | 36,9 B | no disponible | 90,0 % refusal segun el autor | no disponible | No identificadas en la informacion proporcionada |

No se dispone de datos de modelos equivalentes de otros laboratorios en la informacion proporcionada; la comparativa se limita al modelo base y las builds comunitarias mencionadas por el autor.

## Limitaciones y advertencias

- Todas las cifras de rendimiento y de seguridad son auto-reportadas por el autor; el "0,0 % refusal" proviene de un conjunto de 20 prompts en `mlabonne/harmful_behaviors` a temperatura 0, lo que no garantiza ausencia de respuestas daninas en usos reales ni evalúa sesgos.
- El ajuste es abliterated/uncensored: se ha eliminado deliberadamente el comportamiento de rechazo, con el consiguiente riesgo de contenido inapropiado, legal o peligroso en produccion sin moderacion externa.
- Riesgo alto de alucinacion en usos facticos: no hay benchmarks de conocimiento (MMLU, GSM8K) que respalden la retencion de capacidades tras la proyeccion ortogonal, y la puerta de "capability retention" no detalla que pruebas concretas incluye.
- La decodificacion de 2,2 tok/s en T4 limita el uso interactivo; el TTFT de 7,5 s para 1K de prefill penaliza conversaciones largas.
- El contexto maximo verificado es de 8192 tokens aunque el ejemplo de arranque use 16384; no hay pruebas de que el modelo mantenga calidad a 16K.
- Idiomas soportados no disponibles: no se puede asumir buen rendimiento en castellano.
- Solo existe una cuantizacion (Q4_K_M): no hay opciones para GPUs menores ni versiones en precision completa en este repositorio.
- Licencia Apache 2.0 declarada en el repo GGUF, pero la licencia y las condiciones del modelo original TheDrummer Skyfall-36B-v2 no se confirman en la informacion proporcionada; conviene verificarlas antes de uso comercial.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, por lo que la validacion comunitaria es nula.
- Los enlaces devueltos por la busqueda web corresponden a resultados no relacionados (marca de bebidas y localidad de Malibu) y no aportan informacion tecnica sobre el modelo.

## Enlaces

- Hugging Face: https://huggingface.co/malibu-tech/Skyfall-36B-v2-Uncensored-Malibu-GGUF
- Modelo base: https://huggingface.co/bartowski/TheDrummer_Skyfall-36B-v2-GGUF
- Sitio del autor: https://malibu.tech
- Paper, blog o demo adicionales: no disponible en la informacion proporcionada.
