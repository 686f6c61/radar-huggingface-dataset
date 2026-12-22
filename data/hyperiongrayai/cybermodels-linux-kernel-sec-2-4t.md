# HyperionGrayAI/cybermodels-linux-kernel-sec-2.4t

## Resumen

HyperionGrayAI/cybermodels-linux-kernel-sec-2.4t es un adaptador LoRA (PEFT) de rango 8 especializado en seguridad defensiva y conocimiento tecnico sobre el kernel de Linux y endurecimiento de sistemas operativos. Lo desarrolla Hyperion Gray y se publica bajo licencia Apache 2.0, con soporte exclusivo para ingles.

El adaptador se aplica sobre el modelo base `hyperiongray/qwennifer-flash-2.4t` y cubre internals del kernel (gestion de memoria, llamadas al sistema, interrupciones, cgroups, primitivas de sincronizacion) junto con mecanismos de hardening como SELinux, AppArmor, seccomp-bpf, capabilities, namespaces y auditd. Su interes radica en que se ha entrenado con una tecnica de ajuste sin GPU (MeZO nativo promediado con pTPU VNNI) y se distribuye con un indice de referencia SQLite FTS5 y resultados de evaluacion held-out verificables.

El repositorio incluye el adaptador (`adapter_model.safetensors`, `adapter_config.json`), el indice de referencias, las puntuaciones de evaluacion y metadatos de procedencia. No se publican datos sobre el tamano real del modelo base ni sobre su arquitectura interna.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre modelo base `hyperiongray/qwennifer-flash-2.4t`; arquitectura del base no disponible |
| Parametros totales | No disponible (solo se indica adaptador LoRA de rango 8 con adaptacion dispersa en `lm_head`) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (PEFT: `adapter_model.safetensors`, `adapter_config.json`) |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA de rango 8 con adaptacion dispersa sobre la capa `lm_head`, entrenado mediante una tecnica denominada "GPUless native averaged MeZO + pTPU VNNI". MeZO es un metodo de optimizacion zeroth-order que evita el almacenamiento de gradientes completos, lo que permite ajustar modelos sin GPUs dedicadas; la variante promediada y el uso de pTPU con instrucciones VNNI (AVX-512 VNNI en CPU) apuntan a un entrenamiento en CPU con aceleracion vectorial. El modelo base es `hyperiongray/qwennifer-flash-2.4t`, sobre el que se aplica el adaptador en tiempo de inferencia.

La model card declara explicitamente "zero passage leakage between train and held-out splits", es decir, que los pasajes de entrenamiento y de evaluacion no se solapan. Se incluye un indice de referencia SQLite FTS5 (`references.sqlite`) que actua como base de recuperacion para el modo RAG, y un archivo `eval/scores.json` con las puntuaciones held-out. No se especifican el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO. La model card no menciona innovaciones como decodificacion especulativa ni atencion lineal.

## Capacidades

- Generacion de texto en ingles especializada en seguridad defensiva y administracion de sistemas Linux.
- Conocimiento tecnico de internals del kernel: gestion de memoria, llamadas al sistema, interrupciones, cgroups y primitivas de sincronizacion.
- Conocimiento de mecanismos de hardening: SELinux, AppArmor, seccomp-bpf, capabilities, namespaces y auditd.
- Integracion con recuperacion (RAG) mediante el indice FTS5 incluido en el repositorio, que mejora la precision de forma notable segun la evaluacion publicada.
- Funciona como adaptador PEFT, por lo que requiere cargar el modelo base `hyperiongray/qwennifer-flash-2.4t` para la inferencia.
- No se documentan capacidades de tool calling, function calling, agentes, razonamiento multi-paso, vision, audio ni modo de pensamiento extendido.

## Casos de uso

- Asistencia en auditoria de configuracion de SELinux: el modelo puede responder preguntas sobre politicas, contextos y reglas de denegacion, apoyandose en el indice FTS5 para citar referencias verificables.
- Guia de endurecimiento de servidores Linux: consultas sobre seccomp-bpf, capabilities y namespaces para reducir la superficie de ataque en despliegues de produccion.
- Soporte a equipos de operaciones en diagnostico de problemas del kernel: explicaciones sobre cgroups, primitivas de sincronizacion y llamadas al sistema relevantes para incidentes.
- Generacion de documentacion tecnica interna sobre politicas de seguridad: el adaptador esta orientado a conocimiento fuente-grounded, lo que reduce el riesgo de respuestas inventadas cuando se usa con el indice de referencias.
- Formacion y onboarding de ingenieros de seguridad: respuestas sobre conceptos de defensa en profundidad y controles de acceso obligatorios en Linux.
- Base para pipelines de analisis estatico asistido: combinado con el indice FTS5, puede servir como capa de explicacion en herramientas que revisan configuraciones de sistema.
- Evaluacion comparativa de tecnicas de ajuste sin GPU: el repositorio publica artefactos de procedencia y evaluacion que permiten reproducir el experimento MeZO + pTPU VNNI.

## Benchmarks y rendimiento

La model card incluye una evaluacion held-out con dos condiciones: sin recuperacion (`test-closed`) y con recuperacion FTS5 (`test-rag`). Los resultados comparan el modelo base frente al modelo con LoRA aplicado.

| Condicion | Tokens | Base Top-1 | LoRA Top-1 | Base NLL | LoRA NLL |
|---|---:|---:|---:|---:|---:|
| Question only (`test-closed`) | 2322 | 42,98 % | 42,46 % | 2,919 | 2,886 |
| With FTS5 retrieval (`test-rag`) | 3040 | 94,01 % | 94,51 % | 0,464 | 0,361 |

La mejora del adaptador es clara en NLL en ambas condiciones (2,886 frente a 2,919 sin recuperacion; 0,361 frente a 0,464 con recuperacion) y en Top-1 con recuperacion (94,51 % frente a 94,01 %). Sin recuperacion, el Top-1 del LoRA es ligeramente inferior al del base (42,46 % frente a 42,98 %), lo que sugiere que el adaptador esta optimizado para el modo RAG. No se publican resultados de benchmarks estandar como MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El tamano del modelo base no se especifica en la informacion proporcionada; el adaptador LoRA es de rango 8 y ocupa una fraccion minima del peso total.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: el adaptador es PEFT, por lo que puede cargarse con la libreria `peft` de Hugging Face sobre el modelo base; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.
- Nota: el entrenamiento se realizo sin GPU ("gpuless") mediante MeZO y pTPU VNNI, pero la model card no detalla los requisitos de inferencia.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables en la informacion proporcionada. El modelo base `hyperiongray/qwennifer-flash-2.4t` no tiene ficha publica en los datos disponibles, y no se han identificado adaptadores LoRA equivalentes de seguridad defensiva para Linux en el mismo ecosistema.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| cybermodels-linux-kernel-sec-2.4t | No disponible (LoRA rango 8) | No disponible | Apache 2.0 | Hugging Face |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- El modelo solo soporta ingles; no hay evidencia de capacidades multilingues.
- El alcance es estrictamente defensivo y de sistemas; no se documenta comportamiento fuera de ese dominio y no debe asumirse.
- Sin el indice FTS5 de recuperacion, el Top-1 del adaptador es ligeramente inferior al del base (42,46 % frente a 42,98 %), por lo que el modo RAG es practicamente obligatorio para obtener el rendimiento publicado.
- Riesgo de alucinacion: no se han publicado tasas de alucinacion ni evaluaciones de factualidad fuera del conjunto held-out.
- Sesgos conocidos: no disponibles.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base `hyperiongray/qwennifer-flash-2.4t` tiene su propia licencia que debe verificarse antes de desplegar.
- Al ser un adaptador PEFT, no es un modelo autonomo: requiere descargar y cargar el modelo base, cuyo tamano y requisitos no se detallan.
- La fecha de creacion del repositorio (2026-12-22) y el hecho de que no tenga descargas ni likes sugieren un artefacto muy reciente o poco validado por la comunidad.
- No se documentan garantias de robustez ante entradas adversariales ni evaluaciones de seguridad del propio adaptador.

## Enlaces

- Hugging Face: https://huggingface.co/HyperionGrayAI/cybermodels-linux-kernel-sec-2.4t
- Dataset del equipo: https://huggingface.co/datasets/HyperionGrayAI/cybermodels-team
- Dataset v0.4: https://huggingface.co/datasets/HyperionGrayAI/cybermodels-v0.4
