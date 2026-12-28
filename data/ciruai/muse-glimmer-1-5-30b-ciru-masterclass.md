# ciruai/Muse-Glimmer-1.5-30B-Ciru-MASTERCLASS

## Resumen

Muse-Glimmer-1.5-30B-Ciru-MASTERCLASS es una cuantizacion optimizada del modelo multimodal de vision y texto Muse-Glimmer-1.5-30B de meta-models, publicada por ciruai. Frente al lanzamiento original de 30.000 millones de parametros, esta version comprime los pesos a una mezcla de INT4 (4,0625 bpw) en las capas mayoritarias y 6,25 bpw en las capas sensibles, reduciendo el peso en disco a 17,87 GiB y el peso en GPU a 18,51 GiB, frente a los 27,16 y 27,80 GiB del hermano de 7 bits CROWN.

El modelo esta disenado para ejecutarse nativamente en hardware AMD Strix Halo (gfx1151, Ryzen AI Max+ 395 / Radeon 8060S) mediante el motor propietario muse15-halo v2.3 escrito en C++20 e HIP. Es relevante ahora porque demuestra que un VLM de 30B con contexto nativo de hasta 1M de tokens puede servirse en una maquina de 128 GB de memoria unificada con velocidades de decodificacion de 39-45 tok/s por usuario, gracias a decodificacion especulativa DFlash-2, y con un rendimiento agregado de 161,9 tok/s a 16 usuarios concurrentes.

El sistema combina el LLM cuantizado con un codificador de vision BF16 sin perdida de 50 capas (3,58 GiB) y una cache KV F16 paginada que soporta hasta 1M de tokens de contexto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de 52 capas (LLM) + codificador de vision BF16 de 50 capas, decodificacion especulativa DFlash-2 con Coupled Gumbel-Max |
| Parametros totales | 30.000 millones |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Hasta 1.048.576 tokens (1M, contexto nativo) |
| Tipos de cuantizacion | IU4_G256_SYM (4,0625 bpw, rotacion Hadamard H_256) en capas L04-L51; G6U_Fscale (6,25 bpw) en L00-L03, attn_kv, attn_o y lm_head; embeddings en BF16 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Pesos propios del motor muse15-halo (formato IU4/G6U); el repo incluye codigo C++20/HIP en `engine/`; no se indican pesos GGUF ni safetensors |

## Arquitectura y entrenamiento

La arquitectura es un transformer de 52 capas (se mencionan capas L00 a L51) con un codificador de vision BF16 de 50 capas lazy-loaded de 3,58 GiB. La cuantizacion se realizo con GPTQ/LDLQ de rango completo calibrado con 183K tokens de multiples dominios, usando rotacion Hadamard H_256 para las capas en IU4 y el esquema G6U_Fscale para las capas sensibles. Las capas mayoritarias (attn_qgate, mlp_gu, mlp_down en L04-L51) ocupan 230-235 GB/s de ancho de banda de decodificacion en el hardware objetivo.

La inferencia acelera la generacion mediante decodificacion especulativa DFlash-2 con un drafter Coupled Gumbel-Max sin perdida (0 ULP), capturado extremo a extremo en hipGraph. El motor muse15-halo v2.3 ejecuta 65 kernels GPU sin spills. No se han publicado datos sobre el proceso de entrenamiento del modelo base (numero de tokens, composicion del dataset, uso de RLHF o DPO); lo disponible son los detalles de la cuantizacion y del motor de inferencia.

## Capacidades

- Generacion de texto conversacional en pipeline image-text-to-text.
- Vision: procesamiento de imagenes de alta fidelidad con codificador BF16 de 50 capas.
- Contexto largo: ventana nativa de hasta 1M tokens, con 9/9 needles passkey resueltos hasta 131K.
- Razonamiento y codigo: 163-164 de 164 aciertos en HumanEvalSweep.
- Matematicas: hasta 85,3 tok/s en tareas matematicas en modo decode especulativo.
- Tool calling y function calling: la model card menciona que la libreria libpcre2-8 es necesaria para no romper las llamadas a herramientas.
- Servicio multiusuario con ajustes de muestreo independientes por peticion y cache de prefijos.
- Decodificacion especulativa DFlash-2 activa en modo multiusuario.

## Casos de uso

- Inferencia local de VLM en estacion de trabajo AMD Strix Halo: el modelo cabe en 128 GB de memoria unificada con 18,51 GiB de pesos y un codificador de vision de 3,58 GiB, permitiendo desplegar un VLM de 30B sin GPU dedicada, con decodificacion de 39-45 tok/s por usuario.
- Analisis de documentos extensos con imagenes: la ventana de 1M tokens permite procesar documentos largos y paginas escaneadas en una sola peticion, con needles validados hasta 131K.
- Generacion de codigo asistida: con 163-164/164 en HumanEvalSweep y 34,5 tok/s en tareas de codigo, el modelo es apto para autocompletado e integracion en pipelines de CI/CD con tool calling.
- Servidor interno multiusuario: el motor v2.3 alcanza 161,9 tok/s agregados con 16 peticiones concurrentes (12,2 tok/s medianos por usuario), adecuado para equipos pequenos con demanda compartida.
- Atencion al cliente con contexto largo y vision: la interseccion de vision y 1M de contexto permite interpretar capturas de pantalla o tickets escaneados en conversaciones multi-turno sin truncar el historial.
- Razonamiento matematico y tutorizacion interactiva: hasta 85,3 tok/s en tareas matematicas con decodificacion especulativa, apto para aplicaciones interactivas de resolucion de problemas.
- Investigacion reproducible en hardware AMD: el repositorio incluye recepciones de benchmarks y checksums SHA-256 para reproducir resultados en gfx1151.

## Benchmarks y rendimiento

Medidas declaradas por el autor para muse15-halo v2.2 (v2.3 re-verificado en single-user) en un nodo de 128 GB AMD Strix Halo.

| Metrica | MASTERCLASS | CROWN |
|---|---|---|
| Pesos LLM + DFlash-2 (disco / GPU) | 17,87 / 18,51 GiB | 27,16 / 27,80 GiB |
| Decodificacion greedy (T=0) | 44,58 tok/s | 28,1 tok/s (1 usuario, sampled) |
| Decodificacion sampled (T=1.0) | 39,89 tok/s | No disponible |
| Prefill 4K exacto W4A8 | 552 tok/s | No disponible |
| Prefill 4K opt-in W4A4 | 792,9 tok/s | No disponible |
| Agregado B=16 | 199,1 tok/s (benchmark antiguo) / 161,9 tok/s (servidor v2.3) | 108,3 tok/s |
| HumanEvalSweep | 163-164/164 | No disponible |
| Passkey needles | 9/9 hasta 131K | No disponible |

Mejoras frente a llama.cpp ROCm 17 GB en la misma arquitectura de texto de 52 capas: 1,32x en W4A8 y 1,90x en W4A4 en prefill de 4K. Aceleracion DFlash-2 frente a autoregresivo plano B=1: 3,30x greedy y 2,95x sampled.

## Requisitos de hardware

- VRAM: aproximadamente 18,51 GiB para pesos LLM + DFlash-2 y 3,58 GiB adicionales para el codificador de vision; a anadir la cache KV F16 paginada (la cache de prefijos ocupa alrededor de 20 GiB con contexto de 131K por defecto, reducible a unos 10 GiB con `--kv-tokens 131072 --prefix-snapshots 8`).
- Memoria recomendada: nodo AMD Strix Halo con 128 GB de memoria unificada; no se reportan requisitos para GPU NVIDIA.
- GPU compatibles: Ryzen AI Max+ 395 / Radeon 8060S (gfx1151) con ROCm/HIP; el motor esta orientado exclusivamente a esta plataforma.
- Consumer GPU: no hay datos de compatibilidad con RTX u otras GPU de consumo; el diseno asume memoria unificada de gran capacidad.
- Opciones de despliegue: engine propio muse15-halo v2.3 (C++20/HIP con `build.py`); la model card compara frente a llama.cpp ROCm como referencia, pero no confirma pesos GGUF para este repo.
- Latencia multiusuario: el motor v2.3 mantiene la pausa maxima de 1,2-1,3 s ante peticiones de 8,9K tokens con otros usuarios activos.
- Latencia y throughput detallados por batch en `benchmarks/multi_user_v23_sozo.json`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento clave | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MASTERCLASS (este repo) | 30B | 1M | 44,58 tok/s greedy, 163-164/164 HumanEvalSweep | Apache 2.0 | Hugging Face, motor C++20/HIP propietario |
| Ciru CROWN | 30B | 1M (mismo base) | 28,1 tok/s 1 usuario; 27,16 GiB en disco (7 bits) | Apache 2.0 | Hugging Face |
| Muse-Glimmer-1.5-30B (base) | 30B | 1M | No disponible (pesos sin cuantizar) | No disponible en la informacion | Hugging Face (meta-models) |
| Llama.cpp ROCm 17 GB (referencia) | 30B (misma arquitectura) | No disponible | 1,32x / 1,90x inferior en prefill 4K | No disponible | No disponible |

## Limitaciones y advertencias

- Motor propietario: la inferencia depende del motor muse15-halo C++20/HIP especifico para gfx1151; no hay soporte documentado en vLLM, Ollama ni TGI.
- Actualizacion obligatoria: las versiones v2.2 del motor leian peor las peticiones de mas de 4096 tokens y rompian tool calls sin libpcre2-8; es necesario recompilar con v2.3.
- Sin datos de idiomas: no se detalla que idiomas soporta el modelo ni sus niveles de calidad fuera del ingles.
- Sin datos de entrenamiento: no hay informacion sobre dataset, RLHF o sesgos del modelo base.
- Riesgo de alucinacion: no evaluado en la informacion disponible; los benchmarks son de codigo y needles, no de factualidad.
- Concurrencia: la decodificacion especulativa se desactiva cuando se llenan los 16 slots del servidor; a 16 usuarios la velocidad mediana baja a 12,2 tok/s.
- Licencia Apache 2.0 heredada, aunque el codigo propietario del motor puede tener condiciones adicionales no detalladas en la ficha (ver NOTICE.md del repo).
- Solo 0 descargas y 1 like; el modelo no ha sido validado por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/ciruai/Muse-Glimmer-1.5-30B-Ciru-MASTERCLASS
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Modelo base assistant: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-assistant
- Hermano 7-bit: https://huggingface.co/ciruai/Muse-Glimmer-1.5-30B-Ciru-CROWN
- Demos 3D Pagoda: https://llm.ciru.ai/pixeltest/enhanced-pagoda/
- Guia del motor: `engine/README.md` dentro del repo
- Benchmarks: `benchmarks/multi_user_v23_sozo.json` y resto de `benchmarks/`
- Checksums: `SHA256SUMS`
- Creditos y licencias: `NOTICE.md`
