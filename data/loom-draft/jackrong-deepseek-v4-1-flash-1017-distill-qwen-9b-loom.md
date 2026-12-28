# loom-draft/Jackrong-DeepSeek-V4.1-Flash-1017-Distill-Qwen-9B-loom

## Resumen

`loom-draft/Jackrong-DeepSeek-V4.1-Flash-1017-Distill-Qwen-9B-loom` es un paquete de distribucion del runtime AMD Loom (formato `.loom` con programas generados y un fichero `model.json`) que empaqueta el checkpoint GGUF sin modificar `Jackrong/DeepSeek-V4.1-Flash-1017-Distill-Qwen-9B-GGUF`, en su variante de cuantizacion `Q4_K_M`. Lo publica el usuario `loom-draft` el 25 de diciembre de 2026 dentro del ecosistema `loom-fun`/`rocM/hrx-system`, con licencia MIT.

El objetivo del repositorio no es ofrecer un modelo nuevo, sino una via de ejecucion del GGUF base sobre GPUs AMD mediante Loom: los programas se generan con la herramienta `loom-port` (commit `85a695125d`, sin LLM en el bucle) a partir del GGUF de referencia. El propio autor lo etiqueta como "draft runtime": requiere compilar `loom-serve` desde ese mismo commit, porque ni `hrx-loom` 0.3.0 publicado ni Lemonade pueden servirlo todavia.

Su relevancia es practica y acotada: sirve como banco de pruebas de rendimiento frente a llama.cpp ROCm sobre AMD Strix Halo a 85 W, y como demostracion del pipeline de empaquetado Loom. El tamano del repositorio figura como 0.0 GB, con 120 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (heredada del GGUF base; el paquete Loom no la documenta) |
| Parametros totales | no disponible (el nombre del checkpoint indica 9B en el modelo destilado) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 40.960 tokens por peticion |
| Tipos de cuantizacion | Q4_K_M (unica variante empaquetada) |
| Idiomas soportados | no disponibles |
| Licencia | MIT |
| Formato de pesos | GGUF (base) empaquetado como programas `.loom` + `model.json` |
| Modelo base | `Jackrong/DeepSeek-V4.1-Flash-1017-Distill-Qwen-9B-GGUF` |
| Runtime objetivo | Loom (`hrx-loom`, `loom-serve`, Lemonade) sobre ROCm/AMD |
| Peticiones concurrentes | 1 |
| Tokens maximos de salida | 4.096 (`max_tokens` del preset) |
| API | OpenAI-style `/v1/chat/completions` |

## Arquitectura y entrenamiento

La informacion disponible no documenta la arquitectura del modelo base: el repositorio es un paquete de runtime, no una model card del modelo. El nombre del checkpoint (`DeepSeek-V4.1-Flash-1017-Distill-Qwen-9B`) sugiere una destilacion de una variante Flash de DeepSeek V4.1 sobre una base de la familia Qwen de 9B de parametros, pero no se aportan detalles sobre configuracion de capas, atencion, ventana de contexto nativa ni datos de entrenamiento (numero de tokens, composicion del dataset, si hubo RLHF o DPO). Tampoco hay informacion sobre innovaciones tecnicas como decodificacion especulativa.

Lo que si esta documentado es el pipeline de empaquetado de Loom: `loom-port` genera los programas `.loom` y la tarjeta `model.json` a partir del GGUF `Q4_K_M` sin modificar, en un proceso sin LLM en el bucle (generador puramente deterministico). El runtime se construye contra `ROCm/hrx-system` en el commit `cffb8e5e85` con los backports del propio `loom-port`. Los modos de ejecucion incluidos son `--device=amdgpu://?completion_spin_ns=4294967295` (espera activa de finalizaciones de GPU, con consumo de CPU mientras hay trabajo en vuelo) y `--pool_backing=fixed` (reserva fija del pool de memoria en lugar de crecimiento elastico).

## Capacidades

- Generacion de texto mediante API compatible con OpenAI (`/v1/chat/completions`).
- Contexto de hasta 40.960 tokens por peticion.
- Salida acotada a 4.096 tokens por defecto.
- Una unica peticion concurrente (sin multiprocesamiento de streams en el preset).
- Tool calling: estado "no determinado" en la model card.
- Razonamiento / modo thinking: estado "no determinado" (no se confirma soporte de etiquetas think).
- Entrada de imagen: no soportada por Loom, aunque el modelo upstream si la tiene.
- Entrada/salida de audio: no aplicable segun la model card.
- Decodificacion especulativa: no aplicable (el GGUF no incluye cabeza MTP y no hay drafter publicado para este modelo exacto).
- Idioma y capacidades multilingues: no disponibles.

## Casos de uso

- Evaluacion comparativa de runtimes en AMD: usar este paquete para medir rendimiento de Loom frente a llama.cpp ROCm sobre el mismo GGUF y los mismos prompts, tal y como hace el autor con mediciones de decode y prefill de 1k a 32k.
- Procesado de documentos largos en local: los prefill medidos (1.628,9 tok/s con documentos de 1k y 1.053,7 tok/s con 32k) permiten resumir o extraer informacion de documentos extensos en un Strix Halo sin GPU dedicada.
- Prototipado de agentes de un solo hilo: el preset admite 1 peticion concurrente y 4.096 tokens de salida, suficiente para tareas de generacion acotada en entornos de desarrollo personal.
- Servidor local de chat para desarrolladores: la API OpenAI-style permite conectar clientes y herramientas que hablen ese dialecto sin cambios, siempre que el extremo consuma el endpoint local de `loom-serve`.
- Pruebas de integracion del ecosistema Loom: validar que los paquetes generados por `loom-port` se sirven correctamente con `loom-serve` compilado desde el commit indicado, antes de que `hrx-loom` 0.3.0 incluya la revision.
- Banquillo de validacion de memoria fija: con `--pool_backing=fixed` y la espera activa de GPU, sirve para caracterizar el uso de memoria y CPU del runtime en un dispositivo concreto (Strix Halo a 85 W).
- Evaluacion de cuantizaciones Q4_K_M sobre ROCm: permite comparar la calidad del GGUF cuantizado a 4 bits en tareas de chat corto y contexto largo sin salir del stack AMD.

## Benchmarks y rendimiento

Rendimiento medido en AMD DevLab Dispatch, Strix Halo a 85 W, frente a llama.cpp ROCm `llamacpp-rocm/b1417` con el mismo GGUF y los mismos prompts (mediana de 3 sesiones; ruido de +-3 %):

| Metrica | Loom | Margen vs mejor llama.cpp |
|---|---|---|
| Decode tok/s, prompt corto | 39,4 | +1 % |
| Decode tok/s, contexto 2k | 38,6 | +1 % |
| Decode tok/s, contexto 32k | 32,4 | -1 % |
| Prefill tok/s, documento 1k | 1628,9 | +54 % |
| Prefill tok/s, documento 2k | 1638,8 | +48 % |
| Prefill tok/s, documento 8k | 1544,7 | +38 % |
| Prefill tok/s, documento 16k | 1374,3 | +27 % |
| Prefill tok/s, documento 32k | 1053,7 | +7 % |
| 4 streams, decode agregado | no medido | — |
| Decodificacion especulativa | no aplicable | — |

Condiciones: llama.cpp con `-ngl 99 -cram 0 -c 65536 -np 1`; Loom con el preset del paquete y espera activa; sin barrido de ajustes en ninguno de los dos. Medicion del 25/12/2026 en el runner X2-LA03-S03-D05. Roofline no calculado.

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. La seccion de correctitud del repositorio marca los cuatro controles (`kernel_tests`, `golden`, `compare`, `kl`) como "sin evidencia", por lo que no existe validacion de fidelidad numerica frente a la referencia de llama.cpp.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el GGUF `Q4_K_M` de un modelo de 9B sugiere del orden de 5-6 GB de pesos, pero el paquete no publica cifras de consumo.
- GPU recomendadas: AMD Strix Halo es la plataforma sobre la que se han hecho las mediciones; el despliegue depende de ROCm y del backend `amdgpu://` de Loom.
- Compatibilidad con GPU de consumo: no se han publicado mediciones en NVIDIA ni en GPUs de sobremesa; Loom esta orientado a AMD.
- Opciones de despliegue: `loom-serve` compilado desde `loom-port` commit `85a695125d`; Lemonade para la descarga, aunque no puede servirlo todavia; `llama.cpp` ROCm y Vulkan como runtime alternativo sobre el mismo GGUF.
- Latencia y throughput: 39,4 tok/s en decode corto, 32,4 tok/s en decode con 32k de contexto y prefill entre 1.053,7 y 1.638,8 tok/s segun el tamano del documento en Strix Halo a 85 W.
- El modo de espera activa (`completion_spin_ns=4294967295`) consume CPU mientras la GPU trabaja; el pool fijo reserva memoria de golpe.

## Comparativa con modelos similares

| Aspecto | Este paquete (Loom) | llama.cpp ROCm con el mismo GGUF | Lemonade / hrx-loom 0.3.0 |
|---|---|---|---|
| Formato | Programas `.loom` + `model.json` | GGUF directo | Pendiente de soporte |
| Pesos | GGUF `Q4_K_M` sin modificar | GGUF `Q4_K_M` | No sirve estos programas |
| Contexto por peticion | 40.960 tokens | Configurable por parametro `-c` | No aplica |
| Concurrencia | 1 peticion | Configurable con `-np` | No aplica |
| Throughput de prefill (Strix Halo) | 1.053,7 a 1.638,8 tok/s | Base de comparacion (hasta 54 % inferior) | No disponible |
| Licencia | MIT | MIT del runtime | No disponible |
| Estado de soporte | "Draft runtime", requiere compilacion | Estable (build b1417) | No disponible |

No se dispone de comparativa de calidad frente a modelos de la misma categoria (9B entorno) porque no hay benchmarks publicados en la informacion disponible.

## Limitaciones y advertencias

- El repositorio es un runtime en estado de borrador: las versiones publicadas de `hrx-loom` 0.3.0 y Lemonade no pueden servirlo; hay que compilar `loom-serve` desde el commit `85a695125d` y sustituir el binario.
- La model card del paquete no documenta arquitectura, datos de entrenamiento, sesgos ni rendimiento de calidad; cualquier evaluacion de capacidades del modelo base debe hacerse desde el repositorio `Jackrong/DeepSeek-V4.1-Flash-1017-Distill-Qwen-9B-GGUF`.
- Los controles de correctitud (`kernel_tests`, `golden`, `compare`, `kl`) no tienen evidencia: no hay garantia publicada de que las salidas coincidan token a token con llama.cpp ni de su cercania en distribucion.
- Una sola peticion concurrente en el preset y limite de 4.096 tokens de salida, lo que descarta cargas con paralelismo o generaciones muy largas sin reconfigurar.
- Sin soporte de entrada de imagen en Loom, aunque el modelo upstream la tenga.
- Tool calling y modo de razonamiento no estan determinados.
- Portabilidad limitada: las mediciones y el backend son especificos de AMD Strix Halo sobre ROCm; no hay datos para NVIDIA ni para otros entornos.
- El consumo de CPU con la espera activa activada y la reserva de memoria fija deben planificarse antes de usar el servidor en produccion.
- Licencia MIT declarada, sin clausula adicional conocida; no se documentan restricciones de uso comercial en la informacion disponible.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/loom-draft/Jackrong-DeepSeek-V4.1-Flash-1017-Distill-Qwen-9B-loom
- Modelo base: https://huggingface.co/Jackrong/DeepSeek-V4.1-Flash-1017-Distill-Qwen-9B-GGUF
- Repositorio de loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/85a695125d5336f3c8181ad08d9732ee4263f94f
- Runtime Loom (ROCm/hrx-system): https://github.com/ROCm/hrx-system
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade (descarga): https://lemonade-server.ai/docs/guide/install/
- Ejecucion de referencia (DevLab Dispatch): https://github.com/loom-fun/loom-port/actions/runs/51740776174

Nota: los resultados de la busqueda web para "Loom" corresponden a la aplicacion de grabacion de video y a la marca de ropa del mismo nombre, no al runtime de IA, por lo que no se incluyen.
