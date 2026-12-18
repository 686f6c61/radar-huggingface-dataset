# loom-draft/mradermacher-Qwen3.8-9B-Distill-uncensored-heretic-loom

## Resumen

`loom-draft/mradermacher-Qwen3.8-9B-Distill-uncensored-heretic-loom` no es un modelo nuevo, sino un paquete de despliegue en formato Loom (programas `.loom` y una tarjeta `model.json`) generado por la herramienta loom-port a partir del checkpoint GGUF `Qwen3.8-9B-Distill-uncensored-heretic.Q4_K_M.gguf`, publicado por mradermacher. El modelo subyacente es un Qwen3.8-9B destilado y "uncensored/heretic" (fine-tune que elimina las capas de rechazo del modelo base), cuantizado en Q4_K_M. El paquete está orientado a ejecutar ese GGUF sobre GPUs AMD Strix Halo mediante el runtime `hrx-loom` (ROCm).

Su relevancia es acotada pero concreta: demuestra la cadena de portabilidad de GGUF a Loom y publica mediciones comparativas frente a llama.cpp ROCm en el mismo hardware (Strix Halo a 85 W), con mejoras de prefill de entre +30 % y +55 % y paridad en decodificación. Es, por tanto, una referencia útil para quien evalúe motores de inferencia alternativos en AMD, no un modelo con benchmarks de calidad propios.

El paquete es un borrador (draft runtime): requiere `loom-serve` compilado desde un commit concreto de loom-port, porque la versión publicada de hrx-loom 0.3.0 y Lemonade todavía no pueden servirlo. El repo ocupa 0,0 GB y tiene 142 descargas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.8-9B; detalles de capas y atención no disponibles) |
| Parametros totales | 9B (según nombre del modelo; desglose no disponible) |
| Parametros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | 40.960 tokens por petición (límite del preset Loom); contexto nativo del modelo base no disponible |
| Tipos de cuantizacion | Q4_K_M (única incluida en el paquete) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (Q4_K_M) empaquetado como programas `.loom` + `model.json` |
| Modelo base | mradermacher/Qwen3.8-9B-Distill-uncensored-heretic-GGUF |
| Salida máxima | 4.096 tokens (preset `max_tokens`) |
| Concurrencia | 1 petición concurrente |
| API | OpenAI-style `/v1/chat/completions` |

## Arquitectura y entrenamiento

El paquete no aporta información sobre la arquitectura interna del modelo subyacente más allá de su procedencia: un Qwen3.8-9B destilado y posteriormente ajustado para eliminar el comportamiento de rechazo ("uncensored/heretic"). No se dispone de datos sobre número de tokens de entrenamiento, composición del dataset, ni si hubo RLHF, DPO u otras etapas de alineamiento. Tampoco se documenta ninguna innovación técnica del modelo (atención lineal, decodificación especulativa, etc.); de hecho, la tarjeta indica explícitamente que no hay cabeza MTP en el GGUF ni drafter publicado para este modelo concreto, por lo que la decodificación especulativa no aplica.

La innovación relevante está en el runtime, no en los pesos: loom-port genera kernels y programas `.loom` específicos para el GGUF y el backend ROCm, con un pool de memoria de respaldo fijo (`--pool_backing=fixed`) y espera activa de completados en GPU (`completion_spin_ns=4294967295`). Las mediciones publicadas usan esa configuración, sin barrido de ajuste en ninguno de los dos motores comparados.

## Capacidades

- Generación de texto conversacional vía API compatible con OpenAI (`/v1/chat/completions`).
- Contexto de hasta 40.960 tokens por petición según el preset del paquete.
- Salida limitada a 4.096 tokens por respuesta en la configuración publicada.
- Tool calling: no determinado en la tarjeta.
- Razonamiento / modo thinking: no determinado; no se documenta effort de razonamiento (marcado como no aplicable).
- Decodificación especulativa: no aplicable (sin drafter ni cabeza MTP).
- Entrada de imagen: no soportada por Loom, aunque el modelo upstream sí la soporta.
- Entrada/salida de audio: no aplicable.
- Muestreo: no determinado.
- Concurrencia: 1 petición simultánea.
- Capacidades multilingües: no disponibles.

## Casos de uso

- Evaluación de motores de inferencia en AMD: el paquete sirve para comparar Loom frente a llama.cpp ROCm con el mismo GGUF y las mismas peticiones en Strix Halo; los datos publicados (prefill +30 % a +55 %, decodificación en paridad) permiten decidir si merece la pena el cambio de runtime en ese hardware.
- Asistente conversacional local en un equipo con GPU AMD Strix Halo: con 40.960 tokens de contexto y API OpenAI, se puede integrar en clientes existentes cambiando únicamente la URL base y el nombre de modelo.
- Procesado de documentos largos de hasta ~32k tokens en local: el prefill medido (1.245,6 tok/s a 32k) hace viable indexar o resumir documentos extensos sin depender de la nube, siempre que se acepte una única petición concurrente.
- Generación de texto sin filtros de rechazo en entornos de investigación: el fine-tune "uncensored/heretic" está pensado para estudios sobre comportamiento de modelos y evaluación de sesgos, donde las capas de rechazo interfieren con las pruebas.
- Prototipado de pipelines con API OpenAI-compatible: útil para desarrollar y depurar integraciones (clientes HTTP, orquestadores) contra un endpoint local antes de mover cargas a producción.
- Banco de pruebas de cuantización Q4_K_M: permite medir la pérdida de calidad y el rendimiento de esa cuantización concreta en un modelo de 9B sobre hardware de consumo profesional AMD.
- Integración con Lemonade: el flujo `lemonade pull` está documentado, aunque la propia tarjeta advierte de que la versión publicada aún no puede servir estos programas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Sí hay mediciones de rendimiento del runtime en AMD DevLab Dispatch Strix Halo a 85 W, comparadas con llama.cpp ROCm `llamacpp-rocm/b1411` (mismo GGUF, mismo runner, mismas peticiones; mediana de 3 sesiones):

| Métrica | Loom | Margen vs mejor llama.cpp |
|---|---|---|
| Decode tok/s, prompt corto | 39,6 | +1 % |
| Decode tok/s, contexto 2k | 38,7 | +0 % |
| Decode tok/s, contexto 32k | 32,5 | +0 % |
| Prefill tok/s, documento 1k | 1595,2 | +55 % |
| Prefill tok/s, documento 2k | 1629,5 | +52 % |
| Prefill tok/s, documento 8k | 1557,2 | +44 % |
| Prefill tok/s, documento 16k | 1462,0 | +40 % |
| Prefill tok/s, documento 32k | 1245,6 | +30 % |
| 4 streams, decode agregado | no medido | no medido |
| Decodificación especulativa, tokens aceptados | no aplicable | no aplicable |

Metodología: Loom servido con espera activa y preset del paquete; llama.cpp con `-ngl 99 -cram 0 -c 65536 -np 1`; márgenes dentro de ±3 % considerados empate. Medición del 2026-12-18 en runner X2-LA03-S03-D02. Roofline no calculado.

## Requisitos de hardware

- VRAM estimada: no disponible en la información proporcionada; para un modelo de 9B en Q4_K_M el rango habitual está en torno a 6-8 GB de pesos, pero la tarjeta no lo cuantifica.
- GPU objetivo documentada: AMD Strix Halo (APU con memoria unificada), a 85 W de límite de potencia.
- GPU recomendadas: solo se documenta Strix Halo; no hay datos para A100, H100 ni RTX 4090.
- Compatibilidad con GPU de consumo: no confirmada; el runtime es específico de AMD (`--device=amdgpu://`).
- Opciones de despliegue: `loom-serve` (hrx-loom 0.3.0 o compilado desde el commit `c78994a957` de loom-port con `bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`), `loom-fetch` para descargar el paquete, y Lemonade (`lemonade pull`), aunque la tarjeta advierte de que la versión publicada aún no sirve estos programas.
- Latencia y throughput: decode 32,5-39,6 tok/s según contexto; prefill 1.245,6-1.629,5 tok/s según tamaño del documento (Strix Halo, 85 W).
- Concurrencia limitada a 1 petición simultánea en el preset publicado.

## Comparativa con modelos similares

| Aspecto | Este paquete (Qwen3.8-9B Distill uncensored, Q4_K_M) | llama.cpp ROCm (mismo GGUF) | Lemonade / hrx-loom 0.3.0 |
|---|---|---|---|
| Parámetros | 9B | 9B | 9B |
| Contexto servido | 40.960 tokens | 65.536 configurado (`-c 65536`) | no puede servir este paquete |
| Decode (Strix Halo) | 32,5-39,6 tok/s | paridad (±3 %) | no disponible |
| Prefill (Strix Halo) | 1.245,6-1.629,5 tok/s | 30-55 % inferior | no disponible |
| Licencia | MIT | MIT (mismo GGUF) | no aplica |
| Estado | borrador, requiere build concreto | estable | no compatible aún |

No hay datos en la información disponible para comparar con otros modelos de 9B (Llama, Mistral, Gemma, etc.) en calidad o rendimiento.

## Limitaciones y advertencias

- Es un borrador de runtime: los programas provienen de loom-port `c78994a957` y no funcionan con hrx-loom 0.3.0 publicado ni con Lemonade; hay que compilar `loom-serve` desde ese commit concreto.
- El modelo subyacente es "uncensored/heretic": se ha eliminado el comportamiento de rechazo, lo que incrementa el riesgo de generar contenido dañino o inapropiado y exige controles externos en cualquier uso en producción.
- Riesgo de alucinación: no evaluado; no hay benchmarks de calidad ni gates de corrección superados (los gates `kernel_tests`, `golden` y `compare` figuran como "sin evidencia").
- Concurrencia de 1 petición y salida máxima de 4.096 tokens: insuficiente para cargas con múltiples usuarios simultáneos.
- La entrada de imagen del modelo upstream no está soportada por Loom.
- Tool calling, modo thinking y muestreo figuran como "no determinados": no se recomienda asumir su funcionamiento sin probarlos.
- Licencia MIT en el paquete, pero conviene verificar las condiciones del modelo base y del fine-tune upstream antes de uso comercial.
- Idiomas soportados no documentados.
- El repo pesa 0,0 GB y tiene 142 descargas y 0 likes: proyecto muy incipiente, sin comunidad que valide su funcionamiento.

## Enlaces

- Paquete en Hugging Face: https://huggingface.co/loom-draft/mradermacher-Qwen3.8-9B-Distill-uncensored-heretic-loom
- GGUF base: https://huggingface.co/mradermacher/Qwen3.8-9B-Distill-uncensored-heretic-GGUF
- Runtime ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Generador loom-port (commit usado): https://github.com/loom-fun/loom-port/tree/c78994a9570a94d0da032681a66503a79bf138f7
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/
- Ejecución de referencia (DevLab Dispatch): https://github.com/loom-fun/loom-port/actions/runs/50207544704
