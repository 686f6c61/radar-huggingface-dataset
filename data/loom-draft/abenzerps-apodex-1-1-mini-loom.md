# loom-draft/abenzerps-Apodex-1.1-mini-loom

## Resumen

`loom-draft/abenzerps-Apodex-1.1-mini-loom` es un paquete de despliegue para el ecosistema Loom (runtime de inferencia sobre AMD ROCm/HRX) que empaqueta el checkpoint GGUF sin modificar `abenzerps/Apodex-1.1-mini-GGUF`, en su variante `Apodex-1.1-mini-Q4_K_M.gguf`. No es un modelo nuevo: es una conversión de formato (programas `.loom` y una tarjeta `model.json`) generada con la herramienta `loom-port`, orientada a ejecutar el modelo sobre GPUs AMD Strix Halo mediante `loom-serve` o Lemonade.

El paquete está publicado por el usuario `loom-draft` con licencia MIT y pensado para el runtime `hrx-loom` en su revisión de desarrollo `40c6eb6cf9` (construida contra `ROCm/hrx-system` `4804a0259e`). La model card advierte explícitamente de que se trata de un runtime en borrador: las versiones publicadas de `hrx-loom 0.3.0` y Lemonade todavía no pueden servirlo, por lo que es necesario compilar `loom-serve` desde ese commit concreto.

Su relevancia es acotada pero específica: documenta el rendimiento de Loom frente a `llama.cpp` ROCm sobre el mismo GGUF y el mismo hardware (AMD Strix Halo a 85 W), con métricas de decodificación y prefill hasta 32k tokens de contexto, y sirve como referencia para quienes integran modelos GGUF en el stack Loom sobre GPUs AMD.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (hereda la del checkpoint base `abenzerps/Apodex-1.1-mini-GGUF`) |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible |
| Longitud de contexto | 40.960 tokens por petición (límite del preset Loom); `llama.cpp` de referencia se ejecutó con `-c 65536` |
| Tipos de cuantización | Q4_K_M (checkpoint GGUF empaquetado) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (empaquetado como programas `.loom` + `model.json`) |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura interna, el número de parámetros, los datos de entrenamiento ni el proceso de alineación (RLHF/DPO) del modelo base `abenzerps/Apodex-1.1-mini-GGUF`; la model card de este repositorio no los detalla y se limita a describir el empaquetado.

La innovación técnica de este repositorio no está en el modelo sino en el runtime: `loom-port` genera kernels y programas `.loom` a partir del GGUF sin bucle de LLM (generador puro), y `loom-serve` expone una API compatible con OpenAI (`/v1/chat/completions`). El preset incluye opciones como `completion_spin_ns=4294967295` (espera activa de finalizaciones de GPU, consume CPU mientras hay trabajo en vuelo) y `--pool_backing=fixed` (reserva fija del pool de memoria en lugar de crecimiento elástico). No hay cabezal MTP en el GGUF ni drafter publicado para este modelo, por lo que la decodificación especulativa no aplica.

## Capacidades

- Generación de texto mediante API compatible con OpenAI (`/v1/chat/completions`).
- Contexto de hasta 40.960 tokens por petición según el preset.
- Concurrencia de 1 petición simultánea.
- Límite de 4.096 tokens de salida (`max_tokens` del preset).
- Tool calling: no determinado según la model card.
- Razonamiento / modo thinking: no determinado.
- Entrada de imagen: no soportada por Loom (el modelo aguas arriba sí la soporta, según la model card).
- Entrada/salida de audio: no aplicable.
- Muestreo: no determinado.
- Decodificación especulativa: no aplicable (sin MTP head ni drafter).

## Casos de uso

- Inferencia local en GPUs AMD Strix Halo: el paquete está diseñado para ejecutarse en `loom-serve` con backend `amdgpu://`, lo que permite servir el modelo en equipos con GPU integrada AMD sin depender de CUDA.
- Servicio de chat compatible con OpenAI: al exponer `/v1/chat/completions`, puede conectarse a clientes y frameworks que ya hablan el protocolo OpenAI sin adaptadores adicionales.
- Procesamiento de documentos largos: con 40.960 tokens de contexto por petición, es adecuado para resumir o analizar documentos extensos en una sola pasada, aunque el rendimiento de decodificación cae a 49,8 tok/s en contextos de 32k.
- Evaluación comparativa de runtimes: el repositorio incluye benchmarks frente a `llama.cpp` ROCm sobre el mismo GGUF y hardware, útil para decidir entre ambos motores en despliegues AMD.
- Integración en Lemonade: el paquete se puede instalar con `lemonade pull loom-draft/abenzerps-Apodex-1.1-mini-loom`, lo que facilita su uso en entornos gestionados por Lemonade una vez que la versión publicada soporte la revisión de runtime requerida.
- Prototipado de pipelines de prefill intensivo: con 1.324–1.600 tok/s de prefill entre 1k y 8k tokens, es apto para tareas donde el coste dominante es procesar prompts largos (clasificación, extracción, resumen) más que generar salida.

## Benchmarks y rendimiento

Rendimiento medido en AMD DevLab Dispatch Strix Halo a 85 W, comparado con `llama.cpp` ROCm `llamacpp-rocm/b1408` sobre el mismo GGUF y los mismos prompts (mediana de 3 sesiones):

| Métrica | Loom | Margen vs mejor llama.cpp |
|---|---|---|
| Decode tok/s, prompt corto | 69,3 | -3 % |
| Decode tok/s, contexto 2k | 66,9 | -4 % |
| Decode tok/s, contexto 32k | 49,8 | -13 % |
| Prefill tok/s, documento 1k | 1.324,8 | +2 % |
| Prefill tok/s, documento 2k | 1.561,4 | +15 % |
| Prefill tok/s, documento 8k | 1.600,2 | +16 % |
| Prefill tok/s, documento 16k | 1.375,4 | +9 % |
| Prefill tok/s, documento 32k | 1.115,4 | +1 % |
| 4 streams, decode agregado | no medido | no medido |
| Decodificación especulativa | no aplicable | no aplicable |

No se han publicado resultados de benchmarks de calidad del modelo (MMLU, HumanEval, GSM8K u otros) en la información disponible. Las puertas de corrección (`kernel_tests`, `golden`, `compare`, `kl`) figuran como "sin evidencia" en la model card.

## Requisitos de hardware

- VRAM estimada: no disponible (no se publica el número de parámetros del modelo base; el checkpoint es Q4_K_M).
- GPU objetivo: AMD Strix Halo (medido en runners AMD DevLab Dispatch, modelo X2-LA03-S03-D06).
- GPU recomendadas: no disponible; el paquete está orientado específicamente a `amdgpu://` vía ROCm/HRX.
- Compatibilidad con GPU de consumo: no disponible (Strix Halo es una APU; no hay datos para RTX 4090 u otras).
- Opciones de despliegue: `loom-serve` (compilado desde el commit `40c6eb6cf9` de `loom-port`), Lemonade (pendiente de soporte en la versión publicada), y `llama.cpp` ROCm como alternativa sobre el mismo GGUF.
- Latencia y throughput: 69,3 tok/s de decode en prompt corto y 1.600,2 tok/s de prefill en documento de 8k (ver tabla de benchmarks).
- Concurrencia: 1 petición simultánea en el preset.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de la misma categoría; el único punto de comparación documentado es el motor `llama.cpp` ROCm ejecutando el mismo GGUF, cuyos resultados aparecen en la sección de benchmarks.

## Limitaciones y advertencias

- Runtime en borrador: las versiones publicadas de `hrx-loom 0.3.0` y Lemonade no pueden servir estos programas; es necesario compilar `loom-serve` desde el commit `40c6eb6cf9` de `loom-port`.
- Las puertas de corrección (`kernel_tests`, `golden`, `compare`, `kl`) no tienen evidencia publicada, por lo que no hay garantía documentada de que la salida coincida token a token con la referencia de `llama.cpp`.
- Concurrencia limitada a 1 petición simultánea en el preset.
- Límite de 4.096 tokens de salida por petición.
- La entrada de imagen no está soportada por Loom aunque el modelo aguas arriba sí la soporte.
- Tool calling, razonamiento/thinking y muestreo figuran como "no determinado".
- Sin decodificación especulativa: no hay MTP head en el GGUF ni drafter publicado para este modelo.
- El rendimiento de decode cae un 13 % frente a `llama.cpp` en contextos de 32k.
- No se dispone de información sobre sesgos, riesgo de alucinación ni idiomas soportados del modelo base.
- Licencia MIT en el paquete; las condiciones del modelo base `abenzerps/Apodex-1.1-mini-GGUF` no se detallan en la información disponible.
- El repositorio tiene 0 descargas y 0 likes, y un tamaño de 0,0 GB, lo que sugiere que el paquete podría no estar completamente subido o es de muy reciente creación.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/loom-draft/abenzerps-Apodex-1.1-mini-loom
- Modelo base: https://huggingface.co/abenzerps/Apodex-1.1-mini-GGUF
- Runtime HRX/ROCm: https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/40c6eb6cf9625d77c28349cc395771493739cc54
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/
- Ejecución de benchmark (DevLab Dispatch): https://github.com/loom-fun/loom-port/actions/runs/49466685998
