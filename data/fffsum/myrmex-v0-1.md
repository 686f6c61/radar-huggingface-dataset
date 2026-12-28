# fffsum/Myrmex-v0.1

## Resumen

Myrmex v0.1 es un prototipo de investigación de un modelo de lenguaje comprimido con arquitectura de "cassettes intercambiables", derivado de Qwen/Qwen3.5-2B-Base (2.000 millones de parámetros, aproximadamente). Lo desarrolla Makoto Seno (usuario fffsum en Hugging Face) y se publica bajo licencia Apache 2.0. El modelo no es un fine-tune convencional: combina una base empaquetada en precisión mixta INT3/INT4 con una corrección general de bajo rango (rank-16 UV) y cuatro cassettes especialistas (general, novel, dialogue y code) que se aplican de forma aditiva con intensidades calibradas.

El problema que aborda es el coste de memoria de la inferencia: el núcleo comprimido ocupa 835.806.829 bytes frente a los 3.763.655.360 bytes de los pesos restaurados en BF16, lo que supone un ahorro del 78,0 %. El cambio de cassette tarda entre 11,9 y 31,3 ms, lo que permite alternar especializaciones sin recargar el modelo completo.

Es relevante ahora porque explora una vía poco habitual en el ecosistema open source: la especialización por dominios mediante residuos de bajo rango sobre una base cuantizada, con un runtime de inferencia directa sobre pesos empaquetados (kernels Triton) y con resultados medidos en una GPU de consumo (RTX 3060 de 12 GB). No obstante, el propio autor lo califica como prototipo de investigación, no como modelo de producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivado de Qwen/Qwen3.5-2B-Base, con base empaquetada en precision mixta INT3/INT4 y correccion low-rank (rank-16 UV) |
| Parametros totales | Aproximadamente 2.000 millones (modelo base Qwen3.5-2B-Base); no se detalla el recuento exacto tras la compresion |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | INT3/INT4 en precision mixta (pesos empaquetados); restauracion a BF16 en el CLI; correcciones low-rank rank-16 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Packed base propietario (`shared_base.pack`), cassettes `.myrmexuv`, `config.json` y tokenizer del modelo base; el CLI restaura BF16 en GPU |

## Arquitectura y entrenamiento

Myrmex v0.1 parte de Qwen/Qwen3.5-2B-Base, un modelo Base sin ajuste de instrucciones. Sobre esa base, el autor construye un núcleo compartido empaquetado en precisión mixta INT3/INT4 (789.882.144 bytes) al que se superpone una corrección general de bajo rango (rank-16 UV). Encima de esa corrección general se aplican de forma aditiva cuatro cassettes especialistas con residuos de bajo rango, cuyas intensidades fueron seleccionadas mediante calibración: general 0,25, novel 0,5, dialogue 0,25 y code 0,25.

El paquete incluye un CLI corregido (`myrmex_working_cli.py`, revisión R20.2) que restaura los pesos a BF16 en la GPU, y un directorio `runtime/` con código de inferencia directa sobre pesos comprimidos (revisiones R20/R21) que mantiene los pesos empaquetados en GPU mediante kernels Triton. El autor documenta un defecto de inicialización de RoPE (`inv_freq` a cero) que afectó a una versión anterior del CLI con restauración; fue trazado, auditado (las evaluaciones R9.6–R18 no se vieron afectadas) y corregido en la versión publicada. No se detallan el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto autoregresiva en modo conversacional y de continuación de texto (pipeline `text-generation`).
- Especialización por dominios mediante cassettes: general, novela, diálogo y código, con intensidad ajustable por línea de comandos (`--strength`).
- Cambio de cassette en caliente con latencias de 11,9 a 31,3 ms.
- Decodificación greedy por defecto (`--temp 0`) y muestreo configurable; modo interactivo con comandos `/cassette`, `/strength` y `/quit`.
- Inferencia directa sobre pesos empaquetados con ahorro de memoria del 78,0 % respecto a BF16.
- Soporte de CUDA graphs en el runtime directo, que eleva el throughput de 19,8 a 76,6 tok/s en una RTX 3060 de 12 GB.
- No se documentan capacidades de tool calling, function calling, agentes, visión ni audio; el modelo base es un modelo Base sin ajuste de instrucciones.

## Casos de uso

- Investigación en compresión de modelos: el paquete permite reproducir la evaluación de precisión Top-1 con correcciones de bajo rango sobre documentos no vistos, con un intervalo de confianza del 95 % documentado ([+0,116, +0,437] puntos frente al control general), lo que lo hace adecuado para experimentos de cuantización mixta.
- Experimentación con especialización por dominios en un solo modelo: un investigador puede alternar los cassettes novel, dialogue y code en una misma sesión interactiva para comparar el efecto de cada especialista sin cargar cuatro modelos distintos.
- Prototipado de asistentes conversacionales en GPU de consumo: con 12 GB de VRAM en una RTX 3060, el CLI restaura BF16 y permite generar respuestas de diálogo con el cassette `dialogue` a 0,25 de intensidad.
- Generación de texto creativo en local: el cassette `novel`, con intensidad calibrada de 0,5, está pensado para continuaciones narrativas en entornos sin acceso a la nube.
- Evaluación de runtimes de inferencia comprimida: el directorio `runtime/` con kernels Triton y CUDA graphs sirve como banco de pruebas para medir el compromiso entre ahorro de memoria y throughput (19,8 tok/s sin grafos, 76,6 tok/s con grafos, frente a 27,7 y 61,7 tok/s en BF16 restaurado).
- Docencia y formación en técnicas de cuantización: el repositorio incluye manifiesto con SHA256, checksums y código de CLI y runtime, lo que facilita su uso como material reproducible en cursos sobre eficiencia de modelos.

## Benchmarks y rendimiento

| Metrica | Myrmex v0.1 (empaquetado) | BF16 restaurado | Condiciones |
|---|---|---|---|
| Decodificacion directa (sin CUDA graphs) | 19,8 tok/s | 27,7 tok/s | RTX 3060 12 GB, R20 |
| Decodificacion directa (con CUDA graphs) | 76,6 tok/s | 61,7 tok/s | RTX 3060 12 GB, R21 |
| Cambio de cassette | 11,9–31,3 ms | No aplica | — |
| Ahorro de memoria | 78,0 % (826.489.536 B frente a 3.763.655.360 B) | — | Pesos residentes en inferencia directa |
| Precision Top-1 en documentos no vistos | +0,281 puntos frente al control general (IC 95 % [+0,116, +0,437]) | — | Evaluacion teacher-forcing |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. El autor indica que, en una evaluacion automatica de 768 generaciones, las diferencias entre cassette emparejado y control no fueron estadisticamente significativas.

## Requisitos de hardware

- VRAM estimada: el CLI restaura BF16 y fue medido en una RTX 3060 de 12 GB; la inferencia directa mantiene 826.489.536 bytes de pesos empaquetados residentes en GPU, lo que reduce notablemente el requisito de memoria frente a BF16.
- GPU recomendadas: cualquier GPU NVIDIA con CUDA y al menos 12 GB de VRAM para el CLI con restauracion BF16; el autor confirma que una sola GPU es suficiente. Se uso `cuda:0` por defecto, seleccionable con `CUDA_VISIBLE_DEVICES`.
- Cabe en GPU de consumo: si, en una RTX 3060 de 12 GB, que es el hardware de referencia de las mediciones.
- Opciones de despliegue: CLI propio (`myrmex_working_cli.py`) y runtime directo con kernels Triton (`runtime/`). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Dependencias probadas: Python 3.12, torch 2.14.1+cu126, transformers 5.22.1, numpy 2.5.4, tokenizers 0.23.3, safetensors 0.8.0, pillow 13.0.0 y triton 3.8.0 (solo para el runtime directo).
- Latencia y throughput: 76,6 tok/s con CUDA graphs en inferencia empaquetada y 61,7 tok/s en BF16 restaurado, medidos en RTX 3060 de 12 GB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Myrmex v0.1 | ~2B (base Qwen3.5-2B-Base) | No disponible | Apache 2.0 | Packed INT3/INT4 + cassettes `.myrmexuv` | Prototipo de investigacion con especializacion por cassettes |
| Qwen/Qwen3.5-2B-Base | ~2B | No disponible | No disponible en la informacion proporcionada | Safetensors | Modelo base del que deriva Myrmex; sin ajuste de instrucciones |
| Alternativas de ~2B cuantizadas (p. ej. variantes GGUF de modelos de 2B) | ~2B | No disponible | Variable | GGUF | No se dispone de datos concretos en la informacion proporcionada |

No se dispone de datos suficientes en la informacion proporcionada para establecer una comparativa cuantitativa con alternativas concretas de la misma categoria.

## Limitaciones y advertencias

- Es un prototipo de investigacion, no un modelo de produccion; el modelo base es un Base sin ajuste de instrucciones, por lo que no sigue instrucciones de forma fiable.
- Las mejoras de calidad por especializacion no estan confirmadas: en una evaluacion automatica de 768 generaciones, las diferencias entre cassette emparejado y control no fueron estadisticamente significativas.
- El enrutamiento automatico y la seleccion de cassette tienen limitaciones conocidas; el autor recomienda seleccionar el cassette de forma explicita.
- La inferencia empaquetada intercambia ahorro de memoria por madurez de implementacion; las cifras de throughput dependen del hardware y de la implementacion.
- Un defecto de inicializacion de RoPE (`inv_freq` a cero) afecto a una version anterior del CLI con restauracion; fue corregido en la version publicada (R20.2), pero conviene verificar la version en uso.
- Los pesos de vision y MTP del modelo base no se incluyen en el paquete (la model card se interrumpe en ese punto).
- No se documentan sesgos conocidos, idiomas soportados ni longitud de contexto; deben considerarse no disponibles.
- La licencia Apache 2.0 permite uso comercial, pero el estado de prototipo y la ausencia de ajuste de instrucciones desaconsejan su despliegue directo en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/fffsum/Myrmex-v0.1
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B-Base
