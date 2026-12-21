# loom-draft/mradermacher-AdaVaR-3B-loom

## Resumen

AdaVaR-3B es un modelo de lenguaje de 3.000 millones de parametros, distribuido originalmente en formato GGUF por el usuario mradermacher a partir del checkpoint `ZejunLi/AdaVaR-3B`. Esta ficha concreta, `loom-draft/mradermacher-AdaVaR-3B-loom`, no es un modelo nuevo sino un paquete de despliegue para Loom (el runtime de ROCm/hrx-system): contiene los programas `.loom` generados por `loom-port` y una tarjeta `model.json` que permiten servir el GGUF `AdaVaR-3B.Q4_K_M.gguf` sin modificar en GPUs AMD, en concreto en Strix Halo.

El interes de esta publicacion es de infraestructura mas que de modelado: demuestra que un checkpoint GGUF de 3B puede ejecutarse en un runtime alternativo a llama.cpp con mejoras de prefill (hasta +52 % en documentos de 1k tokens) y un decode ligeramente superior en contexto corto (+6 %), a costa de perder rendimiento en contexto largo (-18 % a 32k). El paquete esta marcado explicitamente como "draft runtime": requiere compilar `loom-serve` desde un commit concreto de `loom-port`, porque las versiones publicadas de hrx-loom 0.3.0 y Lemonade todavia no pueden servirlo.

La licencia es MIT y el contexto declarado es de 40.960 tokens por peticion, con 1 peticion concurrente y un maximo de 4.096 tokens de salida en el preset. No hay informacion sobre arquitectura interna, datos de entrenamiento ni benchmarks de calidad del modelo base en la documentacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base de 3B; no se detalla transformer, MoE ni hibrida) |
| Parametros totales | 3B (segun el nombre del checkpoint AdaVaR-3B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 40.960 tokens por peticion |
| Tipos de cuantizacion | Q4_K_M (unico incluido en este paquete) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF dentro de un paquete Loom (`.loom` + `model.json`); el GGUF de origen es `AdaVaR-3B.Q4_K_M.gguf` |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura del modelo base AdaVaR-3B en la documentacion proporcionada: no se especifica si es un transformer denso, MoE o hibrido, ni el numero de capas, dimensiones de atencion o vocabulario. Tampoco hay datos sobre el corpus de entrenamiento, numero de tokens, composicion del dataset ni si se aplicaron tecnicas de alineacion como RLHF o DPO.

Lo que si documenta esta publicacion es la capa de ejecucion: el paquete ha sido generado con `loom-port` (commit `85a695125d`), compilado contra `ROCm/hrx-system` (commit `cffb8e5e85`) con backports de runtime propios. Los programas `.loom` se generan automaticamente a partir del GGUF, sin intervencion de un LLM en el bucle de generacion. El runtime expone una API compatible con OpenAI (`/v1/chat/completions`) y permite ajustes de ejecucion como `completion_spin_ns=4294967295` (espera activa de finalizaciones de GPU, que consume CPU mientras hay trabajo en vuelo) y `--pool_backing=fixed` (reserva fija del pool de memoria en lugar de crecimiento elastico). No hay decodificacion especulativa: el GGUF no incluye cabeza MTP y no existe un drafter publicado para este modelo exacto.

## Capacidades

- Generacion de texto conversacional mediante API compatible con OpenAI (`/v1/chat/completions`).
- Procesamiento de prompts largos: prefill de documentos de hasta 32k tokens medido en el benchmark del autor.
- Contexto de 40.960 tokens por peticion, con maximo de 4.096 tokens de salida segun el preset.
- Concurrencia limitada a 1 peticion simultanea en la configuracion documentada.
- Tool calling: no aplicable segun la tabla de features del paquete.
- Razonamiento o modo thinking: no aplicable.
- Ajuste de esfuerzo de razonamiento: no aplicable.
- Decodificacion especulativa: no aplicable.
- Entrada de imagen: no soportada por Loom, aunque el modelo upstream si la tiene.
- Entrada o salida de audio: no aplicable.
- Muestreo: estado no determinado en la documentacion.
- Capacidades multilingues: no disponible.

## Casos de uso

- Despliegue en equipos AMD Strix Halo: el paquete esta pensado para ejecutarse en APUs Strix Halo con ROCm, donde Loom ofrece un prefill entre un 17 % y un 52 % mas rapido que llama.cpp ROCm en documentos de 1k a 16k tokens, lo que reduce la latencia de arranque en asistentes que reciben prompts largos.
- Asistentes conversacionales de contexto corto: con 96,7 tok/s de decode en prompt corto y 92,1 tok/s tras 2k tokens de contexto, el modelo es adecuado para chat interactivo en local sobre GPU integrada, siempre que las respuestas no requieran mas de 4.096 tokens.
- Procesamiento de documentos de hasta 32k tokens: el prefill de 1.607 tok/s a 32k permite indexar o resumir documentos extensos en una sola peticion, aunque el decode cae a 49,3 tok/s en ese regimen.
- Evaluacion de runtimes alternativos: el paquete sirve como banco de pruebas reproducible para comparar Loom frente a llama.cpp ROCm y Vulkan con el mismo GGUF, los mismos prompts y el mismo runner (DevLab Dispatch), util para equipos que evaluan migrar su capa de inferencia.
- Integracion via Lemonade: el comando `lemonade pull loom-draft/mradermacher-AdaVaR-3B-loom` permite incorporar el modelo a un servidor local con API OpenAI, aunque la documentacion advierte que la version publicada de Lemonade todavia no puede servir estos programas.
- Pruebas de desarrollo de `loom-port`: al estar generado con un commit concreto del generador, el paquete permite validar la cadena de herramientas de compilacion de programas `.loom` a partir de GGUF en un caso real de 3B.
- Chat local con requisitos de privacidad: al ejecutarse en hardware local con un checkpoint de 3B cuantizado en Q4_K_M, encaja en escenarios donde los datos no pueden salir del equipo, como borradores internos o asistencia offline.

## Benchmarks y rendimiento

Los unicos datos publicados son de rendimiento de inferencia en AMD Strix Halo (DevLab Dispatch runner X2-LA03-S02-D01, limite de 85 W, Linux), comparando Loom con llama.cpp ROCm `llamacpp-rocm/b1412` sobre el mismo GGUF:

| Metrica | Loom | Margen vs mejor llama.cpp |
|---|---|---|
| Decode tok/s, prompt corto | 96,7 | +6 % |
| Decode tok/s, contexto 2k | 92,1 | +3 % |
| Decode tok/s, contexto 32k | 49,3 | -18 % |
| Prefill tok/s, documento 1k | 4438,0 | +52 % |
| Prefill tok/s, documento 2k | 4129,5 | +45 % |
| Prefill tok/s, documento 8k | 3240,0 | +32 % |
| Prefill tok/s, documento 16k | 2431,6 | +17 % |
| Prefill tok/s, documento 32k | 1607,4 | +3 % |
| 4 streams, decode agregado | no medido | no medido |
| Decodificacion especulativa, tokens aceptados | no aplicable | no aplicable |

Metodologia: mediana de 6 sesiones; llama.cpp con `-ngl 99 -cram 0 -c 65536 -np 1`; sin barrido de ajuste en ninguno de los dos motores; sin drafting en ninguna fila; margen calculado como (Loom / max(ROCm, Vulkan) - 1) x 100 %. Un margen dentro de +-3 % se considera empate. El roofline no se calculo.

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el checkpoint es un GGUF Q4_K_M de 3B, que en la practica ocupa del orden de 2 GB de pesos, pero la documentacion no publica el consumo total del runtime Loom.
- GPU objetivo documentada: AMD Strix Halo (APU con memoria unificada), en runners DevLab Dispatch con limite de 85 W.
- Compatibilidad con GPU consumer: no se documenta soporte para NVIDIA ni para GPUs AMD discretas; el paquete esta orientado a `--device=amdgpu://` bajo ROCm.
- Opciones de despliegue: `loom-serve` (instalado con `pipx install "hrx-loom[hf]==0.3.0"`, aunque la documentacion advierte que la version 0.3.0 publicada no sirve estos programas y hay que compilar `loom-serve` desde el commit `85a695125d` de `loom-port` con `bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`), y Lemonade (`lemonade pull loom-draft/mradermacher-AdaVaR-3B-loom`, igualmente no funcional hasta que hrx-loom incluya esa revision).
- Latencia y throughput: 96,7 tok/s de decode en prompt corto, 49,3 tok/s a 32k de contexto; prefill de 4438 tok/s en 1k y 1607 tok/s en 32k, medidos en Strix Halo a 85 W.
- Concurrencia: 1 peticion simultanea; la fila de 4 streams no tiene valor medido.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| AdaVaR-3B (paquete Loom) | 3B | 40.960 tokens | Loom + GGUF Q4_K_M | MIT | Runtime draft, solo AMD Strix Halo documentado |
| AdaVaR-3B GGUF (mradermacher) | 3B | no disponible | GGUF | MIT (heredada) | Checkpoint de origen, ejecutable con llama.cpp |
| llama.cpp ROCm b1412 sobre el mismo GGUF | 3B | 65.536 configurado en el benchmark | GGUF | MIT | Referencia de comparacion: mejor decode a 32k, peor prefill |

No se dispone de datos de calidad ni de otros modelos comparables de 3B en la informacion proporcionada, por lo que la comparativa se limita al propio checkpoint y al motor de inferencia de referencia.

## Limitaciones y advertencias

- Runtime en estado draft: los programas `.loom` requieren `loom-serve` compilado desde el commit `85a695125d` de `loom-port`; ni hrx-loom 0.3.0 ni Lemonade pueden servirlos todavia, lo que complica el despliegue en produccion.
- Sin evidencia de correctitud: las cuatro puertas de validacion (`kernel_tests`, `golden`, `compare`, `kl`) figuran como "no evidence", es decir, no hay pruebas publicadas de que los kernels generados coincidan con las implementaciones de referencia ni de que la salida greedy coincida con llama.cpp.
- Rendimiento inferior en contexto largo: a 32k tokens el decode cae un 18 % respecto a llama.cpp, por lo que no es la mejor opcion para generacion larga sobre contextos extensos.
- Concurrencia de 1 peticion: no apto para servir cargas multi-usuario sin escalado horizontal.
- Sin tool calling, sin modo thinking y sin decodificacion especulativa: no sirve para flujos agenticos que dependan de llamadas a funciones.
- Sin soporte de imagen en Loom aunque el modelo upstream la tenga: la capacidad multimodal se pierde en este paquete.
- Datos ausentes del modelo base: no hay informacion sobre idiomas, sesgos, riesgo de alucinacion ni composicion del entrenamiento, lo que impide evaluar su idoneidad para dominios regulados.
- Muestreo no determinado: la documentacion no aclara que parametros de muestreo estan soportados.
- Licencia MIT: permisiva para uso comercial, pero conviene verificar la licencia del checkpoint original `ZejunLi/AdaVaR-3B` antes de redistribuir.
- Hardware restringido: solo se documenta funcionamiento en AMD Strix Halo con ROCm; no hay datos para NVIDIA, AMD discreta ni CPU.

## Enlaces

- Paquete Loom en Hugging Face: https://huggingface.co/loom-draft/mradermacher-AdaVaR-3B-loom
- Checkpoint GGUF de origen: https://huggingface.co/mradermacher/AdaVaR-3B-GGUF
- Modelo base citado en la peticion de ejemplo: https://huggingface.co/ZejunLi/AdaVaR-3B
- Repositorio ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit concreto de loom-port: https://github.com/loom-fun/loom-port/tree/85a695125d5336f3c8181ad08d9732ee4263f94f
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Documentacion de Lemonade: https://lemonade-server.ai/docs/guide/install/
- Ejecucion del benchmark (DevLab Dispatch run 50592584442): https://github.com/loom-fun/loom-port/actions/runs/50592584442
