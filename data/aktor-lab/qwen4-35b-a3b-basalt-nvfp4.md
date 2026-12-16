# aktor-lab/Qwen4-35B-A3B-Basalt-NVFP4

## Resumen

Qwen4-35B-A3B-Basalt-NVFP4 es un empaquetado cuantizado en un unico archivo `.basalt` del modelo Qwen/Qwen4-35B-A3B, un transformer de tipo Mixture-of-Experts (MoE) con 35.000 millones de parametros totales y 3.000 millones activos por token. Lo publica aktor-lab (Lasse y Niklas Lenz) combinando los expertos enrutados en NVFP4 procedentes de Enntity/Qwen4-35B-A3B-NVFP4 con una espina densa en Q6_K convertida desde el checkpoint BF16 oficial, e incorpora el drafter especulativo RadixArk/Qwen4-35B-A3B-Dflash2 como seccion `dflash2-nvfp4` del propio pack.

El objetivo es ofrecer inferencia de un MoE de 35B en GPUs consumer NVIDIA Blackwell (`sm_120`, como RTX 5060 Ti 16 GB, RTX 5070 Ti, RTX 5080 y RTX 5090) y en `sm_121` (DGX Spark GB10), sin pasos de conversion ni descargas separadas del drafter. El archivo pesa 46,2 GB (43,0 GiB) y se distribuye como un unico `.basalt` con SHA-256 verificable, pensado para el motor Basalt y no para vLLM, llama.cpp u Ollama.

Su relevancia actual radica en el enfoque de cuantizacion hibrida: expertos en NVFP4 (formato de 4 bits nativo de Blackwell) y espina densa en Q6_K, con decodificacion especulativa integrada (DFlash2 mas Hybrid Suffix Drafter activado por defecto) y una divergencia KL agregada frente a BF16 de 0,0686 con 93,51 % de acuerdo top-1.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Mixture-of-Experts), modelo base Qwen/Qwen4-35B-A3B |
| Parametros totales | 35B (segun nomenclatura del modelo base) |
| Parametros activos | 3B (segun nomenclatura A3B del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (expertos enrutados, GPTQ lossless type-40) + Q6_K (espina densa); drafter en NVFP4 |
| Idiomas soportados | no disponible |
| Licencia | other (recetas y model card Apache-2.0; pesos del drafter sin licencia declarada por el publicador) |
| Formato de pesos | `.basalt` (single-file pack, 46.176.596.756 bytes) |
| Hardware objetivo | NVIDIA Blackwell `sm_120` y `sm_121` |
| SHA-256 | `abb82cb584a0fa8f3a1233e935f22ba8b20c82a6f254a64573e5338733a4ed48` |
| Libreria | basalt |

## Arquitectura y entrenamiento

El modelo subyacente es un transformer MoE de Qwen con 35B parametros totales y 3B activos. Esta ficha no es un entrenamiento nuevo sino un artefacto de cuantizacion y empaquetado: los expertos enrutados provienen de Enntity/Qwen4-35B-A3B-NVFP4 (commit `1b897f6298f069b4c738eed6fb00499cdb82ea90`, NVFP4 sin perdida de tipo 40), la espina densa se convierte desde el checkpoint BF16 oficial Qwen/Qwen4-35B-A3B a Q6_K mediante `--dense-from`, y el drafter especulativo RadixArk/Qwen4-35B-A3B-Dflash2 se incrusta como seccion `dflash2-nvfp4` del pack.

La innovacion tecnica principal es la decodificacion especulativa integrada: DFlash2 se activa automaticamente en los tiers `32gb-*`, `96gb` y `spark`, y todos los pines activos habilitan por defecto el Hybrid Suffix Drafter (`--suffix-draft 3`, con `KL = 0.0` y opt-out via `--suffix-draft 0`). Se reporta una tasa de aceptacion de DFlash2 del 71,26 %–72,67 %. Ademas, el pack incluye soporte opt-in de LoRA en tiempo de carga (fusion PEFT con promocion densa Q6_K a Q8_0) para los presets `omp` y `hermes`, ambos desactivados por defecto con delta de VRAM cero. El modo `--looped` / `--loopcd-mode wrap` (Track B) tambien es opt-in y desactivado por defecto.

## Capacidades

- Generacion de texto en el pipeline `text-generation`.
- Razonamiento y generacion de codigo, con resultados verificados por carga de trabajo (`prose`, `code`, `conv`, `structured`) en los receipts del autor.
- Decodificacion especulativa con DFlash2 integrado y Hybrid Suffix Drafter activado por defecto.
- Soporte de adaptadores LoRA en tiempo de carga (presets `omp` y `hermes`, opt-in).
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Tool calling, function calling y agentes: no disponible en la informacion proporcionada.
- Modo thinking, vision o audio: no disponible en la informacion proporcionada.

## Casos de uso

- Inferencia local en GPU consumer Blackwell: el pack de 46,2 GB cabe en RTX 5090 (32 GB) con el tier `32gb-5090` y en RTX PRO 4500/5000/6000, permitiendo ejecutar un MoE de 35B en hardware de escritorio con decodificacion especulativa activada.
- Despliegue en DGX Spark GB10 (121 GiB): el tier `spark` usa automaticamente el drafter DFlash2 incluido, adecuado para entornos de laboratorio o edge con memoria unificada.
- Generacion de codigo en pipelines locales: los resultados por carga de trabajo `code` verificados en los receipts permiten evaluar el modelo antes de integrarlo en flujos de asistencia de codigo, con la ventaja de no requerir conversion ni descarga separada del drafter.
- Prototipado de agentes con adaptadores: los presets LoRA `omp` y `hermes` (opt-in, Apache-2.0) permiten ajustar el comportamiento del modelo sin reentrenar, util para experimentar con estilos de razonamiento o formato de conversacion.
- Evaluacion de cuantizacion NVFP4: con una divergencia KL agregada de 0,0686 frente a BF16 y 93,51 % de acuerdo top-1, sirve como referencia para validar el impacto de la cuantizacion 4 bits en Blackwell antes de adoptarla en produccion.
- Investigacion en decodificacion especulativa: el pack expone tasas de aceptacion de DFlash2 (71,26 %–72,67 %) y permite comparar `--spec 0` frente a `--spec 8` con salida identica en modo greedy, util para estudiar el trade-off latencia/calidad.
- Despliegue en RTX 5060 Ti 16 GB: el tier `16gb` usa por defecto la receta MTP sin drafter, permitiendo ejecutar el modelo en 16 GB de VRAM con un perfil de calidad menor.

## Benchmarks y rendimiento

| Metrica | Pack B-Q6K | Baseline jesdga/Qwen4-35B-A3B-Basalt @ `85d2c8607e` |
|---|---|---|
| Divergencia KL agregada vs BF16 | 0,0686 | 0,0879 |
| Acuerdo top-1 vs BF16 | 93,51 % | 92,66 % |
| Tasa de aceptacion DFlash2 | 71,26 %–72,67 % | no disponible |

Condiciones de la medicion de KL: 34.884 filas en 96 conversaciones, RC2 `9bb44325`, KV en `fp16`, `--spec 0`, `max_context 1024`. El autor advierte que solo se calculo KL agregada, sin desglose por carga de trabajo. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el archivo pesa 46,2 GB (43,0 GiB); los tiers publicados son `16gb`, `32gb-5090`, `32gb-pro4500`, `96gb` y `spark`, lo que indica que el tier de 16 GB usa una receta MTP sin drafter y los de 32 GB o mas usan el drafter DFlash2 incluido.
- GPUs recomendadas: NVIDIA Blackwell `sm_120` (RTX 5060 Ti 16 GB, RTX 5070 Ti, RTX 5080, RTX 5090, RTX PRO 4000/4500/5000/6000) y `sm_121` (DGX Spark GB10 121 GiB). No es compatible con arquitecturas anteriores a Blackwell segun la informacion disponible.
- Cabe en GPU consumer: si, en RTX 5060 Ti 16 GB (tier `16gb`) y en RTX 5090 / RTX PRO 4500 (tiers `32gb-*`).
- Opciones de despliegue: motor Basalt (`./basalt/bin/basalt`) con el instalador y lanzadores del repositorio aktor-lab/Qwen4-Basalt-NVFP4. No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Hardware |
|---|---|---|---|---|---|
| aktor-lab/Qwen4-35B-A3B-Basalt-NVFP4 | 35B totales / 3B activos | no disponible | `.basalt` (NVFP4 + Q6_K) | other | Blackwell `sm_120`/`sm_121` |
| Enntity/Qwen4-35B-A3B-NVFP4 | 35B totales / 3B activos | no disponible | NVFP4 (expertos) | Apache-2.0 | no disponible |
| jesdga/Qwen4-35B-A3B-Basalt @ `85d2c8607e` | 35B totales / 3B activos | no disponible | `.basalt` | no disponible | no disponible |
| Qwen/Qwen4-35B-A3B (BF16) | 35B totales / 3B activos | no disponible | BF16 | Apache-2.0 | no disponible |

El pack B-Q6K mejora al baseline `jesdga` en KL agregada (0,0686 frente a 0,0879) y en acuerdo top-1 (93,51 % frente a 92,66 %), a igualdad de modelo base. Frente al BF16 oficial, la cuantizacion introduce una divergencia medible pero acotada. No se dispone de datos de contexto ni de rendimiento absoluto para el resto de variantes.

## Limitaciones y advertencias

- Restriccion de hardware severa: solo funciona en NVIDIA Blackwell `sm_120` y `sm_121`; no hay soporte para Ampere, Ada ni Hopper segun la informacion disponible.
- Licencia `other`: las recetas y la model card son Apache-2.0, pero el drafter RadixArk/Qwen4-35B-A3B-Dflash2 no tiene licencia declarada por su publicador, lo que introduce incertidumbre para uso comercial del pack completo.
- La medicion de calidad es solo KL agregada frente a BF16, sin desglose por carga de trabajo, por lo que no se puede garantizar el comportamiento en tareas especificas.
- Riesgo de alucinacion: no se han publicado evaluaciones de veracidad ni de tasas de alucinacion en la informacion disponible.
- Idiomas soportados no disponibles; no se puede confirmar el rendimiento multilingue.
- La longitud de contexto no esta documentada; las mediciones de KL se hicieron con `max_context 1024`, lo que no permite inferir la ventana real del modelo.
- Dependencia de un motor propio (Basalt) y de un repositorio externo para instalacion y lanzadores; no hay integracion estandar con ecosistemas como vLLM o llama.cpp.
- El modo `--looped` (Track B) es experimental y opt-in; su comportamiento por defecto es desactivado.
- Los adaptadores LoRA `omp` y `hermes` son experimentales y estan desactivados por defecto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/aktor-lab/Qwen4-35B-A3B-Basalt-NVFP4
- Repositorio de recetas y lanzadores: https://github.com/aktor-lab/Qwen4-Basalt-NVFP4
- Todos los modelos del autor: https://huggingface.co/aktor-lab
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Expertos NVFP4 de origen: https://huggingface.co/Enntity/Qwen4-35B-A3B-NVFP4
- Drafter especulativo: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- LoRA OMP: https://huggingface.co/wolfiesch/Qwen4-35B-A3B-omp-v3-lora
- LoRA Hermes: https://huggingface.co/harness-hub/Qwen4-35B-A3B-hermes-adapted-xhigh-preview
- Receipt del Hybrid Suffix Drafter: https://github.com/aktor-lab/Qwen4-Basalt-NVFP4/blob/main/receipts/sm120-basalt-hybrid-suffix-drafter-20261213/README.md
- Receipt de Track B (looped): https://github.com/aktor-lab/Qwen4-Basalt-NVFP4/blob/main/receipts/blackwell-basalt-track-b-looped-qwen4-loopcd-20261213/README.md
- Receipt de LoRA en tiempo de carga: https://github.com/aktor-lab/Qwen4-Basalt-NVFP4/blob/main/receipts/blackwell-basalt-load-time-lora-20261211/README.md
