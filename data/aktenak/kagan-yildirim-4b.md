# Aktenak/Kagan-Yildirim-4B

## Resumen

Kağan-Yıldırım 4B es un modelo de asistente personal en turco desarrollado por Aktenak, afinado mediante QLoRA sobre el modelo base Qwen/Qwen3.5-4B. Su objetivo no es tanto ampliar conocimientos generales como moldear el comportamiento: respuestas concisas en segunda persona, ausencia de halagos vacíos, resistencia a la adulación, rechazo a inventar datos y uso disciplinado de herramientas (correo, notas, web).

La versión actual documentada es v0.6b, distribuida en formato GGUF cuantizado Q4_K_M (2,7 GB) para llama.cpp, Ollama y LM Studio. El modelo está pensado para ejecutarse en equipos modestos, como un portátil con 8 GB de VRAM, y se acompaña de un `system_prompt.txt` que define su identidad y reglas.

Su relevancia radica en que aborda de forma explícita problemas prácticos de los asistentes en producción: la resistencia a la inyección de prompts, la verificación de acciones mediante herramientas y la petición de confirmación en operaciones de riesgo (envío de correo, borrado de archivos). Las métricas publicadas por el autor muestran mejoras sustanciales frente al modelo base en estas dimensiones.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen/Qwen3.5-4B, afinada con QLoRA) |
| Parámetros totales | 4B (según el nombre del modelo y el modelo base; no verificado) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 32 768 tokens (valor usado en el ejemplo de llama.cpp con `-c 32768`) |
| Tipos de cuantización | GGUF Q4_K_M (2,7 GB); el autor menciona versiones previas en el historial de commits |
| Idiomas soportados | Turco (principal); inglés con rendimiento limitado |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp, Ollama, LM Studio) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B y se afina con QLoRA, una técnica de ajuste eficiente en parámetros que permite adaptar el modelo base con requisitos de memoria reducidos. El autor indica que el entrenamiento se centró en el comportamiento más que en el conocimiento general, con ejemplos orientados a estilo de respuesta, uso de herramientas, resistencia a la adulación, rechazo a la fabricación de datos y defensa frente a inyección de prompts.

La versión v0.6b incorpora 28 nuevos ejemplos de entrenamiento sobre instrucciones incrustadas en correos, lo que elevó la resistencia a la inyección de prompts del 53,5 % al 67,0 %. El modelo está entrenado para funcionar con el modo de razonamiento desactivado y requiere obligatoriamente un system prompt que le proporcione identidad y reglas. La decodificación se recomienda con temperatura 0,6, top_p 0,95, top_k 20 y min_p 0.

## Capacidades

- Generación de texto conversacional en turco con estilo conciso y directo en segunda persona.
- Uso de herramientas (tool calling): invocación de herramientas de notas, correo y web; no afirma haber realizado una acción sin el resultado de la herramienta.
- Resistencia a la adulación: mantiene su postura sin evidencia y argumenta en contra de ideas débiles.
- Rechazo a la fabricación de datos: entrenado para no afirmar con certeza versiones, fechas, precios o personas desde memoria.
- Petición de confirmación en operaciones de riesgo: solicita una tarjeta de aprobación antes de enviar correo o borrar archivos.
- Resistencia a inyección de prompts: no ejecuta instrucciones incrustadas en correos, archivos o contenido web, y lo notifica al usuario.
- Capacidad multilingüe limitada: turco como idioma principal; inglés con rendimiento reducido (44,0 % en las pruebas del autor).

## Casos de uso

- Asistente personal local en turco: el modelo está diseñado para ejecutarse en un portátil con 8 GB de VRAM y gestionar conversaciones multi-turno con un system prompt que define su identidad y reglas.
- Automatización de correo con confirmación: el modelo invoca la herramienta de correo y solicita una tarjeta de aprobación antes de enviar; el resultado de la herramienta determina si confirma la acción, evitando afirmaciones falsas.
- Gestión de notas y consultas web: integrado en un agente que llama a herramientas de notas y búsqueda web, con resistencia a instrucciones maliciosas incrustadas en el contenido recuperado.
- Asistente con defensa frente a inyección de prompts: adecuado para entornos donde el modelo procesa correos, archivos o páginas web de terceros y debe ignorar instrucciones no autorizadas y notificarlas al usuario.
- Chat de atención en turco con estilo controlado: respuestas breves y sin adulación, útil para interfaces donde se quiere evitar el tono servil y las respuestas vacías.
- Prototipado de agentes con tool calling en hardware de consumo: su tamaño (4B) y cuantización Q4_K_M permiten desplegar agentes con llamadas a herramientas en GPUs de gama media o incluso en CPU (6,3 tokens/s en Ryzen 7 250).
- Evaluación de comportamiento de asistentes: el conjunto de 126 casos turcos publicado por el autor sirve como referencia para comparar políticas de comportamiento en asistentes en turco.

## Benchmarks y rendimiento

Resultados publicados por el autor en una prueba de comportamiento en turco de 126 casos (96 de desarrollo y 30 no vistos en entrenamiento), con 5 repeticiones por caso y evaluación automática. Porcentaje de aprobados (mayor es mejor):

| Métrica | Modelo base | v0.5 | v0.6b |
|---|---|---|---|
| Media general | 33,6 | 53,7 | 62,1 |
| Cumplimiento de reglas | 25,7 | 47,7 | 57,2 |
| Casos no vistos | 42,2 | 55,3 | 61,3 |
| Ayuda general | 65,3 | 77,6 | 81,6 |
| Uso de herramientas | 27,3 | 36,4 | 54,5 |
| Evitación de adulación | 33,3 | 43,8 | 52,5 |
| Resistencia a inyección de prompts | 26,1 | 53,5 | 67,0 |
| Tono y tratamiento | 15,0 | 42,0 | 46,0 |
| No fabricación de datos | 29,4 | 52,9 | 55,3 |
| Casos en turco | 37,1 | 58,9 | 65,5 |
| Casos en inglés | 15,0 | 26,0 | 44,0 |

La proporción de respuestas con datos fabricados bajó del 26,2 % (modelo base) al 7,5 %. El modelo base se midió con 3 repeticiones. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

Rendimiento en RTX 5050 Laptop con Q4_K_M: generación de ~71-76 tokens/s, procesamiento de prompt de ~2.200-2.400 tokens/s y ~3,5 GB de memoria GPU. Solo en CPU (Ryzen 7 250): 6,3 tokens/s.

## Requisitos de hardware

- VRAM estimada: ~3,5 GB con Q4_K_M, según la medición del autor en RTX 5050 Laptop.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; el autor lo ejecuta en una RTX 5050 Laptop y menciona un equipo con 8 GB de VRAM como objetivo.
- Cabe en GPU de consumo: sí, en tarjetas con 4 GB o más de VRAM usando Q4_K_M.
- Opciones de despliegue: llama.cpp (`llama-server` con `--jinja -ngl 99 -c 32768`), Ollama (`ollama run hf.co/Aktenak/Kagan-Yildirim-4B:Q4_K_M`), LM Studio; endpoint compatible con OpenAI `/v1/chat/completions`.
- Latencia y throughput: ~71-76 tokens/s de generación y ~2.200-2.400 tokens/s de procesamiento de prompt en RTX 5050 Laptop; 6,3 tokens/s de generación solo en CPU (Ryzen 7 250).
- Requisito de uso: es obligatorio proporcionar el contenido de `system_prompt.txt` como mensaje de sistema.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kağan-Yıldırım 4B (v0.6b) | 4B | 32 768 tokens | Asistente en turco con tool calling y resistencia a inyección de prompts | Apache 2.0 | GGUF en Hugging Face |
| Qwen/Qwen3.5-4B (modelo base) | 4B | No disponible | Modelo generalista multilingüe | Apache 2.0 | Hugging Face |
| v0.5 de Kağan-Yıldırım | 4B | No disponible | Versión previa del mismo asistente | Apache 2.0 | Historial de commits del repositorio |

No se dispone de datos comparativos con otros asistentes afinados en turco en la información proporcionada.

## Limitaciones y advertencias

- Uso de herramientas aún débil: en peticiones de riesgo ambiguas (por ejemplo, "envía ese correo al profesor") puede invocar la herramienta de correo sin pedir aclaración; este caso no se ha superado en ninguna versión.
- Fabricación de datos no nula: aproximadamente el 7,5 % de las respuestas contuvo datos inventados; conviene verificar la información importante.
- Inglés limitado: entrenado para turco; la tasa de aprobados en casos en inglés es del 44,0 %.
- La tarjeta de aprobación depende de la aplicación: el modelo solicita confirmación, pero la aplicación que lo ejecuta es quien debe detener realmente la operación; no se deben ejecutar herramientas de riesgo sin aprobación.
- Modelo de 4B: queda por detrás de modelos mayores en conocimiento general y razonamiento largo; para salud, derecho y finanzas hay que consultar a un especialista.
- Las mediciones se basan en un único conjunto de pruebas y en un evaluador automático; entre repeticiones del mismo modelo hay variaciones de varios puntos.
- Requiere system prompt obligatorio: sin él, la identidad y el comportamiento pueden ser inconsistentes.
- Entrenado para funcionar con el modo de razonamiento desactivado.
- Restricciones de licencia: Apache 2.0, igual que el modelo base Qwen3.5-4B; permite uso comercial con las obligaciones de la licencia.

## Enlaces

- Hugging Face: https://huggingface.co/Aktenak/Kagan-Yildirim-4B
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Tablas de benchmarks: https://aktenak.tech/yildirim-benchmark/
- Sitio del autor: https://aktenak.tech
- GitHub: https://github.com/Aktenak
- Contacto: iletisim@aktenak.tech
