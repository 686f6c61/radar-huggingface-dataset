# jakeatx/qwen3.8-27b-Swift1.5-ATX-8GB-agent-adapter

## Resumen

Este repositorio no contiene pesos de modelo, sino un conjunto de ajustes y scripts listos para usar que conectan agentes de programación locales con el modelo `jakeatx/qwen3.8-27b-Swift1.5-Uncensored-ATX-AI2-8GB`, servido mediante `llama-server` de [llamAmpere](https://github.com/JakeATX/llamAmpere). Lo publica el usuario jakeatx y su función es eliminar la fricción de configuración: instala el modelo, arranca el servidor con el preset adecuado para tarjetas de 8 GB y registra el proveedor en herramientas como pi, OpenCode y Hermes Agent.

El modelo subyacente es un Qwen3.8 de 27.000 millones de parámetros afinado por el mismo autor (variante "Swift 1.5", sin censura, ATX AI2), orientado a tareas de agente de código. El adaptador define una ventana de contexto de 204.800 tokens y hasta 188.416 tokens de salida por respuesta, con niveles de razonamiento mapeados a esfuerzo (`off`, `minimal`, `low`, `medium`, `high`, `xhigh`).

Su relevancia actual radica en que demuestra un caso poco habitual: ejecutar un modelo de 27B con contexto de 200K en una GPU consumer de 8 GB (RTX 30-series) gracias a los tipos de tensor propios de llamAmpere y al preset `8dense`. La licencia es MIT y el repositorio es de código y configuración, no de pesos.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Qwen3.8 de 27B; el adaptador no la detalla) |
| Parámetros totales | 27.000 millones (según el nombre del modelo base) |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 204.800 tokens (preset `8dense` en 8 GB) |
| Tipos de cuantización | no disponible (usa tipos de tensor propios de llamAmpere; no se especifican bits) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | no disponible en este repositorio (no contiene pesos); el modelo base se sirve con `llama-server` de llamAmpere |

## Arquitectura y entrenamiento

Este repositorio es un adaptador de configuración, no un modelo entrenado. No documenta la arquitectura interna del modelo base ni su proceso de entrenamiento (número de tokens, composición del dataset, RLHF/DPO). Lo que sí detalla es la capa de integración: scripts `serve-8gb.sh` y `serve-8gb.ps1` que arrancan `llama-server` con el preset `8dense` (204.800 tokens de contexto en 8 GB), la plantilla de chat del modelo y el razonamiento devuelto por separado.

La innovación técnica destacable es el uso de los tipos de tensor propios de llamAmpere, que impiden cargar el modelo con llama.cpp estándar (las entradas de un clic de llama.cpp y pi en Hugging Face no funcionan con este modelo). Requiere llamAmpere v0.7.1 o superior para tarjetas de 8 GB (el preset `10dense` también funciona en v0.7.0.1). El build de Linux corre en Ubuntu 22.04 o superior con driver NVIDIA R550 o superior e incluye sus propias bibliotecas de CUDA y C++.

## Capacidades

- Agente de programación: configuración lista para pi, OpenCode y Hermes Agent mediante entradas de proveedor en `models.json`, `opencode.json` y `config.yaml`.
- Razonamiento con esfuerzo configurable: niveles `off`, `minimal`, `low`, `medium`, `high` y `xhigh`, mapeados desde los niveles de pensamiento de pi.
- Tool calling: usa el formato estándar de herramientas de OpenAI; la plantilla de chat del servidor lo convierte al formato nativo del modelo.
- Contexto largo: 204.800 tokens de ventana y hasta 188.416 tokens de salida por respuesta (204.800 − 16.384, reservando espacio para pensamiento largo y llamada a herramienta).
- Servidor compatible con API OpenAI en `http://127.0.0.1:8080/v1`, con el modelo expuesto como `atx-swift-27b-8gb`.
- Muestreo recomendado: temperatura 1.0, top-p 0.95, top-k 20, min-p 0.
- Capacidades multilingües, de visión o de audio: no disponible.

## Casos de uso

- Agente de código local en GPU consumer: con una RTX 3070 de 8 GB se puede arrancar el servidor con `atx-serve` y trabajar con `pi` en el proyecto, sin depender de APIs en la nube; el preset `8dense` mantiene 204.800 tokens de contexto.
- Asistencia en refactorizaciones de repositorios grandes: la ventana de 200K permite cargar varios ficheros y el historial de conversación, útil para tareas multi-paso sobre código existente.
- Automatización con tool calling: integrar el endpoint compatible con OpenAI en pipelines internos que necesiten ejecutar herramientas (lectura de ficheros, comandos, tests) mediante el formato estándar de OpenAI.
- Configuración reproducible de entornos de agente: el instalador de un comando (`install.sh` / `install.ps1`) verifica la tarjeta RTX 30-series, descarga el modelo y el adaptador y crea los lanzadores `atx-serve` y `atx-pi-add`, útil para equipos que quieran estandarizar su setup.
- Uso con OpenCode o Hermes Agent: fusionando `opencode/opencode.json` o `hermes/config.yaml` se selecciona `llamampere/atx-swift-27b-8gb`; conviene arrancar el servidor con `--chat-template-kwargs '{"reasoning_effort":"medium"}'` para turnos más rápidos, ya que estas herramientas no eligen esfuerzo de razonamiento.
- Experimentación con modelos sin censura en local: el modelo base es la variante "Uncensored", adecuada para investigación sobre comportamiento del modelo en entornos controlados y aislados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM: el preset `8dense` está pensado para tarjetas de 8 GB; el preset `10dense` para tarjetas de 10 GB.
- GPU: NVIDIA RTX 30-series (el instalador comprueba la tarjeta). El build de Linux requiere Ubuntu 22.04 o superior y driver NVIDIA R550 o superior.
- Consumer GPU: sí, cabe en una RTX 3070 de 8 GB (probado en una instancia alquilada con Ubuntu 22.04 y pi 1.5.2).
- Software: llamAmpere v0.7.1 o superior para 8 GB (v0.7.0.1 admite `10dense`). Si se compila a mano, definir `LLAMA_SERVER=/path/to/llama-server` en `~/.config/atx-8gb/env`.
- Despliegue: `llama-server` de llamAmpere; no es compatible con llama.cpp estándar. Endpoint en `http://127.0.0.1:8080/v1`.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| qwen3.8-27b-Swift1.5-ATX-8GB-agent-adapter (este) | 27B (base) | 204.800 tokens | MIT | Hugging Face; requiere llamAmpere |
| Modelo base jakeatx/qwen3.8-27b-Swift1.5-Uncensored-ATX-AI2-8GB | 27B | no disponible | no disponible | Hugging Face |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento de alternativas comparables en la información proporcionada.

## Limitaciones y advertencias

- Este repositorio no contiene pesos: es solo configuración y scripts; el modelo debe descargarse aparte.
- No funciona con llama.cpp estándar ni con las integraciones de un clic de Hugging Face; requiere llamAmpere v0.7.1 o superior.
- Las entradas de OpenCode y Hermes Agent no han sido probadas por el autor; solo la de pi está verificada.
- Versiones antiguas de pi (se observó en 0.73) limitaban cada respuesta a 32.000 tokens, lo que puede truncar razonamientos largos en el nivel más alto; se recomienda actualizar.
- El modelo base es una variante "Uncensored": puede producir contenido sin los filtros habituales; conviene evaluar riesgos antes de usarlo en producción.
- Sesgos conocidos, riesgo de alucinación y limitaciones de idioma: no disponible.
- Licencia MIT, que permite uso comercial, pero sin garantías explícitas sobre el comportamiento del modelo base.

## Enlaces

- Repositorio del adaptador: https://huggingface.co/jakeatx/qwen3.8-27b-Swift1.5-ATX-8GB-agent-adapter
- Modelo base: https://huggingface.co/jakeatx/qwen3.8-27b-Swift1.5-Uncensored-ATX-AI2-8GB
- llamAmpere: https://github.com/JakeATX/llamAmpere
- pi: https://pi.dev
- OpenCode: https://opencode.ai
- Hermes Agent: https://hermes-agent.nousresearch.com/
