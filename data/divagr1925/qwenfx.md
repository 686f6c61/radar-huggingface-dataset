# divagr1925/QwenFX

## Resumen

QwenFX es un adaptador de pesos publicado por el usuario divagr1925 (bajo el paraguas del proyecto Qwenputer) que no contiene un modelo de lenguaje al uso, sino el estado compilado de una CPU RISC-V sobre la que se ejecuta fx, el agente de programación de Vercel Labs. El repositorio incluye un fichero safetensors disperso con 19,07 millones de pesos bf16 no nulos que codifican 162 capas de una máquina de 4.096 marcos de RAM y 13 unidades de código caliente, junto con el estado de arranque de fx y su binario ELF RV32IM+Zba. El modelo base, Qwen/Qwen3.5-4B, no se redistribuye: se usa sin modificar y actúa como el modelo que fx invoca durante la resolución de tareas.

La propuesta es poco convencional: en lugar de fusionar el circuito en los pesos de Qwen, el autor mantiene dos conjuntos de pesos separados en el mismo proceso y en la misma GPU, de modo que el "chip" (125 MB) se carga junto al modelo base (8,5 GB). Según la model card, fx resolvió 15 de 15 tareas pequeñas de programación verificadas con tests ocultos y abrió cinco pull requests en GitHub de forma autónoma. Es relevante como demostración de ejecución de agentes compilados dentro de un pipeline de inferencia, aunque su naturaleza experimental y su tamaño de repo (0,3 GB) lo alejan de un modelo listo para producción.

No hay información sobre arquitectura del LLM subyacente más allá de que es Qwen3.5-4B; el componente publicado es el circuito compilado, no un transformer entrenado con datos de texto.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Circuito RISC-V compilado en pesos (162 capas, 4.096 marcos de RAM, 13 unidades de código caliente) sobre Qwen3.5-4B como modelo base |
| Parámetros totales | 19,07 M de pesos bf16 no nulos en el fichero del chip; el modelo base Qwen3.5-4B no se incluye |
| Parámetros activos | No aplica (no es un MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | bf16 (pesos del chip); no se documentan otras cuantizaciones |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors disperso (`fx-live-u13-f4096.safetensors`, 124.960.497 bytes) y variante con puente de texto (`fx-live-u13-f4096-text.safetensors`, 129.060.613 bytes); binario ELF RV32IM+Zba (`fx-fastcopy.elf`, 75.606.908 bytes) e `imports.json` |

## Arquitectura y entrenamiento

El componente publicado no es un transformer entrenado con corpus de texto, sino un artefacto de compilación: un fichero safetensors disperso que codifica el circuito de una CPU RISC-V y el estado de arranque del agente fx. El ejecutor v4 del proyecto eleva el circuito desde esos pesos en tiempo de carga. El modelo base Qwen3.5-4B se usa sin cambios y aporta la capacidad de lenguaje; el chip aporta la lógica del agente compilada. No hay datos de entrenamiento, número de tokens, composición del dataset ni procesos de RLHF/DPO documentados, porque no se trata de un modelo entrenado en el sentido habitual.

La innovación técnica destacable es el layout: en lugar de fusionar el circuito en un checkpoint único (que el autor estima en 25-37 GB, mayoritariamente relleno de ceros), se mantienen dos conjuntos de pesos en un mismo proceso y GPU. El host sigue encargándose de renderizar la plantilla de chat, tokenizar, parsear llamadas a herramientas, gestionar el almacén de ficheros y ejecutar las operaciones de git y GitHub; el código de fx se ejecuta íntegramente en el chip. El autor indica que también es posible construir el mismo fichero desde el circuito en Python (`qwenfx.py chip`, unos 3 minutos y 6,4 GB de RAM), con arrays idénticos.

## Capacidades

- Ejecución de un agente de programación (fx de Vercel Labs) compilado como binario RISC-V dentro de los pesos.
- Resolución de tareas de código verificadas con tests ocultos: 15 de 15 tareas pequeñas resueltas según la model card.
- Apertura autónoma de pull requests en GitHub: cinco PRs (#6 a #10) en el repositorio de pruebas fxputer-sandbox.
- Verificación de cada token de chip contra una máquina de referencia, sin errores reportados.
- Puente de texto opcional (`--text`) que transporta el texto de Qwen a través del circuito.
- No se documentan capacidades de visión, audio, tool calling genérico ni razonamiento multi-paso más allá del flujo de agente descrito.

## Casos de uso

- Investigación en ejecución de agentes compilados: reproducir el flujo `qwenfx.py task t1_bug` para estudiar cómo un agente compilado interactúa con un LLM base en el mismo proceso.
- Automatización de resolución de bugs pequeños: el agente recibe una tarea, lee y escribe ficheros a través del host y abre un pull request, adecuado para tareas acotadas con test verificable.
- Docencia y divulgación sobre layouts de pesos: el fichero disperso sirve para explicar la diferencia entre checkpoint fusionado y pesos separados en memoria.
- Pruebas de integración de fx en pipelines de CI: el flujo issue-a-PR documentado en el README de GitHub permite experimentar con revisión automática de cambios.
- Benchmarking de memoria en GPU: con un pico de 10-14 GB en una L4 junto al modelo base, sirve para medir costes de convivencia de dos conjuntos de pesos.
- Reproducibilidad de artefactos: la construcción desde Python (`qwenfx.py chip`) permite verificar que los arrays generados coinciden con los publicados.

## Benchmarks y rendimiento

La model card reporta resultados cualitativos, no métricas estándar de benchmarks de LLM:

| Métrica | Resultado |
|---|---|
| Tareas de código resueltas | 15 de 15 (verificadas con test oculto) |
| Pull requests abiertos autónomamente | 5 (#6 a #10 en fxputer-sandbox) |
| Tokens de chip verificados contra máquina de referencia | Todos correctos, ninguno erróneo |
| Pico de memoria en GPU (L4, tarea en vivo) | 10-14 GB |
| Tiempo de construcción del chip desde Python | ~3 minutos, 6,4 GB de RAM |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni benchmarks equivalentes en la información disponible.

## Requisitos de hardware

- VRAM estimada: 10-14 GB de pico en una GPU L4 durante una tarea en vivo, incluyendo el modelo base Qwen3.5-4B (8,5 GB) y el fichero del chip (125 MB).
- GPU recomendadas: L4 según la model card; no se documentan otras. Por el rango de memoria, cabría esperar compatibilidad con GPUs de 16 GB o más, pero no está confirmado.
- Cabe en GPU de consumo: no confirmado; el pico de 10-14 GB sugiere que una RTX 4090 (24 GB) sería suficiente, pero la información no lo verifica.
- Opciones de despliegue: el flujo documentado usa `uv sync --extra hf` y `hf download` de Hugging Face; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se han identificado en la información proporcionada modelos comparables de la misma categoría (agentes compilados en pesos sobre un LLM base). El modelo base Qwen3.5-4B es la referencia natural, pero no se ofrecen datos comparativos de parámetros, contexto o rendimiento entre ambos.

## Limitaciones y advertencias

- No es un modelo de lenguaje autónomo: requiere Qwen3.5-4B sin modificar y el ejecutor v4 del proyecto para funcionar.
- Naturaleza experimental: 0 descargas y 2 likes en el momento de la consulta; el proyecto depende de un repositorio GitHub externo y de un entorno `uv` concreto.
- El host sigue realizando tokenización, plantilla de chat, parseo de tool calls, almacén de ficheros y operaciones de git/GitHub; el chip no cubre esas funciones.
- No hay información sobre sesgos, alucinación o comportamiento multilingüe del conjunto, porque el componente publicado no es un LLM entrenado.
- La licencia Apache-2.0 cubre el artefacto, pero el ELF y el estado de arranque derivan de fx (Vercel, Apache-2.0); deben respetarse `LICENSE`, `THIRD_PARTY_NOTICES.md` y `NOTICE` en `third_party/fx/`.
- Qwen3.5-4B no se redistribuye en este repositorio; su uso queda sujeto a su propia licencia Apache-2.0.
- Los resultados de 15/15 tareas y 5 PRs provienen de la model card del autor y no han sido verificados de forma independiente en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/divagr1925/QwenFX
- GitHub del proyecto: https://github.com/divagr18/QwenFX
- Mirror en ModelScope: https://www.modelscope.ai/models/Spartan1925/QwenFX
- Qwenputer (proyecto paraguas): https://github.com/divagr18/qwenputer
- fx de Vercel Labs: https://github.com/vercel-labs/fx
- Repositorio de pruebas con los PRs: https://github.com/divagr18/fxputer-sandbox (PRs #6 a #10)
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
