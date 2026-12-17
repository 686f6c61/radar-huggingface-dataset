# loom-draft/unsloth-Qwen3.6-35B-A3B-MTP-loom

## Resumen

`loom-draft/unsloth-Qwen3.6-35B-A3B-MTP-loom` es un paquete de despliegue en formato Loom (programas `.loom` y una tarjeta `model.json`) generado a partir del checkpoint GGUF `Qwen3.6-35B-A3B-UD-Q4_K_XL.gguf` publicado por unsloth. No es un modelo nuevo ni un fine-tuning: los pesos son los del GGUF original, sin modificar, y el repositorio aporta el codigo de ejecucion generado con `loom-port` para el runtime `hrx-loom` de ROCm.

El modelo subyacente, Qwen3.6-35B-A3B-MTP, es un transformer de tipo Mixture-of-Experts con 35.000 millones de parametros totales y aproximadamente 3.000 millones activos por token (de ahi la nomenclatura A3B), con soporte de prediccion multi-token (MTP) en el checkpoint de origen. La cuantizacion empaquetada es UD-Q4_K_XL, una cuantizacion dinamica de 4 bits de Unsloth.

Su relevancia es acotada: se trata de un artefacto de borrador (draft) orientado a hardware AMD Strix Halo (gfx1151) que, en el momento de la publicacion, no puede servirse con versiones estables de `hrx-loom` (0.3.0) ni con Lemonade, y cuyas mediciones de rendimiento y correctitud aun no se han vuelto a medir. El repositorio ocupa 0,0 GB y no registra descargas ni likes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (según el modelo base Qwen3.6-35B-A3B-MTP) |
| Parametros totales | 35B (según nomenclatura del modelo base) |
| Parametros activos | ~3B (según nomenclatura A3B del modelo base) |
| Longitud de contexto | 40.960 tokens por peticion (limite del preset Loom) |
| Tipos de cuantizacion | UD-Q4_K_XL (GGUF, cuantizacion dinamica de 4 bits de Unsloth) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF de origen; empaquetado como programas `.loom` + `weights.loom` |
| Salida maxima | 4.096 tokens (preset `max_tokens`) |
| Concurrencia | 1 peticion concurrente |
| API | Compatible con OpenAI `/v1/chat/completions` |
| Hardware objetivo | AMD Strix Halo (gfx1151) via `hrx-loom` |
| Version de tarjeta | `loom-card/3`, generador `7742274` |

## Arquitectura y entrenamiento

El repositorio no entrena ni modifica el modelo: genera programas `.loom` a partir del checkpoint `unsloth/Qwen3.6-35B-A3B-MTP-GGUF` (commit `5bc3e23`), archivo `Qwen3.6-35B-A3B-UD-Q4_K_XL.gguf`, mediante la herramienta `loom-port` (commit `c78994a957`) compilada contra `ROCm/hrx-system` (commit `4804a0259e`). La generacion se realizo sin LLM en el bucle ("the generator alone, no LLM in the loop").

La arquitectura del modelo subyacente es la de Qwen3.6-35B-A3B-MTP: un transformer disperso con mezcla de expertos, ~35B parametros totales y ~3B activos, con prediccion multi-token (MTP) en el checkpoint original. El paquete Loom no expone decodificacion especulativa (marcada como "not applicable" en la tabla de caracteristicas), ni razonamiento con esfuerzo configurable, ni entrada de audio. La entrada de imagen no esta soportada por Loom aunque el modelo original si la tenga. No se dispone de datos sobre el dataset de entrenamiento, numero de tokens, composicion ni si hubo RLHF o DPO en la informacion proporcionada.

## Capacidades

- Generacion de texto conversacional mediante API compatible con OpenAI (`/v1/chat/completions`).
- Contexto de hasta 40.960 tokens por peticion.
- Salida maxima de 4.096 tokens por respuesta (limite del preset).
- Concurrencia limitada a 1 peticion simultanea.
- Tool calling: estado "not determined" (no determinado).
- Razonamiento / thinking mode: estado "not determined"; el paquete no soporta esfuerzo de razonamiento configurable.
- Decodificacion especulativa: no aplicable en este paquete.
- Entrada de imagen: no soportada por Loom (aunque el modelo original la soporta).
- Entrada/salida de audio: no aplicable.
- Muestreo (temperature, top_k, seed, penalizaciones): estado "not determined".
- Multilingue: no disponible (idiomas no declarados en la tarjeta).

## Casos de uso

- Evaluacion de inferencia en AMD Strix Halo: el paquete permite probar el modelo cuantizado UD-Q4_K_XL sobre la APU Ryzen AI Max+ 395 (gfx1151) con el runtime `hrx-loom`, util para validar el ecosistema Loom frente a llama.cpp en el mismo hardware.
- Prototipado de chat local con API OpenAI: el endpoint `/v1/chat/completions` permite conectar clientes existentes (SDKs de OpenAI, frameworks de agentes) sin cambios de codigo, aunque limitado a 1 peticion concurrente y 40.960 tokens de contexto.
- Procesamiento de documentos largos de hasta ~40k tokens: resumen, extraccion de informacion o preguntas sobre contratos, informes o codigo fuente que quepan en la ventana de contexto, con la advertencia de que las puertas de correctitud aun no se han vuelto a medir.
- Desarrollo de kernels y validacion de runtime: el repositorio incluye `program/*.loom` y `weights.loom`, lo que permite inspeccionar los kernels generados por `loom-port` y ejecutar las puertas de correctitud (`kernel_tests`, `golden`, `compare`, `kl`) para comparar contra llama.cpp.
- Integracion en Lemonade: la tarjeta documenta `lemonade pull loom-draft/unsloth-Qwen3.6-35B-A3B-MTP-loom`, si bien en el momento de la publicacion Lemonade no puede servir este paquete porque requiere una revision de `hrx-loom` posterior a 0.3.0.
- Banco de pruebas de cuantizacion: al ser un GGUF UD-Q4_K_XL sin modificar, sirve para medir el impacto de la cuantizacion dinamica de 4 bits en calidad (puerta `kl`, `golden`) y en rendimiento frente a otras cuantizaciones del mismo modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La seccion de rendimiento frente a llama.cpp en Strix Halo (gfx1151) indica explicitamente que los resultados de este paquete aun no se han vuelto a medir, y todas las puertas de correctitud (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `agent_think_off`, `sampling`, `logits`, `decision`) figuran como "not yet re-measured".

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Como referencia del modelo base, un GGUF de 35B en Q4 ronda los 18-20 GB de pesos, pero no se ha confirmado en este repositorio.
- Hardware objetivo declarado: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151), con memoria unificada.
- GPU recomendadas: no disponible; el paquete esta orientado exclusivamente al backend AMD `hrx-loom` (`--device=amdgpu://`).
- GPU de consumo: no disponible; no se documenta compatibilidad con NVIDIA ni con ROCm sobre GPU discretas.
- Opciones de despliegue: `loom-serve` (instalado con `pipx install "hrx-loom[hf]==0.3.0"`, aunque el paquete requiere compilar `loom-serve` desde el commit `c78994a957` de `loom-port` con `bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`), Lemonade (documentado pero no funcional con la version estable actual) y `loom-fetch` para descargar el paquete.
- Ajustes de ejecucion documentados: `completion_spin_ns=4294967295` (espera activa de finalizaciones de GPU) y `--pool_backing=fixed` (reserva fija del pool de memoria).
- Latencia y throughput: no disponibles; las mediciones en Strix Halo aun no se han vuelto a medir.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / runtime | Licencia | Estado |
|---|---|---|---|---|---|
| `loom-draft/unsloth-Qwen3.6-35B-A3B-MTP-loom` | 35B totales / ~3B activos | 40.960 tokens (preset Loom) | `.loom` + `hrx-loom` (AMD) | MIT | Borrador; gates sin medir |
| `unsloth/Qwen3.6-35B-A3B-MTP-GGUF` | 35B totales / ~3B activos | Según el modelo base (no disponible) | GGUF; llama.cpp y derivados | MIT (según la tarjeta de este paquete) | Publicado y estable |
| Otras cuantizaciones del mismo Qwen3.6-35B-A3B-MTP | 35B totales / ~3B activos | Según el modelo base | GGUF con distintas cuantizaciones | MIT | No disponible en la informacion |

La unica diferencia real entre este paquete y el GGUF de Unsloth es el runtime: Loom genera kernels especificos para Strix Halo y expone una API OpenAI, mientras que el GGUF de origen se ejecuta con llama.cpp. No se dispone de datos comparativos de rendimiento ni de calidad entre ambos en este hardware.

## Limitaciones y advertencias

- Artefacto de borrador: los programas se generaron con `loom-port` `c78994a957` y requieren una revision de `hrx-loom` posterior a la 0.3.0 publicada; Lemonade no puede servirlos en el estado actual.
- Todas las puertas de correctitud y las mediciones de rendimiento figuran como "not yet re-measured"; no hay evidencia registrada de que la salida coincida con llama.cpp.
- Concurrencia limitada a 1 peticion simultanea, lo que descarta escenarios de servidor con carga paralela.
- Entrada de imagen no soportada por Loom aunque el modelo base la tenga.
- Tool calling, razonamiento (thinking) y muestreo tienen estado "not determined": no se recomienda su uso en produccion sin validacion previa.
- Licencia MIT declarada en la tarjeta; el uso comercial esta permitido por la licencia, pero la ausencia de gates de correctitud y de soporte de version estable hace desaconsejable el despliegue productivo.
- Riesgo de alucinacion y sesgos: no se documentan en la informacion disponible; son los inherentes al modelo base Qwen3.6-35B-A3B-MTP, no evaluados aqui.
- Idiomas soportados: no disponibles; no se puede confirmar cobertura multilingue.
- Repositorio sin descargas ni likes y con tamano de 0,0 GB registrado: el paquete puede estar incompleto o ser un esqueleto de publicacion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/loom-draft/unsloth-Qwen3.6-35B-A3B-MTP-loom
- Modelo base GGUF: https://huggingface.co/unsloth/Qwen3.6-35B-A3B-MTP-GGUF
- Runtime ROCm `hrx-system`: https://github.com/ROCm/hrx-system
- Generador `loom-port`: https://github.com/loom-fun/loom-port
- Commit de `loom-port` usado: https://github.com/loom-fun/loom-port/tree/c78994a9570a94d0da032681a66503a79bf138f7
- Sitio del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Documentacion de Lemonade: https://lemonade-server.ai/docs/guide/install/

Nota: los resultados de busqueda web devueltos corresponden a Loom (la aplicacion de grabacion de pantalla y la marca de ropa) y no guardan relacion con el runtime Loom de ROCm; no se han incluido como fuentes.
