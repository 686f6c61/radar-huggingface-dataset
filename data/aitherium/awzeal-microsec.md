# Aitherium/awzeal-microsec

## Resumen

`Aitherium/awzeal-microsec` no es un modelo de lenguaje en sentido estricto: es un repositorio de runtime de seguridad y ToolPacks firmados publicado por Aitherium bajo el identificador de Hugging Face de un modelo derivado de `Qwen/Qwen4-35B-A3B`. El repositorio contiene binarios C/WASM/ELF freestanding sin dependencias (zero-libc), concretamente un binario WebAssembly de 13,15 KiB y un ELF estático x86-64 de 14,51 KiB, junto con paquetes `.awpack` firmados con Ed25519 y un playbook `SKILL.md` de configuración de SOC autónomo. La model card indica explícitamente que el repositorio contiene cero ficheros de pesos `.gguf`.

La propuesta técnica es una arquitectura de dos niveles: un nivel 1 de triaje en C freestanding que parsea STIX 2.1, CVE y avisos, clasifica vectores de ataque, sintetiza políticas defensivas iniciales y calcula una prueba de ejecución SHA-256 (FIPS-180-4) en 0,228 ms de media, y un nivel 2 que solo despierta un LLM local de 35B MoE cuando hay escalados CRITICAL verificados. Las políticas generadas deben superar una prueba HTTP en vivo de cinco etapas (RED, PATCH, GREEN) con comprobación anti-trampa mediante IP rotada y regresión de tráfico benigno antes de sellarse y empaquetarse.

El interés actual reside en el patrón de diseño: reducir el coste marginal de barridos masivos de artefactos de amenazas a cero en el nivel 1 y reservar la inferencia cara para los casos críticos. El autor reporta 11.068 artefactos procesados en 2,52 s de tiempo de cómputo (23,0 s extremo a extremo con arranque de VM de CI) y 10,04 s de MTTP medio sobre DGX Spark a 42,5 tok/s en flujo único.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Runtime de seguridad freestanding en C/WASM/ELF; no es un modelo de pesos. El modelo base declarado es `Qwen/Qwen4-35B-A3B` (MoE) |
| Parametros totales | No disponible para este repositorio (sin pesos). El modelo base asociado es de 35B con 3B activos segun su nomenclatura |
| Parametros activos | No disponible (aplicable al modelo base: 3B por la nomenclatura A3B) |
| Longitud de contexto | No disponible en este repositorio; la model card menciona 1M de contexto para el modelo de nivel 2 de la familia |
| Tipos de cuantizacion | No disponible; la familia usa esquemas propietarios PTQ1_0 y PTQ2_A32 en otros repositorios |
| Idiomas soportados | Ingles (`en`) |
| Licencia | `orrl-1.0` (etiquetada como `license: other`); el fichero C fuente `awzeal_microsec.c` se declara Apache-2.0 |
| Formato de pesos | Sin pesos. Binarios WASM (13.466 B) y ELF estático x86-64 (14.856 B), mas paquetes `.awpack` firmados |

## Arquitectura y entrenamiento

El repositorio no contiene un modelo entrenado, sino un runtime de seguridad escrito en un único fichero C de 29.202 bytes (`awzeal_microsec.c`) que compila con `-ffreestanding -nostdlib` y cero bibliotecas compartidas externas. El resultado son dos artefactos: un binario WebAssembly de 13.466 bytes con cero importaciones y un ELF estático de Linux x86-64 de 14.856 bytes sin `PT_INTERP` ni `PT_DYNAMIC`. Cada agente aislado ejecuta triaje sobre cargas STIX 2.1, CVE y avisos, clasifica vectores de ataque, sintetiza políticas defensivas iniciales y produce una prueba de ejecución SHA-256 conforme a FIPS-180-4 dentro del propio binario.

El nivel 2 se activa estrictamente ante escalados CRITICAL verificados y recurre a un MoE local de 35B (`Qwen/Qwen4-35B-A3B` y la familia `AitherZeal-35B v2` PTQ1_0-MoTE). Toda política de firewall o guard generada debe pasar una prueba HTTP en vivo de cinco etapas RED, PATCH y GREEN, que incluye una comprobación anti-trampa con IP de atacante rotada no vista (`127.0.0.1`) y una comprobación de regresión de tráfico benigno, antes de sellarse con Ed25519 (`awseal`) y empaquetarse en bundles `.awpack` firmados mediante `awpatch`. No se documentan datos de entrenamiento, tokens, composición de dataset ni fases de RLHF o DPO, porque no hay entrenamiento de pesos implicado en este repositorio.

## Capacidades

- Triaje de seguridad sobre cargas STIX 2.1, CVE y avisos en agentes aislados sin dependencias externas.
- Clasificación de vectores de ataque y síntesis de políticas defensivas iniciales.
- Cálculo de prueba de ejecución SHA-256 (FIPS-180-4) en el propio binario, con 0,228 ms de tiempo medio de triaje.
- Ejecución en WebAssembly con cero importaciones y en ELF estático x86-64 sin intérprete dinámico.
- Firma y verificación de paquetes mediante Ed25519 (`awseal`) y empaquetado en `.awpack` (`awpatch`).
- Orquestación de SOC autónomo mediante el playbook `SKILL.md`.
- Escalado condicional a un LLM local de 35B MoE solo ante eventos CRITICAL verificados.
- Validación de políticas mediante prueba HTTP en vivo de cinco etapas con comprobación anti-trampa y regresión de tráfico benigno.
- No se documentan capacidades de generación de texto general, visión, audio, tool calling estándar ni razonamiento multilingüe en este repositorio.

## Casos de uso

- Barrido masivo de artefactos de amenazas: el nivel 1 procesa cargas STIX 2.1 y CVE en isolates WASM o procesos ELF con 0,228 ms por triaje, lo que permite barrer miles de artefactos sin coste de API ni arranque de contenedores pesados.
- Defensa perimetral en el edge: los 5.000 isolates WASM desplegados en Cloudflare Workers del informe del autor demuestran un patrón viable para clasificar tráfico y avisos en el borde con 13,15 KiB de huella por agente.
- Automatización de SOC con escalado selectivo: solo los eventos CRITICAL verificados despiertan el MoE local de 35B, lo que reduce el gasto de inferencia frente a enviar cada alerta a un LLM alojado.
- Generación y sellado de parches de firewall: el flujo RED, PATCH y GREEN con comprobación anti-trampa y regresión benigna permite producir políticas verificadas y firmarlas con Ed25519 antes de distribuirlas como `.awpack`.
- Integración en pipelines de CI/CD de seguridad: los 20 runners Ubuntu del informe ejecutan 3.000 procesos ELF dentro de GitHub Actions, lo que sirve como patrón para validar políticas en cada cambio de infraestructura.
- Respuesta a incidentes con MTTP medido: sobre DGX Spark el autor reporta 10,04 s de tiempo medio hasta el parche con 42,5 tok/s y 2,82 s de TTFT medio, adecuado para flujos donde la latencia de parcheo es crítica.
- Auditoría reproducible de ejecuciones: la prueba SHA-256 embebida en el binario permite verificar que cada agente ejecutó el triaje declarado sin depender de un runtime externo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de modelos (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. Los datos de rendimiento publicados por el autor son operativos del runtime:

| Metrica | Valor reportado |
|---|---|
| Tiempo medio de triaje (nivel 1) | 0,228 ms |
| Artefactos procesados en el barrido | 11.068 |
| Tiempo de computo del barrido | 2,52 s |
| Tiempo extremo a extremo con arranque de VM de CI | 23,0 s |
| IDs perdidos | 0 |
| Gasto marginal en API cloud | 0,00 USD |
| MTTP medio en DGX Spark | 10,04 s |
| Throughput en flujo unico (B=1) | 42,5 tok/s |
| TTFT medio | 2,82 s |
| Tamano del binario WASM | 13.466 B (13,15 KiB) |
| Tamano del binario ELF x86-64 | 14.856 B (14,51 KiB) |
| Tamano del fuente C | 29.202 B |

## Requisitos de hardware

- Nivel 1 (runtime de seguridad): sin requisitos de GPU. El binario WASM de 13,15 KiB se ejecuta en cualquier runtime WebAssembly; el ELF estático de 14,51 KiB se ejecuta en cualquier Linux x86-64 sin bibliotecas compartidas.
- Nivel 2 (LLM local de 35B MoE): la model card no detalla requisitos de VRAM para este repositorio. Para el modelo de la familia asociado, el autor reporta 8,81 GiB de GPU (21,93 GiB con PLE) para el flagship de 35B y 148-179 tok/s en RTX 5090.
- GPU recomendadas para el nivel 2: el autor cita DGX Spark para las mediciones de MTTP y RTX 5090 para el flagship de la familia. No se detallan requisitos para A100, H100 ni RTX 4090 en la informacion disponible.
- Cabe en GPU de consumo: el nivel 1 no requiere GPU; para el nivel 2, la cifra de 8,81 GiB de GPU del flagship de la familia es compatible con GPU de consumo de gama alta, aunque este repositorio no lo especifica.
- Opciones de despliegue: runtime WebAssembly para el binario WASM, ejecucion directa del ELF estatico en Linux, Cloudflare Workers Edge y GitHub Actions Ubuntu VMs segun el informe del autor. No se documentan vLLM, llama.cpp, Ollama ni TGI para este repositorio.
- Latencia y throughput: 0,228 ms de triaje medio en nivel 1; 42,5 tok/s en flujo unico y 2,82 s de TTFT medio en nivel 2 sobre DGX Spark.

## Comparativa con modelos similares

No disponible. El repositorio no contiene pesos de modelo, por lo que no es comparable en parametros, contexto o benchmarks con modelos de lenguaje. Como referencia del modelo base declarado, `Qwen/Qwen4-35B-A3B` es un MoE de 35B con 3B activos bajo Apache-2.0, pero la informacion proporcionada no incluye datos de benchmarks de ese modelo ni de alternativas comparables.

## Limitaciones y advertencias

- El repositorio no contiene pesos `.gguf`; no debe tratarse como un modelo de lenguaje descargable pese al pipeline `text-generation` y al campo de modelo base.
- La licencia `orrl-1.0` esta etiquetada como `other`: las condiciones de uso comercial no estan detalladas en la informacion disponible y deben revisarse en el fichero `LICENSE` antes de cualquier despliegue en produccion.
- El fuente C se declara Apache-2.0, lo que introduce una posible discrepancia de licencias entre el codigo y los artefactos empaquetados que conviene aclarar.
- El soporte de idiomas se limita a ingles (`en`).
- Las metricas de rendimiento (0,228 ms, 2,52 s, 10,04 s de MTTP, 42,5 tok/s) son cifras autoinformadas por el autor en la model card y no se han verificado de forma independiente.
- La comprobacion anti-trampa con IP `127.0.0.1` y la prueba HTTP en vivo asumen un entorno de validacion controlado; su comportamiento en redes de produccion con NAT, proxies o balanceadores no esta documentado.
- No se documentan sesgos, tasas de alucinacion ni evaluaciones de robustez del nivel 2 en este repositorio.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta, sin evidencia externa de adopcion.
- La activacion condicional del nivel 2 depende de que la clasificacion CRITICAL del nivel 1 sea correcta; no se documentan tasas de falsos positivos o negativos del triaje.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Aitherium/awzeal-microsec
- Flagship de la familia citado en la model card: https://huggingface.co/Aitherium/AitherZeal-35B-v2-PTQ1_0-MoTE
- Tier 1 Omni 4B: https://huggingface.co/Aitherium/AitherBits-4B-v3-Omni
- Tier 1 Browser y Edge 4B: https://huggingface.co/Aitherium/AitherBits-4B-v2-PTQ1_0
- Tier 2 Orchestrator 35B: https://huggingface.co/Aitherium/AitherZeal-35B-Orchestrator-v2-PTQ1_0-MoTE
- Tier 2 Research 35B con audio: https://huggingface.co/Aitherium/AitherZeal-35B-v2.1-PTQ1_0-MoTE
- Tier 2 Engineer 35B: https://huggingface.co/Aitherium/AitherZeal-35B-Engineer-v1-Mixed
- Proyector de audio: https://huggingface.co/Aitherium/Aither-AudioProj-v3-WhisperSmall
- Run de GitHub Actions citado: https://github.com/Aitherium/awrun/actions/runs/47960898340
- Aither Model Forge: https://app.aitherium.com/forge/models
- Pool de Aitherium: https://aitherium.com/pool
