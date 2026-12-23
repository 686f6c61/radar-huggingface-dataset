# loom-draft/openbmb-MiniCPM-V-4.7-1B-loom

## Resumen

`loom-draft/openbmb-MiniCPM-V-4.7-1B-loom` es un paquete de despliegue en formato Loom (programas `.loom` y una tarjeta `model.json`) generado a partir del checkpoint GGUF sin modificar `openbmb/MiniCPM-V-4.7-1B-gguf`, en concreto la cuantizacion `MiniCPM-V-4_7-1B-Q4_K_M.gguf`. Lo publica el usuario `loom-draft` y se produce con la herramienta `loom-port`, un generador que traduce el GGUF a programas ejecutables para el runtime Loom de ROCm (hrx-system), sin ningun LLM en el bucle de generacion.

El modelo subyacente es MiniCPM-V 4.7 en su variante de 1B de parametros, un modelo multimodal de la familia MiniCPM-V de OpenBMB. Sin embargo, este paquete Loom concreto solo expone la ruta de texto: la entrada de imagen no esta soportada por Loom, aunque el modelo original si la tenga. El interes practico del paquete es el rendimiento en GPUs AMD Strix Halo (APU con memoria unificada), donde el autor reporta mejoras de hasta +51 % en prefill y +10 % en decode frente a llama.cpp ROCm con el mismo GGUF.

Es un artefacto experimental y de borrador ("draft runtime"): requiere `loom-serve` compilado desde un commit concreto de `loom-port` y no funciona con las versiones publicadas de hrx-loom 0.3.0 ni con Lemonade sin ese paso previo. No es un modelo nuevo ni un fine-tune, sino un empaquetado de inferencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible en la informacion proporcionada (modelo base MiniCPM-V 4.7, familia multimodal de OpenBMB) |
| Parametros totales | 1B (segun el nombre del modelo base, MiniCPM-V-4.7-1B) |
| Parametros activos | no disponible |
| Longitud de contexto | 40.960 tokens por peticion (limite del preset Loom) |
| Tipos de cuantizacion | Q4_K_M (unica incluida en el paquete) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF de origen; empaquetado como programas `.loom` + `model.json` |
| Tamano del repo | 0,0 GB (segun metadatos de Hugging Face) |
| Concurrencia | 1 peticion concurrente |
| Maximo de tokens de salida | 4.096 (preset `max_tokens`) |
| API | compatible con OpenAI (`/v1/chat/completions`) |
| Hardware objetivo | AMD Strix Halo (ROCm / hrx-system) |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna del modelo base en la documentacion proporcionada: no se detallan tipo de transformer, mecanismos de atencion, datos de entrenamiento, numero de tokens, composicion del dataset ni si hubo RLHF, DPO u otras fases de alineamiento. Lo unico conocido por el nombre del checkpoint es que pertenece a la familia MiniCPM-V 4.7 de OpenBMB y que la variante empaquetada tiene 1B de parametros.

El paquete Loom en si no modifica los pesos: parte del GGUF `MiniCPM-V-4_7-1B-Q4_K_M.gguf` sin cambios y genera programas `.loom` mediante `loom-port` (commit `85a695125d`), construidos contra ROCm/hrx-system (`cffb8e5e85`) con backports del runtime de loom-port. La innovacion tecnica destacable no esta en el modelo sino en el runtime: ejecucion nativa sobre GPUs AMD con espera activa de finalizaciones (`completion_spin_ns=4294967295`) y pool de memoria fijo (`--pool_backing=fixed`), que es la configuracion usada en las mediciones de rendimiento. No hay cabezal MTP en el GGUF ni drafter publicado para este modelo exacto, por lo que la decodificacion especulativa no esta disponible.

## Capacidades

- Generacion de texto por API compatible con OpenAI (`/v1/chat/completions`).
- Contexto de hasta 40.960 tokens por peticion.
- Salida de hasta 4.096 tokens por respuesta (limite del preset).
- Concurrencia limitada a 1 peticion simultanea.
- Tool calling / function calling: no determinado en la informacion disponible.
- Razonamiento / modo thinking: no determinado en la informacion disponible.
- Entrada de imagen: no soportada por Loom, aunque el modelo base MiniCPM-V si la tiene.
- Entrada/salida de audio: no aplicable.
- Decodificacion especulativa: no aplicable (sin cabezal MTP ni drafter).
- Capacidades multilingues: no disponible.
- Soporte de agentes y razonamiento multi-paso: no determinado.

## Casos de uso

- Servicio de chat de texto en local sobre APUs AMD Strix Halo: el paquete expone un endpoint compatible con OpenAI y un modelo de 1B en Q4_K_M, adecuado para asistentes ligeros en equipos con memoria unificada donde no hay GPU dedicada.
- Procesamiento de documentos largos en local: con 40.960 tokens de contexto y un prefill medido de 12.856,5 tok/s en documentos de 2k y 6.407,1 tok/s en documentos de 32k, es viable resumir o extraer informacion de documentos extensos en una sola pasada.
- Evaluacion comparativa de runtimes de inferencia en AMD: el paquete incluye metodologia y resultados frente a llama.cpp ROCm, por lo que sirve como banco de pruebas reproducible para medir el runtime Loom en Strix Halo.
- Prototipado de aplicaciones de texto con API OpenAI-compatible: permite sustituir un endpoint remoto por uno local en desarrollo sin cambiar el codigo cliente, usando `curl` o cualquier SDK compatible.
- Generacion de texto de baja latencia en entornos de un solo usuario: el decode de 272,8 tok/s en prompt corto y 168,4 tok/s con 32k de contexto lo hace adecuado para interaccion en tiempo real con una unica sesion.
- Integracion en pipelines de CI para validacion de kernels y runtime: los resultados de las puertas de correccion (`kernel_tests`, `golden`, `compare`, `kl`) permiten usar el paquete como caso de prueba del generador `loom-port` en integracion continua.
- Despliegue controlado en hardware ROCm con memoria fija: la opcion `--pool_backing=fixed` reserva el pool de memoria por adelantado, util en entornos donde se necesita un consumo de memoria determinista.

## Benchmarks y rendimiento

Rendimiento medido en AMD DevLab Dispatch Strix Halo (runner X2-LA03-S03-D03), limite de potencia 85 W, Linux, frente a llama.cpp ROCm `llamacpp-rocm/b1412` con el mismo GGUF y los mismos prompts. Valores medianos de 6 sesiones.

| Metrica | Loom | Margen vs mejor llama.cpp |
|---|---|---|
| Decode tok/s, prompt corto | 272,8 | +10 % |
| Decode tok/s, contexto 2k | 252,6 | +7 % |
| Decode tok/s, contexto 32k | 168,4 | +3 % |
| Prefill tok/s, documento 1k | 12.636,0 | +51 % |
| Prefill tok/s, documento 2k | 12.856,5 | +46 % |
| Prefill tok/s, documento 8k | 11.481,5 | +35 % |
| Prefill tok/s, documento 16k | 9.387,7 | +33 % |
| Prefill tok/s, documento 32k | 6.407,1 | +12 % |
| 4 streams, decode agregado | no medido | no medido |
| Decodificacion especulativa | no aplicable | no aplicable |

Metodologia: Loom con espera activa de finalizaciones; llama.cpp con `-ngl 99 -cram 0 -c 65536 -np 1`. Sin barrido de ajuste en ninguno de los dos motores. El margen se calcula como `(Loom / max(ROCm, Vulkan) - 1) x 100 %`. Medicion del 2026-12-20. El techo roofline no se calculo.

No se han publicado resultados de benchmarks de calidad del modelo (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. Las puertas de correccion (`kernel_tests`, `golden`, `compare`, `kl`) figuran como "sin evidencia" en la documentacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; al ser un modelo de 1B en Q4_K_M, el peso de los pesos es de aproximadamente 0,6-0,8 GB, pero el paquete no publica una cifra de memoria total del preset.
- Hardware objetivo: AMD Strix Halo (APU con memoria unificada), ejecutado en runners AMD DevLab Dispatch.
- GPU recomendadas: no disponible; las mediciones son exclusivamente sobre Strix Halo con ROCm.
- Compatibilidad con GPU consumer: no disponible; no hay datos para RTX 4090, A100, H100 ni otras.
- Opciones de despliegue: `loom-serve` (instalado con `pipx install "hrx-loom[hf]==0.3.0"`, aunque la version publicada 0.3.0 no sirve estos programas y hay que compilar `loom-serve` desde el commit `85a695125d` de `loom-port`), Lemonade (`lemonade pull loom-draft/openbmb-MiniCPM-V-4.7-1B-loom`, con la misma limitacion de version), y `loom-fetch` para descargar el paquete.
- Latencia y throughput: 272,8 tok/s de decode en prompt corto, 252,6 tok/s con 2k de contexto y 168,4 tok/s con 32k; prefill entre 6.407,1 y 12.856,5 tok/s segun longitud del documento.
- Concurrencia: 1 peticion concurrente; la fila de 4 streams no tiene valor medido.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| loom-draft/openbmb-MiniCPM-V-4.7-1B-loom | 1B | 40.960 tokens | `.loom` + `model.json` | MIT | Solo texto en Loom; runtime ROCm para Strix Halo; borrador |
| openbmb/MiniCPM-V-4.7-1B-gguf (modelo base) | 1B | no disponible | GGUF | MIT | Checkpoint original; soporta imagen en el modelo base |
| llama.cpp ROCm (referencia de rendimiento) | 1B (mismo GGUF) | 65.536 tokens configurados (`-c 65536`) | GGUF | MIT (del modelo) | Motor de inferencia usado como comparativa; hasta 51 % mas lento en prefill |

No se dispone de datos de otros modelos de la misma categoria en la informacion proporcionada para ampliar la comparativa.

## Limitaciones y advertencias

- Runtime en estado de borrador: los programas se generaron con `loom-port` `85a695125d` y no los sirven hrx-loom 0.3.0 publicado ni Lemonade sin compilar `loom-serve` desde ese commit.
- Solo texto: la entrada de imagen no esta soportada por Loom, pese a que el modelo base MiniCPM-V si la tiene.
- Concurrencia de 1 peticion: no apto para cargas con multiples usuarios simultaneos.
- Limite de salida de 4.096 tokens impuesto por el preset.
- Sin evidencia de correccion: las puertas `kernel_tests`, `golden`, `compare` y `kl` figuran como "sin evidencia" en la documentacion, por lo que la fidelidad numerica frente a llama.cpp o frente a la matematica exacta del modelo no esta verificada.
- Sin decodificacion especulativa: no hay cabezal MTP en el GGUF ni drafter publicado para este modelo.
- Tool calling, modo de razonamiento y muestreo: no determinados; no se debe asumir su funcionamiento en produccion.
- Hardware restringido: las mediciones y el soporte se limitan a AMD Strix Halo con ROCm; no hay datos para otras GPUs.
- Sesgos y riesgo de alucinacion: no disponible; no se publican evaluaciones de sesgo ni de calidad del modelo base en la informacion proporcionada.
- Idiomas: no disponible; no se especifica que idiomas soporta.
- Licencia MIT: permite uso comercial, pero el estado de borrador del runtime y la ausencia de pruebas de correccion desaconsejan su uso en produccion sin validacion previa.
- El tamano del repositorio aparece como 0,0 GB en los metadatos, lo que no refleja necesariamente el contenido real del paquete.

## Enlaces

- Hugging Face: https://huggingface.co/loom-draft/openbmb-MiniCPM-V-4.7-1B-loom
- Modelo base GGUF: https://huggingface.co/openbmb/MiniCPM-V-4.7-1B-gguf
- Repositorio loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/85a695125d5336f3c8181ad08d9732ee4263f94f
- Runtime hrx-system (ROCm): https://github.com/ROCm/hrx-system
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/
- Ejecucion de benchmark (DevLab Dispatch run 50620062890): https://github.com/loom-fun/loom-port/actions/runs/50620062890
