# FabrykaAI/Wrobel-Cwir-1.7B-v0.3-GGUF

## Resumen

Wrobel-Cwir-1.7B-v0.3-GGUF es la version cuantizada en formato GGUF del modelo SlayerLab/Wrobel-Cwir-1.7B-v0.3, publicado por FabrykaAI (Arkadiusz Słota) el 24 de diciembre de 2026. Se trata de un modelo de lenguaje de 1.728.801.600 parametros (1,73B) con arquitectura hibrida de 24 capas que combina ShortConv y Grouped-Query Attention, disenado como agente autonomo de programacion y uso de herramientas en polaco, con soporte secundario de ingles.

El modelo esta orientado a ejecutarse localmente en entornos como Oh-My-Pi (OMP v19.7.1+), LM Studio o llama-server con modo Jinja, y ha sido entrenado con SFT multi-turno de 32K verificado por ejecucion. Su relevancia actual radica en que ofrece capacidades de tool calling y razonamiento multi-paso en un peso de apenas 1,02-1,72 GiB, lo que permite desplegarlo en portatiles y ejecutar subagentes concurrentes sin GPU dedicada.

La distribucion incluye dos cuantizaciones (Q8_0 y Q4_K_M) con plantilla de chat Jinja embebida que habilita bucles de herramientas compatibles con OpenAI sin flags adicionales del cliente. Requiere un runtime de llama.cpp con soporte LFM3 (release b11960 o superior).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida: 24 capas ShortConv + Grouped-Query Attention (LFM3) |
| Parametros totales | 1.728.801.600 (1,73B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 65.536 tokens (configurado en el ejemplo de serving con `-c 65536`) |
| Tipos de cuantizacion | Q8_0 (1,72 GiB), Q4_K_M (1,02 GiB) |
| Idiomas soportados | Polaco (pl), ingles (en) |
| Licencia | LFM Open License v1.0 (lfm1.0) |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura hibrida de 24 capas que alterna capas ShortConv (convoluciones de estado corto) con capas de Grouped-Query Attention, siguiendo el diseno LFM3 de Liquid AI. Esta combinacion busca reducir el coste computacional de la atencion clasica manteniendo capacidad de modelado de contexto largo. Los pesos originales se distribuyeron en bf16 y se convirtieron a GGUF con llama.cpp release b13561.

El entrenamiento se realizo mediante SFT multi-turno de 32K con verificacion de ejecucion, segun indica la model card del modelo base. La unica modificacion respecto al modelo base en esta version GGUF es el bloque de generacion de la plantilla de chat Jinja: `enable_thinking` por defecto es `false` (emitiendo un prefijo cerrado con etiquetas think) y los argumentos de tool calls en formato JSON se parsean con `fromjson`, lo que permite bucles multi-turno compatibles con OpenAI sin necesidad de flags adicionales en el cliente. No se dispone de informacion sobre numero total de tokens de entrenamiento, composicion del dataset ni uso de RLHF o DPO.

## Capacidades

- Generacion de texto conversacional en polaco e ingles.
- Uso de herramientas y function calling en bucles multi-turno compatibles con la API de OpenAI.
- Razonamiento multi-paso orientado a agentes autonomos de programacion.
- Operacion como agente dentro de Oh-My-Pi (OMP v19.7.1+), con acceso a herramientas como `glob`, `grep` y `task` para subagentes.
- Ejecucion local en LM Studio y llama-server con `--jinja`.
- Modo thinking controlable mediante `enable_thinking` (desactivado por defecto en esta version).
- Parsing nativo de argumentos JSON de tool calls.

## Casos de uso

- Agente de programacion local en repositorios: el modelo puede ejecutarse dentro de OMP en el directorio del proyecto, invocando `glob` y `grep` para inspeccionar codigo y proponer cambios, con la ventaja de que los escaneos quedan acotados al arbol del repositorio.
- Subagentes concurrentes en tareas de `task`: con la cuantizacion Q4_K_M (1,02 GiB) es viable lanzar varias instancias en paralelo en una misma maquina, coordinadas por un agente principal.
- Asistente de tool calling en produccion con backend llama.cpp: la plantilla Jinja embebida parsea argumentos JSON con `fromjson`, permitiendo integrar el modelo tras un endpoint compatible con OpenAI sin adaptadores adicionales.
- Atencion al cliente en polaco con contexto largo: los 65.536 tokens de ventana permiten mantener conversaciones multi-turno extensas con historial de cliente en un modelo de 1,73B ejecutable en portatil.
- Generacion asistida de scripts y automatizacion de tareas de mantenimiento en entornos de desarrollo con presupuesto de VRAM reducido.
- Prototipado de pipelines de agentes en CPU: la cuantizacion Q4_K_M esta pensada para inferencia en CPU, lo que facilita entornos de integracion y pruebas sin GPU.
- Extraccion estructurada y transformacion de datos en polaco mediante function calling, aprovechando el entrenamiento especifico en herramientas para idioma polaco.

## Benchmarks y rendimiento

Los resultados publicados corresponden al modelo base SlayerLab/Wrobel-Cwir-1.7B-v0.3, referenciados en la model card:

| Benchmark | Resultado |
|---|---|
| OMP v19.7.1 held-out decision accuracy | 24,64% -> 62,32% (mejora tras SFT) |
| NARZĘDZIA-PL | 81,25% macro |
| IFEVAL-PL v4 | mencionado, sin cifra en la informacion disponible |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para Q8_0: aproximadamente 1,8-2,0 GiB de pesos mas overhead de contexto KV cache (a 65.536 tokens el overhead puede ser significativo, dependiendo del runtime).
- VRAM estimada para Q4_K_M: aproximadamente 1,1-1,3 GiB de pesos mas overhead de contexto.
- GPU recomendadas: cualquier GPU consumer con al menos 4 GB de VRAM (RTX 3060, RTX 4060, RTX 4090); tambien cabe en iGPU y CPU.
- Cabe en GPU consumer: si, incluso en tarjetas de gama baja y en portatiles; Q4_K_M esta explicitamente orientada a CPU.
- Opciones de despliegue: llama.cpp (release b11960 o superior con soporte LFM3), llama-server con `--jinja`, LM Studio (build reciente con soporte LFM3), Oh-My-Pi (OMP v19.7.1+), `llama-server --n-gpu-layers 99` para descarga completa en GPU.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Wrobel-Cwir-1.7B-v0.3 (GGUF) | 1,73B | 65.536 | LFM Open License v1.0 (comercial <= USD 10M ingresos) | GGUF en Hugging Face |
| SlayerLab/Wrobel-Cwir-1.7B-v0.3 (base) | 1,73B | no disponible en la ficha | LFM Open License v1.0 | Pesos bf16 en Hugging Face |
| Otros modelos polacos de ~1,5-2B orientados a tool use | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes en la informacion proporcionada para construir una comparativa cuantitativa con alternativas equivalentes.

## Limitaciones y advertencias

- Checkpoint experimental de investigacion: el autor indica explicitamente que las salidas y las llamadas a herramientas requieren ejecucion en sandbox y no constituyen asesoramiento profesional.
- Riesgo de alucinacion inherente a un modelo de 1,73B: la precision en tareas fuera del dominio de tool calling en polaco puede degradarse.
- Cobertura linguistica limitada a polaco e ingles; no se garantiza rendimiento en castellano ni en otros idiomas.
- El objetivo de decision en OMP held-out tras SFT es del 62,32%, lo que deja un margen de error considerable en entornos autonomos.
- Licencia LFM Open License v1.0: uso comercial restringido a usuarios o entidades legales con ingresos anuales no superiores a 10 millones de USD (Seccion 5).
- Requiere runtime con soporte LFM3: builds antiguos de LM Studio reportan "unsupported architecture".
- La ventana de 65.536 tokens puede aumentar significativamente el consumo de VRAM por KV cache; no se han publicado cifras exactas de memoria a maxima longitud.
- Al lanzar OMP dentro del directorio del repositorio (y no en `%TEMP%`) se evita que `glob`/`grep` escaneen rutas no acotadas.
- Etiquetas think: el modelo emite un prefijo cerrado con etiquetas think cuando `enable_thinking=false`, comportamiento que puede afectar a clientes que parseen esos marcadores.

## Enlaces

- Modelo GGUF en Hugging Face: https://huggingface.co/FabrykaAI/Wrobel-Cwir-1.7B-v0.3-GGUF
- Modelo base: https://huggingface.co/SlayerLab/Wrobel-Cwir-1.7B-v0.3
- Licencia LFM Open License v1.0: archivo LICENSE incluido en el repo
- Aviso de modificaciones: archivo MODIFIED.txt incluido en el repo
- Atribucion de datos de terceros: archivo THIRD_PARTY_DATA_ATTRIBUTION.md incluido en el repo
