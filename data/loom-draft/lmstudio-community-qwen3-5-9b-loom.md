# loom-draft/lmstudio-community-Qwen3.5-9B-loom

## Resumen

Este repositorio no contiene un modelo nuevo, sino un paquete de despliegue en formato Loom (programas `.loom` y una tarjeta `model.json`) para el checkpoint GGUF sin modificar `Qwen3.5-9B-Q4_K_M.gguf` de `lmstudio-community/Qwen3.5-9B-GGUF`. Lo publica el usuario `loom-draft` y se genera con la herramienta `loom-port` (sin intervención de un LLM en el proceso) contra el runtime ROCm/hrx-system. Su relevancia es acotada pero concreta: permite servir el modelo en GPUs AMD mediante el runtime Loom, con una API compatible con OpenAI.

El modelo subyacente es Qwen3.5-9B, un transformer denso de aproximadamente 9.000 millones de parámetros en cuantización Q4_K_M. El paquete está etiquetado como draft runtime: las versiones publicadas de `hrx-loom` 0.3.0 y Lemonade no pueden servirlo todavía y es necesario compilar `loom-serve` desde un commit concreto de `loom-port`.

El interés practico del paquete son las cifras de rendimiento publicadas frente a llama.cpp ROCm en hardware Strix Halo (límite de 85 W): decodificación prácticamente empatada (39,9 tok/s en prompt corto) y preprocesado entre un 23 % y un 44 % más rápido según la longitud del documento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3.5-9B; detalles internos no disponibles en la información proporcionada) |
| Parametros totales | ~9B (según el nombre del modelo base; cifra exacta no disponible) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 40.960 tokens por petición (preset Loom); llama.cpp configurado con `-c 65536` en el benchmark |
| Tipos de cuantizacion | Q4_K_M (GGUF) |
| Idiomas soportados | No disponibles en la información proporcionada |
| Licencia | MIT |
| Formato de pesos | GGUF (checkpoint base) + paquete Loom (`.loom` + `model.json`) |

## Arquitectura y entrenamiento

La ficha describe únicamente el empaquetado: el checkpoint GGUF `Qwen3.5-9B-Q4_K_M.gguf` se compila a programas `.loom` con `loom-port` (commit `c78994a957`), construido contra ROCm/hrx-system `4804a0259e` con backports de runtime propios de `loom-port`. No se modifican los pesos del modelo base. El paquete expone una API estilo OpenAI en `/v1/chat/completions`, con un límite de 40.960 tokens por petición, concurrencia de 1 petición y un máximo de 4.096 tokens de salida definido en el preset.

No se proporciona información sobre la arquitectura interna de Qwen3.5-9B, el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO. Tampoco hay datos sobre innovaciones técnicas del modelo base. En el plano del runtime, el paquete usa `completion_spin_ns=4294967295` (espera activa de finalizaciones de GPU) y `--pool_backing=fixed` (reserva fija del pool de memoria); las mediciones publicadas emplean esa configuración.

## Capacidades

- Generación de texto y conversación multi-turno mediante API compatible con OpenAI (`/v1/chat/completions`).
- Ventana de contexto de 40.960 tokens por petición, suficiente para documentos largos y conversaciones extensas.
- Máximo de 4.096 tokens de salida por petición según el preset (`max_tokens`).
- Tool calling: estado no determinado en la tabla de características del paquete.
- Razonamiento / modo thinking: estado no determinado; "reasoning effort" no aplica en este runtime.
- Decodificación especulativa: no aplica (no hay cabeza MTP en el GGUF ni drafter publicado para este modelo exacto).
- Entrada de imagen: no soportada por Loom, aunque el modelo upstream sí la soporta.
- Entrada/salida de audio: no aplica.
- Concurrencia: 1 petición simultánea.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Servir Qwen3.5-9B en GPUs AMD Strix Halo: el paquete está pensado para ejecutarse con `loom-serve` sobre `amdgpu://`, con rendimiento de decodificación equivalente a llama.cpp ROCm y preprocesado hasta un 44 % más rápido en documentos de 1k tokens. Adecuado si ya se usa el ecosistema Loom/Lemonade en hardware AMD.
- Procesamiento de documentos largos: con 40.960 tokens de contexto y un preprocesado de 1.214,9 tok/s a 32k tokens, el paquete es util para resumir, extraer información o responder preguntas sobre documentos extensos en una sola petición.
- Asistente conversacional local para un único usuario: la concurrencia de 1 petición y los 4.096 tokens de salida encajan con un uso interactivo de escritorio, no con un servicio multiusuario.
- Integración en pipelines con API OpenAI: al exponer `/v1/chat/completions`, se puede apuntar un cliente existente (SDK de OpenAI, frameworks de orquestación) a `http://127.0.0.1:8080` sin cambiar el código de aplicación.
- Evaluación comparativa de runtimes: el paquete incluye metodología y datos brutos en `info.json`, por lo que sirve para reproducir la comparación Loom frente a llama.cpp ROCm en el mismo GGUF y el mismo runner.
- Prototipado de agentes y tool calling: el modelo upstream y la API lo permiten en principio, pero el estado de tool calling en este paquete es "no determinado", así que habría que verificarlo antes de usarlo en producción.
- Despliegue en Lemonade: una vez que una versión de `hrx-loom` incluya el commit necesario, `lemonade pull loom-draft/lmstudio-community-Qwen3.5-9B-loom` permite instalar el paquete desde el gestor de Lemonade.

## Benchmarks y rendimiento

Mediciones publicadas en la model card: AMD DevLab Dispatch Strix Halo a 85 W, Loom frente a llama.cpp ROCm `llamacpp-rocm/b1411`, mismo GGUF y mismos prompts. Mediana de 3 sesiones.

| Metrica | Loom (tok/s) | Margen vs mejor llama.cpp |
|---|---|---|
| Decode, prompt corto | 39,9 | +1 % |
| Decode, contexto ~2k | 39,0 | +1 % |
| Decode, contexto ~32k | 32,5 | +0 % |
| Prefill, documento 1k | 1549,1 | +44 % |
| Prefill, documento 2k | 1582,7 | +41 % |
| Prefill, documento 8k | 1511,9 | +35 % |
| Prefill, documento 16k | 1417,1 | +31 % |
| Prefill, documento 32k | 1214,9 | +23 % |
| 4 streams, decode agregado | No medido | No medido |
| Decodificación especulativa | No aplica | No aplica |

Notas de metodología: los márgenes dentro de ±3 % se consideran empate; llama.cpp se ejecutó con `-ngl 99 -cram 0 -c 65536 -np 1`; Loom con la espera activa y el preset del paquete; sin barrido de ajuste en ninguno de los dos motores; medición del 17 de diciembre de 2026 en un runner X2-LA03-S04-D04. El techo roofline no se calculó. No hay benchmarks de calidad del modelo (MMLU, HumanEval, GSM8K) en la información proporcionada.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita. Un GGUF Q4_K_M de ~9B ocupa del orden de 5-6 GB de pesos, más el pool de memoria del preset Loom y la caché KV para 40.960 tokens, que el paquete no cuantifica.
- GPU objetivo: AMD Strix Halo (APU con memoria unificada), medida en runners DevLab a 85 W. El paquete se sirve con `--device=amdgpu://`, por lo que requiere una GPU AMD con ROCm.
- GPU NVIDIA: no soportada por este paquete (el backend es `amdgpu://`).
- Cabe en GPU de consumo: sí, en el sentido de que Strix Halo es hardware de consumo; no hay datos para RTX 4090 u otras tarjetas NVIDIA con este paquete.
- Despliegue: `loom-serve` (compilado desde el commit `c78994a957` de `loom-port`, porque `hrx-loom` 0.3.0 no lo sirve), Lemonade (pendiente de una release que incluya ese commit), y `loom-fetch` para descargar el paquete. No se menciona soporte de vLLM, TGI, Ollama ni llama.cpp para este paquete concreto (llama.cpp solo aparece como referencia de comparación con el GGUF original).
- Latencia y throughput: 39,9 tok/s de decodificación en prompt corto y 1.549,1 tok/s de prefill en documento de 1k; 32,5 tok/s de decodificación tras 32k tokens de contexto y 1.214,9 tok/s de prefill a 32k. Con 4 streams no se registró medición.

## Comparativa con modelos similares

| Aspecto | Este paquete (Qwen3.5-9B Q4_K_M en Loom) | Qwen3.5-9B GGUF en llama.cpp ROCm | Qwen3.5-9B upstream (LM Studio / GGUF) |
|---|---|---|---|
| Parametros | ~9B | ~9B | ~9B |
| Contexto | 40.960 tokens por petición | 65.536 configurado en el benchmark | No disponible |
| Rendimiento (Strix Halo) | 39,9 tok/s decode corto; 1.549 tok/s prefill 1k | Base de comparación (margen de Loom: +1 % decode, +44 % prefill 1k) | No disponible |
| Licencia | MIT | MIT (heredada del modelo base) | MIT |
| Formato | `.loom` + `model.json` | GGUF | GGUF |
| Disponibilidad | Draft runtime; requiere compilar `loom-serve` | Estable con llama.cpp ROCm | Estable en LM Studio |

No se dispone de datos de otros modelos comparables de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Draft runtime: las versiones publicadas de `hrx-loom` 0.3.0 y Lemonade no pueden servir el paquete; hay que compilar `loom-serve` desde el commit `c78994a957` de `loom-port`. Esto lo hace inadecuado para producción sin trabajo previo de compilación y verificación.
- Sin evidencia de corrección: las cuatro puertas de calidad (`kernel_tests`, `golden`, `compare`, `kl`) figuran como "no evidence" en la model card. No hay confirmación publicada de que las salidas coincidan con la referencia de llama.cpp ni de que las probabilidades se acerquen al cálculo exacto del modelo.
- Tool calling y razonamiento: estado "no determinado"; no se debe asumir que funcionen sin probarlos.
- Entrada de imagen no soportada por Loom, aunque el modelo upstream sí la soporta.
- Concurrencia limitada a 1 petición: no apto para servir a varios usuarios simultáneos.
- Máximo de 4.096 tokens de salida por petición según el preset.
- Contexto efectivo de 40.960 tokens por petición, inferior a los 65.536 configurados en la comparación con llama.cpp.
- Hardware restringido a GPU AMD con ROCm (`amdgpu://`); no hay soporte documentado para NVIDIA.
- Riesgo de alucinación y sesgos: no se documentan en la información proporcionada.
- Licencia MIT: permite uso comercial, pero el paquete no ofrece garantías de corrección ni de estabilidad al ser un draft.
- El tamaño del repositorio figura como 0.0 GB, lo que sugiere que los artefactos pueden no estar completos o se sirven por otra vía; conviene verificarlo antes de desplegar.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/loom-draft/lmstudio-community-Qwen3.5-9B-loom
- Modelo base (GGUF): https://huggingface.co/lmstudio-community/Qwen3.5-9B-GGUF
- Runtime Loom (ROCm/hrx-system): https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/c78994a9570a94d0da032681a66503a79bf138f7
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade (instalación y documentación): https://lemonade-server.ai/docs/guide/install/
- Ejecución de benchmark (DevLab Dispatch): https://github.com/loom-fun/loom-port/actions/runs/50160748920
- Datos brutos de rendimiento: `info.json` dentro del repositorio de Hugging Face
