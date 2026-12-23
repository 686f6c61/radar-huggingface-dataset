# loom-draft/ggml-org-Qwen3.5-4B-loom

## Resumen

`loom-draft/ggml-org-Qwen3.5-4B-loom` es un paquete de despliegue para AMD Loom, la pila de ejecución de modelos de ROCm/hrx-system, que empaqueta el checkpoint GGUF sin modificar `ggml-org/Qwen3.5-4B-GGUF` (concretamente la cuantización `Qwen3.5-4B-Q4_K_M.gguf`) en forma de programas `.loom` y una tarjeta `model.json`. No es un modelo nuevo ni un fine-tune: es una conversión de formato generada automáticamente con la herramienta `loom-port` (commit `85a695125d`), sin intervención de un LLM en el proceso.

El interés del paquete es de infraestructura más que de modelado: permite servir Qwen3.5-4B en GPUs AMD Strix Halo mediante `loom-serve` o Lemonade, con un rendimiento medido frente a llama.cpp ROCm b1412 ligeramente superior en decodificación (+2 % a +3 %) y muy superior en prefill de documentos cortos y medios (+17 % a +61 %), a costa de perder rendimiento en prefill de 32k (−7 %). El modelo subyacente es un transformer de 4B parámetros con ventana de contexto de 40.960 tokens por petición y capacidad de entrada de imagen en el modelo original, aunque Loom no soporta todavía esa modalidad.

Es relevante ahora porque el paquete se publica como runtime en borrador: las versiones publicadas de hrx-loom 0.3.0 y Lemonade aún no pueden servirlo, y hace falta compilar `loom-serve` desde el mismo commit de `loom-port`. Además, las puertas de corrección (`kernel_tests`, `golden`, `compare`, `kl`) figuran sin evidencia en la model card, lo que lo sitúa en una fase temprana de validación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3.5), empaquetado como programas `.loom` para AMD Loom |
| Parametros totales | 4B (según el nombre del checkpoint base `Qwen3.5-4B`) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 40.960 tokens por petición |
| Tipos de cuantizacion | Q4_K_M (única incluida en el paquete) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF de origen (`Qwen3.5-4B-Q4_K_M.gguf`), convertido a programas `.loom` + `model.json` |
| Pipeline | image-text-to-text (en el modelo base; Loom no soporta entrada de imagen) |
| Concurrencia | 1 petición concurrente |
| Tokens máximos de salida | 4.096 (preset `max_tokens`) |
| API | OpenAI-style `/v1/chat/completions` |
| Tamaño del repo | 0,0 GB (según metadatos de Hugging Face) |
| Descargas / likes | 58 / 0 |

## Arquitectura y entrenamiento

El paquete no aporta información sobre el entrenamiento del modelo base: la model card es exclusivamente de despliegue. Lo que sí documenta es la arquitectura de ejecución: `loom-port` traduce el GGUF a programas `.loom` que se ejecutan sobre `loom-serve` (ROCm/hrx-system), con dos opciones de runtime relevantes: `completion_spin_ns=4294967295`, que activa espera activa de las finalizaciones de GPU consumiendo CPU mientras hay trabajo en vuelo, y `--pool_backing=fixed`, que reserva el pool de memoria del preset por adelantado en lugar de usar backing elástico.

No hay datos sobre número de tokens de entrenamiento, composición del dataset ni si hubo RLHF o DPO. Tampoco se menciona decodificación especulativa: la model card indica explícitamente que no se aplica ("no MTP head in the GGUF and no drafter published for this exact model"). El paquete se generó contra ROCm/hrx-system `cffb8e5e85` con backports de runtime del propio `loom-port`.

## Capacidades

- Generación de texto y chat mediante API compatible con OpenAI (`/v1/chat/completions`).
- Contexto de 40.960 tokens por petición, suficiente para documentos largos y conversaciones multi-turno extensas.
- Tool calling: estado "not determined" en la model card; no verificado.
- Razonamiento / modo thinking: estado "not determined"; no verificado. Si el modelo base usa etiquetas think, el paquete no lo documenta.
- Razonamiento multi-paso y agentes: no determinado.
- Entrada de imagen: **no soportada por Loom**, aunque el modelo base sí la tiene (el paquete se etiqueta como `image-text-to-text` por herencia del base).
- Entrada/salida de audio: no aplica.
- Multilingüismo: no disponible (los idiomas del modelo no figuran en los metadatos).
- Concurrencia: 1 petición simultánea.
- Salida máxima: 4.096 tokens por respuesta (límite del preset).

## Casos de uso

- **Servicio de chat local en Strix Halo**: desplegar un asistente conversacional en un equipo con GPU AMD Strix Halo usando `loom-serve` o Lemonade, aprovechando el rendimiento de decodificación de 62,8 tok/s en prompt corto y 60,9 tok/s con 2k de contexto, suficiente para uso interactivo de un usuario.
- **Procesado de documentos largos en local**: con 40.960 tokens de contexto y un prefill de 2.837,8 tok/s en documentos de 2k y 2.601,5 tok/s en 8k, el paquete es adecuado para resumir, extraer información o responder preguntas sobre informes y contratos sin salir del equipo.
- **Evaluación de la pila Loom frente a llama.cpp**: el paquete incluye una metodología de benchmark reproducible (mismo GGUF, mismo runner DevLab, mismos prompts) que sirve para comparar motores de inferencia en ROCm antes de adoptar uno en producción.
- **Prototipado de pipelines con API OpenAI**: al exponer `/v1/chat/completions`, se puede apuntar cualquier cliente compatible con OpenAI a `http://127.0.0.1:8080` para probar aplicaciones existentes sin reescribir el cliente.
- **Generación de código asistida en un solo flujo**: con salida máxima de 4.096 tokens y contexto de 40k, el modelo base Qwen3.5-4B es utilizable para completar funciones, explicar código o generar tests en un entorno de desarrollo local; conviene validar antes el soporte de tool calling, que figura como no determinado.
- **Investigación sobre cuantización Q4_K_M en AMD**: el paquete permite medir el impacto real de Q4_K_M en latencia y calidad en GPUs AMD, con las puertas de corrección (`golden`, `compare`, `kl`) como marco de validación pendiente de ejecutar.
- **Integración en Lemonade**: una vez que hrx-loom publique la revisión necesaria, `lemonade pull loom-draft/ggml-org-Qwen3.5-4B-loom` permite distribuir el modelo como paquete gestionado por el servidor local de Lemonade.

## Benchmarks y rendimiento

Rendimiento medido en runners AMD DevLab Dispatch Strix Halo a 85 W, comparado con llama.cpp ROCm `llamacpp-rocm/b1412` sobre el mismo GGUF y los mismos prompts:

| Metrica | Loom | Margen vs mejor llama.cpp |
|---|---|---|
| Decode tok/s, prompt corto | 62,8 | +3 % |
| Decode tok/s, contexto 2k | 60,9 | +3 % |
| Decode tok/s, contexto 32k | 46,8 | +2 % |
| Prefill tok/s, documento 1k | 2.774,3 | +61 % |
| Prefill tok/s, documento 2k | 2.837,8 | +54 % |
| Prefill tok/s, documento 8k | 2.601,5 | +37 % |
| Prefill tok/s, documento 16k | 2.036,5 | +17 % |
| Prefill tok/s, documento 32k | 1.402,9 | −7 % |
| 4 streams, decode agregado | no medido | no medido |
| Decodificación especulativa, tokens aceptados | no aplica | no aplica |

Metodología: mediana de 3 sesiones (cada sesión, mediana de sus muestras: 4 muestras para `decode_2k`, una para el resto); Loom cronometrado por el cliente, llama.cpp por su servidor; sin barrido de ajuste en ninguno de los dos motores; llama.cpp con `-ngl 99 -cram 0 -c 65536 -np 1`. Medido el 2026-12-20 en un runner X2-LA03-S03-D05 con Linux. Un margen dentro de ±3 % se considera empate. El techo roofline no se calculó.

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- **VRAM estimada**: no disponible en la model card. Con 4B parámetros en Q4_K_M, la estimación habitual ronda los 2,5-3 GB de pesos más overhead de contexto; el paquete no publica cifra propia.
- **GPU objetivo**: AMD Strix Halo (runners DevLab Dispatch, límite de 85 W). No se documentan otras GPU.
- **GPU consumer**: no se indica compatibilidad con RTX 4090 ni otras GPU NVIDIA; el runtime es ROCm/hrx-system.
- **Despliegue**: `loom-serve` (hrx-loom) o Lemonade. Las versiones publicadas de hrx-loom 0.3.0 y Lemonade no pueden servir el paquete; hay que compilar `loom-serve` desde el commit `85a695125d` de `loom-port` con `bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`.
- **Latencia y throughput**: 62,8 tok/s de decode en prompt corto y 2.837,8 tok/s de prefill en documento de 2k, según la tabla anterior.
- **Memoria**: `--pool_backing=fixed` reserva el pool por adelantado; `completion_spin_ns=4294967295` consume CPU durante la espera activa de la GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `loom-draft/ggml-org-Qwen3.5-4B-loom` | 4B | 40.960 | `.loom` + `model.json` | MIT | Borrador; requiere `loom-serve` compilado desde commit |
| `ggml-org/Qwen3.5-4B-GGUF` | 4B | no disponible en esta ficha | GGUF (Q4_K_M y otras) | MIT | Público en Hugging Face |
| llama.cpp ROCm b1412 sobre el mismo GGUF | 4B | 65.536 (`-c 65536`) | GGUF | MIT (motor) | Público |

La comparativa de rendimiento entre Loom y llama.cpp está en la sección de benchmarks. No se dispone de datos para comparar con otros modelos de 4B de la misma categoría.

## Limitaciones y advertencias

- **Runtime en borrador**: las versiones publicadas de hrx-loom 0.3.0 y Lemonade no sirven este paquete; es necesario compilar `loom-serve` desde el commit indicado. No es apto para producción sin ese paso.
- **Puertas de corrección sin evidencia**: `kernel_tests`, `golden`, `compare` y `kl` figuran como "no evidence" en la model card. No hay verificación publicada de que la salida coincida con la referencia de llama.cpp ni de que las probabilidades se acerquen al cálculo exacto del modelo.
- **Sin soporte de imagen**: aunque el modelo base es image-text-to-text, Loom no soporta entrada de imagen; el pipeline declarado puede inducir a error.
- **Tool calling y razonamiento sin determinar**: ambos figuran como "not determined"; no asumir su funcionamiento en producción.
- **Concurrencia limitada a 1 petición**: no apto para servir a varios usuarios simultáneos sin escalado horizontal.
- **Salida máxima de 4.096 tokens**: insuficiente para tareas que requieran respuestas muy largas.
- **Idiomas no disponibles**: no se documenta qué idiomas cubre el modelo base.
- **Rendimiento en prefill de 32k por debajo de llama.cpp (−7 %)**: para documentos muy largos, llama.cpp puede ser mejor opción.
- **Sesgos y alucinación**: no hay información específica en la model card; aplican los riesgos habituales de un modelo de 4B cuantizado a Q4_K_M.
- **Licencia MIT**: permisiva para uso comercial, pero el paquete hereda las condiciones del modelo base; conviene revisar la licencia de `ggml-org/Qwen3.5-4B-GGUF` antes de distribuirlo.
- **Mediciones en hardware concreto**: los benchmarks se tomaron en runners DevLab Strix Halo a 85 W; los runners varían entre sesiones y el margen de ruido es ±3 %.

## Enlaces

- Paquete en Hugging Face: https://huggingface.co/loom-draft/ggml-org-Qwen3.5-4B-loom
- Modelo base GGUF: https://huggingface.co/ggml-org/Qwen3.5-4B-GGUF
- Repositorio de Loom (ROCm/hrx-system): https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/85a695125d5336f3c8181ad08d9732ee4263f94f
- Ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade (servidor local): https://lemonade-server.ai/docs/guide/install/
- Ejecución de benchmark (DevLab Dispatch run 50558930255): https://github.com/loom-fun/loom-port/actions/runs/50558930255
