# AXERA-TECH/Qwen3.5-9B-AX8860-llama.cpp

## Resumen

Qwen3.5-9B-AX8860-llama.cpp es una distribucion de pesos cuantizados en formato GGUF del modelo Qwen3.5-9B de Qwen, publicada por AXERA-TECH y optimizada para ejecutarse en las placas de desarrollo AX8860 y AX8860P de Axera mediante el backend NPU `ggml-axera` de llama.cpp. El modelo es nativo multimodal (texto e imagen) e incorpora un codificador visual ViT que, en esta distribucion, se ejecuta integramente en la NPU.

El paquete incluye tres niveles de cuantizacion (`Q4_K_M`, `Q8_0` y `BF16`) junto con el proyector multimodal `mmproj-BF16.gguf`, y el repositorio proporciona los binarios ARM64 de llama.cpp con soporte de NPU, scripts de arranque de un servidor compatible con la API de OpenAI, gestion de concurrencia de hasta 8 peticiones y control del numero de nucleos NPU asignados. Esto lo convierte en una referencia practica para desplegar inferencia multimodal local en hardware de borde.

Su relevancia radica en que demuestra inferencia 100% en NPU con los estandares GGUF de la comunidad, sin adaptaciones de formato propietarias: el mismo archivo que se usa en llama.cpp convencional funciona directamente en la placa, con un rendimiento declarado de 39,63 tokens/s en decodificacion para `Q4_K_M` en un solo flujo y 238,1 tokens/s agregados con 8 flujos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida: Gated DeltaNet (atencion lineal) + Gated Attention (atencion completa) + codificador visual nativo (ViT) |
| Parametros totales | 8.953.803.264 (aproximadamente 8,95 mil millones) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | 32.768 tokens configurados en el servidor por defecto |
| Tipos de cuantizacion | GGUF `Q4_K_M`, `Q8_0` y `BF16`; control opcional de precision de capas lineales en NPU con `--axera-weight-bits` (`4` NVFP4, `8` MXFP8, `16` BF16) |
| Idiomas soportados | Ingles y chino (`en`, `zh`) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp) + `mmproj-BF16.gguf` para la torre de vision |

## Arquitectura y entrenamiento

La model card describe Qwen3.5-9B como una arquitectura hibrida que combina capas de atencion lineal Gated DeltaNet con capas de atencion completa Gated Attention, ademas de un codificador visual nativo para entrada multimodal imagen-texto. No se proporcionan detalles sobre el numero de tokens de entrenamiento, la composicion del conjunto de datos ni el proceso de alineacion (RLHF, DPO o similar); esa informacion no esta disponible en el material consultado.

La contribucion tecnica de esta publicacion no esta en el entrenamiento, sino en la adaptacion de ejecucion: el backend `ggml-axera` permite cargar GGUF estandar de la comunidad y mapear los pesos a formatos nativos de la NPU (4-bit NVFP4 para los GGUF cuantizados a 4 bits, 8-bit MXFP8 para `Q8_0` y `BF16` por defecto, o BF16 nativo activable). El backend compila y cachea por forma de calculo en `AXERA_CACHE_DIR`, soporta planificacion elastica de 1, 2 o 4 nucleos NPU con afinidad fisica por mascara de bits y ejecuta el ViT completamente en NPU.

## Capacidades

- Generacion de texto y razonamiento en contexto conversacional de hasta 32.768 tokens.
- Comprension de imagenes y generacion de texto a partir de imagen (`image-text-to-text`), incluido OCR segun las pruebas del autor.
- Soporte multilingue limitado a ingles y chino.
- Servicio multimodal compatible con la API de OpenAI (`/v1/chat/completions`), lo que permite integrarlo en clientes y orquestadores existentes.
- Inferencia concurrente de hasta 8 peticiones con cache KV compartida y decodificacion agregada de 238,1 tokens/s en `Q4_K_M`.
- Control fino de precision numerica en las capas lineales de la NPU (4, 8 o 16 bits) para equilibrar velocidad y fidelidad.
- Coexistencia de multiples instancias mediante afinidad de nucleos NPU (`AXERA_AFFINITY`).
- No se menciona soporte de tool calling, function calling ni modo de razonamiento explicito en la informacion disponible.

## Casos de uso

- OCR y extraccion de datos en documentos sobre dispositivo de borde: el modelo acepta imagenes y texto con un ViT ejecutado en NPU (185,5 ms en la imagen de prueba `bus.jpg`), lo que permite digitalizar tickets, formularios o etiquetas sin salir de la placa.
- Asistente conversacional local con contexto largo: el servidor admite 32.768 tokens de contexto y 8 sesiones simultaneas, adecuado para atencion al cliente o soporte interno en instalaciones sin acceso a la nube.
- Descripcion y clasificacion de imagenes en planta industrial: el reparto 100% NPU y la ausencia de retorno a CPU facilitan despliegues con requisitos de consumo y determinismo acotados.
- Validacion de calidad en linea de producto con entrada imagen-texto: el procesamiento visual en 199 ms end-to-end permite inspeccionar lotes en cadenas de produccion.
- Prototipado rapido de aplicaciones multimodales con clientes OpenAI: al exponer una API compatible, basta con cambiar la URL base para reutilizar codigo existente de SDK de OpenAI.
- Evaluacion comparativa de cuantizaciones en plataforma embebida: los scripts `bench.sh` y las tres variantes de pesos permiten medir en la propia placa el compromiso entre calidad y rendimiento (39,63 frente a 24,09 tokens/s en decodificacion monoflujo).
- Investigacion en eficiencia energetica de inferencia: la planificacion de 1, 2 o 4 nucleos NPU y la afinidad fisica permiten aislar el coste de cada configuracion de hardware.

## Benchmarks y rendimiento

Resultados declarados por el autor en placa AX8860P con 4 nucleos NPU, 48 GiB de CMM y ejecucion 100% en NPU (sin retorno a CPU). La model card no incluye resultados de benchmarks academicos estandar (MMLU, HumanEval, GSM8K u otros); los datos disponibles son mediciones de throughput de llama.cpp.

Rendimiento monoflujo en texto (`llama-bench`):

| Version | Tamano | Precision en NPU | Prefill 512 (t/s) | Prefill 2048 (t/s) | Prefill 4096 (t/s) | Decode 128 (t/s) |
|---|---|---|---|---|---|---|
| `Q4_K_M` | 5,28 GiB | NVFP4 4-bit | 4.190 | 5.123 | 4.828 | 39,63 |
| `Q8_0` | 8,86 GiB | MXFP8 8-bit | 2.001 | 3.130 | 3.019 | 24,09 |
| `BF16` | 16,68 GiB | MXFP8 8-bit (por defecto) | 1.946 | No disponible | 2.819 | 21,02 |

Rendimiento concurrente con `Q4_K_M` (8 sesiones, contexto de 32.768, CMM 8,19 GiB):

| Flujos | Prefill 512 total (t/s) | Prefill 2048 total (t/s) | Decode total (t/s) | Decode por flujo (t/s) |
|---|---|---|---|---|
| 1 | 2.904-2.926 | 4.498-4.632 | 36,1 | 36,1 |
| 2 | 3.812-3.825 | 4.716-4.785 | 67,3 | 33,7 |
| 4 | 4.318-4.337 | 4.695-4.748 | 125,5 | 31,4 |
| 8 | 4.613-4.687 | 4.669-4.734 | 238,1 (226,1 end-to-end) | 29,8 |
| 8 (KV de 17,4K) | No disponible | No disponible | 178,5 | 22,3 |

Rendimiento en modos adicionales:

- `Q8_0` con 8 flujos: 160,5 tokens/s de decode total (20,1 por flujo) y 124,7 tokens/s con KV de 17,4K.
- Vision (`bus.jpg`, 768 tokens de imagen, estado caliente): ViT 185,5 ms, extremo a extremo 199,0 ms; time-to-first-token multimodal de 610 ms y decode entre 37,8 y 39,1 tokens/s.

## Requisitos de hardware

- Plataforma objetivo: placas Axera AX8860 o AX8860P con SDK `V0.9.0+`; el autor declara funcionamiento con 48, 64 o 112 GiB de CMM.
- Memoria CMM estimada: 8,19 GiB con `Q4_K_M` y 11,51 GiB con `Q8_0` en inferencia concurrente; `BF16` ocupa 16,68 GiB de pesos y requiere capacidad adicional para cache.
- No requiere GPU convencional: la ejecucion es en la NPU integrada, con 1, 2 o 4 nucleos configurables.
- Aceleracion en escritorio con GPU no documentada en esta publicacion; el binario incluido es ARM64 para la plataforma Axera.
- Despliegue: `llama-server` y `llama-bench` propios del repositorio, con scripts `run.sh` y `bench.sh`; compatible con clientes OpenAI mediante HTTP.
- Latencia y throughput: 27,68 ms por paso de decodificacion en monoflujo `Q4_K_M`, 33,60 ms por paso con 8 flujos, y 610 ms de TTFT multimodal.
- Para reducir consumo de CMM en carga puramente textual se recomienda desactivar el modulo de vision (`VISION=0`).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-9B-AX8860-llama.cpp | 8,95 B | 32.768 | Si (imagen-texto) | Apache-2.0 | GGUF en Hugging Face, con binarios ARM64 en el repositorio |
| Qwen/Qwen3.5-9B | No disponible | No disponible | No disponible | No disponible | Pesos base en Hugging Face (referencia del autor) |
| Modelos de ~9B en GGUF para llama.cpp | Variable, 7-9 B | No disponible | No disponible | Segun cada autor | Amplia disponibilidad en GGUF, sin ruta NPU Axera documentada |

La comparacion con alternativas concretas de la misma categoria no puede completarse con la informacion disponible: la model card no cita modelos rivales ni datos de terceros. La distincion principal de esta publicacion es el soporte de backend NPU Axera y la distribucion de binarios precompilados, no diferencias en capacidad del modelo base.

## Limitaciones y advertencias

- El modelo base solo declara soporte de ingles y chino; otros idiomas, incluido el espanol, no estan garantizados.
- No hay datos publicados de sesgos, tasas de alucinacion ni evaluaciones de seguridad en la informacion disponible.
- La licencia Apache-2.0 permite uso comercial, pero las condiciones del modelo base Qwen3.5-9B no se detallan aqui y conviene revisarlas.
- Los binarios, scripts y resultados de rendimiento son especificos de la plataforma Axera AX8860/AX8860P; no se garantiza su funcionamiento en otras arquitecturas.
- El repositorio ocupa 42,5 GB, lo que incluye las tres cuantizaciones y los binarios; hay que prever espacio en disco.
- Los archivos descargados de Hugging Face no tienen permisos de ejecucion; deben lanzarse con `sh`, segun indica el autor.
- La ejecucion en NPU puede requerir compilacion de nuevas formas de calculo (con posterior cache), con una primera latencia mayor.
- El servidor debe detenerse con `Ctrl+C` para liberar correctamente los recursos de NPU y CMM.
- Los datos de rendimiento son mediciones del autor en condiciones concretas (estado caliente, version de build `4206a7744`) y no han sido replicados de forma independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AXERA-TECH/Qwen3.5-9B-AX8860-llama.cpp
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Repositorio llama.cpp (backend generico y documentacion): https://github.com/ggml-org/llama.cpp
