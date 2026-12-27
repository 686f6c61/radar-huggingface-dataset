# barha/shell-tactic-alora-v2

## Resumen

Shell Tactic (aAloRA) es un adaptador LoRA activado (aLoRA) sobre el modelo base IBM Granite 4.1 8B, publicado por el usuario barha en Hugging Face. Resuelve una tarea concreta de analisis de seguridad: clasificar cada sentencia de una sesion de shell en las tacticas que usa el dataset LogPrecis (discovery, execution, persistence, defense_evasion, impact, harmless, other), devolviendo un objeto JSON con la etiqueta.

Es relevante porque demuestra como un adaptador de bajo rango puede especializar un modelo generalista de 8.000 millones de parametros en una tarea de etiquetado secuencial muy especifica, multiplicando la precision del modelo base sin reentrenarlo. El adaptador ocupa 0,4 GB y se invoca mediante tokens de cabecera del asistente, manteniendo compartido el prefill de cada sesion entre todas las sentencias.

El modelo esta orientado a pipelines de deteccion de intrusiones, honeypots y analisis forense de registros de comandos, y se publica con licencia Apache 2.0. No dispone de datos de adopcion (0 descargas y 0 likes en el momento de la consulta).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA activado (aLoRA) de rango bajo sobre un transformer denso (IBM Granite 4.1 8B) |
| Parametros totales | 8B en el modelo base; adaptador r=32, alpha=64 sobre q, k, v, o, gate, up y down_proj |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible (no especificada en la model card; hereda la del base Granite 4.1 8B) |
| Tipos de cuantizacion | No disponible (pesos safetensors del adaptador; la cuantizacion dependera del modelo base) |
| Idiomas soportados | No disponibles (la tarea se define sobre sentencias de shell en ingles segun el formato descrito) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (PEFT) |

## Arquitectura y entrenamiento

El adaptador es un aLoRA (Activated LoRA) de rango 32 y alpha 64 aplicado a las proyecciones q, k, v, o, gate, up y down_proj del modelo base ibm-granite/granite-4.1-8b (revision 1504002f650e656a0a3789d99574df12e3e94ed0). La invocacion se produce al alcanzar los tokens de cabecera del asistente (alora_invocation_tokens [100264, 78191, 100265]), lo que permite que todas las sentencias de una misma sesion compartan el prefill del contexto. La perdida se calcula unicamente sobre la parte de respuesta.

Los datos de entrenamiento se generaron programaticamente mediante el script training/shell_tactic/sessions.py: bloques sinteticos de comandos como descarga y ejecucion de payloads, plantado de claves SSH, cambio de contrasena de root, reconocimiento de la maquina, parada del cortafuegos y borrado de huellas, con direcciones, nombres, claves y contrasenas aleatorizadas. El conjunto total suma 9.196 sentencias etiquetadas (defense_evasion 949, harmless 1.021, other 459, discovery 1.879, impact 1.331, execution 2.122, persistence 1.435). El entrenamiento se detuvo en el batch 2.124 de 2.299 (una epoca) tras 55 minutos. Ningun ejemplo procede de LogPrecis, que solo se usa como test; se descartaron sesiones generadas con solapamiento de 8-gramas de palabra igual o superior al 50% respecto a las de LogPrecis (0 descartadas).

## Capacidades

- Clasificacion de sentencias de shell en siete tacticas: discovery, execution, persistence, defense_evasion, impact, harmless, other.
- Formato de salida estructurado: devuelve JSON con la clave "tactic".
- Procesamiento secuencial de sesiones: cada sentencia numerada se evalua en el contexto del resto de la sesion, compartiendo prefill.
- Uso de etiquetas think segun el formato de invocacion descrito (alora_invocation_tokens).
- Razonamiento sobre cadenas de comandos y atribucion de una sentencia a un bloque o tactica mayor.
- Capacidades generales heredadas del modelo base Granite 4.1 8B (generacion de texto, codigo, matematicas); no detalladas en la model card para este adaptador.
- Soporte multilingue: no disponible para este adaptador.
- Tool calling / function calling: no disponible.
- Vision o audio: no disponible.

## Casos de uso

- Analisis de registros de honeypot: un servidor honeypot captura sesiones SSH y el adaptador etiqueta cada comando con su tactica, permitiendo reconstruir la cadena de ataque (descubrimiento, persistencia, evasion) y priorizar alertas.
- Deteccion de intrusiones en SIEM: integrar el etiquetado de sentencias en un pipeline que enriquezca eventos de shell con la fase MITRE-like asignada, acelerando la correlacion entre sesiones.
- Analisis forense post-incidente: dado el historial de comandos de un equipo comprometido, clasificar cada paso para reconstruir el impacto (impact, defense_evasion) y el orden de acciones del atacante.
- Identificacion de actividad maliciosa frente a ruido: separar las sentencias harmless y other de las tacticas de ataque, reduciendo falsos positivos en revisiones manuales.
- Entrenamiento de modelos de deteccion supervisados: generar etiquetas de tactica automaticas sobre grandes volumenes de registros para alimentar clasificadores posteriores o sistemas de puntuacion de riesgo.
- Segmentacion de sesiones en bloques: agrupar sentencias consecutivas con la misma etiqueta en fases de un ataque, util para generar informes legibles en herramientas de respuesta automatizada (SOAR).
- Investigacion academica en atribucion de comandos: reproduccion de baselines sobre LogPrecis comparando el adaptador con el modelo base solo con prompt.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre el corpus de ejemplo de LogPrecis (72 sesiones de test, 826 sentencias) y el de train leido como dev (287 sesiones, 4.140 sentencias), frente al modelo base con prompt:

| Conjunto | Sesiones | Sentencias | Metrica | Adaptador | Base |
|---|---|---|---|---|---|
| Test (LogPrecis) | 72 | 826 | statement_accuracy | 0,9104 | 0,6574 |
| Test (LogPrecis) | 72 | 826 | word_accuracy | 0,9105 | 0,6255 |
| Dev (train LogPrecis) | 287 | 4.140 | statement_accuracy | 0,9046 | 0,6341 |
| Dev (train LogPrecis) | 287 | 4.140 | word_accuracy | 0,9002 | 0,6079 |

Entrenamiento: 55 minutos, detenido en el batch 2.124 de 2.299. No se reportan benchmarks generalistas (MMLU, HumanEval, GSM8K) para este adaptador.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador suma un overhead minimo sobre el modelo base de 8B. En BF16/FP16 el base ronda los 16-17 GB de VRAM; con cuantizacion de 8 bits, unos 8-9 GB; en 4 bits, unos 5-6 GB (estimaciones orientativas, no publicadas en la model card).
- GPU recomendadas: para BF16, A100 40 GB, H100 o L40S; para cargas de produccion con vLLM, A100/H100 concentran mejor el throughput.
- Consumer GPU: en 4 bits (por ejemplo GGUF Q4 o AWQ) puede ejecutarse con dificultad en tarjetas de 8-12 GB como RTX 3060 12 GB o RTX 4070; en 8 bits en RTX 4090 24 GB con holgura. El adaptador aLoRA exige soporte PEFT; el despliegue en llama.cpp/Ollama requeriria fusionar o porter el adaptador.
- Opciones de despliegue: PEFT + Transformers (necesario para invocar el aLoRA con alora_invocation_tokens), vLLM con soporte LoRA/aLoRA, TGI con adaptadores; llama.cpp/Ollama solo si se fusionan pesos o se implementa la invocacion.
- Latencia y throughput: no disponibles; el reuso de prefill entre sentencias de una misma sesion reduce el coste por sentencia.

## Comparativa con modelos similares

No hay datos publicados de otros adaptadores de clasificacion de tacticas de shell en la informacion disponible. Se compara con el propio base y la mera configuracion via prompt:

| Modelo | Tipo | Parametros | Contexto | Statement acc. (test) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| shell-tactic-alora-v2 | aLoRA sobre Granite 4.1 8B | 8B + adaptador r=32 | No disponible | 0,9104 | Apache 2.0 | Hugging Face (peft) |
| Granite 4.1 8B (prompt) | Modelo base generalista | 8B | No disponible | 0,6574 | Apache 2.0 | Hugging Face |
| Clasificador LogPrecis o similares | No disponible | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Los datos de entrenamiento son sinteticos y generados por codigo; el modelo puede fallar en sesiones reales con comandos poco frecuentes, shell no estandar u ofuscacion.
- La evaluacion se limita al corpus LogPrecis (72 sesiones de test y 287 de dev); el rendimiento en distribuciones distintas no esta medido.
- Riesgo de alucinacion: el modelo puede etiquetar de forma plausible pero incorrecta cuando el contexto de la sesion es ambiguo o incompleto.
- Idiomas: la tarea se define sobre sentencias de shell; no hay informacion sobre lenguajes naturales soportados.
- Restriccion de despliegue: requires PEFT y la invocacion por tokens especificos; sin esa invocacion el adaptador no aplica.
- Licencia Apache 2.0 heredada del base Granite 4.1 8B, permisiva para uso comercial; revisar terminos del base por si hubiera condiciones adicionales.
- Sin datos de ADOPCION, idiomas ni benchmarks generalistas; no usar como modelo de proposito general sin evaluacion adicional.

## Enlaces

- Hugging Face: https://huggingface.co/barha/shell-tactic-alora-v2
- Modelo base: https://huggingface.co/ibm-granite/granite-4.1-8b
- Repositorio de codigo de datos: training/shell_tactic/sessions.py (no se ha encontrado URL publica en la informacion proporcionada)
- Dataset de evaluacion: LogPrecis (no se ha encontrado URL publica en la informacion proporcionada)
- Paper o blog del adaptador: no disponible
- Demo: no disponible
