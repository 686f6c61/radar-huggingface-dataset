# Arkavo/neuros-gen-0

## Resumen

NeurOS Gen-0 (`Arkavo/neuros-gen-0`) es un checkpoint semanal de modelos del proyecto NeurOS, un sistema operativo de IA para el edge, nativo en RAM y con capacidad de autoevolucion, desarrollado por Arkavo para Raspberry Pi 5. El modelo no genera scripts convencionales de Python o shell, sino secuencias compactas de "op-tokens" (8-20 tokens por herramienta) que se traducen directamente a bytecode eBPF de Linux, pasan el verificador estatico del kernel con politica fail-closed y se compilan JIT a instrucciones ARM64 `ROX` en memoria.

El repositorio aloja los artefactos de sintesis de op-tokens de la generacion Gen-0, vinculados a un `isa_hash` bloqueado en el arranque: un GGUF cuantizado en `Q4_K_M` para ejecucion con `llama.cpp` y NEON de ARM en Raspberry Pi 5 (4, 8 y 16 GB), adaptadores LoRA `.hef` de Hailo-10H para ejecucion pura en el AI HAT+ 2 con HailoRT 5.5.0, y una tarjeta de evaluacion con manifiesto de `isa_hash` para despliegues A/B firmados.

Es relevante porque propone una via distinta para la IA en el edge: en lugar de emitir texto libre interpretable por un parser, restringe la decodificacion mediante enmascaramiento determinista de logits sobre una maquina de estados, lo que reduce el consumo de tokens, elimina el parser y permite ejecutar acciones del sistema operativo verificadas por el kernel. El estado del repositorio es inicial: los pesos GGUF, los adaptadores `.hef` y la tarjeta de evaluacion se publicaran en el lanzamiento de Gen-0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de sintesis de op-tokens con decodificacion restringida por enmascaramiento de logits) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | `Q4_K_M` (GGUF) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (tarjetas de modelo, herramientas de espacio de usuario y artefactos del verificador); GPL-2.0 para el modulo de kernel de NeurOS |
| Formato de pesos | GGUF, adaptadores LoRA `.hef` (Hailo-10H) |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna de la red (tipo de transformer, numero de capas, dimensiones ni funcion de activacion); ese dato figura como no disponible. Lo que si se documenta es el mecanismo de salida: el modelo emite secuencias de op-tokens de 8 a 20 tokens por herramienta, en lugar de scripts de cientos de tokens. La generacion esta restringida por enmascaramiento determinista de logits mediante una maquina de estados, siguiendo el patron de IR de tokens sin parser implementado en `arkavo-ai/torg` (`torg-mask` y `Builder::valid_next_tokens()`).

Los op-tokens se traducen a bytecode eBPF de Linux que debe superar el verificador estatico del kernel en modo fail-closed antes de compilarse JIT a instrucciones ARM64 `ROX` residentes en RAM. La etiqueta `rlvr` sugiere entrenamiento con refuerzo a partir de recompensas verificables, pero la model card no aporta detalles sobre volumen de tokens, composicion del dataset, ni uso de RLHF o DPO. El repositorio esta "pinned" a un `isa_hash` que bloquea los pesos a una version concreta de la ISA de op-tokens del kernel Ring-0, lo que habilita despliegues A/B firmados.

## Capacidades

- Sintesis de op-tokens compactos (8-20 tokens por herramienta) para acciones del sistema operativo.
- Generacion de secuencias restringidas por enmascaramiento de logits con maquina de estados determinista.
- Traduccion de op-tokens a bytecode eBPF valido para el verificador estatico del kernel de Linux.
- Compilacion JIT a instrucciones ARM64 `ROX` en RAM.
- Ejecucion en Raspberry Pi 5 (4, 8 y 16 GB) mediante `llama.cpp` con NEON de ARM, y en modo Split-Brain con AI HAT+ 2.
- Ejecucion pura en NPU Hailo-10H mediante adaptadores LoRA `.hef` (HailoRT 5.5.0).
- Capacidad autoevolutiva declarada por el proyecto NeurOS (checkpoint semanal).
- No se documentan capacidades de tool calling generico, agentes multi-paso, razonamiento conversacional, vision, audio ni multilingueismo; figuran como no disponibles.

## Casos de uso

- Automatizacion de tareas del sistema en Raspberry Pi 5: el modelo genera op-tokens que se compilan a eBPF y se ejecutan en el kernel, lo que permite implementar acciones del sistema con verificacion fail-closed y sin parser intermedio.
- Monitorizacion y observabilidad en el borde: las trazas semanales curadas (`Arkavo/neuros-traces`) y el inspector de trazas (`Arkavo/neuros-inspector`) permiten revisar y depurar las decisiones del modelo en modo shadow antes de activarlas.
- Despliegue A/B firmado de modelos: el manifiesto con `isa_hash` bloquea los pesos a una version concreta de la ISA de op-tokens, lo que hace verificable que el modelo y el kernel hablan el mismo idioma antes de aplicar cambios en produccion.
- Inferencia en dispositivo con restricciones de memoria: el GGUF `Q4_K_M` esta pensado para ejecucion en RAM bloqueada con `llama.cpp` y NEON de ARM en equipos de 4, 8 y 16 GB, escenario habitual en nodos de borde sin GPU.
- Aceleracion por NPU en modo puro: con Raspberry Pi 5 y AI HAT+ 2, los adaptadores LoRA `.hef` permiten ejecutar el modelo exclusivamente en la NPU Hailo-10H con HailoRT 5.5.0, liberando la CPU.
- Modo Split-Brain: combinacion de CPU y AI HAT+ 2 para repartir la carga entre el GGUF en `llama.cpp` y los adaptadores `.hef`, util cuando el modelo completo no cabe en un unico acelerador.
- Investigacion en agentes restringidos: el patron de IR de tokens sin parser de `torg` sirve como base para experimentar con agentes que emiten acciones verificables en lugar de texto libre.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM: no se especifica el tamano del modelo; el autor indica ejecucion en Raspberry Pi 5 con 4, 8 y 16 GB de RAM, lo que sugiere que el checkpoint cabe en el perfil de 4 GB en cuantizacion `Q4_K_M`.
- GPU: no aplica; el objetivo es CPU ARM (NEON) y NPU Hailo-10H (AI HAT+ 2, HailoRT 5.5.0).
- Consumer GPU: no se documenta soporte; el foco es ARM64 y NPU.
- Opciones de despliegue: `llama.cpp` (GGUF `Q4_K_M`, RAM-locked), HailoRT 5.5.0 con adaptadores `.hef`, y modo Split-Brain con AI HAT+ 2.
- Latencia y throughput: no disponibles.
- Nota: los pesos GGUF y los adaptadores `.hef` aun no estan publicados; el repositorio esta provisionado para el lanzamiento de Gen-0.

## Comparativa con modelos similares

No disponible. La model card no referencia modelos comparables de la misma categoria (sintesis de op-tokens para eBPF en Raspberry Pi 5) ni publica metricas que permitan comparar con alternativas.

## Limitaciones y advertencias

- Repositorio en estado inicial: los pesos GGUF, los adaptadores `.hef` y la tarjeta de evaluacion de Gen-0 no estan publicados todavia; no es posible evaluar el modelo en la actualidad.
- No se documentan parametros, contexto, arquitectura ni datos de entrenamiento, lo que impide estimar calidad y coste computacional.
- No hay benchmarks publicados; no se puede verificar el rendimiento frente a alternativas.
- La salida del modelo esta restringida a la ISA de op-tokens del kernel Ring-0; un cambio de `isa_hash` invalida los pesos y exige recompilar o fijar versiones.
- La licencia es mixta: Apache-2.0 para tarjetas, herramientas de usuario y artefactos del verificador, pero GPL-2.0 para el modulo de kernel; revisar implicaciones antes de uso comercial combinado.
- Riesgo de alucinacion en la sintesis de op-tokens no evaluado; la mitigacion declarada es el enmascaramiento de logits y el verificador eBPF fail-closed, no datos de evaluacion.
- Idiomas soportados no disponibles; no se documenta capacidad conversacional ni multilingue.
- Dependencia de ecosistema concreto (Raspberry Pi 5, AI HAT+ 2, HailoRT 5.5.0, `llama.cpp`, `torg`); la portabilidad a otras plataformas no esta documentada.

## Enlaces

- Hugging Face: https://huggingface.co/Arkavo/neuros-gen-0
- Coleccion NeurOS (Raspberry Pi 5): https://huggingface.co/collections/Arkavo/neuros-raspberry-pi-5-6b3475e3d587dcc5107f998a
- Repositorio NeurOS: https://github.com/arkavo-ai/NeurOS
- Repositorio torg (enmascaramiento de logits): https://github.com/arkavo-ai/torg
- Dataset de trazas: https://huggingface.co/datasets/Arkavo/neuros-traces
- Inspector de trazas (Space): https://huggingface.co/spaces/Arkavo/neuros-inspector
