# damianborek/polaris-2

## Resumen

Polaris 2 es un adaptador LoRA de clasificación desarrollado por damianborek sobre el modelo base bespokelabs/Bespoke-Nimble-9B, que a su vez deriva de Qwen3.5-9B. No es un modelo generativo: su función es emitir decisiones de "conductor" para agentes autónomos de programación, devolviendo una probabilidad por cada etiqueta permitida en lugar de texto libre. El adaptador puntúa los tokens de respuesta mediante el scorer de Nimble y selecciona la etiqueta más probable.

El modelo cubre dos pistas independientes con una única pregunta por petición: la pista `decision` decide qué debe hacer el conductor con una lane (`STOP`, `ASK`, `DISPATCH`) y la pista `manager` decide qué hacer con la evidencia devuelta (`ACCEPT`, `VERIFY`, `REJECT`, `REOPEN`, `ESCALATE`). Sustituye a Polaris 1 y, según la model card, obtiene un 72% (69/96) sobre 96 paquetes reales de orquestador frente al 59% (57/96) de su predecesor.

Su relevancia es acotada pero concreta: ofrece un mecanismo de decisión ligero y desplegable en local (aproximadamente 20 GB en bf16) para integrarse en plugins de Pi y Claude Code. La model card advierte que el modelo ya ha sido superado por Polaris 3 y que la confianza no está calibrada sobre paquetes reales, por lo que algunos errores peligrosos aparecen con confianza igual o superior a 0,99.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only (Bespoke-Nimble-9B, derivado de Qwen3.5-9B) |
| Parametros totales | no disponible (adaptador LoRA; el modelo base es de 9B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (el servidor de referencia fija `max_input_tokens` a 2048) |
| Tipos de cuantizacion | no disponible (la model card menciona ejecución en bf16) |
| Idiomas soportados | inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA, 0,2 GB de repositorio) |

## Arquitectura y entrenamiento

Polaris 2 no es un modelo completo sino un adaptador LoRA acoplado al modelo base Bespokelabs/Bespoke-Nimble-9B en la revisión `594dfdcfb6f94e3d0c0db7535180d3c71689169a`. Nimble aporta un mecanismo de puntuación de tokens candidatos: en lugar de generar texto, el adaptador produce logits para cada etiqueta permitida y los convierte en probabilidades. La convención de llamada replica exactamente la del entrenamiento: una sola pregunta con id de campo `label`, estado `{"packet": <texto>}` y descripciones de campo y opciones tomadas de `conductor-questions.json`.

No se detalla en la información disponible el volumen de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. La model card sí indica que el adaptador se entrenó sobre paquetes de orquestador reales (versiones v5 a v8) y que se evaluó sobre 96 paquetes reales de la versión v9. Un detalle técnico relevante es que el adaptador debe cargarse sin fusionar con el modelo base: la fusión en bf16 altera las probabilidades. La confianza emitida no está calibrada sobre paquetes reales.

## Capacidades

- Clasificación de decisiones de orquestación en dos pistas: `decision` (`STOP`, `ASK`, `DISPATCH`) y `manager` (`ACCEPT`, `VERIFY`, `REJECT`, `REOPEN`, `ESCALATE`).
- Emisión de una etiqueta, una puntuación de confianza y el vector completo de probabilidades por petición.
- Integración mediante tool calling en los clientes de autonoxis: herramientas `autonoxis_conductor` y `autonoxis_evaluate`.
- Soporte de agentes multi-paso como componente de decisión dentro de un orquestador mayor.
- Rechazo explícito de etiquetas que no pertenecen a la pista solicitada.
- Modo de escalado: ante cualquier error del servidor o respuesta inválida, devuelve error en lugar de etiqueta para que la decisión pase a un modelo superior o a un humano.
- No genera texto libre, no tiene capacidades de visión, audio ni matemáticas, y su cobertura lingüística se limita al inglés.

## Casos de uso

- Orquestación de agentes de código en Claude Code: el plugin autonoxis-model invoca al modelo para decidir si un agente debe detenerse, pedir aclaración o despachar una nueva tarea, con umbral de actuación fijado en confianza igual o superior a 0,8.
- Gestión de evidencia en pipelines de agentes: la pista `manager` permite aceptar, verificar, rechazar, reabrir o escalar los resultados devueltos por una lane, integrándose en el flujo del orquestador sin generación de texto.
- Extensión de Pi: la herramienta `autonoxis_conductor` expone las dos pistas como funciones invocables, lo que permite incorporar el modelo como paso de decisión dentro de un asistente ya existente.
- Despliegue local en estación de trabajo con GPU NVIDIA: el servidor de referencia (`server.py`) ocupa unos 20 GB en bf16 y escucha solo en loopback, lo que encaja en entornos de desarrollo con datos sensibles que no deben salir de la máquina.
- Enrutado y triaje en sistemas multiagente: al devolver probabilidades por etiqueta, el sistema puede aplicar umbrales propios y derivar los casos dudosos a un modelo mayor.
- Investigación sobre calibración de confianza: la propia model card señala que la confianza no está calibrada, por lo que el modelo sirve como banco de pruebas para estudiar gates de confianza y errores de alta seguridad aparente.
- Control de calidad con escalado humano: el código de salida del CLI distingue ACT (confianza suficiente), ESCALATE (por debajo de 0,8) y error, lo que facilita integrarlo en flujos con revisión humana.

## Benchmarks y rendimiento

| Conjunto de evaluación | Polaris 2 | Polaris 1 |
|---|---|---|
| Paquetes reales de orquestador v9 (96 paquetes) | 72% (69/96) | 59% (57/96) |
| Paquetes v5–v8 | 100% de acierto | no disponible |
| Medias por semilla con etiquetas de 3 modelos (comparación con Polaris 3) | 76,3% | no disponible |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible, ya que el modelo no es generativo y se evalúa exclusivamente sobre paquetes de orquestador propios.

## Requisitos de hardware

- VRAM estimada: aproximadamente 20 GB en bf16 para el conjunto de modelo base más adaptador.
- GPU recomendadas: NVIDIA con al menos 20 GB de VRAM; encajan A100, H100 y variantes profesionales de gama alta. No se especifican modelos concretos en la información disponible.
- GPU de consumo: no se confirma compatibilidad con RTX 4090 (24 GB) ni con tarjetas de 16 GB; la cifra de 20 GB en bf16 deja poco margen y no se documentan cuantizaciones alternativas.
- Opciones de despliegue: servidor propio `server.py` del repositorio pi-autonoxis-model, con torch, transformers, peft y huggingface_hub. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.
- Nota de despliegue: el adaptador debe cargarse sin fusionar con el modelo base; la fusión en bf16 altera las probabilidades.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento (v9) | Licencia | Estado |
|---|---|---|---|---|---|---|
| Polaris 2 | LoRA de clasificación sobre Nimble-9B | 9B (base) | no disponible | 72% (69/96) | Apache 2.0 | Disponible, superado por Polaris 3 |
| Polaris 3 | LoRA de clasificación sobre Nimble-9B | 9B (base) | no disponible | 77,1% de media por semilla (etiquetas de 3 modelos) | no disponible | Recomendado por el autor |
| Polaris 1 | LoRA de clasificación sobre Nimble-9B | 9B (base) | no disponible | 59% (57/96) | no disponible | Predecesor, compatible con plugins antiguos |
| Vega 1 | Modelo generativo anterior | no disponible | no disponible | no disponible | no disponible | Anterior al enfoque de clasificación |

## Limitaciones y advertencias

- La confianza no está calibrada sobre paquetes reales: cinco errores de la evaluación v9 son inseguros (un `ACCEPT` o `DISPATCH` incorrecto) con confianza igual o superior a 0,99, por lo que el umbral de 0,8 no los detiene.
- La model card recomienda tratar `ACCEPT` como "verificar primero", lo que limita su uso como aprobación automática.
- El modelo ha sido superado por Polaris 3, según el propio autor, y no se recomienda para nuevos despliegues.
- Solo admite inglés, lo que restringe su uso en entornos hispanohablantes.
- No genera texto: cualquier caso de uso que requiera explicaciones o resúmenes necesita otro modelo.
- La convención de llamada debe replicarse exactamente (una pregunta por petición, id `label`, estado `{"packet": ...}`, instrucciones y criterios de `conductor-questions.json`); desviarse de ella degrada las probabilidades.
- El servidor de referencia escucha solo en loopback y no tiene autenticación, por lo que no está pensado para exposición en red.
- Licencia Apache 2.0: permite uso comercial, pero debe conservarse el aviso de licencia y no se ofrece garantía alguna.
- Riesgo de alucinación no aplica en el sentido generativo, pero sí existe riesgo de clasificación errónea con alta confianza, que es la advertencia principal para producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/damianborek/polaris-2
- Modelo base: https://huggingface.co/bespokelabs/Bespoke-Nimble-9B
- Sucesor Polaris 3: https://huggingface.co/damianborek/polaris-3
- Predecesor Polaris 1: https://huggingface.co/damianborek/polaris-1
- Modelo anterior generativo Vega 1: https://huggingface.co/damianborek/vega-1
- Plugin y servidor para Pi: https://github.com/damian87x/pi-autonoxis-model
- Plugin para Claude Code: https://github.com/damian87x/autonoxis-model
- Servidor de referencia: https://github.com/damian87x/pi-autonoxis-model/tree/main/server
- Repositorio de Nimble: https://github.com/bespokelabsai/nimble
