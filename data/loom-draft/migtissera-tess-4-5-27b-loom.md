# loom-draft/migtissera-Tess-4.5-27B-loom

## Resumen

`loom-draft/migtissera-Tess-4.5-27B-loom` es un paquete de despliegue para el runtime Loom (ecosistema ROCm/AMD) generado a partir del checkpoint GGUF sin modificar `migtissera/Tess-4.5-27B-GGUF` (cuantización Q4_K_M). No es un modelo nuevo ni un fine-tune: es un artefacto de portabilidad que traduce el GGUF original a programas `.loom` y una tarjeta `model.json`, generados con la herramienta `loom-port` (sin LLM en el bucle).

Su relevancia es de infraestructura, no de modelado: permite servir Tess-4.5-27B sobre GPUs AMD Strix Halo con el stack Loom, con mejoras medidas de prefill de hasta un +44 % frente a llama.cpp ROCm en documentos de 2k tokens, a cambio de un decode prácticamente equivalente (+1-2 % en contexto corto, -4 % a 32k). El paquete está marcado explícitamente como **draft runtime**: requiere una build concreta de `loom-serve` desde el commit `85a695125d` de `loom-port`, y ni `hrx-loom` 0.3.0 publicado ni Lemonade pueden servirlo todavía.

El modelo subyacente es un transformer denso de 27B parámetros con licencia MIT, contexto servido de 40.960 tokens por petición y salida máxima de 4.096 tokens en el preset. El repo tiene 68 descargas y 0 likes en el momento de la consulta, y un tamaño de repo de 0,0 GB (los pesos se descargan aparte mediante `loom-fetch`).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (no se especifica variante en la informacion disponible) |
| Parametros totales | 27B (segun nombre del modelo base) |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | 40.960 tokens por peticion (limite del preset Loom) |
| Tipos de cuantizacion | Q4_K_M (GGUF de origen); el paquete Loom sirve ese preset |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | Programas `.loom` + `model.json` (generados desde GGUF Q4_K_M) |
| Modelo base | migtissera/Tess-4.5-27B-GGUF |
| Tokens maximos de salida | 4.096 (preset `max_tokens`) |
| Concurrencia | 1 peticion concurrente |
| API | OpenAI-style `/v1/chat/completions` |
| Runtime | Loom (`loom-serve` desde `loom-port` 85a695125d, hrx-system `cffb8e5`) |
| Acelerador objetivo | AMD Strix Halo (amdgpu) |

## Arquitectura y entrenamiento

La informacion disponible no describe la arquitectura interna del modelo base Tess-4.5-27B ni su proceso de entrenamiento: no hay datos sobre número de tokens, composición del dataset, ni si hubo RLHF, DPO u otras fases de alineamiento. Lo único verificable es que se trata de un checkpoint de 27B parámetros en formato GGUF con cuantización Q4_K_M, servido por Loom a través de kernels generados.

La innovación técnica del paquete no está en el modelo sino en el runtime: `loom-port` compila el GGUF a programas `.loom` con kernels específicos para AMD, y el preset incluye dos ajustes relevantes de despliegue: `completion_spin_ns=4294967295` (espera activa de finalizaciones de GPU, que consume CPU mientras hay trabajo en vuelo) y `--pool_backing=fixed` (reserva el pool de memoria por adelantado en lugar de crecimiento elástico). No hay cabeza MTP en el GGUF ni drafter publicado para este modelo exacto, por lo que la decodificación especulativa no está disponible.

## Capacidades

- Generación de texto conversacional vía API compatible con OpenAI (`/v1/chat/completions`).
- Contexto largo: hasta 40.960 tokens por petición, con rendimiento de prefill medido hasta documentos de 32k tokens.
- Tool calling: no determinado en la model card del paquete.
- Razonamiento / modo thinking: no determinado (no se confirma soporte de etiquetas think ni de control de esfuerzo de razonamiento).
- Sampling: no determinado.
- Entrada de imagen: no soportada por Loom, aunque el modelo upstream sí la soporta según la model card.
- Entrada/salida de audio: no aplicable.
- Concurrencia: limitada a 1 petición simultánea en el preset.
- Decodificación especulativa: no aplicable (sin MTP head ni drafter).
- Idiomas: no disponible.

## Casos de uso

- Servicio de chat local en hardware AMD Strix Halo: desplegar un asistente conversacional de 27B en un equipo con GPU integrada AMD usando `loom-serve` o Lemonade, aprovechando el prefill rápido para prompts largos y asumiendo un decode de ~13 tok/s.
- Procesamiento de documentos largos en local: el prefill de 478-500 tok/s en documentos de 1k-8k tokens y 298 tok/s a 32k lo hace adecuado para resumir, extraer datos o responder preguntas sobre contratos, informes o documentación técnica de decenas de miles de tokens en una sola petición.
- Evaluación comparativa de runtimes: el paquete incluye metodología y datos de benchmark frente a llama.cpp ROCm (`llamacpp-rocm/b1412`) sobre el mismo GGUF, por lo que sirve como banco de pruebas reproducible para medir el rendimiento de Loom en Strix Halo.
- Prototipado de pipelines RAG con contexto amplio: ventana de 40.960 tokens y API OpenAI permiten integrarlo con frameworks cliente existentes sin adaptadores, aunque la concurrencia de 1 petición limita el uso a entornos de desarrollo o un solo usuario.
- Inferencia privada sin salida de datos: al ejecutarse íntegramente en local sobre GPU AMD con licencia MIT, encaja en escenarios con requisitos de soberanía de datos donde no se puede usar API en la nube.
- Base para portar otros GGUF a Loom: el flujo `loom-port` + `loom-fetch` documentado aquí es replicable para otros checkpoints, útil para equipos que quieran evaluar el stack antes de que haya releases estables.
- Generación de texto de propósito general con salida acotada: el preset limita la salida a 4.096 tokens, suficiente para respuestas de chat, clasificación, extracción estructurada y redacción de correos o informes breves.

## Benchmarks y rendimiento

Rendimiento medido en runners AMD DevLab Dispatch Strix Halo a 85 W, frente a llama.cpp ROCm `llamacpp-rocm/b1412` con el mismo GGUF, mismos prompts y sin barrido de tuning en ninguno de los dos motores. Medianas de 3 sesiones.

| Metrica | Loom | Margen vs mejor llama.cpp | % de roofline |
|---|---|---|---|
| Decode tok/s, prompt corto | 13,5 | +2 % | no calculado |
| Decode tok/s, contexto 2k | 13,2 | +1 % | no calculado |
| Decode tok/s, contexto 32k | 11,0 | -4 % | no calculado |
| Prefill tok/s, documento 1k | 478,4 | +42 % | no calculado |
| Prefill tok/s, documento 2k | 498,8 | +44 % | no calculado |
| Prefill tok/s, documento 8k | 499,7 | +43 % | no calculado |
| Prefill tok/s, documento 16k | 422,3 | +25 % | no calculado |
| Prefill tok/s, documento 32k | 298,3 | -4 % | no calculado |
| 4 streams, decode agregado tok/s | no medido | no medido | no aplicable |
| Decodificacion especulativa, tokens aceptados | no aplicable | no aplicable | no aplicable |

Notas de metodología: los márgenes dentro de ±3 % se consideran empate (ruido del mismo runner); Loom se cronometra en cliente y llama.cpp en servidor; llama.cpp se lanzó con `-ngl 99 -cram 0 -c 65536 -np 1`; la medición se realizó el 2026-12-20 en el runner X2-LA03-S01-D05 con Linux.

No se han publicado resultados de benchmarks de calidad del modelo (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; un GGUF Q4_K_M de 27B ocupa aproximadamente 16-17 GB de pesos, más el pool de memoria del preset (reservado por adelantado con `--pool_backing=fixed`) y la caché KV para hasta 40.960 tokens.
- GPU objetivo: AMD Strix Halo (APU con memoria unificada), validada en runners AMD DevLab Dispatch a 85 W.
- GPU NVIDIA (A100, H100, RTX 4090): no soportadas por este paquete, que apunta al backend `amdgpu://` de Loom.
- Cabe en GPU de consumo: sí, en el sentido de que Strix Halo es hardware de consumo/prosumer con memoria unificada; no hay datos de ejecución en GPUs discretas de consumo.
- Opciones de despliegue: Lemonade (`lemonade pull loom-draft/migtissera-Tess-4.5-27B-loom`) y `loom-serve` directo. **Advertencia**: las builds publicadas de `hrx-loom` 0.3.0 y Lemonade no pueden servir estos programas; hay que compilar `loom-serve` desde el commit `85a695125d` de `loom-port` con `bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`.
- Latencia y throughput: decode de 11,0-13,5 tok/s según contexto; prefill de 298-500 tok/s según longitud del documento, medidos a 85 W.
- Concurrencia: 1 petición simultánea en el preset.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento relevante | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| migtissera/Tess-4.5-27B-GGUF (base) | 27B | no disponible | Referencia de calidad del paquete Loom; sirve en llama.cpp | MIT | Hugging Face, GGUF Q4_K_M |
| Este paquete (Loom) | 27B | 40.960 tokens (preset) | Prefill +42-44 % vs llama.cpp ROCm en 1k-8k; decode ~igual | MIT | Hugging Face, requiere build draft de `loom-serve` |
| llama.cpp ROCm (b1412) sirviendo el mismo GGUF | 27B | 65.536 configurado en el benchmark | Base de comparación; decode ligeramente superior a 32k (+4 %) | MIT (runtime) | Ampliamente disponible |

No se dispone de datos de benchmarks de calidad que permitan comparar Tess-4.5-27B con otros modelos de 27B de la misma categoría.

## Limitaciones y advertencias

- **Estado draft del runtime**: el paquete no funciona con `hrx-loom` 0.3.0 publicado ni con Lemonade; exige compilar `loom-serve` desde un commit concreto de `loom-port`. No es apto para producción sin esa build.
- **Correctitud no verificada**: las cuatro puertas de validación (`kernel_tests`, `golden`, `compare`, `kl`) figuran como "no evidence" en la model card. No hay confirmación de que las salidas coincidan con la referencia de llama.cpp ni de fidelidad numérica frente a la matemática exacta del modelo.
- **Concurrencia de 1 petición**: el preset solo admite una petición simultánea, lo que descarta uso multiusuario sin cambios en el despliegue.
- **Salida limitada a 4.096 tokens**: puede truncar respuestas largas o generaciones de código extensas.
- **Sin decodificación especulativa**: no hay MTP head ni drafter, por lo que no se puede acelerar el decode con esa técnica.
- **Sin entrada de imagen en Loom**: aunque el modelo upstream la soporta, el runtime Loom no la implementa.
- **Capacidades sin determinar**: tool calling, modo thinking, control de esfuerzo de razonamiento y parámetros de sampling aparecen como "not determined"; no deben asumirse en producción.
- **Rendimiento en contexto muy largo**: a 32k tokens el margen frente a llama.cpp es negativo (-4 % tanto en decode como en prefill).
- **Hardware restringido**: solo validado en AMD Strix Halo; no hay datos para otras GPUs AMD ni NVIDIA.
- **Sesgos y alucinaciones**: no hay información publicada sobre sesgos, tasas de alucinación ni evaluación multilingüe del modelo base.
- **Licencia MIT**: permisiva para uso comercial, pero el aviso de draft runtime y la ausencia de validación de correctitud son caveats operativos, no legales.

## Enlaces

- Paquete Loom en Hugging Face: https://huggingface.co/loom-draft/migtissera-Tess-4.5-27B-loom
- Modelo base GGUF: https://huggingface.co/migtissera/Tess-4.5-27B-GGUF
- Repositorio ROCm/hrx-system (Loom): https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/85a695125d5336f3c8181ad08d9732ee4263f94f
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade Server (instalación): https://lemonade-server.ai/docs/guide/install/
- Ejecución de benchmark (DevLab Dispatch run 50590052068): https://github.com/loom-fun/loom-port/actions/runs/50590052068
