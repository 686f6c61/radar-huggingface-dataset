# loom-draft/HauhauCS-Qwen3.5-4B-Uncensored-HauhauCS-Aggressive-loom

## Resumen
Este repositorio no contiene un modelo entrenado desde cero, sino un paquete de despliegue en formato Loom (programas `.loom` y una tarjeta `model.json`) generado por `loom-port` a partir del checkpoint GGUF `Qwen3.5-4B-Uncensored-HauhauCS-Aggressive-Q4_K_M.gguf`, publicado por el usuario HauhauCS. El autor del repositorio es `loom-draft` y la licencia declarada es MIT. El modelo subyacente es una variante de Qwen3.5 de 4.000 millones de parámetros, ajustada para eliminar filtros de rechazo ("uncensored") y con un perfil de ajuste descrito como "aggressive".

La relevancia de esta publicación es operativa más que algorítmica: proporciona un artefacto listo para servir en GPU AMD Strix Halo mediante el runtime `loom-serve` (ecosistema ROCm/hrx-system), con medidas de rendimiento frente a llama.cpp ROCm. Se trata de un runtime en estado de borrador (*draft runtime*), construido contra una revisión concreta de `hrx-system` (`4804a02`), por lo que no es compatible con las versiones publicadas de `hrx-loom` 0.3.0 ni con Lemonade sin recompilar.

El contexto máximo configurado en el preset es de 40.960 tokens por petición, con una concurrencia de una sola petición y un límite de salida de 4.096 tokens. La información disponible no incluye detalles de arquitectura interna, datos de entrenamiento ni idiomas soportados del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo base Qwen3.5; el paquete Loom no documenta la arquitectura interna) |
| Parametros totales | 4B (según el nombre del checkpoint base) |
| Parametros activos | No disponible (no se indica si es MoE) |
| Longitud de contexto | 40.960 tokens por petición (preset Loom) |
| Tipos de cuantizacion | Q4_K_M (GGUF de origen) |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (checkpoint base) empaquetado como programas `.loom` + `model.json` |
| Concurrencia | 1 petición concurrente |
| Máximo de tokens de salida | 4.096 (preset `max_tokens`) |
| API | OpenAI-compatible `/v1/chat/completions` |
| Dispositivo objetivo | AMD Strix Halo (amdgpu vía ROCm/hrx-system) |

## Arquitectura y entrenamiento
No se dispone de información sobre la arquitectura interna del modelo base Qwen3.5-4B ni sobre el proceso de ajuste "Uncensored-Aggressive" aplicado por HauhauCS: la model card del paquete Loom no describe capas, mecanismos de atención, número de tokens de entrenamiento, composición del dataset ni si hubo RLHF, DPO u otras técnicas de alineación. El nombre del checkpoint sugiere un ajuste orientado a reducir rechazos, pero no se documenta metodología.

Lo que sí está documentado es el proceso de empaquetado: `loom-port` (commit `c78994a957`) genera los programas `.loom` a partir del GGUF sin modificar los pesos y sin bucle de LLM en la generación ("the generator alone, no LLM in the loop"). El paquete se compiló contra `ROCm/hrx-system` en la revisión `4804a0259e` con backports del runtime de `loom-port`. No hay innovaciones algorítmicas propias del paquete; las mejoras de rendimiento provienen del runtime (espera activa de completions en GPU con `completion_spin_ns=4294967295` y pool de memoria de asignación fija con `--pool_backing=fixed`).

## Capacidades
- Generación de texto conversacional mediante API compatible con OpenAI (`/v1/chat/completions`).
- Contexto de hasta 40.960 tokens por petición, suficiente para documentos largos en una sola pasada.
- Salida limitada a 4.096 tokens por respuesta según el preset.
- Concurrencia de una única petición: no apta para servir múltiples usuarios simultáneos sin escalado horizontal.
- Tool calling / function calling: no determinado según la tabla de características del autor.
- Razonamiento / modo thinking: no determinado.
- Entrada de imagen: no soportada por Loom, aunque el modelo upstream sí la soporta según la model card.
- Entrada/salida de audio: no determinado.
- Decodificación especulativa: no aplicable (el GGUF no incluye cabeza MTP y no hay drafter publicado para este modelo exacto).
- Idiomas: no disponibles.

## Casos de uso
- Asistente conversacional local en estación de trabajo con GPU AMD Strix Halo: el paquete está optimizado para ese hardware y permite servir un chat con contexto de 40.960 tokens usando `loom-serve` o Lemonade, sin depender de CUDA.
- Procesamiento de documentos largos en una sola pasada: con 40.960 tokens de contexto y un prefill medido de 2.718 tok/s en documentos de 2k tokens y 1.718 tok/s en documentos de 32k, es viable resumir o extraer información de contratos, informes o expedientes de decenas de miles de tokens.
- Evaluación de runtime en investigación de sistemas: el repositorio incluye metodología de benchmark frente a llama.cpp ROCm b1411, lo que lo convierte en un artefacto útil para reproducir comparativas de motores de inferencia en Strix Halo.
- Prototipado de aplicaciones con API OpenAI-compatible: al exponer `/v1/chat/completions`, se puede integrar con clientes y SDK existentes cambiando únicamente la URL base, sin reescribir el código de la aplicación.
- Generación de texto sin filtros de rechazo en entornos controlados: el ajuste "Uncensored" del modelo base puede interesar en investigación creativa o análisis de contenido sensible, siempre que el despliegue sea local y con las salvaguardas oportunas.
- Banco de pruebas de cuantización Q4_K_M: permite medir calidad y latencia de un modelo de 4B en cuantización de 4 bits sobre hardware AMD, útil para decidir si esa cuantización es suficiente en producción.
- Inferencia de baja concurrencia en edge: con una sola petición concurrente y un consumo moderado, encaja en escenarios de un único usuario (asistente personal, automatización de escritorio) más que en servicios multiusuario.

## Benchmarks y rendimiento
El autor publica medidas de rendimiento del runtime Loom frente a llama.cpp ROCm `llamacpp-rocm/b1411` sobre runners AMD DevLab Dispatch Strix Halo a 85 W, con el mismo GGUF y los mismos prompts. No se publican benchmarks de calidad del modelo (MMLU, HumanEval, GSM8K u otros).

| Métrica | Loom (tok/s) | Margen vs mejor llama.cpp |
|---|---|---|
| Decode, prompt corto | 68,6 | +4 % |
| Decode, contexto 2k | 66,3 | +4 % |
| Decode, contexto 32k | 49,5 | +1 % |
| Prefill, documento 1k | 2.664,4 | +58 % |
| Prefill, documento 2k | 2.718,2 | +51 % |
| Prefill, documento 8k | 2.539,8 | +39 % |
| Prefill, documento 16k | 2.166,6 | +28 % |
| Prefill, documento 32k | 1.718,1 | +17 % |
| 4 streams, decode agregado | No medido | No medido |
| Decodificación especulativa | No aplicable | No aplicable |

Notas de metodología: valores medianos de 3 sesiones (4 muestras para `decode_2k`, una muestra para el resto); Loom cronometrado por el cliente y llama.cpp por su servidor; sin barrido de ajuste en ninguno de los dos motores; argumentos de llama.cpp: `-ngl 99 -cram 0 -c 65536 -np 1`. Un margen dentro de ±3 % se considera empate. Medido el 2026-12-17 en el runner X2-LA03-S04-D06.

## Requisitos de hardware
- VRAM estimada: no disponible de forma explícita; un GGUF Q4_K_M de 4B ocupa típicamente alrededor de 2,5-3 GB de pesos, más la caché KV para hasta 40.960 tokens, que puede añadir varios GB según la configuración del runtime.
- GPU objetivo documentada: AMD Strix Halo (APU con memoria unificada), servida vía `amdgpu://` con ROCm/hrx-system.
- GPU recomendadas: el paquete está pensado y medido exclusivamente en Strix Halo; no hay datos de funcionamiento en A100, H100 ni RTX 4090.
- GPU de consumo: no hay evidencia publicada de ejecución en GPUs NVIDIA de consumo; el formato `.loom` depende del runtime hrx-loom y del backend ROCm.
- Opciones de despliegue: `loom-serve` (compilado desde el commit `c78994a957` de `loom-port` si se usa el runtime en borrador) o Lemonade (`lemonade pull`). Las versiones publicadas de `hrx-loom` 0.3.0 y Lemonade no pueden servir estos programas todavía.
- Latencia y throughput: decode de 68,6 tok/s en prompt corto y 49,5 tok/s a 32k de contexto; prefill entre 1.718 y 2.718 tok/s según longitud del documento (medido en Strix Halo a 85 W).
- Nota de configuración: `completion_spin_ns=4294967295` activa espera activa en CPU mientras hay trabajo en GPU (las cifras publicadas usan ese ajuste); `--pool_backing=fixed` reserva el pool de memoria por adelantado.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad / runtime |
|---|---|---|---|---|
| HauhauCS-Qwen3.5-4B-Uncensored-HauhauCS-Aggressive-loom (este) | 4B | 40.960 tokens (preset Loom) | MIT | Paquete `.loom` para AMD Strix Halo; runtime en borrador |
| HauhauCS/Qwen3.5-4B-Uncensored-HauhauCS-Aggressive (base) | 4B | No disponible | MIT (según este repo) | GGUF Q4_K_M; ejecutable con llama.cpp, Ollama y otros motores GGUF |
| Qwen3.5-4B (upstream, si existe versión oficial) | 4B | No disponible | No disponible | No disponible en la información proporcionada |

La comparativa de rendimiento disponible es de motor, no de modelo: Loom supera a llama.cpp ROCm b1411 entre un 1 % y un 58 % según la métrica en Strix Halo, con la mayor ventaja en prefill. No hay datos de calidad que permitan comparar el ajuste "Uncensored-Aggressive" con el Qwen3.5-4B original.

## Limitaciones y advertencias
- Runtime en estado de borrador: los programas se generaron contra una revisión concreta de `hrx-system` y no funcionan con `hrx-loom` 0.3.0 ni con Lemonade publicados; es necesario compilar `loom-serve` desde el commit indicado.
- Sin evidencia de corrección: las puertas `kernel_tests`, `golden` y `compare` figuran como "no evidence" o incompletas en la model card; no hay verificación publicada de que la salida coincida con la referencia de llama.cpp token a token.
- Concurrencia limitada a una petición: no apto para servir a varios usuarios simultáneos sin desplegar varias instancias.
- Sin soporte de imagen en Loom, pese a que el modelo upstream sí la soporta.
- Tool calling y modo de razonamiento sin determinar: no se puede asumir su funcionamiento en producción sin probarlo.
- Modelo "uncensored": el ajuste elimina filtros de rechazo, lo que aumenta el riesgo de generar contenido inapropiado o dañino; requiere salvaguardas externas si se expone a usuarios.
- Riesgo de alucinación: no hay evaluación publicada de fidelidad; en un modelo de 4B es esperable un riesgo notable en tareas factuales y de razonamiento complejo.
- Idiomas no documentados: no se puede garantizar calidad multilingüe.
- Licencia MIT declarada en este repositorio, pero la licencia del modelo base HauhauCS no se detalla en la información disponible; conviene verificarla antes de uso comercial.
- Hardware restringido: solo hay evidencia de funcionamiento en AMD Strix Halo; no hay datos de compatibilidad con CUDA ni con GPUs discretas.
- Los enlaces de búsqueda web devueltos corresponden a productos homónimos (Loom de grabación de vídeo y la marca textil Loom) y no son relevantes para este modelo.

## Enlaces
- Repositorio en Hugging Face: https://huggingface.co/loom-draft/HauhauCS-Qwen3.5-4B-Uncensored-HauhauCS-Aggressive-loom
- Modelo base: https://huggingface.co/HauhauCS/Qwen3.5-4B-Uncensored-HauhauCS-Aggressive
- Runtime hrx-system (ROCm): https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/c78994a9570a94d0da032681a66503a79bf138f7
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade (cliente de despliegue): https://lemonade-server.ai/docs/guide/install/
- Ejecución de benchmark (DevLab Dispatch): https://github.com/loom-fun/loom-port/actions/runs/50097384395
