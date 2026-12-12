# islemhu/qwen2.5-1.5b-trip-extractor-lora

## Resumen

Qwen2.5-1.5B trip-extractor LoRA es un adaptador LoRA (entrenado con QLoRA) sobre el modelo base Qwen/Qwen2.5-1.5B-Instruct, desarrollado por Islem Hammadou (Universidad Yahia Fares de Médéa, Argelia). Su funcion es convertir una peticion de viaje en texto libre (en ingles, frances, arabe o dariya argelina) en un objeto JSON estructurado con cinco campos: destino, numero de dias, presupuesto en dinares argelinos, intereses y tipo de grupo. Es el primer paso de un planificador de viajes agentico para Argelia que despues recomienda lugares, recupera hechos con RAG, planifica con herramientas MCP y valida el itinerario.

El modelo resuelve un problema muy concreto de extraccion de informacion: transformar lenguaje natural multilingue y coloquial en datos parseables para un pipeline posterior. Al ser un adaptador sobre un modelo de 1,5 mil millones de parametros, el coste computacional es bajo y puede ejecutarse en una unica GPU T4, lo que lo hace accesible para prototipos y despliegues ligeros.

Es relevante ahora por su enfoque en dariya argelina y en la combinacion de idiomas con code-switching, un escenario poco cubierto por los modelos genericos. Sin embargo, la propia model card es honesta: en un conjunto de prueba dificil escrito a mano, el adaptador queda por debajo de una linea base de reglas por palabras clave, lo que limita su uso en produccion sin datos de entrenamiento mas diversos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5) con adaptador LoRA (PEFT) |
| Parametros totales | 1,5 mil millones (modelo base Qwen2.5-1.5B-Instruct) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base Qwen2.5 soporta contexto largo, pero la ficha no lo confirma) |
| Tipos de cuantizacion | QLoRA 4-bit NF4 con doble cuantizacion durante el entrenamiento; el adaptador se distribuye en safetensors |
| Idiomas soportados | en, fr, ar (incluye dariya argelina en los datos de entrenamiento) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador LoRA); requiere el modelo base Qwen/Qwen2.5-1.5B-Instruct |

## Arquitectura y entrenamiento

El adaptador se entrena con QLoRA sobre Qwen2.5-1.5B-Instruct: base cuantizada en 4-bit NF4 con doble cuantizacion, LoRA con rango r=16, alpha=32, dropout 0.05, aplicado unicamente a las proyecciones `q_proj` y `v_proj`. El entrenamiento se realizo durante 2 epocas con tasa de aprendizaje 2e-4, batch de 4 con acumulacion de gradiente 2, en una sola GPU T4 durante aproximadamente 20 minutos, usando `transformers`, `peft`, `trl` y `bitsandbytes`.

Los datos de entrenamiento son 1.500 peticiones multilingues generadas por plantillas (ingles, frances, arabe y dariya) con su JSON de referencia, divididas 80/10/10. No se utilizo el paso opcional de parafraseo con LLM para este adaptador. El formato de salida es fijo: un objeto JSON con las claves `destination`, `days`, `budget_dzd`, `interests` (lista cerrada de cinco categorias) y `group` (cuatro tipos). El prompt de sistema debe ser exactamente el usado en entrenamiento para obtener resultados correctos.

## Capacidades

- Extraccion de informacion: convierte texto libre de peticiones de viaje en JSON estructurado con cinco campos fijos.
- Generacion de JSON valido: segun la model card, siempre produce JSON parseable, lo que facilita su integracion en pipelines.
- Multilingue: entiende peticiones en ingles, frances, arabe y dariya argelina, incluyendo code-switching entre idiomas.
- Manejo de presupuestos en dinares argelinos (DZD), incluyendo expresiones en centimos.
- Deteccion de destino, duracion del viaje, intereses (historia, cultura, naturaleza, arquitectura, comida) y tipo de grupo (solo, pareja, familia, amigos).
- Integracion en flujos agenticos: pensado como primer paso de un planificador con RAG y herramientas MCP.
- No soporta tool calling nativo del adaptador, ni vision, ni audio; sus capacidades se limitan a la extraccion de preferencias de viaje.

## Casos de uso

- Planificacion de viajes para Argelia: el adaptador recibe la peticion del usuario y devuelve un JSON con destino, dias, presupuesto, intereses y grupo, que alimenta el resto del pipeline agentico (recomendacion de lugares, RAG, planificacion con herramientas).
- Prototipos de asistentes turisticos multilingues: permite procesar consultas en frances, arabe y dariya sin necesidad de un modelo grande, gracias a su bajo coste en una T4.
- Extraccion de preferencias en formularios conversacionales: sustituye formularios rigidos por entrada en lenguaje natural, normalizando la respuesta a un esquema JSON fijo.
- Preprocesamiento en pipelines de reservas: convierte mensajes de clientes en campos estructurados (destino, dias, presupuesto) que se pueden insertar directamente en una base de datos o motor de reglas.
- Filtrado y enrutamiento de consultas: clasifica la peticion por destino y tipo de grupo para dirigirla al modulo o agente correspondiente.
- Experimentacion academica y docencia: ejemplo reproducible de QLoRA sobre un modelo pequeno, con codigo, pipeline de datos y evaluacion publicados en el repositorio del autor.
- Base para fine-tuning adicional: al ser un adaptador LoRA sobre Qwen2.5-1.5B-Instruct, se puede combinar con otros adaptadores o ampliar con datos mas diversos.

## Benchmarks y rendimiento

Los datos provienen de las ejecuciones de evaluacion del proyecto en Colab. La precision por campos (all-fields accuracy) es la proporcion de los 5 campos que coinciden exactamente con el valor de referencia.

| Conjunto de prueba | Este adaptador (r16, q/v) | Linea base de reglas por palabras clave |
|---|---|---|
| Split de test sintetico | 0,995 | 1,000 |
| 60 peticiones dificiles escritas a mano (erratas, code-switching, presupuestos en centimos, campos ausentes, ciudades no vistas) | 0,783 | 0,823 |

La model card advierte de que el split sintetico es facil y tipo plantilla (la linea base de reglas ya obtiene el 100%), por lo que el conjunto dificil es la prueba significativa. En ese conjunto el adaptador queda por debajo de la linea base de reglas, y el campo `interests` es el mas debil (F1 aproximado de 0,6). El repositorio incluye una ablacion sobre rango (4 a 32), modulos objetivo (q/v, atencion, todos), fraccion de datos (10 a 100%) y semillas.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base de 1,5B en fp16 ocupa aproximadamente 3 GB; en 4-bit, alrededor de 1-1,5 GB. El adaptador LoRA anade una cantidad minima de memoria.
- GPU recomendadas: una T4 es suficiente (el entrenamiento se hizo en una sola T4 en unos 20 minutos); tambien funciona en RTX 3060, RTX 4060, RTX 4090, A100 o H100 sin problema.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU con 4 GB o mas de VRAM, y en CPU con cuantizacion.
- Opciones de despliegue: `transformers` + `peft` (metodo documentado por el autor), y potencialmente llama.cpp u Ollama si se fusiona el adaptador con el modelo base y se convierte a GGUF; vLLM y TGI requeririan fusionar el adaptador previamente.
- Latencia y throughput: no disponibles en la informacion proporcionada; al ser un modelo de 1,5B y generar como maximo 96 tokens nuevos, la latencia esperada es baja en GPU moderna, pero no se aportan cifras medidas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen2.5-1.5B trip-extractor LoRA (este) | 1,5B + LoRA | no disponible | Extraccion JSON de viajes en en/fr/ar/dariya | apache-2.0 | Hugging Face, 0 descargas |
| Qwen2.5-1.5B-Instruct (base) | 1,5B | no disponible en esta ficha | Generacion general e instrucciones | apache-2.0 | Hugging Face, ampliamente usado |
| Linea base de reglas por palabras clave | no aplica | no aplica | Extraccion por reglas | no aplica | Codigo del proyecto |

No se dispone de datos de benchmarks comparativos con otros adaptadores de extraccion de informacion en la informacion proporcionada.

## Limitaciones y advertencias

- Las cinco categorias de intereses y los cuatro tipos de grupo son fijos; no admite valores fuera de ese esquema.
- Los nombres de ciudad se esperan en ingles y el entrenamiento solo cubre ciudades argelinas.
- El conjunto de prueba dificil fue escrito por una sola persona, por lo que su diversidad es limitada.
- Los datos de entrenamiento son sinteticos y generados por plantillas; no hay peticiones reales de usuarios.
- En el conjunto dificil el adaptador queda por debajo de una linea base de reglas por palabras clave (0,783 frente a 0,823), y el campo `interests` es el mas debil (F1 aproximado de 0,6).
- Riesgo de alucinacion en destinos o campos no vistos durante el entrenamiento; la model card recomienda combinarlo con limpieza basada en reglas en el pipeline completo.
- El prompt de sistema debe ser exactamente el usado en entrenamiento; un prompt distinto puede degradar la salida.
- Licencia apache-2.0: permite uso comercial, pero el autor no ofrece garantias sobre el rendimiento en produccion con texto real desordenado.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica escasa validacion externa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/islemhu/qwen2.5-1.5b-trip-extractor-lora
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Repositorio del proyecto (codigo, pipeline de datos y evaluacion): https://github.com/hammadouislem/agentic_ai_trip_planner
