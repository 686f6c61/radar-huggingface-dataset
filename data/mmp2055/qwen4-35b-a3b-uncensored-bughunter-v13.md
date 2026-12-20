# mmp2055/qwen4-35b-a3b-uncensored-bughunter-v13

## Resumen

`mmp2055/qwen4-35b-a3b-uncensored-bughunter-v13` es un fine-tune del modelo base `Qwen/Qwen4-35B-A3B`, una arquitectura Mixture-of-Experts (MoE) de Qwen con capacidad de visión y predicción multi-token (MTP). El autor, mmp2055, lo especializa en investigación de seguridad ofensiva y defensiva: bug bounty web y de API, auditoría de contratos inteligentes y competiciones CTF. Se distribuye como un único cuantizado GGUF IQ2_XS de 21,99 GiB que conserva visión y razonamiento.

La relevancia de esta ficha no está en el tamaño, sino en el esquema de cuantización: IQ2_XS se aplica únicamente a las FFN de los expertos MoE, mientras que la atención, los routers, la tabla de embeddings por capa y los expertos compartidos se mantienen a 5-6 bits. Con una media de 3,35 bits por peso, el modelo conserva la capacidad de generar payloads técnicos contextualizados en lugar de degradarse en recitados genéricos, algo habitual en cuantizaciones agresivas.

El modelo está abliterado (sin restricciones de contenido) y entrenado con un corpus de conversaciones multi-turno de seguridad, con soporte de español e inglés y un sesgo hacia prosa en español con payloads y comandos en inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer (base Qwen4-35B-A3B) con visión y MTP |
| Parametros totales | 35B (según denominación del modelo base; no verificado) |
| Parametros activos | A3B (aproximadamente 3B activos, según denominación; no verificado) |
| Longitud de contexto | 32.768 tokens recomendados en la configuración de ejemplo |
| Tipos de cuantizacion | IQ2_XS (media 3,35 bits/peso), BF16 (restore point) |
| Idiomas soportados | Inglés (en), español (es) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp), con mmproj F16 para visión e imatrix para recuantizar |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen4-35B-A3B`, un transformer MoE con predicción multi-token y capacidad de visión (pipeline `image-text-to-text`). Sobre esa base se aplicó un fine-tune con LoRA (herramienta Unsloth según los tags) y posteriormente una abliteración para eliminar rechazos de contenido. La cuantización IQ2_XS se restringe a las FFN de los expertos, dejando atención, routers, embeddings por capa y expertos compartidos a 5-6 bits.

El corpus de entrenamiento se diseñó con cuatro decisiones: conversaciones multi-turno de seguridad de hasta 10 turnos de usuario, construidas a partir de write-ups de HTB CTF, informes públicos de HackerOne, un arsenal de técnicas destilado y metodología de laboratorios de PortSwigger; el 14,4% del corpus incluye bloques de razonamiento (etiquetas think), incluidas las conversaciones de seguridad; el razonamiento matemático se mantiene como minoría (400 ejemplos de OpenThoughts); y se entrenó durante una sola época con pérdida de validación decreciente en ocho evaluaciones sin señales de sobreajuste. El modelo expone control de esfuerzo de razonamiento mediante el parámetro `reasoning_effort` del chat template, con valores `off`, `low`, `high` y `xhigh` (no existe `medium`; el valor por defecto es `high`).

## Capacidades

- Generación de texto y razonamiento con modo thinking configurable (`off`, `low`, `high`, `xhigh`).
- Capacidad de visión mediante el proyector `mmproj-F16.gguf` (pipeline image-text-to-text).
- Investigación de seguridad ofensiva: bug bounty web y de API, pentesting, CTF.
- Auditoría de contratos inteligentes y seguridad blockchain (Solidity, Ethereum, Solana, EVM, DeFi).
- Razonamiento multi-turno en conversaciones de hasta 10 turnos de usuario.
- Soporte bilingüe inglés/español, con sesgo hacia prosa en español y payloads/comandos en inglés.
- Modelo abliterado: sin rechazos de contenido en dominios de seguridad.
- Compatible con llama.cpp, LM Studio y el formato GGUF con chat template Jinja.

## Casos de uso

- **Bug bounty web y de API**: el modelo puede analizar alcances de programas (HackerOne, Bugcrowd, Intigriti, YesWeHack) y proponer vectores de ataque concretos, gracias a su entrenamiento con informes públicos y metodología de PortSwigger.
- **Auditoría de contratos inteligentes**: revisión de código Solidity y detección de vulnerabilidades en protocolos DeFi, con conocimiento de ecosistemas Ethereum, Solana y EVM.
- **Resolución de retos CTF**: con el modo thinking desactivado, el modelo responde directamente con payloads y comandos, lo que resulta más eficiente para retos donde la cadena de razonamiento no aporta valor.
- **Redacción de informes de vulnerabilidad**: con el modo thinking activado, el modelo puede estructurar hallazgos, impacto y pasos de reproducción en un informe técnico.
- **Asistencia en pentesting con visión**: el proyector `mmproj-F16.gguf` permite analizar capturas de pantalla de interfaces web o paneles de administración para identificar superficies de ataque.
- **Automatización de reconocimiento**: integrado vía llama-server con `--jinja`, puede servir como backend de agentes que ejecutan reconocimiento y validación de hallazgos a un ritmo controlado (el prompt recomendado sugiere 1-2 peticiones por segundo).
- **Formación y laboratorios de seguridad**: útil en entornos de práctica (HTB, PortSwigger labs) para explicar técnicas y guiar la explotación paso a paso.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- **VRAM para inferencia**: el GGUF IQ2_XS ocupa 21,99 GiB. Cabe íntegramente en una GPU de 80 GB de VRAM sin flags de offload.
- **Memoria mapeada en disco**: llama.cpp puede mapear el modelo desde disco, de modo que una máquina con 16 GB de RAM puede ejecutarlo paginando lo necesario; el rendimiento dependerá entonces del SSD.
- **Rendimiento pleno**: con 24 GB de RAM o más, el modelo permanece residente y funciona a velocidad completa.
- **BF16 completo**: 105,1 GiB en tres partes; requiere `-cmoe` para mantener expertos en RAM del sistema en una GPU de 80 GB.
- **GPU recomendadas**: A100/H100 de 80 GB para ejecución completa en VRAM; RTX 4090 (24 GB) o similar para ejecución residente del cuantizado IQ2_XS.
- **Despliegue**: llama.cpp (`llama-server` con `--jinja`, `-fa on`, `-ngl 999`), LM Studio (colocando modelo y mmproj en la misma carpeta), y cualquier runtime compatible con GGUF.
- **Latencia y throughput**: no disponibles; dependen del hardware y del almacenamiento en caso de paginación.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| qwen4-35b-a3b-uncensored-bughunter-v13 | 35B MoE (A3B) | 32.768 recomendado | Seguridad ofensiva/defensiva, CTF, smart contracts | Apache 2.0 | GGUF en Hugging Face |
| Qwen/Qwen4-35B-A3B (base) | 35B MoE (A3B) | No disponible | Propósito general, visión, razonamiento | Apache 2.0 | Hugging Face |
| Otros fine-tunes de seguridad sobre Qwen | No disponible | No disponible | Pentesting / CTF | Variable | No disponible |

El modelo base `Qwen/Qwen4-35B-A3B` ofrece capacidades generales sin la especialización en seguridad ni la abliteración. No se dispone de datos de benchmarks que permitan comparar rendimiento entre alternativas.

## Limitaciones y advertencias

- **Contenido sin restricciones**: el modelo está abliterado; puede generar contenido ofensivo o peligroso. Su uso debe limitarse a entornos autorizados (bug bounty con alcance verificado, CTF, laboratorios).
- **Riesgo de alucinación**: como cualquier LLM, puede inventar vulnerabilidades, endpoints o código; los hallazgos deben verificarse manualmente.
- **Sesgo lingüístico**: el corpus está sesgado hacia prosa en español con payloads y comandos en inglés; el prompt de sistema puede sobreescribir este comportamiento.
- **Cuantización agresiva**: IQ2_XS a 3,35 bits/peso puede degradar la precisión técnica en comparación con cuantizaciones mayores (IQ3, Q4); el autor recomienda leer el esquema antes de recuantizar.
- **Control de razonamiento limitado en LM Studio**: solo expone `on`/`off` y el thinking no se activa a través de su API; para control fino es necesario llama.cpp con `--jinja`.
- **Contexto**: la configuración recomendada es de 32.768 tokens; no se especifica la longitud máxima nativa del modelo base.
- **Licencia Apache 2.0**: permite uso comercial, pero el autor no ofrece garantías sobre el comportamiento del modelo abliterado en producción.
- **Parámetros no verificados**: el recuento de parámetros (35B/A3B) proviene de la denominación del modelo y no ha sido verificado.

## Enlaces

- [Hugging Face: mmp2055/qwen4-35b-a3b-uncensored-bughunter-v13](https://huggingface.co/mmp2055/qwen4-35b-a3b-uncensored-bughunter-v13)
- [Modelo base: Qwen/Qwen4-35B-A3B](https://huggingface.co/Qwen/Qwen4-35B-A3B)
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información disponible.
