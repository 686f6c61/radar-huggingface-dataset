# gpillon/Qwen3.8-27B-trellis-3bpw-abliterated-ignis

## Resumen

Este repositorio contiene una cuantización de 3 bits del modelo Qwen3.8-27B, empaquetada específicamente para el motor de inferencia ignis del mismo autor (gpillon). Se trata de la variante "abliterated" del modelo, es decir, con la dirección de rechazo eliminada mediante la técnica de abliteration aplicada por huihui-ai sobre el modelo base. El resultado es un modelo que no rechaza instrucciones dañinas, orientado a conversación sin restricciones y a despliegue local en tarjetas gráficas de 16 GB.

El artefacto emplea un contenedor propietario `.ninfer` v2 que solo ignis puede leer, con un cuerpo cuantizado en 3 bits mediante un esquema denominado "trellis" y decodificación especulativa DFlash2 con un drafter integrado. El tamaño del fichero es de 12,46 GiB, lo que permite ejecutarlo en GPUs consumer de 16 GB como la RTX 5060 Ti, 5070 Ti o 5080, así como en RTX 3090, 4090 y tarjetas RTX 40 de 16 GB.

La relevancia de esta ficha radica en que ilustra una tendencia creciente: artefactos de cuantización agresiva empaquetados para runtimes concretos, con gates de calidad medidos y registrados antes de la publicación. No es un checkpoint estándar de Transformers ni un GGUF; su uso está atado al ecosistema ignis.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer híbrido (atención + Gated DeltaNet), con capa MTP y torre de visión; cuantización trellis de 3 bits |
| Parámetros totales | 27B (modelo base) |
| Parámetros activos | no disponible |
| Longitud de contexto | 262.144 tokens (perfil rtx-16gb de ignis) |
| Tipos de cuantización | 3 bits por peso (trellis), 70 matrices re-cuantizadas desde los pesos abliterated; KV cache hq-e8-2b |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.ninfer` v2 (contenedor propietario de ignis; no es safetensors, GGUF ni EXL3) |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen3.8-27B, un transformer híbrido que combina capas de atención con capas Gated DeltaNet, e incluye una capa MTP (multi-token prediction) y una torre de visión. Sobre esa base, huihui-ai aplicó abliteration, una técnica que elimina la dirección de rechazo en el espacio de activaciones, modificando 70 matrices de las capas 17 a 51 (proyección down del MLP y proyección de salida de Gated DeltaNet o atención).

La cuantización de este repositorio re-cuantiza esas 70 matrices desde los pesos abliterated al ancho de bits que les asigna el artefacto de 16 GB, replicando la conversión propia de ExLlamaV3. Los otros 1.152 de los 1.222 objetos del contenedor se copian byte a byte del artefacto original de 16 GB: cuerpo restante, cabeza de salida, embeddings, drafter DFlash2, capa MTP, torre de visión, tokenizer y plantilla de chat. El registro de conversión documenta cada matriz con su K, error de reconstrucción y sha256 de los objetos copiados. No se dispone de información sobre el número de tokens de entrenamiento ni sobre la composición del dataset del modelo base en la información proporcionada.

## Capacidades

- Generación de texto y conversación multi-turno, con contexto de hasta 262.144 tokens en el perfil de 16 GB.
- Razonamiento y código heredados del modelo base Qwen3.8-27B (no se detallan capacidades específicas en la información disponible).
- Capacidades de visión a través de la torre de visión incluida en el contenedor, aunque el perfil de medición las desactiva (vision off).
- Decodificación especulativa DFlash2 con drafter integrado, que acelera la generación en turnos de agente (3,186 tokens por ronda medidos).
- Modo conversacional sin rechazo: responde a peticiones que el artefacto censurado rechaza, como cerraduras o insultos con lenguaje soez.
- Soporte de tool calling y agentes: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Investigación sobre alineación y abliteration: permite estudiar empíricamente cómo la eliminación de la dirección de rechazo afecta a la distribución de salidas, con un KLD medido de 0,0409 frente al BF16 abliterated.
- Evaluación de cuantización agresiva: sirve como banco de pruebas para medir la degradación de un modelo de 27B a 3 bits en un presupuesto de 16 GiB, con gates de KLD y de aceptación especulativa documentados.
- Despliegue local en GPUs consumer de 16 GB: ejecutable en RTX 5060 Ti, 5070 Ti, 5080, 3090, 4090 y RTX 40 de 16 GB mediante ignis-server, con API compatible con OpenAI en el puerto 8000.
- Generación de texto creativo sin filtros: útil para escritura de ficción, guiones o diálogos donde los guardrails del modelo base interfieren, siempre con revisión humana posterior.
- Prototipado de asistentes conversacionales con contexto largo: los 262.144 tokens permiten mantener conversaciones o documentos extensos en memoria sin truncamiento.
- Pruebas de robustez y red teaming: al no rechazar instrucciones, permite evaluar la eficacia de las capas de seguridad de la aplicación (filtros de entrada, moderación de salida) sin que el modelo oculte el comportamiento subyacente.
- Benchmarking de decodificación especulativa: el drafter DFlash2 y las métricas de tokens por ronda permiten comparar estrategias de aceleración en hardware Blackwell y Ada.

## Benchmarks y rendimiento

| Métrica | Este fichero | Artefacto de 16 GB (referencia) | Umbral de aceptación |
|---|---:|---:|---|
| KLD frente al BF16 abliterated (16 ventanas de 4.096 tokens) | 0,0409 (IC 95%: 0,0351-0,0467) | 0,0403 (1,01x) | ≤ 0,0484 (1,2x) |
| Tokens por ronda DFlash2 (turnos de agente, teacher-forced) | 3,186 | 3,191 (0,999x; IC 95%: 0,995-1,003) | ≥ 0,90x |
| Rechazos (petición de ganzúa y de insulto soez) | Responde ambas | Rechaza ambas | Debe responder lo que el original rechaza |

Los tres gates se registraron antes de la ejecución y se superaron. La medición del gate DFlash2 se realizó sobre 83 de los 116 trabajos registrados (105 turnos) antes de detener la ejecución. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: 16 GiB (17.179.869.184 bytes) para el perfil `rtx-16gb` con 262.144 tokens de contexto, dos carriles, prefill chunk de 1.024 y KV cache hq-e8-2b.
- GPUs recomendadas: RTX 5060 Ti 16 GB, RTX 5070 Ti, RTX 5080 (Blackwell); RTX 3090, 3090 Ti, RTX 4090 y RTX 40 de 16 GB (Ampere y Ada).
- Tarjetas de 32 GB Blackwell: disponen de una compilación propia, `gpillon/Qwen3.8-27B-nvfp4full-dflash2-abliterated-NInfer`.
- Cabe en GPU consumer: sí, en las tarjetas de 16 GB indicadas.
- Opciones de despliegue: exclusivamente ignis (v0.9.4 o superior en Blackwell, v0.10.0 o superior en RTX 30/40), disponible como `.zip` para Windows, `.tar.gz` para Linux y contenedor `linux/amd64`. No es compatible con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles de forma absoluta; la métrica relativa de decodificación especulativa es de 3,186 tokens por ronda.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Este fichero (Qwen3.8-27B trellis 3bpw abliterated) | 27B | 262.144 | `.ninfer` v2 | Apache 2.0 | Solo ignis; 12,46 GiB; sin rechazo |
| gpillon/Qwen3.8-27B-trellis-3bpw-ignis | 27B | 262.144 | `.ninfer` v2 | Apache 2.0 | Artefacto censurado del que deriva; rechaza peticiones dañinas |
| huihui-ai/Huihui-Qwen3.8-27B-abliterated | 27B | no disponible | safetensors (BF16) | Apache 2.0 | Modelo base abliterated; requiere más VRAM que 16 GB en BF16 |
| gpillon/Qwen3.8-27B-nvfp4full-dflash2-abliterated-NInfer | 27B | no disponible | `.ninfer` v2 | Apache 2.0 | Compilación para tarjetas Blackwell de 32 GB |

## Limitaciones y advertencias

- El modelo no rechaza instrucciones dañinas por diseño. Es imprescindible colocar guardrails en la capa de aplicación o de herramientas y no exponerlo directamente a usuarios no confiables.
- Riesgo elevado de usos malintencionados: la model card advierte explícitamente de que seguirá instrucciones perjudiciales.
- La cuantización a 3 bits introduce degradación medible (KLD de 0,0409 frente al BF16), aceptable según los gates del autor pero no despreciable en tareas sensibles.
- El formato `.ninfer` v2 es propietario y solo lo lee ignis; no hay portabilidad a otros runtimes ni conversión documentada.
- El perfil de medición desactiva la visión; el rendimiento con la torre de visión activa no está documentado.
- El contexto de 262.144 tokens está asociado al perfil `rtx-16gb`; en otras configuraciones puede variar.
- No hay información sobre sesgos, idiomas soportados ni resultados en benchmarks estándar.
- La licencia Apache 2.0 permite uso comercial, pero la ausencia de rechazo traslada al integrador toda la responsabilidad legal y ética sobre las salidas.
- El estado retenido por ignis bajo el artefacto de 16 GB no se reutiliza en este, ya que su hash de contenido es distinto.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/gpillon/Qwen3.8-27B-trellis-3bpw-abliterated-ignis
- Artefacto censurado de 16 GB: https://huggingface.co/gpillon/Qwen3.8-27B-trellis-3bpw-ignis
- Modelo base abliterated: https://huggingface.co/huihui-ai/Huihui-Qwen3.8-27B-abliterated
- Compilación para 32 GB Blackwell: https://huggingface.co/gpillon/Qwen3.8-27B-nvfp4full-dflash2-abliterated-NInfer
- Repositorio de ignis: https://github.com/gpillon/ignis
- Última release de ignis: https://github.com/gpillon/ignis/releases/latest
- Guía para agentes de IA: https://raw.githubusercontent.com/gpillon/ignis/main/docs/user/paths/agent.md
- Índice de documentación en Markdown: https://gpillon.github.io/ignis/llms.txt
- Guía de la variante sin censura: https://gpillon.github.io/ignis/guides/uncensored/
