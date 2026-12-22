# loom-draft/heabsy-Qwen4-35B-A3B-Uncensored-loom

## Resumen

`loom-draft/heabsy-Qwen4-35B-A3B-Uncensored-loom` es un paquete de despliegue en formato Loom (`.loom` y un `model.json`) para el checkpoint GGUF `heabsy/Qwen4-35B-A3B-Uncensored-GGUF` en cuantizacion Q4_K_M. Lo publica el usuario `loom-draft` y se genera con la herramienta `loom-port` (sin LLM en el bucle) contra el runtime ROCm/hrx-system. No es un modelo entrenado desde cero: es un artefacto de portabilidad y ejecucion orientado a GPUs AMD, en concreto a los equipos Strix Halo.

El modelo subyacente, segun el nombre del checkpoint, es un Qwen4 de 35B de parametros totales con 3B activos (arquitectura MoE, aunque la model card no detalla la arquitectura). La variante "Uncensored" indica un ajuste fino que elimina o relaja los filtros de rechazo del modelo original. El paquete expone una API compatible con OpenAI (`/v1/chat/completions`) con 40.960 tokens de contexto por peticion y 1 peticion concurrente.

Su relevancia es acotada pero concreta: demuestra la viabilidad de servir un MoE de 35B en un APU AMD Strix Halo con un runtime alternativo a llama.cpp, con mejoras de decodificacion del 11-17 % a cambio de un prefill mucho mas lento (hasta un 75 % por debajo). Es un artefacto en estado de borrador ("draft runtime"), con 2 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el nombre indica MoE: 35B totales, 3B activos) |
| Parametros totales | 35B (segun el identificador del modelo) |
| Parametros activos | 3B (segun el identificador del modelo) |
| Longitud de contexto | 40.960 tokens por peticion (preset de Loom) |
| Tipos de cuantizacion | Q4_K_M (GGUF) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF empaquetado como programa `.loom` + `model.json` |
| Salida maxima | 4.096 tokens (preset `max_tokens`) |
| Concurrencia | 1 peticion concurrente |
| Modelo base | heabsy/Qwen4-35B-A3B-Uncensored-GGUF |
| Runtime | hrx-loom 0.3.0 (o build de loom-port `85a695125d`) |
| Hardware objetivo | AMD Strix Halo (ROCm) |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna ni el proceso de entrenamiento del modelo base. El identificador `Qwen4-35B-A3B` sugiere un transformer con mezcla de expertos (MoE) de 35B parametros totales y 3B activos por token, pero no hay confirmacion en la informacion disponible. Tampoco se documentan el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF, DPO o cualquier otra etapa de alineamiento. La etiqueta "Uncensored" implica un ajuste fino posterior sobre el modelo instructivo original para reducir los rechazos, pero el metodo exacto no se detalla.

La innovacion tecnica del paquete no esta en el modelo sino en el runtime: `loom-port` traduce el GGUF a programas `.loom` ejecutables sobre ROCm/hrx-system. El despliegue usa `--pool_backing=fixed` (reserva fija de memoria en lugar de crecimiento elastico) y `completion_spin_ns=4294967295` (espera activa de finalizaciones de GPU, que consume CPU mientras hay trabajo en vuelo). No hay cabecera MTP en el GGUF ni drafter publicado para este modelo, por lo que la decodificacion especulativa no esta disponible.

## Capacidades

- Generacion de texto conversacional a traves de una API compatible con OpenAI (`/v1/chat/completions`).
- Contexto de 40.960 tokens por peticion, suficiente para documentos largos y conversaciones multi-turno extensas.
- Tool calling / function calling: estado "no determinado" en la model card.
- Razonamiento / modo thinking: estado "no determinado".
- Razonamiento multi-paso y uso como agente: no determinado.
- Capacidades multilingues: no disponibles.
- Entrada de imagen: no soportada por Loom, aunque el modelo upstream si la soporta.
- Entrada/salida de audio: no determinado.
- Decodificacion especulativa: no aplicable (sin MTP head ni drafter).
- Muestreo: no determinado.

## Casos de uso

- Asistente conversacional local en un APU AMD Strix Halo: el paquete permite servir el modelo con `loom-serve` o Lemonade y consumirlo desde un cliente compatible con OpenAI, sin GPU dedicada.
- Procesamiento de documentos largos de hasta 40.960 tokens: analisis, resumen o extraccion de informacion sobre contratos, informes o codigo fuente en una sola peticion.
- Generacion de codigo en entornos con hardware AMD: el modelo base Qwen4 esta orientado a codigo y matematicas, y el paquete lo expone con una API estandar que se integra en scripts y pipelines.
- Experimentacion con modelos sin filtros de rechazo: la variante "Uncensored" permite investigar comportamiento en dominios donde el modelo original rechaza peticiones, siempre dentro del marco legal aplicable.
- Evaluacion de runtimes alternativos a llama.cpp: el paquete incluye benchmarks comparativos y sirve para medir el rendimiento de Loom frente a llama.cpp ROCm en el mismo hardware.
- Prototipado de aplicaciones de IA en local: con 1 peticion concurrente y 4.096 tokens de salida maxima, es adecuado para demos y pruebas de concepto de un solo usuario.
- Despliegue en entornos sin conexion: al ser un paquete autocontenido con pesos GGUF y runtime, puede ejecutarse en maquinas aisladas de red.

## Benchmarks y rendimiento

Rendimiento medido en AMD DevLab Dispatch Strix Halo (runner X2-LA03-S02-D01, limite de 85 W, Linux, 2026-12-22) frente a llama.cpp ROCm `llamacpp-rocm/b1414` con el mismo GGUF:

| Metrica | Loom | Margen vs mejor llama.cpp |
|---|---|---|
| Decode tok/s, prompt corto | 48,7 | +11 % |
| Decode tok/s, contexto 2k | 47,8 | +11 % |
| Decode tok/s, contexto 32k | 47,7 | +17 % |
| Prefill tok/s, documento 1k | 293,9 | -73 % |
| Prefill tok/s, documento 2k | 296,1 | -73 % |
| Prefill tok/s, documento 8k | 293,5 | -75 % |
| Prefill tok/s, documento 16k | 300,3 | -73 % |
| Prefill tok/s, documento 32k | 299,8 | -73 % |
| 4 streams, decode agregado | no medido | no medido |
| Decodificacion especulativa | no aplicable | no aplicable |

Notas de metodologia: valores medianos de 3 sesiones (mediana de muestras por sesion); llama.cpp con `-ngl 99 -cram 0 -c 65536 -np 1`; sin ajuste fino de parametros en ninguno de los dos motores; margen calculado como `(Loom / max(ROCm, Vulkan) - 1) × 100 %`. El roofline no se calculo.

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; un GGUF Q4_K_M de 35B ocupa aproximadamente 20-22 GB de pesos, mas la memoria del pool fijo y la cache KV para 40.960 tokens.
- GPU objetivo: AMD Strix Halo (APU con memoria unificada), segun los benchmarks del autor.
- Compatibilidad con GPU NVIDIA: no disponible; el runtime es ROCm/hrx-system.
- Cabe en GPU de consumo: no disponible; Strix Halo es un APU, no una GPU dedicada.
- Opciones de despliegue: `loom-serve` (hrx-loom 0.3.0 o build de loom-port `85a695125d`), Lemonade (`lemonade pull`), y llama.cpp ROCm como alternativa para el mismo GGUF.
- Latencia y throughput: decode de 47,7-48,7 tok/s y prefill de 293,5-300,3 tok/s en Strix Halo a 85 W (ver tabla de benchmarks).
- Concurrencia: 1 peticion simultanea.
- Requisito de build: el runtime publicado (hrx-loom 0.3.0 y Lemonade) no sirve estos programas; hay que compilar `loom-serve` desde el commit `85a695125d` de loom-port con Bazel.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| heabsy-Qwen4-35B-A3B-Uncensored-loom (este) | 35B totales / 3B activos | 40.960 tokens | 48,7 tok/s decode en Strix Halo | MIT | Paquete Loom en HF, 2 descargas |
| heabsy/Qwen4-35B-A3B-Uncensored-GGUF | 35B totales / 3B activos | no disponible | no disponible | MIT (segun este paquete) | GGUF en HF |
| Qwen4-35B-A3B (modelo original) | 35B totales / 3B activos | no disponible | no disponible | no disponible | no disponible |
| llama.cpp ROCm con el mismo GGUF | 35B totales / 3B activos | 65.536 tokens (configurado) | 43,9 tok/s decode (inferido del margen +11 %) | MIT | Runtime generico |

La comparativa se limita al mismo checkpoint y su runtime alternativo; no hay datos de modelos comparables de otros autores en la informacion disponible.

## Limitaciones y advertencias

- Estado de borrador: los programas provienen de loom-port `85a695125d` y no los sirven ni hrx-loom 0.3.0 ni Lemonade; hay que compilar `loom-serve` desde ese commit.
- Correctitud sin verificar: las puertas `kernel_tests`, `golden`, `compare` y `kl` figuran como "sin evidencia" en la model card.
- Prefill mucho mas lento que llama.cpp (hasta un 75 % por debajo), lo que penaliza cargas con prompts largos.
- Concurrencia limitada a 1 peticion; no apto para servidores multiusuario sin escalado horizontal.
- Salida maxima de 4.096 tokens por peticion.
- Sin soporte de imagen en Loom, aunque el modelo upstream si la tenga.
- Tool calling, razonamiento y muestreo sin determinar.
- La variante "Uncensored" puede producir contenido que el modelo original rechazaria; el responsable del despliegue debe aplicar sus propias salvaguardas y cumplir la normativa aplicable.
- Sesgos y riesgo de alucinacion: no documentados en la informacion disponible; son inherentes a cualquier LLM.
- Idiomas soportados no documentados.
- Licencia MIT: permite uso comercial, pero conviene verificar la licencia del modelo base upstream, que no se detalla.
- Solo 2 descargas y 0 likes: sin validacion de la comunidad.
- Los resultados de busqueda web sobre "Loom" corresponden a la herramienta de grabacion de video y a una marca de ropa, no al runtime Loom de este paquete; no son relevantes.

## Enlaces

- Hugging Face: https://huggingface.co/loom-draft/heabsy-Qwen4-35B-A3B-Uncensored-loom
- Modelo base GGUF: https://huggingface.co/heabsy/Qwen4-35B-A3B-Uncensored-GGUF
- Repositorio loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port: https://github.com/loom-fun/loom-port/tree/85a695125d5336f3c8181ad08d9732ee4263f94f
- ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/
- Ejecucion de benchmark (DevLab Dispatch): https://github.com/loom-fun/loom-port/actions/runs/50992004099
