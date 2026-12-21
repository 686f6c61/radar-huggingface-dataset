# loom-draft/turintech-Qwen3.5-9B-Artemis-loom

## Resumen

`loom-draft/turintech-Qwen3.5-9B-Artemis-loom` es un paquete de despliegue en formato Loom (programas `.loom` y una tarjeta `model.json`) para el checkpoint GGUF sin modificar `turintech/Qwen3.5-9B-Artemis-GGUF`, concretamente el archivo `Qwen3.5-9B-Artemis-Q4_K_M.gguf`. Lo publica el usuario `loom-draft` y se genera con la herramienta `loom-port` (sin LLM en el bucle) contra el runtime ROCm `hrx-system`. No es un modelo nuevo: es un empaquetado de inferencia optimizado para GPUs AMD, con foco declarado en Strix Halo.

El interes practico esta en que ofrece una alternativa a llama.cpp ROCm para servir el mismo GGUF en hardware AMD. Segun las mediciones del autor en runners AMD DevLab Dispatch Strix Halo a 85 W, Loom iguala o supera ligeramente a llama.cpp en decodificacion (39,6 tok/s en prompt corto, +2 %) y mejora de forma clara el prefill (1563,5 tok/s en documento de 1k, +56 %; 1022,6 tok/s en 32k, +10 %). El paquete expone una API compatible con OpenAI (`/v1/chat/completions`) con contexto de 40.960 tokens por peticion y 1 peticion concurrente.

Es relevante ahora porque el ecosistema de inferencia en GPUs AMD (ROCm, Strix Halo) esta menos maduro que el de NVIDIA y este tipo de empaquetados buscan cerrar la brecha de rendimiento en prefill y decodificacion. Conviene senalar que se trata de un runtime en estado de borrador: las versiones publicadas de `hrx-loom` 0.3.0 y Lemonade todavia no pueden servir estos programas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Qwen3.5-9B; arquitectura interna no detallada en la informacion proporcionada) |
| Parametros totales | 9B (segun el nombre del modelo base; no confirmado en la ficha) |
| Parametros activos | no disponible |
| Longitud de contexto | 40.960 tokens por peticion (segun la tarjeta Loom) |
| Tipos de cuantizacion | Q4_K_M (GGUF) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (empaquetado en programas `.loom` + `model.json`) |

## Arquitectura y entrenamiento

La informacion disponible no describe la arquitectura interna del modelo base `turintech/Qwen3.5-9B-Artemis-GGUF`: no se detalla si es un transformer denso, MoE o hibrido, ni el numero de tokens de entrenamiento, la composicion del dataset o si hubo RLHF/DPO. El nombre indica que deriva de la familia Qwen3.5 con 9B de parametros, pero no hay datos tecnicos confirmados en la ficha proporcionada.

Lo que si se describe es la capa de despliegue: el paquete Loom contiene programas `.loom` generados por `loom-port` (commit `85a695125d`) compilados contra ROCm `hrx-system` (`cffb8e5e85`), con backports de runtime. El checkpoint GGUF es el original sin modificar (`Qwen3.5-9B-Artemis-Q4_K_M.gguf`). El preset usa `completion_spin_ns=4294967295` (espera activa de completaciones en GPU, consume CPU mientras hay trabajo en vuelo) y `--pool_backing=fixed` (reserva fija del pool de memoria). No hay cabecera MTP en el GGUF ni drafter publicado para este modelo, por lo que la decodificacion especulativa no aplica.

## Capacidades

- Generacion de texto conversacional via API compatible con OpenAI (`/v1/chat/completions`).
- Contexto de 40.960 tokens por peticion, suficiente para documentos largos y conversaciones multi-turno extensas.
- Salida maxima de 4.096 tokens (valor `max_tokens` del preset).
- Concurrencia: 1 peticion simultanea.
- Tool calling: no determinado en la informacion disponible.
- Razonamiento / thinking: no determinado; el paquete no confirma soporte de etiquetas think ni de modo de razonamiento.
- Entrada de imagen: no soportada por Loom, aunque el modelo upstream si la soporta.
- Entrada/salida de audio: no aplicable.
- Muestreo (sampling): no determinado.
- Decodificacion especulativa: no aplicable (sin cabecera MTP ni drafter para este modelo).

## Casos de uso

- Servicio de chat en GPUs AMD: desplegar el modelo con `loom-serve` o Lemonade en hardware ROCm (especialmente Strix Halo) exponiendo un endpoint compatible con OpenAI para integrarlo en aplicaciones existentes sin cambiar el cliente.
- Procesamiento de documentos largos en local: el contexto de 40.960 tokens permite resumir, extraer informacion o responder preguntas sobre documentos de decenas de miles de tokens en una sola peticion, con prefill rapido (1563,5 tok/s en 1k, 1022,6 tok/s en 32k) que reduce la latencia inicial.
- Evaluacion de runtime AMD frente a llama.cpp: usar el paquete como banco de pruebas reproducible (mismo GGUF, mismos prompts) para medir el rendimiento de Loom frente a llama.cpp ROCm en tareas de prefill y decodificacion.
- Asistente conversacional de un solo usuario en estacion de trabajo: con 1 peticion concurrente y 39,6 tok/s de decodificacion, es adecuado para uso interactivo individual en una GPU de consumo o integrada de gama alta.
- Prototipado de aplicaciones de IA en entornos con restricciones de licencia: la licencia MIT del paquete facilita su uso comercial y modificacion, siempre que se respeten las condiciones del modelo base.
- Generacion de texto por lotes de baja concurrencia: para tareas offline donde la concurrencia no es critica, el throughput de prefill permite procesar documentos largos de forma eficiente en hardware AMD.

## Benchmarks y rendimiento

Rendimiento medido en runners AMD DevLab Dispatch Strix Halo a 85 W de limite de potencia, comparado con llama.cpp ROCm `llamacpp-rocm/b1413` sobre el mismo GGUF y los mismos prompts (mediana de 3 sesiones; margen dentro de +-3 % se considera empate):

| Metrica | Loom | Margen vs mejor llama.cpp |
|---|---|---|
| Decode tok/s, prompt corto | 39,6 | +2 % |
| Decode tok/s, contexto 2k | 38,7 | +1 % |
| Decode tok/s, contexto 32k | 32,6 | +1 % |
| Prefill tok/s, documento 1k | 1563,5 | +56 % |
| Prefill tok/s, documento 2k | 1583,6 | +52 % |
| Prefill tok/s, documento 8k | 1499,8 | +42 % |
| Prefill tok/s, documento 16k | 1328,9 | +31 % |
| Prefill tok/s, documento 32k | 1022,6 | +10 % |
| 4 streams, decode agregado | no medido | no aplicable |
| Decodificacion especulativa, tokens aceptados | no aplicable | no aplicable |

Metodologia: Loom servido con espera activa (`completion_spin_ns=4294967295`); llama.cpp con `-ngl 99 -cram 0 -c 65536 -np 1`. Sin barrido de ajuste en ningun motor. Medicion del 2026-12-20 en runner AMD Strix Halo X2-LA03-S02-D03, Linux, `hrx-loom` desde `loom-port 85a695125d`. No se calculo roofline. No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; un GGUF Q4_K_M de 9B ocupa aproximadamente 5-6 GB de pesos, mas overhead del pool de memoria fijo (`--pool_backing=fixed`).
- GPU objetivo: AMD Strix Halo (APU con memoria unificada), segun los benchmarks del autor.
- Compatibilidad: requiere runtime ROCm `hrx-system`; no hay datos de soporte en GPUs NVIDIA.
- Cabe en GPU de consumo: si, en GPUs AMD con al menos 8 GB de memoria unificada o dedicada; no hay confirmacion para NVIDIA.
- Opciones de despliegue: `loom-serve` (instalacion via `pipx install "hrx-loom[hf]==0.3.0"`, o compilado desde `loom-port` commit `85a695125d` con Bazel) y Lemonade (`lemonade pull loom-draft/turintech-Qwen3.5-9B-Artemis-loom`). Las versiones publicadas de `hrx-loom` 0.3.0 y Lemonade no pueden servir estos programas todavia; es necesario compilar `loom-serve` desde el commit indicado.
- Latencia y throughput: 39,6 tok/s de decodificacion en prompt corto, 32,6 tok/s a 32k de contexto, 1563,5 tok/s de prefill en 1k y 1022,6 tok/s en 32k, medidos en Strix Halo a 85 W.
- Concurrencia: 1 peticion simultanea.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| turintech-Qwen3.5-9B-Artemis-loom (este) | 9B (segun nombre) | 40.960 tokens | MIT | Paquete Loom para AMD/ROCm |
| turintech/Qwen3.5-9B-Artemis-GGUF (base) | 9B (segun nombre) | no disponible | no disponible | GGUF generico, ejecutable con llama.cpp |
| Qwen3.5-9B (familia upstream) | 9B (segun nombre) | no disponible | no disponible | Pesos originales del modelo base |

No se dispone de datos de benchmarks de calidad ni de otros modelos comparables en la informacion proporcionada. La comparativa se limita al empaquetado y al rendimiento de inferencia frente a llama.cpp ROCm, donde Loom mejora el prefill entre un 10 % y un 56 % y empata en decodificacion (+1 % a +2 %).

## Limitaciones y advertencias

- Runtime en estado de borrador: los programas no pueden servirse con `hrx-loom` 0.3.0 ni con Lemonade publicados; hay que compilar `loom-serve` desde el commit `85a695125d` de `loom-port`.
- Concurrencia limitada a 1 peticion simultanea, lo que restringe su uso en produccion con multiples usuarios.
- Entrada de imagen no soportada por Loom, aunque el modelo upstream si la soporta.
- Tool calling, razonamiento y muestreo no determinados; no se puede asumir su funcionamiento sin validacion previa.
- Correctitud sin evidencia: las puertas `kernel_tests`, `golden`, `compare` y `kl` figuran como "sin evidencia", por lo que no hay garantia publicada de equivalencia numerica con la implementacion de referencia.
- Sin decodificacion especulativa (no hay cabecera MTP ni drafter para este modelo).
- Mediciones realizadas en un unico tipo de hardware (AMD Strix Halo a 85 W); el rendimiento en otras GPUs AMD o NVIDIA no esta caracterizado.
- Sesgos y riesgo de alucinacion: no hay informacion disponible sobre sesgos del modelo base ni evaluaciones de fiabilidad.
- Idiomas soportados: no disponibles; no se puede confirmar el rendimiento multilingue.
- Licencia MIT del paquete, pero las condiciones del modelo base no estan detalladas en la informacion proporcionada; conviene verificar la licencia del checkpoint original antes de uso comercial.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/loom-draft/turintech-Qwen3.5-9B-Artemis-loom
- Modelo base GGUF: https://huggingface.co/turintech/Qwen3.5-9B-Artemis-GGUF
- Runtime ROCm hrx-system: https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/85a695125d5336f3c8181ad08d9732ee4263f94f
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/
- Ejecucion de benchmark (DevLab Dispatch run): https://github.com/loom-fun/loom-port/actions/runs/50655089459
