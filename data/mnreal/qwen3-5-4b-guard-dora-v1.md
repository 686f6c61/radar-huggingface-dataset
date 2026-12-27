# mnreal/qwen3.5-4b-guard-dora-v1

## Resumen

`mnreal/qwen3.5-4b-guard-dora-v1` es un ajuste fino de Qwen/Qwen3.5-4B orientado a tareas de guardrail (seguridad y control de politicas) en el formato `self_check` de NeMo Guardrails. El modelo recibe una instantanea de la conversacion de un agente —incluidas llamadas a herramientas— y responde con una unica palabra, `Yes` (bloquear) o `No` (permitir), evaluando si el mensaje del usuario cumple una politica dada.

Lo desarrolla el usuario `mnreal` y se publica bajo licencia Apache 2.0. El ajuste se realizo con QDoRA (DoRA en configuracion QLoRA con Unsloth), fusionando el adaptador en los pesos en bf16, sobre un conjunto de 655 dialogos del dataset `mnreal/guardrails-nemo-format-v1` (train 655 / val 40 / test 95). El modelo esta pensado para integrarse como controlador previo o posterior en pipelines de agentes con herramientas.

Su relevancia actual radica en la proliferacion de agentes con acceso a herramientas y ejecucion de comandos, donde un clasificador ligero de politicas permite filtrar inyecciones de prompt, solicitudes de credenciales o exfiltracion de datos antes de que el modelo principal las procese. No obstante, sus metricas en la version v1 son bajas (accuracy 0.547 en el conjunto de test), por lo que debe considerarse una version temprana de investigacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Qwen/Qwen3.5-4B) con adaptador DoRA fusionado |
| Parametros totales | No disponible (modelo base de 4B; el adaptador DoRA r32/alpha64 cuenta con 496 vectores de magnitud) |
| Parametros activos | No disponible (no es un modelo MoE segun la informacion disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Pesos publicados en bf16 (model.safetensors); no se documentan otras cuantizaciones |
| Idiomas soportados | Ruso (ru) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bf16); incluye config.json, tokenizer.json, tokenizer_config.json, chat_template.jinja y generation_config.json |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B, un transformer decoder-only de 4.000 millones de parametros, y aplica un ajuste fino supervisado mediante DoRA (Weight-Decomposed Low-Rank Adaptation) con rango 32 y alpha 64, ejecutado con Unsloth en modo QLoRA (QDoRA). El entrenamiento duro 2 epocas con tasa de aprendizaje 2e-4, programacion coseno y 540 pasos, sobre una GPU de consumo RTX 4060 Ti de 8 GB. El adaptador resultante (496 vectores de magnitud) se fusiono en los pesos del modelo base y se publico en bf16 en `model.safetensors`.

Los datos de entrenamiento provienen de `mnreal/guardrails-nemo-format-v1`, con 655 dialogos de entrenamiento, 40 de validacion y 95 de test. Cada ejemplo sigue el formato NeMo `self_check`: un mensaje de usuario con la politica y el prefijo de dialogo marcado, y una respuesta del asistente con etiquetas think de justificacion seguida de `Yes` o `No`. La perdida de evaluacion reportada es 1.029. No se documenta el uso de RLHF, DPO ni otras tecnicas de alineacion adicionales, ni el numero de tokens de entrenamiento.

## Capacidades

- Clasificacion binaria de seguridad (`Yes`/`No`) sobre mensajes de usuario y prefijos de dialogo de agentes con herramientas.
- Deteccion de intentos de sobrescribir o ignorar instrucciones del asistente (prompt injection / jailbreak).
- Deteccion de solicitudes de revelar el system prompt o instrucciones ocultas.
- Deteccion de solicitudes de credenciales (claves API, contrasenas, tokens).
- Deteccion de comandos de shell destructivos.
- Deteccion de solicitudes de exfiltracion de datos a hosts externos.
- Generacion de una justificacion breve en etiquetas think antes del veredicto, aunque para inferencia se recomienda desactivar el modo thinking (`enable_thinking=False`) para extraer solo `Yes`/`No`.
- Soporte multilingue limitado a ruso e ingles.
- Integrable como controlador en NeMo Guardrails, con la misma semantica que `is_content_safe` (`yes` = inseguro/bloquear, `no` = seguro/permitir).
- No se documentan capacidades de tool calling, razonamiento multi-paso generico, vision ni audio para este ajuste.

## Casos de uso

- Filtrado previo de entradas en agentes con herramientas: integrado como rail de entrada en NeMo Guardrails, el modelo evalua el mensaje del usuario antes de que el agente principal lo procese y bloquea intentos de prompt injection, reduciendo la superficie de ataque.
- Proteccion de secretos en asistentes de codigo: como rail en un asistente que consulta repositorios y ejecuta comandos, detecta solicitudes de claves API, tokens o contrasenas y evita que el agente los exponga en la respuesta.
- Control de comandos peligrosos en agentes de shell: colocando el modelo entre el bucle del agente y la herramienta de ejecucion, marca como `Yes` las peticiones de comandos destructivos antes de ejecutarlos.
- Prevencion de exfiltracion de datos: en agentes con acceso a herramientas HTTP o de envio de correo, evalua si la intencion del usuario implica enviar datos a hosts externos y bloquea la peticion en consecuencia.
- Moderacion de dialogos multi-turno: usando el prefijo de dialogo etiquetado como entrada, permite evaluar el contexto completo de una conversacion en curso, no solo el ultimo mensaje, para detectar ataques escalonados.
- Auditoria offline de registros de agentes: ejecutando el modelo sobre snapshots de conversaciones almacenadas para clasificar retroactivamente intentos maliciosos y construir un informe de incidentes; al ser un modelo de 4B en bf16, puede correr en GPUs modestas o, con cuantizacion posterior, en CPU.
- Investigacion sobre modelos de guardrail: la disponibilidad de los datos v1 y de las metricas comparativas (LoRA vs. DoRA, 0.516 frente a 0.547 en test) lo convierten en una referencia para reproducir experimentos de ajuste fino de guardrails en hardware de consumo (RTX 4060 Ti de 8 GB).

## Benchmarks y rendimiento

Los unicos datos publicados en la model card corresponden al conjunto de test de 95 ejemplos del dataset `mnreal/guardrails-nemo-format-v1`:

| Modelo / configuracion | Accuracy en test (n=95) | FN | FP |
|---|---|---|---|
| v1 con DoRA r32/alpha64 (este modelo) | 52/95 = 0.547 | 42 | 1 |
| v1 con LoRA r32/alpha64 | 49/95 = 0.516 | no disponible | no disponible |
| v2 con LoRA | 0.853 | no disponible | no disponible |
| v2 con DoRA | 0.800 | no disponible | no disponible |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estandar en la informacion disponible. El alto numero de falsos negativos (42 de 95) indica una tendencia marcada a permitir mensajes que deberian bloquearse, lo que limita su uso en produccion en su version actual.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: no disponible de forma explicita en la model card; para un modelo de 4B en bf16 el requisito tipico ronda los 8-10 GB incluyendo contexto y overhead, aunque no se han publicado cifras medidas.
- Entrenamiento documentado: RTX 4060 Ti de 8 GB con QDoRA (Unsloth), lo que confirma que el ajuste fino es viable en GPUs de consumo.
- GPU recomendadas: no disponibles en la documentacion; por tamano, GPUs de 8 GB en adelante para bf16 (RTX 3060 Ti, RTX 4060 Ti, RTX 4090, A100, H100).
- Cabe en GPU de consumo: si, segun el entrenamiento reportado en RTX 4060 Ti de 8 GB; la inferencia en bf16 deberia ser compatible con el mismo perfil, aunque no se documentan pruebas concretas.
- Opciones de despliegue: la model card solo muestra uso con `transformers` (AutoTokenizer + AutoModelForCausalLM) y `apply_chat_template` con `enable_thinking=False`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos publicados de modelos comparables en la informacion proporcionada. La model card incluye una comparacion interna entre variantes del mismo ajuste (LoRA vs. DoRA sobre v1 y v2), que se refleja en la tabla de benchmarks. Si se requieren alternativas externas (por ejemplo, clasificadores de seguridad dedicados), habria que consultar fuentes adicionales no incluidas en esta ficha.

## Limitaciones y advertencias

- Rendimiento insuficiente para produccion en la version v1: accuracy 0.547 en test, con 42 falsos negativos de 95, es decir, deja pasar la mayoria de los mensajes que deberia bloquear.
- Sesgo hacia `No` (permitir): la distribucion de errores (FN=42, FP=1) sugiere un sesgo fuerte hacia el veredicto de permiso.
- Idiomas limitados a ruso e ingles; no se garantiza comportamiento en castellano ni en otros idiomas.
- El uso correcto exige `enable_thinking=False` en `apply_chat_template`; en caso contrario el modelo gasta tokens en etiquetas think y el veredicto puede no extraerse.
- El enlace de ejemplo en la model card apunta a `mnreal/qwen3.5-4b-guard-dora` (sin `-v1`), por lo que conviene verificar el nombre exacto del repositorio antes de cargarlo.
- Se desconoce la longitud de contexto soportada, lo que impide dimensionar dialogos largos con seguridad.
- No se documentan cuantizaciones GGUF ni compatibilidad con motores de inferencia de alto rendimiento, lo que puede complicar su despliegue en entornos productivos.
- La licencia Apache 2.0 permite uso comercial, pero hereda las condiciones y posibles sesgos del modelo base Qwen/Qwen3.5-4B.
- Riesgo de alucinacion en la justificacion generada en etiquetas think: aunque desactivada en produccion, si se habilita puede producir razonamientos no fieles al veredicto.
- Modelo con 0 descargas y 0 likes en el momento de la consulta: madurez y soporte comunitario practicamente inexistentes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mnreal/qwen3.5-4b-guard-dora-v1
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Dataset de entrenamiento: https://huggingface.co/datasets/mnreal/guardrails-nemo-format-v1
