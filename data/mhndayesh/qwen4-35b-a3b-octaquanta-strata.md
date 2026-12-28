# mhndayesh/Qwen4-35B-A3B-OctaQuanta-Strata

## Resumen

Qwen4-35B-A3B-OctaQuanta-Strata es una coleccion de cuantizaciones experimentales del modelo MoE Qwen/Qwen4-35B-A3B, publicada por el usuario mhndayesh el 25 de diciembre de 2026. Se distribuye en un formato propietario denominado `.strata v1.1` (con codecs propietarios ODCE8, E8P12, QTIP y S4_K) en lugar de los formatos habituales de safetensors o GGUF, y requiere el runtime fork `mhndayesh/octaquanta-Strata` para su carga e inferencia.

El modelo base es un Mixture-of-Experts de 35.000 millones de parametros nominales con unos 3.000 millones de parametros activos por token (segun la nomenclatura A3B) y 20.480.458.752 parametros de pesos completos informados por los metadatos del Hub. La propuesta principal del autor es comprimir el modelo a rangos de 2,0 bpw (11,86 GB) hasta 4 bits (19,92 GB) con perdidas de perplejidad muy reducidas frente a la referencia oficial FP8 (`7.206` PPL), lo que permitiria ejecutar el modelo en GPU de consumo de 16 GB y en un abanico amplio de backends (ROCm/HIP, CUDA, SYCL, Metal y CPU).

Su relevancia inmediata es tecnica y experimental: demuestra que cuantizaciones agresivas basadas en cuantizacion vectorial con reticulos trellis pueden igualar o superar la precision de FP8 en el masked MoE, con velocidad de decodificacion especulativa de hasta 191,9 t/s en una AMD RX 9070 XT. No obstante, todas las mediciones publicadas se han realizado exclusivamente sobre esa GPU RDNA4, por lo que el soporte real en otros aceleradores esta sin verificar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Qwen4-35B-A3B, modelo base de Qwen) |
| Parametros totales | 20.480.458.752 pesos completos informados en metadatos del Hub; 35B nominales por nombre del modelo base |
| Parametros activos | ~3B segun la nomenclatura A3B del nombre del modelo base |
| Longitud de contexto | No disponible de forma explicita; se han verificado pruebas con 16K (14.855 tokens) |
| Tipos de cuantizacion | E8P12 (2,0 bpw), E8P12+S4_K, Mix E8P12+QTIP-3.0, QTIP-2.5, QTIP-3.0, QTIP-3.0+S4_K, S4_K (4 bits); tecnicas trellis-quantization y vector-quantization |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.strata v1.1` (formato propietario); GGUF disponible en repositorio separado `mhndayesh/Qwen4-35B-A3B-OctaQuanta-GGUF` |

## Arquitectura y entrenamiento

El modelo base `Qwen/Qwen4-35B-A3B` es un transformer de tipo Mixture-of-Experts de Qwen, con una arquitectura de expertos en la que se activan aproximadamente 3.000 millones de parametros por token. El repositorio en si no documenta los detalles de arquitectura interna, ni el numero de expertos, ni la composicion del dataset de entrenamiento, ni si hubo etapas de RLHF, DPO o aprendizaje por refuerzo. Tampoco publica innovaciones de arquitectura del propio Qwen4-35B-A3B, como atencion lineal o decodificacion especulativa nativa.

La innovacion principal de esta publicacion es el proceso de cuantizacion: el toolkit `mhndayesh/OctaQuanta` genera codecs propietarios en formato `.strata v1.1`. Se documentan siete variantes verificadas (`T-025`) con tamanos entre 11,86 GB (`e8p12`, 2,0 bpw) y 19,92 GB (`ultra`, 4 bits S4_K), usando esquemas como E8P12 (cuantizacion vectorial sobre el reticulo E8), QTIP-2.5 y QTIP-3.0 (cuantizacion trellis), y S4_K (4 bits). El MTP (`Multi-Token Prediction`) de Qwen4-35B-A3B se utiliza para decodificacion especulativa (`--spec`), y hay ficheros auxiliares `Qwen4-35B-A3B-PLE-Q4_0.gguf` y `Qwen4-35B-A3B-MTP.strata` que deben descargarse junto a la variante elegida. El runtime fork `octaquanta-Strata` implementa la rama `odce8-q4lite` y soporta ROCm/HIP (CDNA y RDNA1/2/3/3.5/4), CUDA, SYCL y Metal.

## Capacidades

- Generacion de texto en ingles y chino.
- Razonamiento y conversacion multi-turno propios del modelo base Qwen4-35B-A3B.
- Codigo: el autor reporta 7/7 scripts Python validos generados en pruebas de contexto largo (`T-025`).
- Contexto largo verificado hasta 16K tokens (14.855 tokens en la prueba publicada).
- Decodificacion especulativa mediante MTP (`--spec 2`, `--spec 3`) para acelerar la generacion.
- Ejecucion en CPU, ROCm/HIP, CUDA, SYCL y Metal via runtime `octaquanta-Strata`.
- Capacidades de agente y tool calling: no disponibles de forma documentada en la ficha; heredan lo que soporte el modelo base Qwen4-35B-A3B, no documentado en el repositorio.
- Vision y audio: no soportados (pipeline text-generation).
- Capacidades especiales: cuantizacion vectorial con reticulos trellis, KV-cache optimizada `k8v4` automatica con `--max-ctx >= 16384`, y gestion automatica de reserva VRAM en Windows WDDM.

## Casos de uso

- Inferencia de bajo coste en GPU de consumo: se puede ejecutar la variante `e8p12` (11,86 GB) o `fast_mix` (13,71 GB) en una GPU de 16 GB como la RX 9070 XT, alcanzando 106-191 t/s con MTP, lo que permite servir un MoE de 35B en hardware de escritorio.
- Evaluación de tecnicas de cuantizacion vectorial: investigadores pueden comparar los codecs E8P12, QTIP-2.5, QTIP-3.0 y S4_K sobre el mismo modelo base usando la tabla de PPL y t/s publicada en el repositorio.
- Experimentos de contexto largo en un solo equipo: con las variantes `ultra_lite` (17,47 GB) y `ultra` (19,92 GB) se pueden probar tareas de recuperacion de informacion en contextos de 8K-16K, verificadas por el autor con 5/5 needles enterrados.
- Investigacion en decodificacion especulativa: el MTP de Qwen4-35B-A3B se puede usar como cabeza especulativa sobre las cuantizaciones `.strata` para medir el impacto en throughput y calidad.
- Evaluacion en plataformas no NVIDIA: el runtime soporta ROCm/HIP, SYCL y Metal, lo que permite probar el modelo en Intel Arc, Apple Silicon o AMD CDNA una vez medidas las prestaciones reales (no publicadas aun).
- Servir un asistente en ingles y chino: el modelo soporta explicitamente esos dos idiomas, por lo que puede usarse en chatbots o generadores de texto locales orientados a esos mercados.
- Comparar PPL frente a FP8 oficial: `qwen4_v5_ultra` (19,92 GB) y `qwen4_v5_ultra_lite` (17,47 GB) alcanzan 7,166 y 7,199 PPL respectivamente frente a 7,206 de FP8 oficial, lo que permite estudiar el compromiso tamano/calidad de un MoE de Qwen4.

## Benchmarks y rendimiento

| Variante | Tamano | WT2 PPL | vs FP8 oficial (7,206) | Velocidad reportada (RX 9070 XT) |
|---|---:|---:|---:|---|
| `qwen4_v5_e8p12.strata` | 11,86 GB | 7,477 | +3,76% | 191,9 t/s (spec=2), 2.970 t/s pp512 |
| `qwen4_v5_fast_mix.strata` | 13,71 GB | 7,374 | +2,33% | 177,7 t/s MTP, 106,1 t/s plain, 3.021 t/s pp512 |
| `qwen4_v5_mix_e8p12_qtip30.strata` | 13,71 GB | 7,330 | +1,72% | 137,8 t/s MTP |
| `qwen4_v5_qtip25.strata` | 13,88 GB | 7,284 | +1,08% | 134,8 t/s MTP, 101,5 t/s plain |
| `qwen4_v5_qtip30.strata` | 15,89 GB | 7,214 | +0,11% | 93,4 t/s MTP (2x GPU) |
| `qwen4_v5_ultra_lite.strata` | 17,47 GB | 7,199 | -0,11% | 116,9 t/s (spec 3, 2x GPU) |
| `qwen4_v5_ultra.strata` | 19,92 GB | 7,166 | -0,56% | 190,7 t/s (spec 3, 2x GPU) |

Pruebas de calidad adicionales (`T-025` y `T-026`):
- 28/28 prompts superados sin bucles.
- 5/5 needles exactos recuperados a 3.230 tokens.
- 7/7 scripts Python validos.
- 5/5 needles enterrados a 3K, 8K (7.135 tokens) y 16K (14.855 tokens) sin ecos ni bucles en las 7 variantes.

No se han publicado resultados de benchmarks en la informacion disponible para MMLU, HumanEval, GSM8K ni otras pruebas estandar.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 11,86 GB (`e8p12`, 2,0 bpw) y 19,92 GB (`ultra`, S4_K 4 bits), segun la variante elegida y el KV-cache configurado.
- GPU recomendadas: AMD RDNA4 (RX 9070 XT, 16 GB) es la unica plataforma con mediciones publicadas; se declara compatibilidad con AMD CDNA (gfx906, gfx90a, gfx942), RDNA1 (gfx1010), RDNA2 (gfx1030-gfx1036), RDNA3/RDNA3.5 (gfx1100-gfx1103, gfx1151), NVIDIA CUDA, Intel Arc SYCL, Apple Silicon Metal y CPU, aunque las cifras reales en estos aceleradores no se han medido.
- Cabe en consumer GPU: si, en GPU de 16 GB para las variantes `e8p12`, `fast_mix`, `mix_e8p12_qtip30`, `qtip25` y parte de `qtip30` (15,89 GB). Las variantes `ultra_lite` (17,47 GB) y `ultra` (19,92 GB) requieren 20 GB o mas de VRAM.
- Opciones de despliegue: runtime propietario `mhndayesh/octaquanta-Strata` (`odce8-q4lite`); para GGUF se dispone de un fork de `llama.cpp` en `mhndayesh/octaquanta-llama.cpp` y un repositorio separado `mhndayesh/Qwen4-35B-A3B-OctaQuanta-GGUF`. No se declara soporte en vLLM, Ollama ni TGI.
- Latencia y throughput: 191,9 t/s (e8p12, spec=2) y 190,7 t/s (ultra, spec=3) medidos en 1x RX 9070 XT y 2x GPU respectivamente; 106,1 t/s en modo plain para `fast_mix` y 3.021 t/s de prefill (`pp512`).
- Ajustes automaticos: KV-cache `k8v4` se activa automaticamente con `--max-ctx >= 16384`; en Windows WDDM se reserva `min(1920 MiB, 12% VRAM)` por defecto, con override `--vram-reserve` o `STRATA_WIN_WDDM_RESERVE_MB=0`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (base, FP8 oficial) | ~35B nominales, ~3B activos | No documentado | 7,206 PPL WT2 (referencia) | Apache 2.0 | Hugging Face (`Qwen/Qwen4-35B-A3B`) |
| Qwen4-35B-A3B-OctaQuanta-Strata (esta ficha) | ~35B nominales, ~3B activos (20,48B pesos contados) | Hasta 16K verificados | 7,166-7,477 PPL segun variante; 93-192 t/s en RX 9070 XT | Apache 2.0 | Hugging Face |
| Qwen4-35B-A3B-OctaQuanta-GGUF | ~35B nominales, ~3B activos | No documentado | No disponible en esta ficha | Apache 2.0 | Hugging Face (`mhndayesh/Qwen4-35B-A3B-OctaQuanta-GGUF`) |
| Otras cuantizaciones GGUF de Qwen4-35B-A3B (Q4_K_M, Q5_K_M, etc.) | ~35B nominales, ~3B activos | No documentado | No disponible | Apache 2.0 (heredada) | No disponibles en esta ficha |

No se dispone de modelos comparables con mediciones publicadas para contrastar en la informacion proporcionada; la comparativa se limita a las variantes del mismo modelo base.

## Limitaciones y advertencias

- Estado experimental: la model card etiqueta el modelo como `experimental`, y el autor indica que las variantes y el runtime estan en desarrollo activo (`v5`, `T-025`, `T-026`).
- Formato propietario `.strata v1.1`: no es compatible con `llama.cpp`, vLLM, TGI, Ollama, Transformers ni otros runtimes estandar; requiere el fork `octaquanta-Strata`. Para GGUF hay que acudir a un repositorio distinto.
- Mediciones limitadas a una sola GPU: todas las cifras publicadas se midieron en una AMD RX 9070 XT (`gfx1201`). No hay benchmarks reales en CDNA, RDNA1/2/3/3.5, NVIDIA CUDA, Intel SYCL, Apple Metal ni CPU, aunque se declare compatibilidad.
- Los ficheros adicionales `Qwen4-35B-A3B-PLE-Q4_0.gguf` y `Qwen4-35B-A3B-MTP.strata` son obligatorios para usar las variantes `.strata`; no se puede cargar un unico fichero de forma aislada.
- Idioma: solo se declaran ingles y chino; no se ha verificado calidad en castellano ni en otros idiomas.
- Riesgo de alucinacion: no se han publicado evaluaciones de tasa de alucinacion, sesgos ni robustez frente a prompts adversarios para las variantes cuantizadas. La variante `e8p12` (2,0 bpw) presenta un empeoramiento de perplejidad de +3,76% frente a FP8, lo que previsiblemente degradara la calidad en tareas complejas.
- Sesgos: no disponibles. No hay informacion sobre sesgos de genero, etnicos o culturales del modelo base ni de las variantes cuantizadas.
- Restricciones de licencia: Apache 2.0, sin restricciones comerciales documentadas, pero el runtime `octaquanta-Strata` y el toolkit `OctaQuanta` tienen su propia licencia que debe revisarse antes de uso en produccion.
- Contexto: la longitud maxima de contexto no se declara; solo se han verificado pruebas hasta 16K (14.855 tokens) y el modelo puede fallar por encima de ese rango o al activar `k8v4`.
- Repositorio de 250,7 GB por la cantidad de variantes; conviene descargar solo la variante necesaria.
- En Windows, sin la reserva WDDM correcta o con `STRATA_WIN_WDDM_RESERVE_MB=0` se puede producir un colapso de rendimiento a 2 t/s en algunas variantes, segun el aviso del autor.
- El modelo hereda cualquier limitacion de tool calling, agentes o razonamiento del Qwen4-35B-A3B base, que no esta documentada en la model card.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/mhndayesh/Qwen4-35B-A3B-OctaQuanta-Strata
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante GGUF: https://huggingface.co/mhndayesh/Qwen4-35B-A3B-OctaQuanta-GGUF
- Coleccion OctaQuanta en Hugging Face: https://huggingface.co/collections/mhndayesh/octaquanta
- Toolkit de cuantizacion: https://github.com/mhndayesh/OctaQuanta
- Runtime Strata (rama odce8-q4lite): https://github.com/mhndayesh/octaquanta-Strata
- Fork de llama.cpp: https://github.com/mhndayesh/octaquanta-llama.cpp
- Prompt de configuracion para agentes: https://github.com/mhndayesh/octaquanta-Strata/blob/odce8-q4lite/AGENT_SETUP.md
- Logs de auditoria T-026: https://github.com/mhndayesh/OctaQuanta/blob/main/audits/t026_logs/README.md
