# loom-draft/Qwen-Qwen3-VL-8B-Instruct-loom

## Resumen

`loom-draft/Qwen-Qwen3-VL-8B-Instruct-loom` es un paquete de inferencia en formato Loom (programas `.loom` y una tarjeta `model.json`) generado a partir del checkpoint GGUF sin modificar `Qwen/Qwen3-VL-8B-Instruct-GGUF`, en su cuantizacion `Qwen3VL-8B-Instruct-Q4_K_M.gguf`. Lo publica el usuario `loom-draft` y su proposito no es entrenar un modelo nuevo, sino portar el grafo de computo del modelo base a un runtime propio (Loom, sobre ROCm/hrx-system) orientado a GPUs AMD, en concreto el Ryzen AI Max+ 395 "Strix Halo" (gfx1151).

El modelo subyacente es Qwen3-VL-8B-Instruct, un modelo de vision-lenguaje de 8.000 millones de parametros de la familia Qwen3-VL de Alibaba, con ventana de contexto de 40.960 tokens segun la configuracion del paquete. La relevancia de esta ficha es acotada: se trata de un artefacto de portabilidad y evaluacion temprana (runtime "draft"), no de un modelo listo para produccion. El propio autor advierte de que las versiones publicadas de hrx-loom 0.3.0 y Lemonade todavia no pueden servir estos programas y que las mediciones de rendimiento y las puertas de correccion no se han vuelto a medir.

La licencia declarada es MIT y el paquete expone una API compatible con OpenAI (`/v1/chat/completions`) a traves de `loom-serve`, con una concurrencia de 1 peticion y un maximo de 4.096 tokens de salida.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer del modelo base Qwen3-VL (no se detalla en la informacion disponible); empaquetado como programas `.loom` generados por loom-port |
| Parametros totales | 8B (derivado del nombre del checkpoint `Qwen3VL-8B-Instruct`) |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | 40.960 tokens por peticion |
| Tipos de cuantizacion | Q4_K_M (GGUF de origen) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (checkpoint base) empaquetado en `weights.loom` y `program/*.loom`; incluye `tokenizer.json`, `llm_config.json`, `model.json` |

## Arquitectura y entrenamiento

No hay informacion sobre el entrenamiento del modelo base en la documentacion proporcionada: no se indican tokens de entrenamiento, composicion del dataset ni si hubo RLHF o DPO. El paquete Loom no modifica los pesos: toma el GGUF `Qwen3VL-8B-Instruct-Q4_K_M.gguf` (revision `f982a07` del repositorio `Qwen/Qwen3-VL-8B-Instruct-GGUF`) y genera programas `.loom` con `loom-port` (commit `c78994a957`), compilados contra ROCm/hrx-system `4804a0259e` con backports del runtime.

La innovacion tecnica del artefacto es el propio pipeline de portado: traduccion del grafo a kernels generados, verificacion por puertas de correccion (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `sampling`, `logits`, `decision`) y comparacion token a token frente a llama.cpp como referencia. En esta publicacion ninguna de esas puertas tiene medicion registrada para Strix Halo, por lo que no hay evidencia publicada de correccion numerica. El paquete tampoco soporta decodificacion especulativa ni modo de razonamiento (marcados como "not applicable").

## Capacidades

- Generacion de texto y conversacion multi-turno mediante API compatible con OpenAI (`/v1/chat/completions`).
- Contexto de 40.960 tokens por peticion, suficiente para documentos largos y conversaciones extensas.
- Salida maxima de 4.096 tokens por peticion (preset `max_tokens`).
- Tool calling / function calling: estado "not determined" en la tabla de caracteristicas del autor.
- Razonamiento / thinking mode: no aplicable en este paquete.
- Entrada de imagen: no soportada por Loom, aunque el modelo base Qwen3-VL si la tiene. El paquete incluye una puerta `vision` para comparar frente a llama.cpp con el mismo proyector, pero sin medicion registrada.
- Entrada/salida de audio: no aplicable.
- Multilingue: no disponible en la informacion proporcionada.
- Concurrencia: 1 peticion simultanea.

## Casos de uso

- Evaluacion de portabilidad en GPUs AMD: el paquete sirve para medir si el grafo de Qwen3-VL-8B-Instruct produce salidas equivalentes a llama.cpp en hardware Strix Halo (gfx1151), usando las puertas `golden`, `compare` y `kl` una vez re-medidas.
- Desarrollo de kernels y runtime: los programas `.loom` y `REPORT.md` permiten a desarrolladores de hrx-loom depurar generacion de kernels, gestion de memoria (`--pool_backing=fixed`) y espera activa de completions (`completion_spin_ns=4294967295`).
- Prototipado local de asistentes de texto en un Ryzen AI Max+ 395: con 40.960 tokens de contexto y una sola peticion concurrente, es adecuado para pruebas de un solo usuario, no para servir trafico concurrente.
- Integracion con Lemonade: el flujo `lemonade pull loom-draft/Qwen-Qwen3-VL-8B-Instruct-loom` permite probar el paquete desde un cliente existente, aunque el autor advierte de que la version publicada de Lemonade aun no puede servirlo.
- Banco de pruebas de correccion frente a llama.cpp: la puerta `kl` compara las probabilidades de siguiente palabra con una ejecucion f32 del mismo GGUF, lo que sirve para validar la fidelidad numerica de un backend alternativo.
- Investigacion sobre cuantizacion Q4_K_M en GPUs integradas: el paquete fija la cuantizacion y el hardware, lo que permite estudiar el compromiso entre calidad y velocidad en un entorno controlado.
- Referencia para portar otros modelos GGUF: el generador `loom-port` y el esquema `loom-card/3` documentado en `model.json` e `info.json` sirven de plantilla para empaquetar checkpoints adicionales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explicitamente que los resultados para Strix Halo "not yet re-measured" y que todas las puertas de correccion aparecen sin medicion registrada. Tampoco hay datos de latencia ni de throughput.

## Requisitos de hardware

- VRAM estimada: no disponible en la informacion proporcionada. Como referencia del checkpoint base, un GGUF Q4_K_M de 8B ocupa del orden de 5 GB en disco, pero el paquete no publica cifras de memoria en ejecucion.
- GPU objetivo declarada: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151). El dispositivo se selecciona con `--device=amdgpu://`.
- GPU NVIDIA (A100, H100, RTX 4090): no soportadas por este paquete, que depende de ROCm/hrx-system.
- Opciones de despliegue: `loom-serve` (instalado con `pipx install "hrx-loom[hf]==0.3.0"`), descarga con `loom-fetch`, y Lemonade (`lemonade pull`). El autor advierte de que hrx-loom 0.3.0 publicado no sirve estos programas y que hay que compilar `loom-serve` desde el commit `c78994a957` de loom-port con Bazel.
- Ajustes de ejecucion documentados: `completion_spin_ns=4294967295` (espera activa de completions, consume CPU mientras hay trabajo en GPU) y `--pool_backing=fixed` (reserva fija del pool de memoria).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| `loom-draft/Qwen-Qwen3-VL-8B-Instruct-loom` | 8B | 40.960 tokens | Loom (`.loom`) sobre GGUF Q4_K_M | MIT | Runtime draft para AMD Strix Halo; sin benchmarks ni puertas medidas; sin vision |
| `Qwen/Qwen3-VL-8B-Instruct-GGUF` | 8B | no disponible en esta ficha | GGUF | MIT (heredada) | Checkpoint de origen; soporta vision; ejecutable con llama.cpp |
| `Qwen/Qwen3-VL-8B-Instruct` | 8B | no disponible en esta ficha | safetensors | MIT (heredada) | Modelo original en pesos completos; referencia de calidad |

La comparativa se limita a variantes del mismo modelo base porque la informacion proporcionada no incluye datos de rendimiento que permitan contrastarlo con otras familias. La diferencia practica entre el paquete Loom y el GGUF original es el backend de ejecucion (AMD/ROCm frente a llama.cpp) y la perdida de la entrada de imagen en Loom.

## Limitaciones y advertencias

- Runtime en estado draft: las versiones publicadas de hrx-loom 0.3.0 y Lemonade no pueden servir estos programas; es necesario compilar `loom-serve` desde un commit concreto de loom-port.
- Sin evidencia de correccion: todas las puertas (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `sampling`, `logits`, `decision`) aparecen como "not yet re-measured" en Strix Halo.
- Sin benchmarks de rendimiento: no hay cifras de latencia ni throughput publicadas para este paquete.
- Vision no soportada: aunque el modelo base Qwen3-VL es multimodal, Loom no admite entrada de imagen en este paquete.
- Concurrencia limitada a 1 peticion simultanea y 4.096 tokens de salida por peticion, lo que restringe su uso en produccion con trafico concurrente.
- Tool calling sin determinar: el estado de function calling es "not determined", por lo que no debe asumirse su funcionamiento en agentes.
- Hardware restringido: solo AMD gfx1151 (Strix Halo) segun la documentacion; no hay soporte declarado para NVIDIA ni para otras GPUs AMD.
- Idiomas no disponibles en la informacion proporcionada; no se puede confirmar el soporte multilingue del paquete.
- Riesgo de alucinacion y sesgos: no hay informacion especifica del paquete; aplican los del modelo base Qwen3-VL-8B-Instruct, no documentados aqui.
- Licencia MIT declarada en el paquete, heredada del checkpoint base; conviene verificar los terminos del repositorio original antes de uso comercial.
- El paquete se genero solo con `loom-port`, sin LLM en el bucle, lo que reduce el riesgo de modificaciones no verificadas pero no sustituye la validacion numerica.

## Enlaces

- Hugging Face: https://huggingface.co/loom-draft/Qwen-Qwen3-VL-8B-Instruct-loom
- Modelo base GGUF: https://huggingface.co/Qwen/Qwen3-VL-8B-Instruct-GGUF
- Repositorio ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/c78994a9570a94d0da032681a66503a79bf138f7
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Documentacion de Lemonade: https://lemonade-server.ai/docs/guide/install/

Nota: los resultados de busqueda web devueltos corresponden a Loom (la herramienta de grabacion de video de Atlassian) y a la marca de ropa Loom, no al runtime Loom para IA, por lo que no se han incluido como enlaces relevantes.
