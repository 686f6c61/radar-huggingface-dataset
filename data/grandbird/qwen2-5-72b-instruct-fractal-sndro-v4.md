# GrandBird/Qwen2.5-72B-Instruct-Fractal-SNDRO-V4

## Resumen

Qwen2.5-72B-Instruct-Fractal-SNDRO-V4 es un paquete de cuantizacion preconvertido del modelo Qwen2.5-72B-Instruct de Alibaba, publicado por el usuario GrandBird. No es un modelo nuevo ni un fine-tuning: es una representacion comprimida y reorganizada de los pesos originales (72.700 millones de parametros, 80 capas, 145 GB en BF16) disenada para ejecutarse en equipos de consumo con 4-8 GB de VRAM, 16-32 GB de RAM y un SSD NVMe.

El paquete emplea un esquema propio denominado Fractal SN-DRO V4, que combina un esqueleto fractal de las capas FFN a 0,720 bits por peso (4,89 GiB), atencion cuantizada a Q4 (6,33 GiB), embeddings en INT8 (1,16 GiB), LM head en Q4 (668,2 MiB) y bloques frios Q4 alineados a 4 KB (30,59 GiB) para lectura directa desde SSD mediante `O_DIRECT` en Linux. El total del repositorio es de 46,8 GB.

Su relevancia radica en que permite ejecutar un modelo de 72B en hardware muy modesto (por ejemplo, un portatil con 16 GB de RAM y 4 GB de GPU, o un PC con 32 GB de RAM y una RTX 3050 de 8 GB), algo inviable con los formatos de cuantizacion convencionales como GGUF Q4, que rondan los 40-45 GB de memoria residente. La contrapartida es que requiere un motor especifico (fractal-sndro) y no es compatible con el ecosistema estandar de inferencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen2.5), 80 capas, empaquetado con esquema Fractal SN-DRO V4 |
| Parametros totales | 72,7 mil millones (modelo base Qwen2.5-72B-Instruct) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible (la del modelo base Qwen2.5-72B-Instruct es de 131.072 tokens, pero la model card del paquete no lo especifica) |
| Tipos de cuantizacion | FFN fractal a 0,720 BPW, atencion Q4, embeddings INT8, LM head Q4, bloques frios Q4 |
| Idiomas soportados | No disponibles (heredados del modelo base Qwen2.5, que soporta mas de 29 idiomas) |
| Licencia | other (licencia personalizada; el modelo base Qwen2.5 usa Qwen License) |
| Formato de pesos | `.npz` (esqueleto fractal y normas), `.bin` (atencion Q4, embeddings INT8, LM head Q4, bloques Q4) |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen2.5-72B-Instruct, un transformer denso de 72,7B parametros y 80 capas entrenado por Alibaba con tecnicas de ajuste por instrucciones (SFT y RLHF/DPO segun la documentacion oficial de Qwen2.5). Este paquete no modifica los pesos de forma que altere el comportamiento del modelo: los reorganiza y cuantiza.

La innovacion tecnica del paquete Fractal SN-DRO V4 es la separacion entre una parte "caliente" residente en GPU/RAM y una parte "fria" en SSD. El esqueleto FFN fractal (`layers/anchor_*.npz`, 4,89 GiB a 0,720 BPW) contiene el bloque 0 con un 6,25 % de super-neuronas globales y 15 bloques de 192 neuronas ancla intra-bloque con `r_L0 = 256`; cabe integramente en una GPU de 8 GB. La atencion Q4 (6,33 GiB), los embeddings INT8 mapeables con `mmap` (1,16 GiB) y el LM head Q4 (668,2 MiB) completan la parte residente. Los 30,59 GiB restantes son bloques Q4 alineados a 4 KB que se leen bajo demanda desde NVMe con `O_DIRECT` en Linux, lo que evita el doble buffering del page cache del sistema operativo. El parametro `--k-dyn 3` del runner controla la dinamica de carga de bloques frios.

## Capacidades

- Generacion de texto y razonamiento en el mismo nivel que Qwen2.5-72B-Instruct, sujeto a la perdida de calidad introducida por la cuantizacion agresiva del FFN (0,720 BPW) y de la atencion (Q4).
- Generacion de codigo y matematicas, heredadas del modelo base.
- Soporte de tool calling / function calling, heredado del modelo base Qwen2.5-Instruct.
- Capacidades de agente y razonamiento multi-paso, heredadas del modelo base.
- Multilingue (el modelo base Qwen2.5 cubre mas de 29 idiomas; la model card del paquete no detalla el subconjunto efectivo tras la cuantizacion).
- Sin capacidades de vision ni audio: el modelo base es solo de texto.
- Ejecucion en hardware de consumo mediante el motor fractal-sndro con perfiles predefinidos (`laptop16g`, `pc32g-3050`).

## Casos de uso

- Ejecucion local de un 72B en portatiles modestos: con el perfil `laptop16g` (16 GB de RAM y 4 GB de GPU) se puede mantener una sesion de chat con un modelo de 72B, algo imposible con GGUF Q4 en esas condiciones; util para experimentacion y evaluacion sin acceso a la nube.
- Prototipado de agentes en estaciones de trabajo sin GPU de datacenter: el soporte de tool calling del modelo base permite construir agentes multi-paso en un PC con 32 GB de RAM y una RTX 3050 u RTX 4060 usando el perfil `pc32g-3050`.
- Evaluacion de tecnicas de offloading y cuantizacion extrema: el paquete sirve como banco de pruebas para investigar el compromiso entre calidad y uso de memoria/SSD en modelos de gran tamano.
- Generacion de codigo asistida en entornos con requisitos de privacidad: al ejecutarse localmente sin llamadas a la nube, el modelo puede integrarse en flujos de autocompletado o revision de codigo donde los datos no pueden salir de la maquina.
- Investigacion academica con presupuesto de hardware limitado: permite comparar el comportamiento de un 72B cuantizado a 0,720 BPW en FFN frente al modelo original en tareas de razonamiento y matematicas.
- Demostraciones educativas de arquitecturas de inferencia hibrida GPU/RAM/SSD: el desglose del paquete (esqueleto caliente, atencion Q4, bloques frios) es un caso de estudio concreto de gestion de memoria en inferencia de LLM.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye mediciones de MMLU, HumanEval, GSM8K ni de latencia o throughput, ni comparaciones con el modelo base sin cuantizar.

## Requisitos de hardware

- VRAM estimada: 4-8 GB segun el perfil. El esqueleto FFN fractal (4,89 GiB) cabe en una GPU de 8 GB; el perfil `laptop16g` asume 4 GB de GPU y 16 GB de RAM; el perfil `pc32g-3050` asume 8 GB de GPU y 32 GB de RAM.
- RAM: 16-32 GB segun perfil.
- Almacenamiento: SSD NVMe con al menos 46,8 GB libres para el paquete; la lectura de los 30,59 GiB de bloques frios Q4 usa `O_DIRECT` (solo Linux).
- GPU recomendadas: RTX 3050 8 GB, RTX 4060 8 GB (perfil `pc32g-3050`); para el perfil `laptop16g`, cualquier GPU con 4 GB. No se mencionan A100, H100 ni RTX 4090.
- Opciones de despliegue: exclusivamente el motor `DENX380/fractal-sndro` (`sndro_72b_runner.py`). No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. Al leer 30,59 GiB de bloques frios desde SSD por token generado, el rendimiento dependera fuertemente de la velocidad del NVMe y del cacheo parcial.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / tamano | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen2.5-72B-Instruct-Fractal-SNDRO-V4 | 72,7B | No disponible en la card | Fractal SN-DRO V4, 46,8 GB | other | Hugging Face (0 descargas, 0 likes) |
| Qwen2.5-72B-Instruct (original) | 72,7B | 131.072 tokens | BF16 safetensors, ~145 GB | Qwen License | Hugging Face oficial |
| Qwen2.5-72B-Instruct GGUF Q4 | 72,7B | 131.072 tokens | GGUF Q4, ~40-45 GB | Qwen License | Comunidad (llama.cpp) |
| Qwen2.5-32B-Instruct | 32,5B | 131.072 tokens | BF16 / GGUF | Qwen License | Hugging Face oficial |

La ventaja del paquete Fractal SN-DRO V4 es el requisito de memoria (4-8 GB de VRAM en lugar de 40-45 GB para GGUF Q4), a costa de depender de un motor no estandar, de la lectura desde SSD y de una cuantizacion mucho mas agresiva en las capas FFN.

## Limitaciones y advertencias

- Cuantizacion extrema: el esqueleto FFN a 0,720 BPW y la atencion Q4 implican una perdida de calidad no cuantificada; no hay benchmarks que la midan.
- Dependencia de un motor propietario: solo funciona con el runner `fractal-sndro`; no hay integracion con vLLM, llama.cpp, Ollama ni TGI.
- `O_DIRECT` requiere Linux; no se documenta soporte para Windows ni macOS.
- Rendimiento dependiente del SSD: los 30,59 GiB de bloques frios se leen bajo demanda, por lo que la latencia por token dependera del NVMe y del cacheo.
- Licencia "other": es necesario revisar los terminos exactos del paquete y de la Qwen License del modelo base antes de cualquier uso comercial.
- Sin datos de benchmarks, latencia ni throughput publicados; 0 descargas y 0 likes en el momento de la consulta.
- Riesgo de alucinacion y sesgos: heredados del modelo base Qwen2.5-72B-Instruct, no caracterizados en la model card.
- Idiomas efectivos tras la cuantizacion: no documentados.
- Contexto maximo efectivo: no documentado en la model card del paquete.

## Enlaces

- Hugging Face: https://huggingface.co/GrandBird/Qwen2.5-72B-Instruct-Fractal-SNDRO-V4
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-72B-Instruct
- Motor y codigo: https://github.com/DENX380/fractal-sndro
