# loom-draft/Qwen-Qwen2.5-7B-Instruct-loom

## Resumen

`loom-draft/Qwen-Qwen2.5-7B-Instruct-loom` es un paquete de despliegue para el runtime AMD Loom (ecosistema `hrx-system`/`hrx-loom`) que empaqueta el checkpoint GGUF sin modificar `Qwen/Qwen2.5-7B-Instruct-GGUF` (concretamente la variante `q4_k_m`). No es un modelo entrenado ni afinado: es un artefacto generado automaticamente con la herramienta `loom-port` (commit `85a695125d`) que traduce el GGUF a programas `.loom` y una tarjeta `model.json` ejecutables sobre GPUs AMD, en particular Strix Halo.

El modelo subyacente es Qwen2.5-7B-Instruct, un transformer denso de 7.000 millones de parametros desarrollado por Alibaba Qwen, con licencia MIT y entrenamiento orientado a instrucciones. La relevancia de este paquete concreto es de infraestructura: ofrece una via de ejecucion en ROCm/AMD con un servidor compatible con la API de OpenAI (`/v1/chat/completions`) y mediciones publicadas frente a llama.cpp ROCm en el mismo hardware.

Es un artefacto en estado de borrador ("Draft runtime"): las versiones publicadas de `hrx-loom` 0.3.0 y Lemonade aun no pueden servirlo sin compilar `loom-serve` desde el commit indicado. Tiene 89 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen2.5, modelo base `Qwen/Qwen2.5-7B-Instruct`) |
| Parametros totales | 7,6 mil millones (7B, segun el modelo base) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 40.960 tokens por peticion (limite del preset Loom); el modelo base soporta hasta 131.072 tokens |
| Tipos de cuantizacion | Q4_K_M (GGUF, `qwen2.5-7b-instruct-q4_k_m-00001-of-00002.gguf`) |
| Idiomas soportados | no disponible en la informacion proporcionada |
| Licencia | MIT |
| Formato de pesos | GGUF empaquetado como programas `.loom` + `model.json` |

## Arquitectura y entrenamiento

El modelo subyacente, Qwen2.5-7B-Instruct, es un transformer decoder-only denso de 7B parametros entrenado por Alibaba Qwen con datos multilingues y una fase de ajuste por instrucciones. La informacion disponible en esta ficha no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplico RLHF o DPO; esos datos corresponden a la model card original de Qwen y no se reproducen aqui.

La innovacion de este artefacto no esta en el modelo sino en el runtime: `loom-port` compila el GGUF a programas `.loom` ejecutables sobre AMD ROCm mediante `hrx-system`, con un preset de memoria fija (`--pool_backing=fixed`) y espera activa de finalizacion en GPU (`completion_spin_ns=4294967295`). El paquete no incluye cabeza MTP ni drafter, por lo que la decodificacion especulativa no esta disponible.

## Capacidades

- Generacion de texto y conversacion multi-turno mediante API estilo OpenAI (`/v1/chat/completions`).
- Razonamiento, codigo y matematicas heredados del modelo base Qwen2.5-7B-Instruct (no verificados en este paquete).
- Tool calling / function calling: estado "not determined" en la model card; no hay evidencia de soporte en el runtime Loom.
- Concurrencia: 1 peticion concurrente.
- Tamano de contexto por peticion: 40.960 tokens; maximo de tokens de salida: 4.096 (preset `max_tokens`).
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Sin soporte de vision, audio, modo de razonamiento ni esfuerzo de razonamiento (marcados como "not applicable").
- Sin decodificacion especulativa ("not applicable").

## Casos de uso

- Servidor local compatible con OpenAI en GPUs AMD: el paquete expone `/v1/chat/completions`, de modo que aplicaciones existentes que apuntan a un endpoint OpenAI pueden redirigirse a `127.0.0.1:8080` sin cambios de codigo, siempre que se compilen las herramientas desde el commit de `loom-port` indicado.
- Evaluacion de rendimiento en Strix Halo: con 48,0 tok/s de decodificacion en prompt corto y 28,2 tok/s a 32k de contexto, es adecuado para pruebas comparativas de runtimes ROCm frente a llama.cpp en el mismo hardware.
- Asistente de chat de proposito general en escritorio: el modelo base Qwen2.5-7B-Instruct cubre generacion de texto y conversacion; el limite de 1 peticion concurrente lo restringe a uso monousuario.
- Procesamiento de documentos de hasta ~32k tokens: la model card incluye mediciones de prefill a 8k, 16k y 32k, lo que indica que el caso de resumen o extraccion sobre documentos largos es viable, aunque con throughput de prefill inferior a llama.cpp (156,6 tok/s a 32k frente a una penalizacion del -83 %).
- Prototipado de pipelines de agentes en AMD: aunque el tool calling no esta determinado, el modelo base Qwen2.5-7B-Instruct es conocido por soportarlo; conviene validar el comportamiento en el runtime antes de usarlo en produccion.
- Banco de pruebas de portabilidad GGUF: sirve para validar la cadena `loom-port` -> `loom-fetch` -> `loom-serve` con un checkpoint estandar y comparar salidas frente a llama.cpp.

## Benchmarks y rendimiento

Mediciones publicadas en la model card frente a llama.cpp ROCm (`llamacpp-rocm/b1412`) sobre AMD Strix Halo (DevLab Dispatch runner X2-LA03-S03-D05, limite de 85 W, Linux, 2026-12-20):

| Metrica | Loom | Margen vs mejor llama.cpp |
|---|---|---|
| Decode tok/s, prompt corto | 48,0 | +3 % |
| Decode tok/s, contexto 2k | 45,8 | +4 % |
| Decode tok/s, contexto 32k | 28,2 | +29 % |
| Prefill tok/s, documento 1k | 1325,7 | -5 % |
| Prefill tok/s, documento 2k | 1085,8 | -22 % |
| Prefill tok/s, documento 8k | 510,5 | -60 % |
| Prefill tok/s, documento 16k | 291,3 | -74 % |
| Prefill tok/s, documento 32k | 156,6 | -83 % |
| 4 streams, decode agregado | no medido | no medido |
| Decodificacion especulativa | no aplica | no aplica |

Metodologia: mediana de 3 sesiones, mismo GGUF, mismo runner y mismos prompts; Loom con espera activa de GPU; llama.cpp con `-ngl 99 -cram 0 -c 65536 -np 1`. Los margenes dentro de +-3 % se consideran empate. No se publican resultados de benchmarks de calidad del modelo (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita. Un Qwen2.5-7B en Q4_K_M ocupa aproximadamente 4,5-5 GB de pesos; el preset usa `--pool_backing=fixed`, que reserva el pool de memoria por adelantado.
- Hardware medido: AMD Strix Halo (APU con memoria unificada), limite de potencia de 85 W.
- GPU recomendadas: no se indican modelos concretos; el runtime apunta a GPUs AMD via ROCm (`--device=amdgpu://`). No hay datos para NVIDIA ni Apple.
- Cabe en GPU de consumo: si, en GPUs AMD con al menos ~6 GB de memoria disponible; no hay confirmacion para GPUs NVIDIA en este paquete.
- Opciones de despliegue: `loom-serve` (hrx-loom) con `loom-fetch`; Lemonade (`lemonade pull loom-draft/Qwen-Qwen2.5-7B-Instruct-loom`), aunque la model card advierte que la version publicada aun no puede servirlo y hay que compilar `loom-serve` desde el commit `85a695125d` de `loom-port`.
- Throughput estimado: 48,0 tok/s en decodificacion con prompt corto; 28,2 tok/s con 32k de contexto; prefill de 1325,7 tok/s para documentos de 1k.
- Concurrencia: 1 peticion simultanea.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Runtime / disponibilidad |
|---|---|---|---|---|
| `loom-draft/Qwen-Qwen2.5-7B-Instruct-loom` (este) | 7B denso | 40.960 tokens (preset) | MIT | Paquete `.loom` para ROCm/AMD; runtime en borrador |
| `Qwen/Qwen2.5-7B-Instruct-GGUF` | 7B denso | hasta 131.072 tokens | MIT | GGUF estandar; llama.cpp, Ollama, vLLM |
| `Qwen/Qwen2.5-7B-Instruct` (safetensors) | 7B denso | hasta 131.072 tokens | MIT | Transformers, vLLM, TGI |
| llama.cpp ROCm `b1412` sobre el mismo GGUF | 7B denso | 65.536 tokens configurados | MIT | Runtime de referencia usado en la comparativa |

La diferencia principal frente a las alternativas no es de modelo sino de runtime y de limite de contexto efectivo (40.960 frente a 131.072 tokens del modelo base). En rendimiento, Loom supera a llama.cpp en decodificacion a contexto largo (+29 % a 32k) pero queda por debajo en prefill a partir de 2k (-22 % a -83 %).

## Limitaciones y advertencias

- Runtime en estado de borrador: las versiones publicadas de `hrx-loom` 0.3.0 y Lemonade no pueden servir el paquete; es necesario compilar `loom-serve` desde el commit `85a695125d` de `loom-port`, lo que implica un entorno de compilacion con Bazel.
- Correctness sin evidencia: las cuatro puertas de verificacion de la model card (`kernel_tests`, `golden`, `compare`, `kl`) figuran como "no evidence"; no hay garantia publicada de que las salidas coincidan con las de llama.cpp.
- Tool calling no determinado: no hay confirmacion de que el runtime exponga correctamente el formato de llamadas a herramientas del modelo base.
- Contexto efectivo reducido: 40.960 tokens por peticion frente a los 131.072 del modelo base.
- Concurrencia limitada a 1 peticion, lo que descarta cargas de servidor multiusuario.
- Rendimiento de prefill degradado a partir de 2k tokens (hasta -83 % a 32k), lo que penaliza casos de uso con documentos largos.
- Sin decodificacion especulativa ni cabeza MTP, por lo que no se puede acelerar la generacion con drafter.
- Sesgos y riesgo de alucinacion: no hay informacion especifica en la model card; son los del modelo base Qwen2.5-7B-Instruct.
- Licencia MIT: permite uso comercial, pero el estado de borrador del runtime traslada el riesgo a la infraestructura, no a la licencia.
- Los resultados de rendimiento se midieron en un unico tipo de hardware (Strix Halo a 85 W) y los propios autores indican que los runners varian entre sesiones.

## Enlaces

- Hugging Face: https://huggingface.co/loom-draft/Qwen-Qwen2.5-7B-Instruct-loom
- Modelo base GGUF: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct-GGUF
- Repositorio del runtime: https://github.com/ROCm/hrx-system
- Generador loom-port (commit usado): https://github.com/loom-fun/loom-port/tree/85a695125d5336f3c8181ad08d9732ee4263f94f
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/
- Ejecucion de benchmark (DevLab Dispatch): https://github.com/loom-fun/loom-port/actions/runs/50629355005
