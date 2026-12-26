# felix86lee/Muse-Glimmer-1.5-30B-FITQ2-3.8bpw

## Resumen

Muse-Glimmer-1.5-30B-FITQ2-3.8bpw es un checkpoint cuantizado en formato FITQ 2.0 del modelo base `meta-models/Muse-Glimmer-1.5-30B`, publicado por el usuario felix86lee. Se trata de una cuantizacion de un modelo denso de 30.000 millones de parametros orientado a tareas de imagen-texto a texto (pipeline `image-text-to-text`), disenada para ejecutarse en una unica GPU de consumo con 24 GB de VRAM, concretamente la RTX 3090 (`sm_86`).

El checkpoint ocupa aproximadamente 14 GiB en lo que el autor denomina pesos de texto, con una tasa de ~3,8 bits por peso (`--size 14G`), y reserva espacio para KV cache de contexto largo mediante un LM-Head en `plain8` y un `lmhead_svd512.bin`. La propuesta principal es habilitar arneses de agente y programacion con ventanas de 128K a 512K tokens en hardware de consumo, mediante el motor de inferencia Dolsoe Engine (`DS_SM86`) y decodificacion especulativa DFlash2.

Es relevante ahora porque combina cuantizacion sensible a la sensibilidad con un formato nativo (`FITQ`, version 2, `block-128 A8`) y carga bajo demanda de la torre de vision, que no consume VRAM en reposo. No obstante, el repositorio esta recien inicializado: los pesos, la verificacion `fitq verify`/`fitq eval` y los benchmarks de SpeedBench estan pendientes de subida segun la propia model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Densa (tag `dense`); arquitectura base Muse-Glimmer 1.5; detalles internos no disponibles |
| Parametros totales | 30B (segun nombre del modelo base) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 128K–512K tokens en arneses de programacion (objetivo declarado); limite nativo no disponible |
| Tipos de cuantizacion | FITQ 2.0 (~3,8 bpw, `format=FITQ`, `version=2`, `tile_order=input_major`, `a8_block_size=128`) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | `safetensors` + `fitq_manifest.json` |

## Arquitectura y entrenamiento

El modelo base es `meta-models/Muse-Glimmer-1.5-30B`, un transformer denso de 30B parametros con capacidad multimodal (pipeline `image-text-to-text`). El checkpoint aqui descrito no reentrena el modelo: aplica una cuantizacion FITQ 2.0 con anchos mixtos sensibles a la sensibilidad, bloques de 128 y activaciones de 8 bits (`A8`), con una tecnica de escalado de filas KL de coste `+0 B`. El resultado son ~3,8 bits por peso y unos 14 GiB de pesos de texto.

La torre de vision se mantiene fuera de la VRAM de texto y se carga bajo demanda (`+0 MiB` en reposo), lo que permite dedicar el resto de los 24 GB de la GPU a KV cache en contextos largos. El formato es compatible con decodificacion especulativa mediante un drafter `Muse-Glimmer-1.5-30B-DFlash2` y un shortlist hibrido SVD (`lmhead_svd512.bin`). No se dispone de datos sobre tokens de entrenamiento, composicion del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento en modelos densos de 30B, con contexto extendido (objetivo 128K–512K tokens en arneses de programacion).
- Capacidad multimodal de entrada imagen+texto a texto (pipeline `image-text-to-text`), con vision cargada bajo demanda.
- Inferencia con decodificacion especulativa DFlash2 para reducir latencia en generacion autoregresiva.
- Servidor compatible con OpenAI API (`/v1`) a traves de Dolsoe Engine (`ds-server`), con interfaz web integrada.
- Autodeteccion de arquitectura (`Qwen4`/`Muse`) y formato (`FITQ 1.0`/`FITQ 2.0`) por el motor, sin flags adicionales.
- Compatibilidad con arneses de programacion y agentes de multiples pasos gracias al contexto largo y a la API compatible.
- Soporte de tool calling/function calling: no disponible de forma explicita en la informacion proporcionada.

## Casos de uso

- Programacion asistida con contexto muy largo: usar el checkpoint en arneses de codigo que necesitan 60K–128K tokens de contexto, donde la cuantizacion a ~14 GiB deja margen para KV cache en una RTX 3090.
- Agentes de multiples pasos en una sola GPU de consumo: desplegar con `ds-server` y exponer `/v1` para clientes OpenAI, habilitando flujos de razonamiento iterativo sin necesidad de clúster.
- Analisis de repositorios completos: cargar ficheros, diffs y documentacion hasta 128K+ tokens y realizar tareas de revision o refactorizacion asistida.
- Asistencia multimodal bajo demanda: procesar capturas de pantalla, diagramas o imagenes de UI cargando la torre de vision solo cuando se necesita, sin penalizar la VRAM en turnos de texto.
- Prototipado local en investigacion: evaluar un 30B denso cuantizado en una estacion de trabajo con RTX 3090 para experimentos de prompting, evaluacion de agentes y comparativas de cuantizacion frente a BF16.
- Servicio interno de baja concurrencia: usar la API OpenAI-compatible para integrar el modelo en herramientas internas de documentacion tecnica o generacion de codigo en un entorno controlado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que las mediciones de `fitq verify`, `fitq eval` (KLD/PPL en 7 dominios frente a BF16), prefill en frio (2K/16K/32K), decodificacion (AR/Spec y 8 workloads de SpeedBench), NIAH de 3 agujas y vision multimodal estan pendientes de subida. El estado del repositorio aparece como "Repository initialized (Weights & benchmarks uploading soon)".

## Requisitos de hardware

- VRAM estimada para inferencia: ~14 GiB de pesos de texto (FITQ 2.0 ~3,8 bpw), dejando ~9–10 GiB libres en una GPU de 24 GB para KV cache en contexto largo (128K–512K).
- GPU objetivo: RTX 3090 (`sm_86`, 24 GB) para una sola GPU. Adecuado tambien para RTX 3090 Ti y, con menos margen de contexto, otras GPU `sm_86` de 24 GB.
- GPU de consumo: si cabe en consumer GPU de 24 GB; 12 GB se menciona como rango soportado por el motor `sm_86` pero el contexto disponible sera mucho menor.
- Opciones de despliegue: Dolsoe Engine (`DS_SM86` v3.0+, `ds-server` con API OpenAI-compatible); no se indica soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles (pendientes de SpeedBench). Se menciona decodificacion especulativa DFlash2 y un KV cache en RAM configurable (`DS_RAM_KV_CACHE_MIB=4096`).
- Requiere compilacion de cubins CUDA para `sm_86` (`scripts/build_sm86_cubins.sh`) sobre Linux y NVIDIA.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-FITQ2-3.8bpw | 30B denso (~3,8 bpw) | 128K–512K objetivo | FITQ 2.0 `safetensors` | Apache-2.0 | Repo HF inicializado, pesos pendientes |
| meta-models/Muse-Glimmer-1.5-30B (base) | 30B denso | No disponible | No disponible (BF16 presumible) | Apache-2.0 | Disponible en HF (segun enlace) |
| Muse-Glimmer-1.5-30B-DFlash2-FITQ-t2 (drafter) | No disponible | No disponible | FITQ | No disponible | Drafter complementario para decodificacion especulativa |
| Otras alternativas de 30B cuantizados | No disponible | No disponible | No disponible | No disponible | No se dispone de datos comparables en la informacion |

## Limitaciones y advertencias

- Repositorio recien inicializado: pesos y mediciones pendientes de subida segun la model card; el autor indica que la cuantizacion, `fitq verify`, `fitq eval` y SpeedBench estan en curso. No debe asumirse disponibilidad completa del checkpoint.
- Sin benchmarks publicados: no hay evidencia de degradacion frente a BF16 (KLD/PPL por dominio) ni de calidad en contexto largo (NIAH) en el momento de redactar.
- Dependencia de motor propietario: la inferencia optimizada se apoya en Dolsoe Engine (`DS_SM86`) y en cubins CUDA para `sm_86`; no se documenta compatibilidad con vLLM, llama.cpp u Ollama.
- Hardware restringido: el tuning esta orientado a `sm_86` (RTX 30xx); en otras arquitecturas no hay garantias de soporte ni de kernels optimizados.
- Idiomas no declarados: no se confirma el soporte multilingue del modelo base ni del cuantizado.
- Cuantizacion agresiva (~3,8 bpw): riesgo de perdida de calidad en tareas sensibles (matematicas, codigo de precision, instrucciones largas); debe validarse con `fitq eval` antes de usar en produccion.
- Riesgo de alucinacion y sesgos: no hay informacion sobre evaluaciones de sesgo ni mitigaciones; aplicar las cautelas habituales de un modelo de 30B.
- Licencia Apache-2.0 declarada por el autor; no se detallan restricciones adicionales del formato FITQ (el formato se atribuye a `Morrowmake/fitq` bajo Apache-2.0 y CC BY 4.0).
- La torre de vision se carga bajo demanda: en produccion conviene monitorizar picos de VRAM al alternar peticiones texto e imagen.

## Enlaces

- Hugging Face: https://huggingface.co/felix86lee/Muse-Glimmer-1.5-30B-FITQ2-3.8bpw
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Motor de inferencia Dolsoe Engine: https://github.com/Felix-lee86/DS_SM86
- Formato FITQ: https://github.com/Morrowmake/fitq
- Guia en coreano: ./README_KO.md (en el repositorio del modelo)
