# macayaven/piguard-controller-clean-v2

## Resumen

PiGuard Controller Clean v2.1 es un ajuste fino (fine-tuning) del modelo `unsloth/gpt-oss-20b-BF16` desarrollado por Carlos Crespo Macaya (`@macayaven`) para la competición White Circle Halo, en la categoría `ft-gpt-oss`. El modelo está especializado en robótica: recibe una especificación verificada de pinout de una Raspberry Pi (generada por su modelo hermano PiGuard Architect) e inspecciona un banco de pruebas virtual, invocando herramientas de verificación deterministas para escribir bucles de control en Python seguros y tolerantes a fallos.

La relevancia del modelo reside en su enfoque de entrenamiento reproducible y sin contaminación de datos: SFT sobre 965 trazas Harmony sin fugas, seguido de un Offline GRPO con 711 grupos de prompts y 5.522 completaciones, y una fusión WARP que combina el 95% del modelo ajustado con el 5% del base. Todo el proceso se completó en 89,33 minutos sobre una única NVIDIA H200.

Arquitectura y tamaño: el modelo hereda la arquitectura del `gpt-oss-20b` (20.914.757.184 parámetros totales según safetensors), con licencia Apache 2.0 y soporte exclusivo para inglés. Su evaluación se realiza en el simulador aislado `VirtualPiBench`, con métricas que superan al modelo profesor `gpt-oss-120b` en varios benchmarks de resolución de tareas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer basada en `gpt-oss-20b` (hereda la del modelo base) |
| Parametros totales | 20.914.757.184 |
| Parametros activos | No disponible (el modelo base `gpt-oss-20b` es MoE, pero no se detalla en la informacion proporcionada) |
| Longitud de contexto | No disponible (el entrenamiento usa `max_length=14336`) |
| Tipos de cuantizacion | No disponible (pesos en BF16 en el repositorio) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (`transformers`) |

## Arquitectura y entrenamiento

El modelo parte de `unsloth/gpt-oss-20b-BF16` (revision `5a6fe4c0c1a86147cb9dc1bb99486e61d12a3c9e`) y se entrena en tres etapas dentro del entorno Halo. La primera etapa (`clean-sft-v2`) aplica LoRA con `r=64`, `alpha=64`, `lr=1.5e-5`, 2,0 épocas y `max_length=14336` sobre 965 trazas Harmony sin fugas de datos. La segunda etapa (`clean-grpo-v2`) usa Offline GRPO con ponderación por probabilidad (`prob_weighted`), normalización de ventaja `z_norm`, `kl_beta=0.08`, LoRA `r=64`, `alpha=128`, `lr=4.0e-6` y 1,5 épocas sobre 711 grupos de prompts y 5.522 completaciones.

La etapa final es una fusión WARP que combina `0.95 * clean-grpo-v2 + 0.05 * unsloth/gpt-oss-20b-BF16`, según la configuración `piguard/configs/controller_clean_v2.yaml`. El entrenamiento completo se realizó con semilla 42, sin solapamiento de prompts con las particiones de evaluación Blind 4049 ni Fresh 4050, y consumió 89,33 minutos en una NVIDIA H200 SXM. El modelo profesor para destilación fue `openai/gpt-oss-120b` servido por Nebius, y la validación se ejecutó en Modal.

## Capacidades

- Generación de bucles de control en Python para robótica sobre Raspberry Pi, con tolerancia a fallos y contratos de parada de emergencia.
- Inspección de un banco de pruebas virtual (`VirtualPiBench`) y llamada a herramientas de verificación deterministas.
- Razonamiento multi-paso con hasta 8 turnos de interacción en la evaluación.
- Soporte de tool calling / function calling para verificación de hardware y timing.
- Capacidad de operar en modo agente dentro de un simulador aislado (`SubprocessSandbox`).
- Especialización en tareas de control de actuadores: dispensador, ventilador, torreta y cintransportadora.
- Idioma: únicamente inglés.

## Casos de uso

- Generación de bucles de control para Raspberry Pi en prototipos de robótica: el modelo recibe un pinout verificado y produce código Python con manejo de parada de emergencia y restricciones de timing, adecuado para iterar rápidamente en el diseño de firmware.
- Validación automatizada de cableado y lógica de actuadores: integrado en un pipeline de CI que ejecuta el código generado contra `VirtualPiBench`, detectando riesgos de hardware antes de energizar componentes reales.
- Asistencia en entornos educativos de robótica: los estudiantes pueden describir un rig virtual y obtener bucles de control funcionales, con la ventaja de que el modelo ha sido entrenado para evitar condiciones de carrera y chatter.
- Pruebas de inyección de fallos: el modelo es capaz de razonar sobre paradas de emergencia y fallos simulados, lo que permite generar escenarios de prueba para sistemas de control tolerantes a fallos.
- Integración en PiGuard Studio como contraparte del modelo Architect: el Controller consume la especificación de pinout generada por el Architect y produce el código de control, formando un flujo de trabajo completo de diseño a implementación.
- Evaluación comparativa de modelos de robótica: sirve como referencia de fine-tuning eficiente (menos de 90 minutos en una H200) para equipos que quieran adaptar `gpt-oss-20b` a dominios de control embebido.
- Generación de código de control para escenarios de múltiples actuadores: aunque su rendimiento en `multi_actuator` de un solo turno es limitado (27,78%), puede usarse en flujos multi-turno donde el modelo inspecciona y corrige iterativamente.

## Benchmarks y rendimiento

Resultados medidos en `SubprocessSandbox`, BF16 con vLLM 0.32.0, `temperature=0.6`, máximo 8 turnos y 3 semillas de decodificación (42, 43, 44):

| Benchmark | Stock 20B | Teacher 120B | Controller Clean v2.1 |
|---|---|---|---|
| Blind 4049 (144 eps) | 9,03% solve (0,109568 obj, 1,39% crit) | 83,33% solve (0,868640 obj, 0,00% crit) | 85,42% solve (0,909612 obj, 0,00% crit) |
| Fresh 4050 (144 eps) | 10,42% solve (0,113261 obj, 0,00% crit) | 80,56% solve (0,865702 obj, 0,69% crit) | 86,11% solve (0,902778 obj, 0,00% crit) |
| OOD `val.jsonl` (64 tareas, semilla 42) | - | - | 79,69% solve (0,867969 obj, 0,00% crit) |
| General 6-Bench Paired (2.566 items, 0 err) | 90,97% | - | 91,54% (+0,57 pp, no inferior) |
| Throughput 1x H200 BF16 (Batch 1 / Conc 16) | 323,68 / 1.991,08 tok/s | - | 323,34 / 2.004,95 tok/s |
| Closed-Loop E2E Handoff (300 eps) | 12,00% (0,67% crit) | - | 67,33% (0,7766 obj, 0,00% crit) |

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 42 GB solo para pesos (20.914.757.184 parámetros × 2 bytes), más overhead de activaciones y caché KV.
- GPU recomendadas: NVIDIA H200 (usada en entrenamiento y evaluación), A100 80 GB, H100 80 GB. Para cuantizaciones de 8 bits o 4 bits no se proporcionan datos en la información disponible.
- No cabe en GPU de consumo convencionales en BF16 (RTX 4090 con 24 GB no es suficiente); se requeriría cuantización, cuyos formatos no se detallan.
- Opciones de despliegue: `transformers` (librería declarada) y vLLM 0.32.0 (usado en la evaluación). No se confirma soporte de llama.cpp, Ollama ni TGI en la información disponible.
- Throughput medido en 1x H200 BF16: 323,34 tok/s con batch 1 y 2.004,95 tok/s con concurrencia 16, prácticamente idéntico al modelo base.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento (Blind 4049) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PiGuard Controller Clean v2.1 | 20.914.757.184 | No disponible | 85,42% solve | Apache 2.0 | Hugging Face |
| `gpt-oss-20b` (stock) | 20B (aprox.) | No disponible | 9,03% solve | Apache 2.0 (heredada) | Hugging Face |
| `gpt-oss-120b` (teacher) | 120B (aprox.) | No disponible | 83,33% solve | Apache 2.0 (heredada) | Hugging Face |

## Limitaciones y advertencias

- El nivel "Dispenser" queda por debajo del profesor 120B: 63,89% en Blind y 66,67% en Fresh, frente a 77,78% y 83,33% del 120B. Los niveles Vent, Turret y Conveyor igualan o superan al 120B.
- El rendimiento E2E en `multi_actuator` de un solo turno es bajo (27,78%); el E2E cerrado depende del contrato explícito de latch de parada de emergencia en el prompt de handoff.
- Evaluado exclusivamente en entornos Linux simulados; el despliegue en una Raspberry Pi física requiere revisión del cableado antes de energizar actuadores.
- Solo soporta inglés, lo que limita su uso en entornos hispanohablantes sin traducción previa.
- Riesgo de alucinación en la generación de código de control: aunque el modelo ha sido entrenado para invocar herramientas de verificación, no se garantiza corrección en todos los pinouts.
- Licencia Apache 2.0 permite uso comercial, pero se debe respetar los términos de la competición Halo y la licencia del modelo base.
- El repositorio ocupa 83,7 GB, lo que implica requisitos de almacenamiento considerables para su descarga y despliegue.

## Enlaces

- [Modelo en Hugging Face](https://huggingface.co/macayaven/piguard-controller-clean-v2)
- [Modelo base unsloth/gpt-oss-20b-BF16](https://huggingface.co/unsloth/gpt-oss-20b-BF16)
- [Competición White Circle Halo](https://github.com/whitecircle/halo)
- [Dataset SFT](https://huggingface.co/datasets/macayaven/piguard-controller-clean-v2-sft)
- [Dataset GRPO](https://huggingface.co/datasets/macayaven/piguard-controller-clean-v2-grpo)
- [Modelo hermano PiGuard Architect](https://huggingface.co/macayaven/piguard-architect-clean-v2)
