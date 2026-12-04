# aexol/Qwen4-35B-A3B-HYPERFLARE-TP2

## Resumen

Qwen4-35B-A3B-HYPERFLARE-TP2 es un núcleo de inferencia preparado (prepared core) del modelo Qwen4-35B-A3B, un transformer de tipo Mixture-of-Experts (MoE) con 35.000 millones de parámetros totales y aproximadamente 3.000 millones activos por token, según la nomenclatura del checkpoint original. Lo publica el usuario aexol dentro del ecosistema Hyperflare, un motor de serving que empaqueta los pesos en un formato firmado y reproducible como grafos CUDA capturados, en lugar de un checkpoint convencional de Hugging Face.

El repositorio no contiene pesos cargables por Transformers, vLLM o llama.cpp: es un artefacto de despliegue específico para dos GPUs NVIDIA Blackwell de clase SM120 (gb202), con paralelismo tensorial de tamaño 2, cuantización NVFP4 heredada del checkpoint base y una tabla PLE (n-gram embedding) de 20,5 GB en FP8 almacenada en RAM del host. El modelo base es local-inference-lab/Qwen4-35B-A3B-NVFP4, del que se declara una ventana de contexto de 1.048.576 tokens, vocabulario de 248.320 entradas y modo thinking habilitado por defecto.

Su relevancia es acotada pero concreta: documenta un caso real de empaquetado y cualificación de un MoE grande en un motor de inferencia alternativo, con mediciones de throughput (233 tok/s con concurrencia 1 y 1.253 tok/s con concurrencia 8 en dos RTX PRO 6000 Blackwell) y una lista explícita de lo que no está validado (decodificación especulativa desactivada, contexto largo no ejercitado, torre de visión sin preparar). Es, por tanto, más útil como referencia de ingeniería de despliegue que como modelo listo para producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE), según tag `qwen4_moe`; núcleo empaquetado como grafos CUDA capturados por Hyperflare |
| Parámetros totales | 35B declarados en el nombre; el payload de pesos por rango verificado es de 13.380.515.229 B (≈13,4 GB) y el metadato del core 15.171.178 B |
| Parámetros activos | ≈3B (nomenclatura A3B del checkpoint base) |
| Longitud de contexto | 1.048.576 tokens (declarada, no ejercitada) |
| Tipos de cuantización | NVFP4 en los pesos del checkpoint base; tabla PLE compartida en FP8 con una escala por tabla; tag adicional `8-bit` |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `safetensors` empaquetado como core Hyperflare firmado (no cargable por Transformers, vLLM ni llama.cpp); biblioteca `flare` |

Otros datos técnicos declarados: vocabulario de 248.320 tokens, concurrencia preparada de 8, chunk de prefill de 4.096 tokens, despliegue `gb202-tp2` (2 rangos, SM120), tabla PLE de 20.480.458.752 B con 160.003.584 filas, firma con clave de desarrollo local `f44ed29c…d9c0aeb` en el namespace `local-development`.

## Arquitectura y entrenamiento

El checkpoint base es un MoE de la familia Qwen4 con 35B parámetros totales y 3B activos, cuantizado a NVFP4 por local-inference-lab. Sobre ese material, aexol construye un «prepared core» mediante Ignition: los pesos se reorganizan en un layout específico para el motor Flare, se firman y se replican como grafos CUDA capturados que el runtime reproduce en dos GPUs Blackwell con paralelismo tensorial de mundo 2. El core incluye un metadato de 15,1 MB y un payload de pesos por rango de 13,4 GB, más una tabla PLE compartida de 20,5 GB en FP8 con una única escala externa al payload (parche local FP8-PLE de 12 ficheros, +778/−115 líneas).

No se documentan en la información disponible los datos de entrenamiento del modelo original (número de tokens, composición del dataset, uso de RLHF o DPO). Sí se indica que el checkpoint incorpora una cabeza MTP (multi-token prediction) para decodificación especulativa, pero en este core está desactivada porque los expertos de esa cabeza se almacenan fusionados y sin cuantizar, un layout que la receta de preparación no describe; el core lleva `speculation=None`. También se señala que el `hidden_size` de Qwen4 es 2048, mientras que las implementaciones de combine+norm de HyperConnection en b12x están fijadas a 2560 (valor de Qwen3.8), por lo que esos puntos ejecutan matemática genérica de PyTorch fusionada por Inductor en lugar de un tile optimizado.

## Capacidades

- Generación de texto y razonamiento en modo thinking: el muestreo por defecto emite `reasoning_content` con etiquetas think, según la benchmark de serving del autor.
- Generación de código: la suite de evaluación incluye un prompt de código Python y el modelo responde correctamente en streaming.
- Resumen de documentos: se probó con un prompt de aproximadamente 2.300 tokens de summarization.
- Listas estructuradas: se validó con un prompt de diez elementos.
- Conversación multi-turno: el endpoint es compatible con OpenAI y soporta streaming.
- Capacidades multilingües: no disponible (el campo de idiomas no está declarado).
- Tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible; el modo thinking está habilitado, pero no se documentan flujos de agente.
- Visión: el checkpoint base parece incluir torre de visión, pero en este core está «unprepared for requests» y las entradas de imagen no se probaron.
- Contexto largo: ventana declarada de 1.048.576 tokens, aunque ninguna petición de contexto largo fue servida durante la cualificación.

## Casos de uso

- Serving de chat con razonamiento en dos GPUs Blackwell: el core está preparado para concurrencia 8 y prefill de 4.096 tokens, con TTFT p50 de 9,6 ms a concurrencia 1 y 12,2 ms a concurrencia 8, lo que lo hace adecuado para asistentes interactivos con latencia baja en hardware gb202.
- Generación de código en pipelines internos: la suite de cualificación incluye un prompt de código Python y el modelo responde en streaming a través de un endpoint compatible con OpenAI, lo que permite integrarlo en herramientas de revisión o autocompletado.
- Resumen de documentos de tamaño medio: con prompts de ~2.300 tokens y una ventana declarada de más de un millón de tokens, encaja en flujos de resumen de informes, actas o documentación técnica, siempre que se validen primero las peticiones largas.
- Evaluación de motores de inferencia alternativos: el repositorio documenta el procedimiento completo (runbook, comandos, fallos encontrados) y sirve como referencia para equipos que quieran replicar el empaquetado de un MoE en Hyperflare.
- Pruebas de cuantización NVFP4 en producción: al partir de un checkpoint NVFP4 y añadir una tabla PLE en FP8, permite medir el impacto de estas precisiones en calidad y throughput sobre hardware Blackwell.
- Despliegue en infraestructura alquilada (vast.ai u similar): las mediciones se tomaron en una VM con contenedor y dos RTX PRO 6000, un escenario reproducible para equipos sin clúster propio.
- Investigación sobre decodificación especulativa: el core desactiva la cabeza MTP, por lo que sirve como caso base para comparar con versiones que sí la habiliten una vez resuelto el layout de expertos fusionados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la información disponible. El autor solo proporciona mediciones de serving sobre un endpoint compatible con OpenAI, con streaming, muestreo por defecto y una suite de cuatro prompts (chat corto, código Python, resumen de ~2,3k tokens y lista de diez elementos), en un host con 2× NVIDIA RTX PRO 6000 Blackwell Workstation Edition (97.887 MiB cada una, compute capability 12.0), driver 615.71.09, en una VM de vast.ai dentro de un contenedor:

| Concurrencia | Peticiones | Errores | Tokens de salida | Tiempo total | tok/s agregados | TTFT p50 | tok/s por petición (mediana) |
|---|---|---|---|---|---|---|---|
| 1 | 8 | 0 | 822 | 3,52 s | 233,3 | 9,6 ms | 235,0 |
| 8 | 64 | 0 | 6.530 | 5,21 s | 1.252,8 | 12,2 ms | 160,8 |

Fases de arranque medidas: verificación del core OK (4 firmas, 0,1 s), preparación del modelo OK (2 rangos, 0,6 s), asignación de memoria 27,7 GiB de GPU, carga de pesos 24,9 GiB en 4,3 s, arranque del servidor 0,7 s. El autor advierte que son mediciones de una sola ejecución en un host alquilado, tomadas mientras la subida del repositorio saturaba el enlace, y que constituyen una cualificación, no un benchmark ajustado.

## Requisitos de hardware

- VRAM estimada: 27,7 GiB de GPU asignados al modelo en la configuración cualificada (2 rangos), más 20,5 GB de tabla PLE en RAM del host con `--embedding-table-storage ram`.
- GPU recomendadas: 2× NVIDIA RTX PRO 6000 Blackwell Workstation Edition (97.887 MiB cada una, SM120, compute capability 12.0), que es el hardware exacto de la cualificación. Se requiere arquitectura Blackwell de clase gb202 con paralelismo tensorial de mundo 2.
- ¿Cabe en GPU de consumo? No hay datos para RTX 4090 u otras consumer; el core está preparado para SM120 y TP2, y el motor no soporta otras configuraciones según la información disponible.
- Opciones de despliegue: exclusivamente el motor Flare (`library_name: flare`), con el comando `flare run aexol/Qwen4-35B-A3B-HYPERFLARE-TP2 --gpus 0,1 --max-concurrency 8 --embedding-table-storage ram --bypass-performance-check`. No es cargable por vLLM, llama.cpp, Ollama, TGI ni Transformers.
- Notas de despliegue: `--embedding-table-storage ram` evita la ruta en disco que requiere `io_uring`, habitualmente denegado por las políticas seccomp de los contenedores; `--bypass-performance-check` omite las comprobaciones de PCIe/IOMMU para TP>1 (existe `flare doctor` para ejecutarlas). La carga desde la caché local del host de exportación sí se cualificó; descargar los mismos ficheros desde este repositorio no se ha ejercitado todavía.
- Latencia y throughput: TTFT p50 de 9,6 ms (concurrencia 1) y 12,2 ms (concurrencia 8); 233,3 tok/s agregados a concurrencia 1 y 1.252,8 tok/s a concurrencia 8 en el hardware indicado.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye datos de modelos comparables de la misma categoría (MoE de ~35B con ~3B activos) ni resultados de calidad que permitan una comparación rigurosa. Como referencia estructural, el propio autor menciona Qwen3.8 (hidden_size 2560) en el contexto del kernel de HyperConnection, pero no aporta métricas comparativas.

## Limitaciones y advertencias

- No es un checkpoint de Hugging Face: los pesos están empaquetados como core firmado y solo los reproduce el motor Flare; Transformers, vLLM y llama.cpp no pueden cargarlo.
- La decodificación especulativa está desactivada (`speculation=None`) porque la cabeza MTP del checkpoint almacena sus expertos fusionados y sin cuantizar, un layout que la receta no describe.
- Un kernel fusionado es una ruta de referencia: el `hidden_size` 2048 de Qwen4 no coincide con el 2560 al que están fijadas las implementaciones de HyperConnection en b12x, por lo que esos puntos usan matemática genérica de PyTorch fusionada por Inductor; no se ejecutó comparación numérica contra un kernel de GPU.
- El contexto de 1.048.576 tokens está declarado pero no ejercitado: no se sirvió ninguna petición de contexto largo.
- La torre de visión no está preparada para peticiones y las entradas de imagen no se probaron.
- `io_uring` está parcheado fuera en el host de cualificación; tanto el cargador de pesos b12x como el escritor de exportación de Heliopause caen a `pread`/`pwrite` posicionados cuando el contenedor rechaza `io_uring_setup`.
- La firma usa una clave de desarrollo local: Flare reporta «Local development signer» / «Verified by no publisher». El autor indica que el repositorio es privado, aunque la licencia declarada es Apache 2.0; conviene verificar las condiciones reales de uso comercial antes de desplegar.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y la ruta de descarga desde Hugging Face no se ha probado; el propio autor la marca como no cualificada.
- Riesgo de alucinación y sesgos: no disponible; no se aportan evaluaciones de calidad, sesgo ni seguridad.
- Idiomas soportados: no disponible, lo que impide garantizar cobertura multilingüe en producción.
- Las cifras de rendimiento proceden de una única ejecución en un host alquilado con el enlace de subida saturado; no deben tomarse como un benchmark ajustado ni extrapolarse a otros entornos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/aexol/Qwen4-35B-A3B-HYPERFLARE-TP2
- Modelo base: https://huggingface.co/local-inference-lab/Qwen4-35B-A3B-NVFP4 (commit `42496ec4a707b56858943534cf3cd5b5aab93f15`)
- Fork del motor: `aexol/hyperflare-inference`, commit upstream `cb191a9` (PR #709, «Unblock lossless KV compression across Ignition, selene-manager, and Helios Green Contexts»)
- Recetas: `hyperflare-recipes` en `d248db6`
- Runbook de procedimiento: `runbook-qwen4-35b-tp2.md` en el repositorio Hyperflare (no se proporciona URL directa)
- Papers, blogs y demos adicionales: no disponible
