# loom-draft/llmfan46-gemma-4-26B-A4B-it-ultra-uncensored-heretic-loom

## Resumen

Este repositorio no contiene un modelo entrenado por el autor, sino un paquete de despliegue para AMD Loom (un runtime de inferencia orientado a GPU AMD, en particular Strix Halo / gfx1151) que empaqueta el checkpoint GGUF `gemma-4-26B-A4B-it-ultra-uncensored-heretic-Q4_K_M.gguf`, publicado originalmente por `llmfan46`. El paquete ha sido generado con la herramienta `loom-port` (sin LLM en el bucle) y expone programas `.loom`, un `model.json`, tokenizador y configuración, de modo que el modelo pueda servirse con `loom-serve` o Lemonade mediante una API compatible con OpenAI (`/v1/chat/completions`).

El modelo subyacente es una variante "uncensored/heretic" de un Gemma 4 de 26B de parámetros totales con 4B activos (arquitectura MoE, a juzgar por la nomenclatura `26B-A4B`), cuantizado en Q4_K_M. El interés práctico de este repositorio es que permite ejecutar ese GGUF en hardware AMD Strix Halo (Ryzen AI Max+ 395) mediante el stack Loom, algo que otros runtimes no cubren de forma nativa.

Es importante señalar que se trata de un borrador de runtime: el propio autor advierte que las versiones publicadas de `hrx-loom` 0.3.0 y Lemonade aún no pueden servir estos programas y que es necesario compilar `loom-serve` desde un commit concreto. Además, el repositorio tiene 0 descargas y 0 likes, tamaño 0.0 GB y fecha de creación 2026-12-17, por lo que la evidencia disponible sobre su funcionamiento es mínima.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (según nomenclatura `26B-A4B`; detalles internos no disponibles) |
| Parametros totales | 26B (según nombre del modelo) |
| Parametros activos | 4B (según nombre del modelo) |
| Longitud de contexto | 40.960 tokens por petición (límite del preset Loom) |
| Tipos de cuantizacion | Q4_K_M (GGUF) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF empaquetado como programas `.loom` + `weights.loom` |

## Arquitectura y entrenamiento

La arquitectura del modelo subyacente corresponde a la familia Gemma 4 en configuración Mixture-of-Experts con 26B de parámetros totales y 4B activos por token, según la denominación `gemma-4-26B-A4B-it`. No se dispone de información sobre el número de tokens de entrenamiento, composición del dataset, ni sobre si hubo fases de RLHF o DPO en el modelo base ni en el ajuste "ultra-uncensored-heretic" realizado por `llmfan46`.

El repositorio en sí no aporta entrenamiento nuevo: es un artefacto de portabilidad generado por `loom-port` (commit `c78994a957`) contra `ROCm/hrx-system` (commit `4804a0259e`), con backports de runtime. Los programas `.loom` se generan a partir del GGUF sin modificar y se acompañan de `tokenizer.json`, `llm_config.json`, `info.json` y `REPORT.md`. El paquete está pensado para el backend `amdgpu://` con `completion_spin_ns=4294967295` (espera activa de finalizaciones GPU) y `--pool_backing=fixed` (reserva fija del pool de memoria).

## Capacidades

- Generación de texto conversacional mediante API compatible con OpenAI (`/v1/chat/completions`).
- Contexto de hasta 40.960 tokens por petición según el preset de Loom.
- Salida máxima de 4.096 tokens por defecto (`max_tokens` del preset).
- Concurrencia de 1 petición simultánea.
- Tool calling: estado "no determinado" en la model card.
- Razonamiento / modo thinking: estado "no determinado".
- Entrada de imagen: no soportada por Loom (aunque el modelo upstream sí la soporta).
- Entrada/salida de audio: no soportada por Loom (aunque el modelo upstream sí la soporta).
- Decodificación especulativa: no aplicable en este paquete.
- Muestreo (temperature, top_k, seed, penalizaciones): estado "no determinado".
- Capacidades multilingües: no disponibles en la información del repositorio.

## Casos de uso

- Inferencia local en AMD Strix Halo: el paquete está diseñado específicamente para ejecutarse en Ryzen AI Max+ 395 (gfx1151) mediante `loom-serve`, lo que permite desplegar un MoE de 26B/4B activos en un equipo con memoria unificada sin depender de CUDA.
- Servidor de chat compatible con OpenAI: al exponer `/v1/chat/completions`, puede integrarse como backend en aplicaciones existentes que ya consumen la API de OpenAI sin cambios de código en el cliente.
- Prototipado de agentes conversacionales: con 40.960 tokens de contexto por petición es viable mantener historiales largos en conversaciones multi-turno, aunque la concurrencia de 1 petición limita el uso a un único usuario simultáneo.
- Evaluación de modelos sin censura: la variante "ultra-uncensored-heretic" está orientada a investigación sobre comportamiento de modelos con restricciones de seguridad reducidas, útil para estudiar sesgos, negativas y alineación.
- Comparación de runtimes en AMD: el paquete incluye gates de corrección (`golden`, `compare`, `kl`, `agent`, `sampling`, etc.) pensados para contrastar la salida de Loom frente a llama.cpp sobre el mismo GGUF, por lo que sirve como banco de pruebas de fidelidad numérica.
- Despliegue en entornos con requisitos de licencia permisiva: al publicarse bajo MIT, puede integrarse en productos propietarios siempre que se respeten las obligaciones de atribución de la licencia del modelo base (no detalladas aquí).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que las mediciones de rendimiento para Strix Halo "no se han vuelto a medir" y que ninguno de los gates de corrección (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `agent_think_off`, `sampling`, `logits`, `decision`) tiene ejecución registrada.

## Requisitos de hardware

- VRAM/memoria estimada: no disponible en la información proporcionada; el GGUF es Q4_K_M de un modelo de 26B, pero no se indica el tamaño del archivo (el repositorio figura con 0.0 GB).
- GPU objetivo: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151), según la model card.
- Compatibilidad con GPU consumer: el paquete está orientado a Strix Halo con memoria unificada; no se documenta soporte para RTX 4090, A100, H100 ni otras GPU.
- Opciones de despliegue: `loom-serve` (instalado vía `pipx install "hrx-loom[hf]==0.3.0"`), Lemonade (`lemonade pull loom-draft/...`) y `loom-fetch` para descargar el paquete. Se advierte que las versiones publicadas de `hrx-loom` 0.3.0 y Lemonade no pueden servir estos programas y que hay que compilar `loom-serve` desde el commit `c78994a957` de `loom-port` con Bazel.
- Latencia y throughput: no disponibles; la model card indica que las mediciones para Strix Halo no se han vuelto a medir.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Este paquete (Gemma 4 26B-A4B heretic, Loom) | 26B totales / 4B activos | 40.960 tokens (preset Loom) | MIT | Repositorio con 0 descargas, runtime en borrador |
| `llmfan46/gemma-4-26B-A4B-it-ultra-uncensored-heretic-GGUF` | 26B totales / 4B activos | no disponible | no disponible | GGUF upstream del que deriva este paquete |
| Gemma 4 26B-A4B-it (oficial) | 26B totales / 4B activos | no disponible | no disponible | No referenciado en la información disponible |
| llama.cpp como runtime de referencia | no aplica | no disponible | MIT | Usado por la model card como referencia de corrección |

No se dispone de datos de rendimiento comparativo entre estas opciones en la información proporcionada.

## Limitaciones y advertencias

- Runtime en estado de borrador: las versiones publicadas de `hrx-loom` 0.3.0 y Lemonade no pueden servir estos programas; es necesario compilar `loom-serve` desde un commit concreto de `loom-port`.
- Sin evidencia de corrección: todos los gates de la model card aparecen como "not yet re-measured", por lo que no hay verificación registrada de fidelidad frente a llama.cpp.
- Concurrencia limitada a 1 petición simultánea, lo que impide uso multiusuario.
- Salida máxima de 4.096 tokens por defecto y contexto limitado a 40.960 tokens por petición.
- Sin soporte de imagen ni audio en Loom, aunque el modelo upstream sí los soporta.
- Tool calling, razonamiento y muestreo figuran como "no determinado": no se puede asumir su funcionamiento en producción.
- Modelo "uncensored/heretic": las restricciones de seguridad están reducidas deliberadamente, con el consiguiente riesgo de generar contenido inapropiado o dañino; no es adecuado para aplicaciones orientadas al público sin filtros adicionales.
- Riesgo de alucinación no evaluado en la información disponible.
- Idiomas soportados no disponibles.
- Licencia MIT declarada en el repositorio, pero no se detallan las condiciones de la licencia del modelo base Gemma ni del ajuste de `llmfan46`; conviene verificar antes de uso comercial.
- Repositorio con 0 descargas, 0 likes y tamaño 0.0 GB: la integridad y disponibilidad de los pesos no está verificada por la información proporcionada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/loom-draft/llmfan46-gemma-4-26B-A4B-it-ultra-uncensored-heretic-loom
- Modelo base (GGUF): https://huggingface.co/llmfan46/gemma-4-26B-A4B-it-ultra-uncensored-heretic-GGUF
- Herramienta loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/c78994a9570a94d0da032681a66503a79bf138f7
- ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Sitio del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade (instalación): https://lemonade-server.ai/docs/guide/install/
