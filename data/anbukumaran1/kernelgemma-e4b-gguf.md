# Anbukumaran1/kernelgemma-e4b-gguf

## Resumen

KernelGemma E4B es un ajuste fino (QLoRA con Unsloth) del modelo base Gemma 4 E4B instruct de Google, orientado a la sintesis de codigo eBPF a partir de lenguaje natural. Su proposito concreto es generar programas C de XDP y kprobes para Linux (compilables con BCC/Clang/LLVM) que pasen el verificador del kernel, dentro de un flujo con puerta de aprobacion humana (HITL). El repositorio `Anbukumaran1/kernelgemma-e4b-gguf` publica los pesos cuantizados en formato GGUF con cuantizacion Q4_K_M (~2,8 GB segun su documentacion), listo para su uso en llama.cpp y Ollama en local.

El modelo se construye sobre la arquitectura de Gemma 4 E4B, con licencia Gemma Terms of Use y soporte declarado solo para ingles. El ajuste se realizo sobre un dataset sintetico propio de pares prompt-to-eBPF con convenciones de macros seguras frente al verificador. Es relevante porque los modelos genericos raramente conocen las restricciones que exige el verificador de eBPF (comprobacion de limites de paquetes, helpers soportados); este tuneado busca acercarse a ese dominio sin salir de un despliegue local.

Se trata de un pre-release: la model card publicada es un borrador con varios campos sin medir (`TODO_MEASURE`), sin evaluacion de tasa de aprobacion del verificador, y con solo 30 descargas en la fecha de consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (base Gemma 4 E4B), no se detalla en la informacion disponible |
| Parametros totales | No disponible (nombre E4B; no se detalla la arquitectura de parametros activos) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4_K_M (GGUF); entrenamiento en FP16/BF16 |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Gemma Terms of Use (licencia `gemma`); el codigo del repo Kernel-Gemma es MIT |
| Formato de pesos | GGUF (`kernelgemma-e4b-q4_k_m.gguf`); repo de 5.3 GB |
| Modelo base | google/gemma-4-E4B-it |
| Metodo de ajuste | QLoRA (Unsloth), r=16, alpha=16, dropout=0, adamw_8bit, LR 2e-4 |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del Gemma 4 E4B instruct de Google (transformer); la informacion disponible no describe detalles adicionales de capas, atencion o longitud de contexto. Sobre esa base se aplica un ajuste fino supervisado mediante QLoRA con Unsloth: rango (r) 16, alpha 16, dropout 0, sin sesgos (`bias: none`), modulos objetivo `q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj` y `down_proj`, optimizador `adamw_8bit`, micro-batch de 2 por dispositivo con acumulacion de 4 (batch efectivo 8), tasa de aprendizaje 2e-4 y precision FP16 en T4 / BF16 en Ampere o superior. La exportacion a GGUF se hace con `save_pretrained_gguf(..., quantization_method="q4_k_m")`.

El dataset de entrenamiento es sintetico y propio (`offline_dataset_builder.py` / `dataset_engine.py` en Kernel-Gemma / KernalGemma): pares de prompt a programa eBPF en C con convenciones de macros seguras para el verificador. El numero exacto de filas, el split y el numero de epocas o pasos figuran como `TODO_MEASURE` en la model card, por lo que no se pueden citar. No hay informacion disponible sobre fases de RLHF o DPO adicionales sobre este ajuste.

## Capacidades

- Generacion de codigo eBPF en C para programas XDP (filtrado de paquetes) y kprobes (trazado de syscalls en Linux).
- Traduccion de intenciones en lenguaje natural a programas con convenciones de macros orientadas a pasar el verificador del kernel.
- Generacion de texto y conversacion en ingles (pipeline `text-generation`, tag `conversational`).
- Integracion con flujos BCC / Clang / LLVM para compilacion y verificacion.
- Soporte de ejecucion local mediante llama.cpp y Ollama (GGUF Q4_K_M).
- Capacidades de tool calling, agentes multi-paso, vision, audio o modo pensamiento: no disponibles en la informacion proporcionada.

## Casos de uso

- **Prototipado rapido de filtros XDP:** introducir una intencion en lenguaje natural (por ejemplo "descarta paquetes UDP al puerto 53 para 10.0.0.0/8") y obtener un programa C de XDP para revisar, compilar con Clang/LLVM y pasar por la puerta HITL antes de cargarlo con BCC.
- **Trazado de syscalls con kprobes:** generar automaticamente programas kprobe para observabilidad (por ejemplo, trazar llamadas a `sys_execve`) que luego se validan con el verificador del kernel Linux 5.15 o superior.
- **Laboratorio de formacion en eBPF:** usar el modelo como asistente offline en un entorno de aprendizaje para comparar la salida del modelo con la sintaxis y las comprobaciones de limites requeridas por el verificador.
- **Asistente integrado en IDE o CLI para operaciones en Linux:** combinado con llama.cpp u Ollama, ofrecer sugerencias de codigo eBPF sin enviar datos a la nube, util en entornos con restricciones de red.
- **Generacion de borradores en pipelines de seguridad:** producir borradores de programas XDP para filtrado de trafico y revisarlos manualmente antes de cualquier despliegue; el modelo actua como etapa de pre-procesamiento, no como generador autonomo.
- **Automatizacion de pruebas de compilacion BCC:** generar candidatos de codigo y alimentar un pipeline que compile con BCC y registre la tasa de exito del verificador, para evaluar la utilidad del modelo en un dominio concreto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card declara explicitamente la evaluacion como pendiente (`TODO_MEASURE`), sin tasa de aprobacion del verificador del kernel, sin tasa de compilacion JIT de BCC y sin comparativa contra el Gemma 4 E4B sin ajustar.

## Requisitos de hardware

- **VRAM para inferencia:** el fichero GGUF Q4_K_M ocupa aproximadamente 2,8 GB (repo de 5,3 GB, que incluye otros artefactos); con margen para contexto y overhead de llama.cpp, el orden de magnitud es de unos 3 a 4 GB en cuantizacion Q4_K_M, si bien no hay una medicion publicada.
- **GPU recomendadas:** no se especifica una GPU objetivo; por el tamano del GGUF, cabe en GPUs de consumo con 6-8 GB o mas (por ejemplo RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4090), ademas de cualquier A100/H100 si se requiere mayor concurrencia.
- **CPU:** el formato GGUF permite ejecucion en CPU; no se publica latencia ni throughput.
- **Opciones de despliegue:** `llama.cpp` (`llama-cli -hf Anbukumaran1/kernelgemma-e4b-gguf`) y Ollama (`huggingface-cli download ... --local-dir .`, crear Modelfile y `ollama create`). No se documentan integraciones con vLLM ni TGI.
- **Dependencias del dominio:** para compilar y verificar la salida eBPF se requiere Linux (o WSL2) con kernel 5.15 o superior y BCC/LLVM.
- **Latencia y throughput:** no disponibles.

## Comparativa con modelos similares

| Modelo | Tamano / cuantizacion | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| KernelGemma E4B (este) | Base E4B, GGUF Q4_K_M (~2,8 GB) | No disponible | eBPF generado desde lenguaje natural | Gemma Terms of Use | Hugging Face, GGUF para llama.cpp/Ollama |
| Gemma 4 E4B-it | Base E4B (sin cuantizar o GGUF oficial) | No disponible | Uso general (chat, razonamiento) | Gemma Terms of Use | Hugging Face (Google) |
| Code Llama / Qwen-Coder (alternativas generales de codigo) | No disponible | No disponible | Generacion de codigo general | No disponible | No disponible |

No se dispone de datos comparativos de rendimiento (tasa de aprobacion del verificador o benchmarks) para KernelGemma E4B frente al Gemma 4 E4B sin ajustar u otras alternativas de generacion de codigo.

## Limitaciones y advertencias

- **No autonomo:** debe usarse solo detras de una revision humana (HITL) y un pre-procesador de verificacion; nunca inyectar codigo de kernel generado sin compilar y validar con el verificador.
- **Dependencias de entorno:** los programas generados requieren Linux 5.15+ con BCC/LLVM para compilarse y pasar el verificador.
- **Evaluacion pendiente:** no hay datos publicados de tasa de aprobacion del verificador, ni de compilacion JIT en BCC, ni del dataset de entrenamiento (`TODO_MEASURE`).
- **Idiomas:** solo ingles; no hay soporte declarado de castellano ni de otros idiomas.
- **Licencia:** los pesos estan sujetos a los Gemma Terms of Use; es necesario revisar sus condiciones para uso comercial. El codigo del repositorio Kernel-Gemma es MIT.
- **Riesgo de alucinacion:** al ser un ajuste sobre un modelo generico de lenguaje y sin metricas de verificacion publicadas, no hay garantia de que las comprobaciones de limites de paquetes (`data + sizeof(...) > data_end`) o los helpers BPF usados sean validos.
- **Madurez:** pre-release con model card en borrador, 30 descargas y 0 likes en la fecha de consulta.
- **Sesgos:** no se describe ninguna evaluacion de sesgos subyacentes del modelo base en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/Anbukumaran1/kernelgemma-e4b-gguf
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- No se han encontrado en la informacion proporcionada enlaces adicionales a papers, blogs, repositorios o demos.
