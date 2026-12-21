# loom-draft/Cdfee-Qwen3.8-27B-Heretic-Abliterated-Uncensored-loom

## Resumen

Ficha del paquete Loom `loom-draft/Cdfee-Qwen3.8-27B-Heretic-Abliterated-Uncensored-loom`, una conversión del checkpoint GGUF `Cdfee/Qwen3.8-27B-Heretic-Abliterated-Uncensored-GGUF` (variante `RVN-Q4_K_M.gguf`) a programas `.loom` y una tarjeta `model.json` para el runtime Loom. No es un modelo entrenado desde cero ni un fine-tune nuevo: es un artefacto de empaquetado generado con la herramienta `loom-port` (commit `85a695125d`), sin LLM en el bucle, orientado a ejecutar el GGUF sin modificar sobre GPUs AMD, en concreto los runners Strix Halo.

El modelo subyacente es una variante Qwen de 27B con cuantización Q4_K_M, etiquetada por su autor como "Heretic-Abliterated-Uncensored". El paquete expone un servidor compatible con `/v1/chat/completions` de estilo OpenAI, con 40.960 tokens de contexto por petición, 4.096 tokens máximos de salida y una sola petición concurrente. Su relevancia es acotada pero específica: permite comparar el rendimiento de Loom frente a llama.cpp ROCm sobre el mismo GGUF y el mismo hardware, con ganancias de hasta el 44 % en prefill y cifras de decodificación en torno a 13 tok/s.

Se trata de un runtime en borrador: los programas se generaron contra una revisión concreta de `ROCm/hrx-system` (`cffb8e5e85`) con backports de `loom-port`, y ni `hrx-loom` 0.3.0 ni Lemonade pueden servirlos todavía, por lo que hay que compilar `loom-serve` desde el mismo commit.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Qwen de 27B; no se detalla en la información) |
| Parametros totales | 27B (según el nombre del modelo; no confirmado en la model card) |
| Parametros activos | no disponible |
| Longitud de contexto | 40.960 tokens por petición (preset de Loom); llama.cpp de referencia se ejecutó con `-c 65536` |
| Tipos de cuantizacion | Q4_K_M (archivo `RVN-Q4_K_M.gguf`) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (origen) y programas `.loom` + `model.json` (paquete Loom) |
| Tokens maximos de salida | 4.096 (preset `max_tokens`) |
| Concurrencia | 1 petición concurrente |
| API | `/v1/chat/completions` estilo OpenAI |
| Backend | AMD Strix Halo (amdgpu), runtime hrx-loom / loom-serve |

## Arquitectura y entrenamiento

La información disponible no describe la arquitectura interna del modelo subyacente ni su proceso de entrenamiento: no hay datos de número de tokens, composición del dataset, RLHF, DPO ni innovaciones de atención. Lo único documentado es el pipeline de empaquetado: `loom-port` (`85a695125d`) genera programas `.loom` y una tarjeta `model.json` a partir del GGUF `RVN-Q4_K_M.gguf` del repositorio `Cdfee/Qwen3.8-27B-Heretic-Abliterated-Uncensored-GGUF`, compilando contra `ROCm/hrx-system` (`cffb8e5e85`) con backports de runtime propios.

El artefacto Loom define el preset de servicio: 40.960 tokens de contexto por petición, 4.096 tokens de salida máxima, una petición concurrente y opciones de ejecución como `completion_spin_ns=4294967295` (espera activa de completions en GPU, con consumo de CPU mientras hay trabajo en vuelo) y `--pool_backing=fixed` (reserva fija del pool de memoria en lugar de crecimiento elástico). El GGUF no incluye cabeza MTP y no hay drafter publicado para este modelo exacto, por lo que la decodificación especulativa no está disponible.

## Capacidades

- Generación de texto conversacional mediante API compatible con `/v1/chat/completions`.
- Contexto de 40.960 tokens por petición, suficiente para documentos de decenas de miles de tokens.
- Salida limitada a 4.096 tokens por respuesta (límite del preset).
- Tool calling: estado "no determinado" en la model card.
- Razonamiento / modo thinking: estado "no determinado"; no se confirma el uso de etiquetas think.
- Esfuerzo de razonamiento configurable: estado "no determinado".
- Entrada de imagen: no soportada por Loom, aunque el modelo upstream sí la tiene.
- Entrada y salida de audio: no aplicable.
- Muestreo: estado "no determinado".
- Decodificación especulativa: no aplicable (sin cabeza MTP ni drafter).
- Concurrencia: una única petición simultánea.
- Idiomas: no disponibles en la información del repositorio.

## Casos de uso

- Evaluación comparativa de runtimes en AMD: el paquete sirve para medir Loom frente a llama.cpp ROCm (`llamacpp-rocm/b1412`) sobre el mismo GGUF, el mismo runner Strix Halo y los mismos prompts, con resultados de decodificación y prefill documentados.
- Procesado de documentos largos en local: con 40.960 tokens de contexto por petición y un prefill de 480-500 tok/s en documentos de 1k a 8k tokens, es adecuado para resumir o extraer información de documentos extensos en una máquina Strix Halo.
- Asistentes conversacionales de un solo usuario: el límite de una petición concurrente encaja con uso interactivo personal o de laboratorio, no con servicio multiusuario.
- Prototipado de aplicaciones con API OpenAI-compatible: el endpoint `/v1/chat/completions` permite apuntar clientes existentes al servidor local cambiando la URL base, útil para pruebas de integración.
- Investigación sobre modelos sin censura: al ser una variante "Uncensored" del checkpoint base, puede emplearse en estudios sobre comportamiento de modelos con menos rechazos, siempre asumiendo los riesgos descritos más abajo.
- Validación de kernels y correctitud de runtime: el paquete está pensado para ejecutar las gates `kernel_tests`, `golden`, `compare` y `kl` frente a la referencia de llama.cpp, de modo que sirve como banco de pruebas para desarrolladores de Loom.
- Despliegue en entornos con GPU AMD y ROCm: alternativa a llama.cpp cuando se quiere el formato `.loom` y el servidor `loom-serve` en hardware Strix Halo.

## Benchmarks y rendimiento

Rendimiento medido en runners AMD DevLab Dispatch Strix Halo a 85 W de límite de potencia, comparando Loom con llama.cpp ROCm `llamacpp-rocm/b1412` sobre el mismo GGUF y los mismos prompts. Valores en tok/s; margen frente al mejor llama.cpp (ROCm o Vulkan):

| Metrica | Loom | Margen vs mejor llama.cpp |
|---|---|---|
| Decode tok/s, prompt corto | 13,5 | +2 % |
| Decode tok/s, contexto 2k | 13,2 | +1 % |
| Decode tok/s, contexto 32k | 11,0 | -4 % |
| Prefill tok/s, documento 1k | 480,7 | +43 % |
| Prefill tok/s, documento 2k | 500,9 | +44 % |
| Prefill tok/s, documento 8k | 499,5 | +43 % |
| Prefill tok/s, documento 16k | 421,9 | +25 % |
| Prefill tok/s, documento 32k | 297,5 | -5 % |
| 4 streams, decode agregado | no medido | no medido |
| Decodificación especulativa, tokens aceptados | no aplicable | no aplicable |

Notas de metodología: mediana de 3 sesiones (cada sesión, mediana de sus muestras; 4 muestras para `decode_2k` y una para el resto); Loom cronometrado por el cliente y llama.cpp por su servidor; sin barrido de ajuste en ninguno de los dos motores; llama.cpp con `-ngl 99 -cram 0 -c 65536 -np 1`; márgenes dentro de ±3 % se consideran empate; medición del 2026-12-19 en el runner `X2-LA05-S01-D04`; roofline no calculado. No hay resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el checkpoint es un GGUF Q4_K_M de un modelo de 27B, lo que sitúa el peso en el orden de decenas de GB, pero la model card no publica la cifra exacta.
- GPU objetivo documentada: AMD Strix Halo (APU con memoria unificada), ejecutada en runners AMD DevLab Dispatch a 85 W.
- Compatibilidad con GPU de consumo: no confirmada; el paquete está generado para el backend `amdgpu` de Loom y no se mencionan NVIDIA ni RTX 4090.
- Opciones de despliegue: `loom-serve` (compilado desde el commit `85a695125d` de `loom-port` con `bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`), `hrx-loom[hf]==0.3.0` para `loom-fetch`, y Lemonade para la descarga (`lemonade pull`), aunque Lemonade no puede servir todavía estos programas.
- Parámetros de ejecución recomendados: `--device=amdgpu://?completion_spin_ns=4294967295` y `--pool_backing=fixed`.
- Throughput estimado: 13,5 tok/s de decode en prompt corto, 13,2 tok/s a 2k de contexto y 11,0 tok/s a 32k; prefill entre 297,5 y 500,9 tok/s según longitud del documento.
- Latencia: no publicada de forma explícita.
- Estado de las gates de correctitud: `kernel_tests`, `golden`, `compare` y `kl` figuran como "sin evidencia" en la model card.

## Comparativa con modelos similares

| Aspecto | Este paquete (Loom, Qwen 27B Q4_K_M) | llama.cpp ROCm `b1412` sobre el mismo GGUF | Paquete GGUF original `Cdfee/Qwen3.8-27B-Heretic-Abliterated-Uncensored-GGUF` |
|---|---|---|---|
| Parámetros | 27B (según nombre) | 27B (según nombre) | 27B (según nombre) |
| Contexto | 40.960 tokens por petición | 65.536 configurado en la comparación | no disponible |
| Decode (prompt corto) | 13,5 tok/s | referencia (Loom +2 %) | no disponible |
| Prefill 2k | 500,9 tok/s | referencia (Loom +44 %) | no disponible |
| Licencia | MIT | MIT (del GGUF) | MIT |
| Formato | `.loom` + `model.json` | GGUF | GGUF |
| Hardware | AMD Strix Halo | AMD Strix Halo (ROCm/Vulkan) | no disponible |

No se dispone de datos para comparar con otras familias de modelos de tamaño similar; la única comparación documentada es la del motor Loom frente a llama.cpp sobre el mismo checkpoint.

## Limitaciones y advertencias

- Runtime en borrador: los programas provienen de `loom-port` `85a695125d` y `hrx-loom` 0.3.0 publicado y Lemonade no pueden servirlos; es necesario compilar `loom-serve` desde ese commit.
- Correctitud sin verificar: las gates `kernel_tests`, `golden`, `compare` y `kl` aparecen como "sin evidencia", por lo que no hay garantía publicada de equivalencia numérica con la referencia de llama.cpp.
- Modelo "Uncensored": la variante está modificada para reducir rechazos, lo que aumenta el riesgo de generar contenido inapropiado o dañino; requiere filtros y políticas de uso en producción.
- Riesgo de alucinación: no se han publicado evaluaciones de calidad ni de fidelidad; al tratarse de una cuantización Q4_K_M, cabe esperar cierta degradación respecto al modelo en precisión completa.
- Concurrencia limitada a una petición: no es apto para servir a múltiples usuarios simultáneos sin escalado horizontal.
- Salida máxima de 4.096 tokens por respuesta: insuficiente para tareas que requieran respuestas muy largas en una sola llamada.
- Sin soporte de imagen en Loom aunque el modelo upstream sí la tiene.
- Tool calling, razonamiento y muestreo sin determinar: no se puede asumir su funcionamiento en producción.
- Idiomas no documentados: no hay confirmación de cobertura multilingüe.
- Licencia MIT: permisiva para uso comercial, pero la responsabilidad sobre el contenido generado por una variante sin censura recae en el desplegador.
- Rendimiento dependiente del hardware: las cifras proceden de runners Strix Halo a 85 W y pueden variar entre sesiones y dispositivos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/loom-draft/Cdfee-Qwen3.8-27B-Heretic-Abliterated-Uncensored-loom
- Modelo base (GGUF): https://huggingface.co/Cdfee/Qwen3.8-27B-Heretic-Abliterated-Uncensored-GGUF
- ROCm/hrx-system: https://github.com/ROCm/hrx-system
- loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/85a695125d5336f3c8181ad08d9732ee4263f94f
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/
- Ejecución de referencia (DevLab Dispatch): https://github.com/loom-fun/loom-port/actions/runs/50542837453
- `info.json` del paquete (throughput y fuentes de medición): incluido en el repositorio de Hugging Face
