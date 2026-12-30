# HadrianLabs/NemoChonk-Nano-95B-A7B-Aether

## Resumen

NemoChonk-Nano-95B-A7B-Aether es una cuantizacion del modelo Mixture-of-Experts NemoChonk-Nano-95B-A7B-Preview de Mistral, publicada por HadrianLabs el 26 de diciembre de 2026. Empaqueta en un unico fichero de 47,10 GB (43,87 GiB) el modelo, su drafter de decodificacion especulativa (MTP) y un codificador de imagenes, con el objetivo de ejecutar un MoE de 95.000 millones de parametros (7.000 millones activos) en una unica GPU Blackwell consumer de 16 GB mediante descarga de pesos a memoria del sistema.

La relevancia tecnica no esta tanto en la mejora de calidad respecto al original de Mistral, sino en la viabilidad del despliegue: el autor reporta unos 130 tokens por segundo con el drafter y unos 95 sin el, en una RTX 5060 Ti de 16 GB, con un total conjunto de 1771/1979 preguntas correctas (89,5%), identico al del modelo sin cuantizar en el mismo equipo. No obstante, depende por completo de un motor propietario del ecosistema (Aether v1.1.0 o superior) y no es compatible con llama.cpp, Ollama ni LM Studio, lo que condiciona su adopcion en entornos de produccion reales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer mixture-of-experts (MoE) con decodificacion especulativa MTP y codificador de vision |
| Parametros totales | 95B segun denominacion del modelo (no se detalla recuento exacto en la informacion disponible) |
| Parametros activos | A7B indica 7B activos por token |
| Longitud de contexto | 32.768 tokens en el arranque de referencia (`--max-context 32768`) |
| Tipos de cuantizacion | Cuantizacion propietaria integrada en un unico fichero `.aether` de 47,10 GB; no se publican esquemas (INT4/INT8/FP8) ni metodos estandar |
| Idiomas soportados | No disponible (la model card no declara lista de idiomas) |
| Licencia | `mistral-5-ecosystem-open-weight-license` (identificador `license: other`, fichero `LICENSE.md`) |
| Formato de pesos | `.aether` (formato propio de Aether); un unico fichero contiene modelo, drafter y codificador de imagenes |

## Arquitectura y entrenamiento

El modelo base es un mixture-of-experts de 95B parametros totales y 7B activos por token, derivado de `mistralai/NemoChonk-Nano-95B-A7B-Preview`. Sobre ese checkpoint, HadrianLabs aplica cuantizacion y consolida en un solo fichero tres componentes: el modelo principal, un drafter MTP para decodificacion especulativa y un codificador de imagenes, lo que habilita la modalidad `image-text-to-text`. El autor no detalla el numero de tokens de entrenamiento, la composicion del dataset preentrenado ni si hubo fases de RLHF o DPO; se remite al modelo de Mistral como origen. Si se documenta la configuracion de muestreo recomendada (temperatura 1.0, `top_p` 1.0, `min_p` 0.005) y un parametro `reasoning_effort` con tres niveles (`low`, `high` y `max`, por defecto `high`) que no puede desactivarse por completo. El modelo emplea etiquetas think de forma obligatoria antes de responder. La cuantizacion se apoya en el motor Aether, que descarga la mayor parte de los pesos a memoria del sistema y los va moviendo a la VRAM, y exige procesador con AVX2, FMA y F16C (AVX-512 con VBMI2 y GFNI acelera la ejecucion; con AVX-512 desactivado, el autor midio un 11% menos de velocidad con drafter y un 6% sin el). No hay soporte para ARM.

## Capacidades

- Generacion de texto y razonamiento con modo de pensamiento obligatorio (etiquetas think) regulado por `reasoning_effort` (`low`, `high`, `max`).
- Razonamiento matematico de alta precision: 98,8% en MATH-500 (494/500) en `effort=low`.
- Razonamiento cientifico y conocimiento amplio: 82,8% en GPQA Diamond y 81,9% en MMLU-Pro.
- Seguimiento de instrucciones estricto: 92,6% en IFEval en modo `strict`.
- Tool calling y generacion de JSON: 97,5% (39/40) en la prueba interna del autor.
- Capacidad de vision en modo `dynamic`: el autor probado 33 imagenes (24 de dibujo simple aciertos 24/24 y 9 reales aciertos 8/9).
- Decodificacion especulativa integrada mediante drafter MTP incluido en el mismo fichero.
- Despliegue servido con API compatible OpenAI y Anthropic desde el propio motor Aether.
- Capacidades multilingues no declaradas en la informacion disponible.

## Casos de uso

- Resolucion de problemas matematicos y cientificos asistidos: con 98,8% en MATH-500 y 82,8% en GPQA Diamond en modo `effort=low`, el modelo es adecuado para tutoria o generacion automatizada de soluciones en cuadernos de problemas, siempre que se acepte el coste de pensamiento obligatorio.
- Agentes con tool calling y salida JSON: la tasa del 97,5% en llamadas a funcion permite integrarlo como planificador de agentes que emite acciones estructuradas, con la advertencia de que el servidor expone API compatible OpenAI y Anthropic pero solo bajo Aether.
- Evaluacion y prototipado de un MoE de 95B en un unico equipo de 16 GB: encaja en laboratorios con una RTX 5060 Ti o similar que quieran validar calidad de modelos grandes sin cluster ni GPUs de datacenter, asumiendo 64-96 GB de memoria del sistema.
- Analisis de documentos con imagenes simples (tablas, diagramas, capturas): habilitando `--vision dynamic`, sirve para extraer datos de tablas y figuras; el autor advierte de que se equivoco leyendo un numero en una tabla pequena, por lo que el uso debe ser asistido en casos criticos.
- Generacion de codigo asistida en un fichero local: con 32.768 tokens de contexto y muy buena puntuacion en seguimiento de instrucciones, util para completar e integrar codigo en un flujo personal, aunque sin soporte oficial de integracion en IDEs mas alla de la API local.
- Inferencia interactiva de baja latencia en escritorio: 130 tokens por segundo con drafter en RTX 5060 Ti 16 GB lo hace viable para chat en tiempo real en un solo usuario (`--max-running 1`).
- Investigacion sobre cuantizacion y decodificacion especulativa: el fichero permite reproducir el trade-off entre velocidad con y sin drafter (130 frente a 95 tokens por segundo) y evaluar el impacto de la cuantizacion frente al original.

## Benchmarks y rendimiento

Datos declarados por el autor (los del model-index no figuran como verificados). Ejecutados con `hadrian-labs/evals` v2.2, `temperature=0`, `seed=42`, `reasoning_effort=low` y hasta 8192 tokens por respuesta, en una RTX 5060 Ti de 16 GB. La columna comparativa es el modelo original de Mistral ejecutado en Basalt v0.11.0 en el mismo equipo, por lo que la diferencia incluye variaciones entre motores.

| Prueba | N | Este fichero | Original de Mistral | p |
|---|---:|---:|---:|---:|
| GPQA Diamond | 198 | 82,8% (164) | 85,4% (169) | 0,359 |
| MATH-500 | 500 | 98,8% (494) | 98,8% (494) | 1,000 |
| MMLU-Pro (50 por materia) | 700 | 81,9% (573) | 81,9% (573) | 1,000 |
| IFEval (strict) | 541 | 92,6% (501) | 91,7% (496) | 0,473 |
| JSON y tool calls | 40 | 97,5% (39) | 97,5% (39) | 1,000 |
| Conjunto total | 1979 | 89,5% (1771) | 89,5% (1771) | 1,000 |

Nota del autor: cada puntuacion proviene de una unica ejecucion.

## Requisitos de hardware

- GPU: RTX 50-series o RTX PRO Blackwell con al menos 16 GB de VRAM (el autor valido en RTX 5060 Ti 16 GB). No se mencionan A100, H100 ni RTX 4090.
- Memoria del sistema: alrededor de 47 GB libres (50 GB si se usa vision). El autor recomienda un equipo con 64 GB como minimo, aunque no lo ha probado (su equipo tiene 96 GB) y advierte de que puede ser mas lento.
- CPU: obligatorio AVX2, FMA y F16C; AVX-512 con VBMI2 y GFNI acelera notablemente (hasta un 11% con drafter, 6% sin el, segun medicion del autor). ARM no funciona.
- VRAM estimada: no se especifica una cifra propia; la mayor parte de los pesos reside en memoria del sistema, con 16 GB minimos en GPU.
- Rendimiento: aproximadamente 130 tokens/s con drafter y 95 tokens/s sin el en RTX 5060 Ti 16 GB; el throughput se optimiza con `--max-running 1`.
- Opciones de despliegue: exclusivamente el motor Aether (v1.1.0 o superior) en Windows o Linux, con servidor local compatible con las APIs OpenAI y Anthropic en `127.0.0.1:8090`. No funciona en llama.cpp, Ollama ni LM Studio ni TGI/vLLM.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento declarado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Aether (esta ficha) | 95B totales / 7B activos (segun denominacion) | 32.768 tokens en el arranque de referencia | 89,5% en conjunto interno (n=1979); 82,8 GPQA Diamond, 98,8 MATH-500, 81,9 MMLU-Pro, 92,6 IFEval | mistral-5-ecosystem-open-weight-license | HF, un fichero `.aether` de 47,10 GB, solo motor Aether |
| mistralai/NemoChonk-Nano-95B-A7B-Preview | 95B totales / 7B activos | No disponible | 89,5% en el mismo conjunto; GPQA 85,4, MATH-500 98,8, MMLU-Pro 81,9, IFEval 91,7 | Licencia de Mistral (no disponible detalle) | HF, ejecutado por el autor en Basalt v0.11.0 |
| Otras alternativas MoE del mismo tamano | No disponible | No disponible | No disponible | No disponible | No disponible |

No se han identificado en la informacion proporcionada modelos comparables adicionales (por ejemplo, MoE de ~100B activables en una sola GPU). El unico punto de referencia real es el checkpoint base de Mistral.

## Limitaciones y advertencias

- Restriccion de motor: solo funciona con Aether v1.1.0 o superior; no es compatible con llama.cpp, Ollama, LM Studio, vLLM ni TGI. Esto implica dependencia de un proyecto fork de Basalt mantenido por un tercero.
- Requisitos de memoria elevados: 47 GB de RAM libre (50 GB con vision), lo que excluye equipos domesticos de 32 GB. El autor no ha validado equipos de 64 GB.
- Procesador x86 obligatorio con AVX2, FMA y F16C; sin soporte ARM.
- Pensamiento obligatorio: no se puede desactivar; el modo `high` es el predeterminado y consume latencia y tokens antes de la respuesta.
- Vision con cobertura escasa: 33 imagenes probadas, con un fallo de lectura de un numero en una tabla pequena. No es adecuada para extraccion critica de cifras sin revision.
- Riesgo de alucinacion: no se reportan medidas de calibracion ni tasas de alucinacion fuera de los benchmarks; el comportamiento en dominios abiertos no esta documentado.
- Idiomas soportados no declarados: la model card no lista idiomas, por lo que no hay garantia multilingue verificado.
- Benchmark no verificado: las metricas del model-index tienen `verified: false` y proceden de ejecuciones unicas del autor, con comparativa parcial (modelo y original ejecutados en motores distintos).
- Contexto no validado mas alla de 32.768 tokens en la configuracion de referencia.
- Modelo recien publicado (26 de diciembre de 2026), con 0 descargas y 2 likes en el momento de la consulta: ecosistema y soporte comunitario sin contrastar.
- Licencia `mistral-5-ecosystem-open-weight-license` (identificador `other`): es imprescindible revisar `LICENSE.md` antes de cualquier uso comercial o redistribucion; los terminos no estan recogidos en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/HadrianLabs/NemoChonk-Nano-95B-A7B-Aether
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview (referido en la model card)
- Repositorio del motor Aether: https://github.com/hadrian-labs/aether
- Releases de Aether: https://github.com/hadrian-labs/aether/releases
- Repositorio de evaluaciones: https://github.com/hadrian-labs/evals
- Motor Basalt (origen del fork): https://github.com/jesdga95/basalt
- Script de instalacion Windows: https://raw.githubusercontent.com/hadrian-labs/aether/main/install.ps1
- Script de instalacion Linux: https://raw.githubusercontent.com/hadrian-labs/aether/main/install.sh
