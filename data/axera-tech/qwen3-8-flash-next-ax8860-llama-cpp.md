# AXERA-TECH/Qwen3.8-Flash-Next-AX8860-llama.cpp

## Resumen

Qwen3.8-Flash-Next-AX8860-llama.cpp es una distribucion cuantizada en GGUF del modelo Qwen3.8-Flash-Next (desarrollado por Qwen) preparada por AXERA-TECH para ejecutarse en los aceleradores NPU AX8860 y AX8860P mediante llama.cpp con el backend ggml-axera. El paquete incluye scripts de arranque, un fichero `model.json` compatible con `ax-model-manager` y soporte de servidor compatible con la API de OpenAI.

El modelo base es un transformer MoE hibrido de 48 capas que combina atencion GDN y QSA, con 512 expertos y 10 activos por token, y entrada multimodal de texto e imagen. La distribucion pesa unos 280,2 GB en el repositorio del Hub y declara 179.551.100.544 parametros totales en los metadatos, con una ventana de contexto maxima de 256K tokens.

Su relevancia practica reside en que demuestra inferencia MoE de gran tamano sobre hardware NPU dedicado: incorpora decodificacion especulativa DFlash2 en la propia NPU, concurrencia de hasta 8 usuarios con pool KV paginado, prefill empaquetado entre slots y una cache PLE en CMM de 20,25 GiB. Los datos de rendimiento publicados son mediciones del integrador en AX8860, no resultados de benchmarks academicos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE hibrido (48 capas, mezcla GDN/QSA), multimodal texto-imagen |
| Parametros totales | 179.551.100.544 (metadatos del Hub); la model card indica "125B-A6B" |
| Parametros activos | 6B (etiqueta A6B de la model card); 512 expertos, 10 activos por token |
| Longitud de contexto | Hasta 256K tokens (262.144) |
| Tipos de cuantizacion | FP8 y NVFP4 (mencionados en tags y en la model card); pesos en GGUF de 4 fragmentos |
| Idiomas soportados | Chino (zh) e ingles (en); el resto no disponible |
| Licencia | No disponible |
| Formato de pesos | GGUF (4 fragmentos), con scripts de llama.cpp/ggml-axera |
| Biblioteca | llama.cpp (backend ggml-axera) |
| Pipeline | image-text-to-text |

## Arquitectura y entrenamiento

La model card describe el modelo base como un MoE hibrido de 48 capas con mezcla de mecanismos GDN y QSA, 512 expertos y 10 expertos activados por token, con una etiqueta de 125B-A6B. Acepta texto e imagen como entrada y declara una ventana de contexto de hasta 256K tokens. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO.

La parte diferencial de esta distribucion es la ingenieria de inferencia sobre NPU: decodificacion especulativa DFlash2 con un kernel draft no causal de 5 capas (unos 5,4 ms por pasada) que propone 7 tokens y un kernel `Verify8` fusionado (unos 54,0-57,4 ms) que valida 8 posiciones en paralelo; concurrencia de 1 a 8 slots con `-kvu` (pool KV dinamico paginado) y prefill empaquetado entre slots; y una cache PLE en CMM de 20,25 GiB con 32 slabs (67,1M de slots) que evita el mmap continuo desde SSD. Los pesos se cargan en streaming directamente desde los 4 fragmentos GGUF a CMM, con un arranque en frio de 54-58 s y un incremento de memoria del sistema de unos 1,31 GiB.

## Capacidades

- Generacion de texto en chino e ingles con soporte de razonamiento por pasos.
- Generacion de codigo: la model card reporta escenarios de codigo con tasas de aceptacion del 73,8-76,8 % bajo decodificacion especulativa.
- Razonamiento matematico: escenarios de derivacion (por ejemplo, desarrollo de Maclaurin) con hasta 90,1 % de aceptacion especulativa en salidas largas.
- Entrada multimodal imagen-texto: el pipeline declarado es image-text-to-text y los ejemplos muestran consultas con una imagen (`bus.jpg`) y respuesta en texto.
- Modo de razonamiento configurable: `REASONING=on/off` y `REASONING_EFFORT=low/auto`, con etiquetas think por defecto desactivadas en los perfiles de mayor rendimiento.
- Servidor HTTP compatible con OpenAI (`/v1/chat/completions`) listo para integraciones existentes.
- Concurrencia de hasta 8 usuarios con pool KV paginado y prefill compartido entre slots.
- Contexto largo de hasta 262.144 tokens con recall exacto declarado al 100 % en pruebas de aguja en heno a 60K, 200K y 250K.

## Casos de uso

- Atencion al cliente automatizada: el modelo gestiona conversaciones multi-turno con hasta 256K tokens de historial, y la configuracion `multi-4` o `multi-8` permite atender varios usuarios simultaneos con un pool KV unificado, lo que reduce el coste por sesion frente a instancias independientes.
- Asistentes de programacion y agentes MCP: el perfil `agent-think-low` combina 128K de contexto, razonamiento ligero y decodificacion especulativa con `n_max=5`; la generacion de codigo ronda los 93,8-99,6 t/s, adecuado para ciclos de edicion asistida sobre repositorios completos.
- Analisis de documentos extensos: con 256K de ventana se puede enviar un manual, expediente o informe completo y hacer preguntas sobre cualquier seccion; el prefill se mantiene por encima de 1.160 t/s incluso a 250K tokens, y la prueba de aguja en heno reporta 100 % de recall a 60K, 200K y 250K.
- Procesamiento por lotes de resumenes: los escenarios de resumen de 2K, 4K y 8K dan 47,9-53,9 t/s con投机 decoding activo, lo que permite ingestas masivas de boletines, actas o articulos en una sola maquina.
- Generacion de graficos y arte vectorial: el escenario HTML/SVG alcanza 60,7 t/s con 42,5 % de aceptacion especulativa, suficiente para generar animaciones o diagramas en un flujo interactivo.
- Despliegue en el borde con hardware dedicado: sobre AX8860/AX8860P con 128 GB de memoria (16 GiB de sistema y 112 GiB de CMM) se ejecuta un MoE multimodal de 179.551.100.544 de pesos sin GPU, con un arranque en frio de menos de un minuto.
- Razonamiento matematico asistido en entornos aislados: el escenario de derivacion simbólica produce 96,1 t/s en salidas de 512 tokens y hasta 107,2 t/s en salidas de 1.536 tokens, lo que permite iterar sobre demostraciones largas sin salir de la red local.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K) en la informacion disponible. Las mediciones publicadas por AXERA-TECH son de rendimiento de inferencia en AX8860/AX8860P con los 4 fragmentos GGUF cargados en CMM y 20,25 GiB de cache PLE:

| Escenario de inferencia | Sin especulacion | DFlash2 (n_max=7) | Notas |
|---|---:|---:|---|
| Codigo (`short`) | 40,2 t/s | 93,8 t/s (sesion neta 99,6 t/s) | Aceptacion 73,8-76,8 %; 2,33x-2,48x |
| Matematica (`maclaurin_t0`, 512 tok) | 39,9 t/s | 96,1 t/s | Aceptacion 80,4 %; 2,41x |
| Matematica 1.536 tok | No disponible | 105,2-107,2 t/s | Aceptacion 90,1 %, longitud media 7,31 |
| Muestreo no codicioso (`T=0.6`) | 38,9 t/s | 88,9 t/s | Aceptacion 74,9 %; 2,29x |
| HTML/SVG animacion | 39,8 t/s | 60,7 t/s | Aceptacion 42,5 %; 1,53x |
| Resumen 2K / 4K / 8K | 40,5 / 40,6 / 41,0 t/s | 47,9 / 48,7 / 53,9 t/s | 1,18x / 1,20x / 1,32x |
| Prefill 2K / 4K / 8K | 1.086 / 1.334 / 1.505 t/s | No disponible | 48 capas fusionadas |
| Prefill 60K / 200K / 250K | 1.262 / 1.186 / 1.167 t/s | No disponible | Decode 60K 54,5 t/s; 250K 40,0 t/s |
| Concurrencia 2 (`4x8`) | No disponible | 90,8 t/s (47,2 por usuario) | Agregado |
| Concurrencia 4 (`4x8`) | No disponible | 105,0 t/s (29,4 por usuario) | Agregado |
| Concurrencia 8 (`8x4`) | No disponible | 138,1 t/s (18,6 por usuario) | Batch8 puro: 84,1-88,8 t/s |
| Prefill empaquetado, 4x1K | No disponible | 941,6 t/s | +40,9 % frente a slots independientes |

Medidas de sistema asociadas: arranque en frio de 54-58 s, pico de CMM de 98,7 GiB (limite 112 GiB, margen 13,3 GiB) con `-np 8 -c 262144`, kernel `Verify8` de 54,0-57,4 ms y kernel draft de unos 5,4 ms.

## Requisitos de hardware

- Plataforma objetivo: AX8860 o AX8860P, con SDK V0.9.0 o superior.
- Memoria: 128 GB, recomendado mediante `ax-config` en la configuracion 16 GiB de sistema mas 112 GiB de CMM; con `-np 8 -c 262144` el pico de CMM llega a 98,7 GiB.
- Almacenamiento: los 280,2 GB del repositorio requieren descarga a NVMe SSD; la carga en streaming evita una segunda cache en disco.
- GPU consumer: no aplica; esta distribucion esta pensada para NPU AXERA y los kernels ggml-axera. No se han publicado datos para RTX 4090, A100 ni H100 en esta informacion.
- Despliegue: llama.cpp con backend ggml-axera; servidor compatible con OpenAI mediante `run.sh -s 8080`; despliegue guiado con `ax-model-manager >= v0.8.5` y el `model.json` v6 incluido; pruebas de rendimiento con `bench.sh`.
- Cache especifico: 20,25 GiB de CMM para la cache PLE de 32 slabs, desactivable con `PLE_CMM_MIB=0`.
- Latencia estimada: paso de decodificacion nativo de 24,6 ms; kernel de verificacion de 54,0-57,4 ms para 8 posiciones; prefill entre 1.086 y 1.505 t/s segun longitud.
- Perfiles incluidos: `default` (1 slot, 32K), `agent-think-low` (1 slot, 128K), `long-256k` y `long-256k-think` (1 slot, 256K), `multi-4` (4 slots, 128K), `multi-8` (8 slots, 128K) y `multi-8-256k` (8 slots, 256K).

## Comparativa con modelos similares

No se dispone de datos comparativos de modelos de la misma categoria en la informacion proporcionada, mas alla de las variantes del propio Qwen3.8-Flash-Next distribuidas por Qwen. La tabla recoge unicamente los datos disponibles de este paquete.

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-Flash-Next-AX8860-llama.cpp | 179.551.100.544 totales, etiqueta 125B-A6B | 256K | 40,05 t/s decode sin especulacion; hasta 107,2 t/s con DFlash2; 1.505 t/s prefill 8K | No disponible | Hugging Face, repo de 280,2 GB |
| Otras distribuciones de Qwen3.8-Flash-Next | No disponible | No disponible | No disponible | No disponible | No disponible |
| Otras alternativas de la categoria | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- La licencia no figura en la informacion disponible: antes de cualquier uso comercial hay que consultar la licencia del modelo base en el repositorio de Qwen, porque esta distribucion solo declara el modelo base `Qwen/Qwen3.8-Flash-Next`.
- Dependencia estricta de hardware: los kernels son especificos de AX8860/AX8860P y del SDK V0.9.0 o superior; no se documenta ejecucion en GPU o CPU convencionales.
- Requisito de memoria elevado: 128 GB de plataforma y hasta 98,7 GiB de CMM en el perfil `multi-8-256k`, lo que descarta equipos de escritorio convencionales.
- Idiomas declarados solo chino e ingles; el comportamiento en castellano u otros idiomas no esta documentado en la informacion disponible.
- Los datos de rendimiento son mediciones del integrador en su propio hardware y con sus propios prompts; no son benchmarks estandarizados y pueden variar con el lote, la temperatura y la longitud de salida.
- La decodificacion especulativa depende de la tasa de aceptacion: en tareas de baja aceptacion como SVG (42,5 %) la mejora baja a 1,53x, y en escenarios de aceptacion muy baja se recurre a un control adaptativo que reduce la ganancia.
- En el perfil `multi-8-256k` la cache en RAM se reduce a 0 MiB, por lo que se depende de otros niveles de cache del servidor.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad o de tasas de alucinacion para esta distribucion ni para el modelo base.
- Sesgos: no se documenta ninguna evaluacion de sesgos o seguridad en la informacion disponible.
- Los scripts suministrados no incluyen permiso de ejecucion al descargarse; hay que invocarlos explicitamente con `sh`.
- El modelo declara etiquetas think y un modo de razonamiento desactivable; los perfiles de maximo rendimiento lo desactivan, lo que puede degradar tareas que requieran cadena de razonamiento explicita.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AXERA-TECH/Qwen3.8-Flash-Next-AX8860-llama.cpp
- Modelo base Qwen3.8-Flash-Next: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- `ax-config`: https://github.com/AXERA-TECH/ax-config
- `ax-model-manager`: https://github.com/AXERA-TECH/ax-model-manager
- README en ingles: https://huggingface.co/AXERA-TECH/Qwen3.8-Flash-Next-AX8860-llama.cpp/blob/main/README_EN.md
