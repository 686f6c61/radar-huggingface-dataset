# aktor-lab/Qwen4-35B-A3B-Basalt-NVFP4

## Resumen

Qwen4-35B-A3B-Basalt-NVFP4 es un empaquetado cuantizado del modelo Qwen4-35B-A3B de Qwen, preparado por aktor-lab (Lasse / Maxrio9 y Niklas Lenz / Nipale-ai como coautores iguales). Se distribuye como un unico fichero `.basalt` (Pack B-Q6K) de 46,2 GB que combina expertos enrutados GPTQ NVFP4 procedentes de Enntity/Qwen4-35B-A3B-NVFP4 con una columna densa en Q6_K convertida desde el checkpoint BF16 oficial, y ademas integra el drafter especulativo RadixArk/Qwen4-35B-A3B-Dflash2 como seccion del propio pack.

El modelo es un Mixture of Experts (MoE) de 35B parametros totales y 3B activos, orientado a generacion de texto. La propuesta de este artefacto no es un fine-tuning nuevo, sino una distribucion lista para ejecutar en GPUs NVIDIA Blackwell (`sm_120` y `sm_121`) sin pasos de conversion ni descargas separadas del drafter.

Su relevancia actual radica en que empaqueta en un solo fichero pesos cuantizados NVFP4, columna densa Q6_K y decodificacion especulativa, con verificacion SHA-256 y recetas de despliegue por tarjeta grafica (16 GB, 32 GB, 96 GB y DGX Spark).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE) transformer; empaquetado Basalt con expertos GPTQ NVFP4 y columna densa Q6_K |
| Parametros totales | 35B (heredado de Qwen4-35B-A3B) |
| Parametros activos | 3B (heredado de Qwen4-35B-A3B) |
| Longitud de contexto | no disponible (la model card menciona `max_context 1024` solo como ajuste de evaluacion KL, no como limite del modelo) |
| Tipos de cuantizacion | NVFP4 en expertos enrutados; Q6_K en columna densa; seccion `dflash2-nvfp4` para el drafter |
| Idiomas soportados | no disponible |
| Licencia | other (recetas, receipts y model card Apache-2.0; pesos del drafter sin licencia declarada por el publicador) |
| Formato de pesos | `.basalt` (fichero unico; no safetensors ni GGUF) |

## Arquitectura y entrenamiento

El modelo subyacente Qwen4-35B-A3B es un Mixture of Experts con 35B parametros totales y 3B activos. Este artefacto no reentrena el modelo: reempaqueta pesos. Los expertos enrutados provienen de Enntity/Qwen4-35B-A3B-NVFP4 en el commit `1b897f6298f069b4c738eed6fb00499cdb82ea90`, descrito como NVFP4 tipo 40 sin perdida, y la columna densa se convierte desde el checkpoint BF16 oficial de Qwen a Q6_K mediante la opcion `--dense-from`.

La innovacion principal es el formato Basalt de fichero unico para GPUs Blackwell, que integra el drafter especulativo Dflash2 (RadixArk/Qwen4-35B-A3B-Dflash2) como seccion `dflash2-nvfp4`, evitando una descarga y conversion separadas. En la tier de 16 GB, la receta MTP por defecto no requiere drafter; el modo `--mode dflash2` exige un directorio `--dflash2` externo. El repositorio incluye soporte de fusion PEFT `--lora` en tiempo de carga (promocion densa Q6_K a Q8_0), con presets opcionales OMP y Hermes, desactivados por defecto.

## Capacidades

- Generacion de texto en modo `text-generation` (pipeline declarado).
- Razonamiento y generacion de codigo: la model card reporta evaluacion por cargas de trabajo `prose`, `code`, `conv` y `structured`.
- Decodificacion especulativa mediante el drafter Dflash2 integrado (acceptance reportada del 71,26 % al 72,67 % en la puerta empirica dual-arch).
- Soporte de adaptadores LoRA en tiempo de carga (presets OMP y Hermes, opcionales).
- Capacidades multilingues: no disponible.
- Tool calling, function calling, agentes, vision o audio: no disponible en la informacion proporcionada.

## Casos de uso

- Despliegue en estaciones de trabajo con RTX 5090 (32 GB): la tier `32gb-5090` usa automaticamente el drafter Dflash2 incluido, lo que permite servir generacion de texto con decodificacion especulativa sin descargas adicionales.
- Servicio en RTX PRO 6000 Blackwell de 96 GB: la tier `96gb` esta verificada con receipts por carga de trabajo, adecuada para entornos de produccion que necesiten mayor concurrencia.
- Ejecucion en DGX Spark GB10 (121 GiB, `sm_121`): la tier `spark` permite correr el pack completo en un dispositivo de escritorio con memoria unificada.
- Experimentacion en GPUs consumer de 16 GB (RTX 5060 Ti): la tier `16gb` recurre a la receta MTP por defecto sin drafter, util para prototipado local.
- Ajuste de comportamiento sin reentrenar: los presets LoRA `omp` y `hermes` se activan en tiempo de carga con `--lora`, permitiendo adaptar el modelo a tareas concretas manteniendo la receta base intacta.
- Evaluacion de fidelidad de cuantizacion: el artefacto publica divergencia KL agrupada frente a BF16 (0,0686 KLD, 93,51 % de acuerdo top-1), lo que sirve para validar pipelines de cuantizacion NVFP4 en Blackwell.

## Benchmarks y rendimiento

| Metrica | Pack B-Q6K | Baseline jesdga/Qwen4-35B-A3B-Basalt @ `85d2c8607e` |
|---|---|---|
| Divergencia KL agrupada vs BF16 | 0,0686 | 0,0879 |
| Acuerdo top-1 | 93,51 % | 92,66 % |

Evaluacion con 34.884 filas en 96 conversaciones, RC2 `9bb44325`, KV en `fp16`, `--spec 0` y `max_context 1024`. La model card advierte que solo se calculo KL agrupada, sin desglose por carga de trabajo. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el fichero pesa 46,2 GB (43,0 GiB); la tier de 16 GB requiere la receta MTP sin drafter y la de 32 GB usa el drafter incluido.
- GPUs objetivo: NVIDIA Blackwell `sm_120` (RTX 5060 Ti 16 GB, RTX 5070 Ti, RTX 5080, RTX 5090, RTX PRO 4000/4500/5000/6000) y `sm_121` (DGX Spark GB10 con 121 GiB).
- Cabe en GPU consumer: si, en RTX 5060 Ti 16 GB mediante la tier `16gb` y en RTX 5090 mediante `32gb-5090`.
- Despliegue: motor Basalt propio, instalado con `./scripts/install.sh --download-weights` y lanzado con `./tools/start.sh --tier <tier>`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible (la model card referencia receipts por tarjeta y carga de trabajo, pero no se aportan cifras en la informacion disponible).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| aktor-lab/Qwen4-35B-A3B-Basalt-NVFP4 | 35B totales / 3B activos | no disponible | `.basalt` | other | Drafter Dflash2 integrado; solo Blackwell |
| Enntity/Qwen4-35B-A3B-NVFP4 | 35B totales / 3B activos | no disponible | NVFP4 | Apache-2.0 | Fuente de los expertos enrutados |
| jesdga/Qwen4-35B-A3B-Basalt | 35B totales / 3B activos | no disponible | Basalt | no disponible | Baseline con KLD 0,0879 y 92,66 % top-1 |
| Qwen/Qwen4-35B-A3B | 35B totales / 3B activos | no disponible | BF16 | Apache-2.0 | Checkpoint oficial de referencia |

## Limitaciones y advertencias

- Compatibilidad restringida a NVIDIA Blackwell (`sm_120` y `sm_121`); no funciona en arquitecturas anteriores.
- La licencia es `other`: recetas y model card son Apache-2.0, pero el drafter incluido procede de un publicador que no declara licencia, lo que puede condicionar el uso comercial del pack completo.
- La evaluacion de fidelidad es solo KL agrupada, sin desglose por carga de trabajo, y con `max_context 1024`.
- Riesgo de alucinacion y sesgos: no documentado en la informacion disponible.
- Idiomas soportados: no disponible, por lo que no se puede garantizar calidad multilingue.
- El soporte LoRA es experimental y esta desactivado por defecto; los presets OMP y Hermes se marcan como opt-in.
- La tier de 16 GB no puede usar el drafter integrado en modo `dflash2` sin un directorio externo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/aktor-lab/Qwen4-35B-A3B-Basalt-NVFP4
- Repositorio de recetas y launcher: https://github.com/aktor-lab/Qwen4-Basalt-NVFP4
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Fuente de expertos NVFP4: https://huggingface.co/Enntity/Qwen4-35B-A3B-NVFP4
- Drafter especulativo: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Baseline Basalt: https://huggingface.co/jesdga/Qwen4-35B-A3B-Basalt
- LoRA OMP: https://huggingface.co/wolfiesch/Qwen4-35B-A3B-omp-v3-lora
- LoRA Hermes: https://huggingface.co/harness-hub/Qwen4-35B-A3B-hermes-adapted-xhigh-preview
- Receipt de LoRA en carga: https://github.com/aktor-lab/Qwen4-Basalt-NVFP4/blob/main/receipts/blackwell-basalt-load-time-lora-20261211/README.md
- Receipt de cancel-sync de prefill: https://github.com/aktor-lab/Qwen4-Basalt-NVFP4/blob/main/receipts/blackwell-basalt-prefill-cancel-sync-20261212/README.md
- Receipt de prefill P1: https://github.com/aktor-lab/Qwen4-Basalt-NVFP4/blob/main/receipts/rtxpro6000-basalt-prefill-p1-789312cb4-20261211/README.md
- Commit del motor: https://github.com/aktor-lab/basalt/commit/fd3d2da611b51adc68006ad2843ef64c93c68353
