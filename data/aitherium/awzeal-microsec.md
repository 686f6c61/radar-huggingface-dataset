# Aitherium/awzeal-microsec

## Resumen

`Aitherium/awzeal-microsec` no es un modelo de lenguaje: es un runtime de triaje de seguridad y un conjunto de ToolPacks firmados, etiquetados en el repositorio de Hugging Face con el pipeline `text-generation` y con el modelo base declarado `Qwen/Qwen4-35B-A3B`. El autor, Aitherium, distribuye en este espacio un binario WebAssembly de 13,2 KiB y un ELF estático de 14,5 KiB, ambos compilados en C freestanding con `-ffreestanding -nostdlib` y sin dependencias externas, junto con el manual de despliegue `SKILL.md` para un SOC autónomo. El repositorio contiene cero ficheros `.gguf` de pesos.

El problema que aborda es el coste de ejecutar miles de agentes defensivos autónomos: en lugar de envolver un runtime de 200 MB en Python o Node por agente y consumir tokens de API en cada alerta, propone una arquitectura de dos niveles. El nivel 1 ejecuta en cada agente aislado el binario de 13 KiB, que parsea cargas STIX 2.1, CVE y avisos de seguridad, clasifica vectores de ataque, sintetiza políticas defensivas iniciales y calcula una prueba de ejecución SHA-256 (FIPS-180-4) en el propio binario. Solo las escalaciones verificadas como CRITICAL despiertan el nivel 2, un MoE local de 35B en GPU.

La relevancia actual es la reducción de coste y superficie de ataque: el autor reporta 11.068 artefactos de amenaza procesados en 2,52 s de tiempo de cómputo (23,0 s de extremo a extremo incluyendo el arranque de máquinas de CI), con 0 identificadores perdidos y 0,00 USD de gasto marginal en API. El repo se creó el 8 de diciembre de 2026 y se actualizó el 24 de diciembre de 2026, con 0 descargas y 1 like en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Runtime en C freestanding (sin libc) compilado a WebAssembly y a ELF estático x86-64; no es un modelo neuronal |
| Parametros totales | no disponible (no es un modelo de pesos) |
| Parametros activos | no disponible (no es MoE; el modelo base declarado, Qwen/Qwen4-35B-A3B, sí es MoE) |
| Longitud de contexto | no disponible (no aplica al runtime; el modelo base declarado se asocia a 1M de contexto según la model card) |
| Tipos de cuantizacion | no disponible (el runtime no tiene cuantización; los modelos de la familia referenciados usan PTQ1_0-MoTE y PTQ2_A32) |
| Idiomas soportados | inglés (`en`) |
| Licencia | orrl-1.0 (etiquetada como `other`); el fuente `awzeal_microsec.c` se declara Apache-2.0 |
| Formato de pesos | WASM de 13,15 KiB (0 imports) y ELF estático x86-64 de 14,51 KiB, ambos sin sección `PT_INTERP` ni `PT_DYNAMIC`; ToolPacks `.awpack` firmados con Ed25519 |

## Arquitectura y entrenamiento

El componente ejecutable es un único fichero C, `awzeal_microsec.c`, de 29.202 bytes, que se compila con `-ffreestanding -nostdlib` y sin bibliotecas compartidas. Se producen dos artefactos: un binario WebAssembly de 13.466 bytes (13,15 KiB) con cero imports y un ELF estático de Linux x86-64 de 14.856 bytes (14,51 KiB) en el que están ausentes las cabeceras `PT_INTERP` y `PT_DYNAMIC`. El runtime incluye de forma interna SHA-256 conforme a FIPS-180-4 para emitir pruebas de ejecución, y su función declarada es el triaje: parsear STIX 2.1, CVE y avisos, clasificar vectores de ataque y sintetizar políticas defensivas iniciales.

El segundo nivel es el de LLM y no vive en este repositorio. El autor declara `Qwen/Qwen4-35B-A3B` como modelo base y referencia su propio `AitherZeal-35B-Orchestrator-v2-PTQ1_0-MoTE`, un MoE de 35B cuantizado en PTQ1_0-MoTE, que solo se activa ante escalaciones CRITICAL verificadas. Cada política generada debe superar una prueba HTTP en vivo de cinco etapas (`RED -> PATCH -> GREEN`) que incluye una comprobación anti-trampa con una IP atacante rotada no vista (`127.0.0.1`) y una comprobación de regresión sobre tráfico benigno; solo entonces se sella con Ed25519 (`awseal`) y se empaqueta en `.awpack` firmados mediante `awpatch`. No se aportan datos sobre el conjunto de entrenamiento ni sobre procesos de RLHF o DPO, porque no hay entrenamiento de modelo en este repositorio.

## Capacidades

- Triaje de seguridad autónomo sobre cargas STIX 2.1, CVE y avisos, con clasificación de vectores de ataque y síntesis de políticas defensivas iniciales.
- Cálculo de pruebas de ejecución SHA-256 (FIPS-180-4) dentro del propio binario para trazabilidad de cada ejecución.
- Ejecución aislada por agente: un proceso WASM o ELF por artefacto analizado, sin runtime de Python o Node y sin bibliotecas compartidas.
- Sellado criptográfico con Ed25519 (`awseal`) y empaquetado de parches en bundles `.awpack` firmados (`awpatch`/`awpack`).
- Enrutado en dos niveles: solo las escalaciones CRITICAL verificadas invocan el MoE local de 35B del nivel 2.
- Validación de políticas con prueba HTTP en vivo de cinco etapas, incluyendo comprobación anti-trampa con IP atacante rotada y regresión de tráfico benigno.
- Ejecución sobre WebAssembly genérico y sobre Linux x86-64 estático, lo que permite despliegue en edge (Cloudflare Workers) y en máquinas virtuales de CI.
- Soporte documental en inglés únicamente.

## Casos de uso

- Despliegue masivo en edge para triaje de alertas: el binario WASM de 13,15 KiB se ejecuta en cientos o miles de isolates de Cloudflare Workers sin contenedor ni runtime de terceros; el autor reporta 5.000 isolates WASM procesando parte de un barrido de 11.068 artefactos.
- Barridos de artefactos en pipelines de CI: un proceso ELF de 14,51 KiB por artefacto dentro de máquinas virtuales de GitHub Actions permite analizar repositorios o feeds de vulnerabilidades sin instalar dependencias; el autor reporta 3.000 procesos en 20 VM Ubuntu.
- SOC autónomo en nodos locales: sobre hardware como DGX Spark se combinan 3.068 procesos ELF del nivel 1 con el MoE local de 35B del nivel 2, invocado solo ante CRITICAL verificados, con una MTTP media declarada de 10,04 s.
- Redacción y sellado de políticas de cortafuegos: las políticas sintetizadas por el runtime pasan por una prueba en vivo `RED -> PATCH -> GREEN` de cinco etapas antes de sellarse con Ed25519, lo que permite generar reglas auditables y verificadas antes de aplicarlas a producción.
- Distribución de parches firmados a flota: los bundles `.awpack` sellados con `awseal` y empaquetados con `awpatch` permiten propagar parches con cadena de confianza Ed25519 a agentes distribuidos, evitando canales no autenticados.
- Enrutamiento por severidad para control de coste: mantener el nivel 1 a 0,00 USD de gasto en API y reservar la GPU de 35B para escalaciones CRITICAL reduce el gasto en inferencia sobre alertas rutinarias.
- Validación anti-regresión de cambios de seguridad: la etapa de regresión con tráfico benigno y la comprobación con IP atacante rotada permiten detectar políticas que solo funcionan contra el ataque conocido y no generalizan.
- Uso embebido en entornos restringidos: al ser ELF estático sin `PT_INTERP` ni `PT_DYNAMIC`, puede ejecutarse en sistemas mínimos o de solo lectura donde no hay libc disponible.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de modelos (MMLU, HumanEval, GSM8K u otros) en la información disponible, porque el repositorio no contiene pesos de modelo. Sí se incluyen métricas operativas del runtime, recogidas en la model card:

| Metrica | Valor reportado |
|---|---|
| Artefactos de amenaza procesados en el barrido de referencia | 11.068 |
| Distribucion del barrido | 5.000 isolates WASM en Cloudflare Workers edge, 3.000 procesos ELF en 20 VM Ubuntu de GitHub Actions, 3.068 procesos ELF locales |
| Tiempo de computo del barrido de nivel 1 | 2,52 s |
| Tiempo extremo a extremo del barrido | 23,0 s (incluye arranque de VM de CI) |
| Identificadores perdidos | 0 |
| Gasto marginal en API durante el nivel 1 | 0,00 USD |
| Tiempo medio de triaje por binario | 0,228 ms |
| MTTP media en DGX Spark (nivel 2 local) | 10,04 s |
| Throughput de generacion (B=1, un solo flujo) | 42,5 tok/s |
| TTFT medio | 2,82 s |

## Requisitos de hardware

- Nivel 1 (runtime): sin requisitos de VRAM. El binario WASM de 13,15 KiB (0 imports) y el ELF estático de 14,51 KiB se ejecutan en CPU, en edge (Cloudflare Workers) y en máquinas virtuales estándar de CI.
- Nivel 2 (modelo base declarado `Qwen/Qwen4-35B-A3B` y la variante `AitherZeal-35B-Orchestrator-v2-PTQ1_0-MoTE`): la model card cita 8,81 GiB de memoria de GPU y entre 148 y 179 tok/s en RTX 5090 para la variante cuantizada; también cita 12-32 GB de GPU como rango de destino del nivel 2.
- Hardware de referencia del autor: DGX Spark para el par nivel 1 + nivel 2 completo, con 42,5 tok/s y 2,82 s de TTFT medio.
- Cabe en GPU de consumo: sí, según los datos declarados, en tarjetas con 12-32 GB como la RTX 5090 cuando se usa la cuantización PTQ1_0-MoTE.
- Opciones de despliegue del nivel 1: cualquier runtime WebAssembly (por ejemplo V8/Cloudflare Workers) y cualquier kernel Linux x86-64 con soporte de ELF estático; no requiere contenedores, Python, Node ni bibliotecas compartidas.
- Opciones de despliegue del nivel 2: no se especifican en la información disponible; la model card solo menciona ejecución local en GPU y el manifiesto de pesos declarado (CUDA/GGUF/MoTE).
- Latencia y throughput: 0,228 ms de triaje por binario en nivel 1; 42,5 tok/s en B=1, 2,82 s de TTFT y 10,04 s de MTTP media en nivel 2 sobre DGX Spark.

## Comparativa con modelos similares

No se dispone de proyectos equivalentes con medidas comparables en la información proporcionada. Se compara con los modelos de la misma familia citados en la model card, con la advertencia de que ninguno cumple la misma función que este runtime:

| Proyecto | Tipo | Parametros | Contexto | Rendimiento declarado | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `Aitherium/awzeal-microsec` | Runtime de triaje (WASM/ELF) + ToolPacks | no aplica (13,15 KiB WASM / 14,51 KiB ELF) | no aplica | 0,228 ms por triaje; 11.068 artefactos en 2,52 s | orrl-1.0 (`other`); fuente Apache-2.0 | Hugging Face, 0 descargas, 1 like |
| `Aitherium/AitherZeal-35B-Orchestrator-v2-PTQ1_0-MoTE` | LLM MoE cuantizado | 35B (activos no detallados) | 1M | 148-179 tok/s en RTX 5090; 8,81 GiB de GPU | no disponible | Hugging Face |
| `Aitherium/AitherCore-14B-Hadamard-PTQ2_A32` | LLM denso cuantizado con visión y audio | 14B | no disponible | 42,45 tok/s en RTX 5070 Laptop (batch=1) | no disponible | Hugging Face |
| `Aitherium/AitherBits-4B-v3-Omni` | LLM multimodal para edge | 4B | no disponible | 41,25-84,38 tok/s en RTX 5070 | no disponible | Hugging Face |

## Limitaciones y advertencias

- No contiene pesos de modelo: el repositorio tiene 0,0 GB de tamaño y cero ficheros `.gguf`. Quien busque un modelo de `text-generation` descargable debe acudir a las variantes de la familia enlazadas por el autor. El pipeline declarado en Hugging Face (`text-generation`) no se corresponde con el contenido.
- Licencia no estándar: `orrl-1.0` se etiqueta como `other` y se remite a un fichero `LICENSE` del repositorio. Las condiciones de uso comercial no se detallan en la información disponible y deben revisarse antes de cualquier despliegue en producción. El fuente C se declara Apache-2.0, pero la licencia del código no cubre necesariamente los bundles `.awpack` ni las demás piezas.
- Idioma único: la model card declara únicamente inglés (`en`); no se documenta capacidad multilingüe para los textos de triaje ni para las políticas generadas.
- Datos de rendimiento no reproducibles de forma independiente: las métricas de 11.068 artefactos, 2,52 s de cómputo y 10,04 s de MTTP las publica el propio autor; no se incluyen scripts de reproducción ni metodología de medición detallada en la información disponible.
- Superficie de confianza: la seguridad del sistema depende de la firma Ed25519 (`awseal`) y de la validación en vivo de las políticas. Quien ejecute los binarios en un SOC debe verificar cadenas de firma y la clave pública correspondiente; no se detalla la gestión de claves.
- Dependencia de un nivel 2 local: sin el MoE de 35B desplegado, las escalaciones CRITICAL no pueden sintetizarse ni validarse por la vía completa descrita.
- Prueba anti-trampa con `127.0.0.1`: la comprobación contra una IP atacante rotada citada en la documentación usa `127.0.0.1`, lo que implica un entorno de pruebas local; no se especifica el comportamiento en despliegues reales con tráfico externo.
- Riesgo de alucinación: no es aplicable al binario de triaje, que ejecuta reglas y SHA-256, pero sí al nivel 2 cuando sintetiza políticas contra el guard de regresión en tráfico benigno.
- Sin resultados de benchmarks estándar: no hay MMLU, HumanEval ni GSM8K propios; la evaluación se limita a métricas de tiempo y coste del barrido de triaje.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Aitherium/awzeal-microsec
- Modelo base declarado: https://huggingface.co/Qwen/Qwen4-35B-A3B
- `Aitherium/AitherZeal-35B-Orchestrator-v2-PTQ1_0-MoTE`: https://huggingface.co/Aitherium/AitherZeal-35B-Orchestrator-v2-PTQ1_0-MoTE
- `Aitherium/AitherZeal-35B-Engineer-v1-Mixed`: https://huggingface.co/Aitherium/AitherZeal-35B-Engineer-v1-Mixed
- `Aitherium/AitherCore-14B-Hadamard-PTQ2_A32`: https://huggingface.co/Aitherium/AitherCore-14B-Hadamard-PTQ2_A32
- `Aitherium/AitherCore-8B-Hadamard-PTQ2_A32`: https://huggingface.co/Aitherium/AitherCore-8B-Hadamard-PTQ2_A32
- `Aitherium/AitherCore-3B-Hadamard-PTQ2_A32`: https://huggingface.co/Aitherium/AitherCore-3B-Hadamard-PTQ2_A32
- `Aitherium/AitherBits-4B-v3-Omni`: https://huggingface.co/Aitherium/AitherBits-4B-v3-Omni
- `Aitherium/AitherBits-4B-v2-PTQ1_0`: https://huggingface.co/Aitherium/AitherBits-4B-v2-PTQ1_0
- `Aitherium/Aither-AudioProj-v3-WhisperSmall`: https://huggingface.co/Aitherium/Aither-AudioProj-v3-WhisperSmall
- Run de CI citado (`awrun` #47960898340): https://github.com/Aitherium/awrun/actions/runs/47960898340
- Recibos Omni: https://omni.a30.run/
- Blog de Aitherium sobre consolidación de spine y halting de world model: https://blog.aitherium.com/blog/sleep-wake-spine-consolidation-and-world-model-halting/
- Aither Model Forge: https://app.aitherium.com/forge/models
