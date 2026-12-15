# hisakata-ai/akebono-27m-chat

## Resumen

Akebono-27M-chat es un modelo de lenguaje de tipo chat desarrollado por hisakata-ai, orientado exclusivamente al japones y con un tamano de aproximadamente 27 millones de parametros (26.549.760 exactos segun los metadatos del Hub). Se trata de un modelo muy pequeno, disenado para ejecutarse en CPU y para mantener conversaciones cortas en japones, con una longitud de contexto de 512 tokens.

La arquitectura es un transformer recurrente (looped transformer) en el que un bloque de capas compartidas se ejecuta tres veces, un enfoque que reduce el numero de parametros unicos a cambio de aumentar la profundidad efectiva de computo. Segun la model card, fue preentrenado con aproximadamente 6.000 millones de tokens y posteriormente ajustado para conversacion.

Su relevancia es acotada pero clara: se publica bajo licencia Apache 2.0, ocupa 0,1 GB en el repositorio y funciona en CPU sin GPU, lo que lo convierte en una opcion didactica o de prototipado para experimentar con arquitecturas recurrentes y con ajuste de chat en un idioma distinto del ingles a una escala minima.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer recurrente (looped transformer) con 3 pasadas sobre capas compartidas |
| Parametros totales | 26.549.760 (~27M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantizacion | No disponible (pesos en safetensors; no se documentan cuantizaciones GGUF ni otras) |
| Idiomas soportados | Japones (ja) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PyTorch) |

## Arquitectura y entrenamiento

El modelo emplea un transformer recurrente: un conjunto de capas se comparte y se recorre tres veces ("Looped Transformer") antes de producir la salida. Este diseno permite obtener una profundidad efectiva mayor con un presupuesto de parametros reducido, algo coherente con un modelo de 27M de parametros. No se detallan en la model card el numero de capas, la dimension del modelo, el numero de cabezas de atencion ni la funcion de activacion.

El preentrenamiento se realizo sobre aproximadamente 6.000 millones de tokens, segun la model card. Posteriormente el modelo fue ajustado para conversacion en japones ("日本語の短い会話向けに調整"), aunque no se especifica la tecnica de ajuste (SFT, DPO, RLHF u otra), la composicion del dataset ni si hubo etapas de alineacion. Tampoco se documentan innovaciones adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto en japones para conversaciones cortas.
- Modo chat con gestion de turnos mediante un script de consola (`chat.py`) que admite `/reset` y `/exit`.
- Ejecucion en CPU sin necesidad de GPU.
- No se documenta soporte de tool calling ni de function calling.
- No se documenta soporte de agentes ni de razonamiento multi-paso.
- No se documenta capacidad multilingue fuera del japones.
- No se documentan capacidades de vision, audio, modo thinking ni otras modalidades.

## Casos de uso

- Prototipado educativo de arquitecturas recurrentes: el modelo permite estudiar en CPU como un looped transformer comparte capas y que efecto tiene sobre la calidad de generacion, con un coste computacional minimo.
- Chat de consola en japones para pruebas de concepto: mediante `chat.py` se puede mantener una conversacion breve con contexto de 512 tokens, util para validar pipelines de inferencia antes de escalar a modelos mayores.
- Generacion de respuestas cortas en japones en entornos sin GPU: al ejecutarse en CPU y ocupar 0,1 GB, puede desplegarse en dispositivos con recursos muy limitados para tareas de texto acotadas.
- Base para experimentos de ajuste fino: con 27M de parametros y licencia Apache 2.0, es viable reentrenarlo o ajustarlo en un portatil para estudiar tecnicas de SFT o DPO a pequena escala.
- Evaluacion comparativa de tokenizadores y preprocesado en japones: su tamano reducido permite iterar rapido sobre pipelines de tokenizacion y limpieza de texto japones.
- Componente de demostracion en articulos o talleres: sirve para ilustrar el ciclo completo de preentrenamiento, ajuste de chat y despliegue en CPU con un modelo reproducible y de licencia permisiva.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no requiere GPU; los pesos ocupan aproximadamente 0,1 GB en el repositorio (unos 106 MB en float32 para 26,5M de parametros, o ~53 MB en float16).
- GPU recomendadas: no aplica; el modelo esta pensado para CPU.
- Cabe en cualquier GPU consumer, aunque no es necesario usarla.
- Opciones de despliegue documentadas: script propio `chat.py` con PyTorch (`pip install -r requirements.txt`). No se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles. Con 512 tokens de contexto y 27M de parametros, la inferencia en CPU es viable, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| Akebono-27M-chat | ~27M | 512 | Japones | Apache 2.0 | Looped transformer, ejecucion en CPU |
| Alternativas de ~27M en japones | No disponible | No disponible | No disponible | No disponible | No se dispone de datos de modelos comparables en la informacion proporcionada |
| Modelos chat multilingues de mayor tamano | No disponible | No disponible | No disponible | No disponible | Fuera de la misma categoria por escala |

No se dispone de informacion sobre modelos comparables de la misma categoria y escala en la documentacion proporcionada.

## Limitaciones y advertencias

- Tamano muy reducido (27M de parametros): la calidad de generacion y la coherencia en conversaciones largas seran limitadas en comparacion con modelos de mayor escala.
- Contexto de solo 512 tokens: no admite conversaciones extensas ni documentos largos; el historial se trunca rapidamente.
- Solo japones: no se garantiza un comportamiento correcto en otros idiomas.
- Riesgo de alucinacion alto por la escala del modelo y por el volumen de preentrenamiento (6.000 millones de tokens), insuficiente para un conocimiento factual fiable.
- No se documentan sesgos conocidos ni evaluaciones de seguridad; se desconoce el filtrado del dataset de entrenamiento.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantias ni soporte.
- No se documenta la tecnica de ajuste de chat ni el dataset utilizado, lo que dificulta auditar el comportamiento del modelo en produccion.
- Uso en produccion no recomendado para tareas que requieran precision factual, razonamiento complejo o soporte multilingue.

## Enlaces

- Hugging Face: https://huggingface.co/hisakata-ai/akebono-27m-chat
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la informacion proporcionada.
