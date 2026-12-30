# HadrianLabs/Qwen4-35B-A3B-Aether

## Resumen

Qwen4-35B-A3B-Aether es una cuantización de 4 bits del modelo Qwen/Qwen4-35B-A3B, publicada por HadrianLabs el 17 de diciembre de 2026. Se distribuye como un único archivo de 35,23 GB (32,81 GiB) que empaqueta el modelo, su drafter para decodificación especulativa y su codificador de imagen, pensado para ejecutarse en una GPU Blackwell de 32 GB o en dos GPU de 16 GB. La arquitectura subyacente es un MoE de Qwen con 35 000 millones de parámetros totales y 3 000 millones activos por token.

El modelo es relevante porque permite ejecutar localmente un MoE de 35B con capacidades de razonamiento, generación de código y visión en hardware de consumo de gama alta, usando formatos de cuantización de baja precisión propios de Blackwell (NVFP4 y MXFP8). Solo funciona con el motor Aether de HadrianLabs, un fork de Basalt, y no es compatible con llama.cpp, Ollama ni LM Studio; para esos entornos el autor publica archivos GGUF alternativos.

La model card reporta buenos resultados en HumanEval (92,07%), MATH-500 (90,4%) y GPQA Diamond (68,69%), todos con el modo de pensamiento desactivado y sin verificación independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (transformer con mezcla de expertos) |
| Parametros totales | 35B |
| Parametros activos | 3B |
| Longitud de contexto | 65 536 tokens (configurado con `--max-context 65536`) |
| Tipos de cuantizacion | 4 bits (NVFP4, MXFP8); KV cache en int8 |
| Idiomas soportados | en, zh, fr, de, ja |
| Licencia | Apache 2.0 |
| Formato de pesos | `.aether` (formato propietario de Aether, 35,23 GB) |

## Arquitectura y entrenamiento

El modelo base es Qwen/Qwen4-35B-A3B, un MoE con 35B parámetros totales y 3B activos. Aether redistribuye los pesos en formatos de baja precisión (NVFP4 y MXFP8) orientados a las tensor cores de las GPU Blackwell, y añade al archivo un drafter (`dflash2`) para decodificación especulativa y un codificador de imagen para tareas image-text-to-text. No se dispone de detalles sobre el dataset de entrenamiento, el número de tokens, la composición de los datos ni si hubo fases de RLHF o DPO; la model card no los documenta.

La cuantización conserva un grado de fidelidad alto respecto al modelo original: según el autor, en 8 pasajes cortos (1571 tokens) la coincidencia del siguiente token con el Qwen4-35B-A3B sin cuantizar es del 93,6%. El autor indica también que no ha ejecutado los benchmarks de la model card sobre el modelo original, por lo que no hay comparación directa de rendimiento.

## Capacidades

- Generación de texto en inglés, chino, francés, alemán y japonés.
- Razonamiento científico y matemático (GPQA Diamond, MATH-500 evaluados con el modo de pensamiento desactivado).
- Generación y ejecución de código (HumanEval, HumanEval+, MBPP+).
- Seguimiento de instrucciones y salida estructurada, incluido JSON y llamadas a herramientas (92,5% en la prueba de 40 casos).
- Capacidad de visión con `--vision dynamic`; el autor advierte que solo se han probado imágenes de prueba sencillas.
- Recuperación de información en contextos largos: 45 de 45 passkeys encontradas en hasta 134 220 tokens.
- Decodificación especulativa integrada mediante el drafter `dflash2`.
- No se documenta soporte de agentes multi-paso ni otros modos especiales en la información disponible.

## Casos de uso

- Asistente de programación local: el modelo obtiene 92,07% en HumanEval y 76,19% en MBPP+, y soporta salida JSON y tool calls, por lo que puede integrarse en editores o IDE para autocompletado, generación de tests y refactorizaciones sin enviar código a la nube.
- Atención al cliente multilingüe: cubre inglés, chino, francés, alemán y japonés con una ventana de 65 536 tokens, suficiente para mantener conversaciones multi-turno con historial largo.
- Recuperación en documentos extensos: la prueba de passkeys en hasta 134 220 tokens indica que el modelo puede localizar datos concretos en contratos, manuales o expedientes de cientos de páginas.
- Análisis de documentación técnica con imágenes: con `--vision dynamic` puede leer capturas de pantalla, gráficos sencillos o diagramas junto a texto; útil en soporte técnico y revisión de documentación.
- Tutoría de matemáticas: con 90,4% en MATH-500 (modo de pensamiento desactivado) es adecuado para resolver y explicar problemas de nivel universitario.
- Clasificación y extracción estructurada: el 92,5% en JSON y tool calls lo hace viable para pipelines de extracción de datos y enrutamiento de peticiones mediante function calling.
- Despliegue en estación de trabajo aislada: al ejecutarse en una o dos GPU de consumo se adapta a entornos con requisitos de privacidad o sin conectividad.

## Benchmarks y rendimiento

Resultados declarados por el autor con `hadrian-labs/evals`, temperature=0, seed=42, modo de pensamiento desactivado y Aether v1.0.0 sobre RTX 5060 Ti de 16 GB. Una sola ejecución por prueba; no verificados de forma independiente.

| Prueba | Resultado | Muestra |
|---|---|---|
| WikiText-2 Raw (perplexity, ctx=512) | 7,4833 | test |
| GPQA Diamond | 68,69% | n=198 |
| MATH-500 (equivalencia SymPy) | 90,40% | n=500 |
| IFEval estricto | 78,19% | n=541 |
| IFEval laxo | 82,62% | n=541 |
| HumanEval (pass@1 estricto) | 92,07% | n=164 |
| HumanEval+ (pass@1 EvalPlus) | 85,98% | n=164 |
| MBPP+ (pass@1 EvalPlus) | 76,19% | n=378 |
| JSON y tool calls | 92,5% | n=40 |
| Passkeys en hasta 134 220 tokens | 45 de 45 | - |

Nota del autor: la puntuación de matemáticas se corrigió en diciembre de 2026 (antes 84,2%) por un error en el marcador de respuestas; el resto de pruebas no cambió.

No se proporcionan resultados comparativos frente a modelos similares en la información disponible.

## Requisitos de hardware

- VRAM: archivo de 35,23 GB (32,81 GiB). La model card indica una GPU Blackwell de 32 GB o dos de 16 GB; no se detalla la VRAM adicional para el KV cache.
- GPU compatibles: RTX 50-series o RTX PRO Blackwell (compatibilidad con NVFP4/MXFP8). El autor probó con RTX 5060 Ti de 16 GB; no probó con GPU de 32 GB.
- Memoria del sistema: PC con 32 GB de RAM, con unos 24 GB libres.
- Configuración con una sola GPU de 16 GB: el autor remite a su archivo Single-GPU, aunque este también funciona con parte del modelo en memoria del sistema.
- Despliegue: exclusivamente Aether (fork de Basalt), versión v1.0.2 o superior; la instalación rápida requiere v1.2.0. No compatible con llama.cpp, Ollama ni LM Studio; para esos motores existe el archivo GGUF `Qwen4-35B-A3B-Hadrian-Compact-IQ4-GGUF`.
- Comandos de referencia: `aether serve Qwen4-35B-A3B.aether --gpu 0,1 --gpu-mode peer --drafter dflash2 --kv int8 --max-context 65536` (dos GPU) y `aether serve Qwen4-35B-A3B.aether --gpu 0 --drafter dflash2 --kv int8 --max-context 65536` (una GPU).
- Latencia y throughput: no disponibles; la model card menciona una tabla de velocidad pero no incluye sus cifras en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / motor | Rendimiento |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Aether | 35B totales, 3B activos (cuantizado 4 bits) | 65 536 | Apache 2.0 | `.aether`, motor Aether | GPQA 68,69; MATH-500 90,40; HumanEval 92,07 |
| Qwen/Qwen4-35B-A3B (base) | 35B totales, 3B activos | no disponible | no disponible | pesos originales | Autor: no ejecutó los benchmarks sobre el original; coincidencia del 93,6% en siguiente token |
| Qwen4-35B-A3B-Hadrian-Compact-IQ4-GGUF | 35B totales, 3B activos (IQ4) | no disponible | no disponible | GGUF, llama.cpp / Ollama / LM Studio | no disponible |
| Qwen4-35B-A3B-Single-GPU-Aether | 35B totales, 3B activos (cuantizado) | no disponible | no disponible | `.aether`, motor Aether | no disponible |

No se dispone de datos de otros modelos de la misma categoría en la información facilitada.

## Limitaciones y advertencias

- Dependencia de hardware: requiere GPU Blackwell; no funciona en generaciones anteriores.
- Dependencia de software: solo se abre en Aether v1.0.2 o superior; incompatible con llama.cpp, Ollama, LM Studio, vLLM o TGI.
- Visión poco probada: el autor solo ha verificado imágenes de prueba sencillas; no se garantiza fiabilidad en documentos complejos.
- Resultados de una sola ejecución y no verificados de forma independiente; el autor no ha ejecutado los mismos tests sobre el modelo original.
- Riesgo de alucinación: no evaluado en la model card; los benchmarks incluidos no miden fidelidad factual ni tasa de invención.
- Sesgos: no documentados por el autor.
- Idiomas: la ficha declara cinco idiomas (en, zh, fr, de, ja); no hay evaluación de calidad por idioma.
- Licencia Apache 2.0: permite uso comercial, pero el motor Aether y el código de `hadrian-labs/evals` tienen licencias propias que deben revisarse por separado.
- Consumo de memoria del sistema: oscila entre 24 GB libres como mínimo para la ejecución estándar; la opción single-GPU mueve parte del modelo a RAM, con degradación de velocidad presumible.
- Scores con modo de pensamiento desactivado; no hay datos sobre el rendimiento con «thinking» activado.

## Enlaces

- Hugging Face: https://huggingface.co/HadrianLabs/Qwen4-35B-A3B-Aether
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante single-GPU: https://huggingface.co/HadrianLabs/Qwen4-35B-A3B-Single-GPU-Aether
- Variante GGUF: https://huggingface.co/HadrianLabs/Qwen4-35B-A3B-Hadrian-Compact-IQ4-GGUF
- Motor Aether: https://github.com/hadrian-labs/aether
- Motor Basalt (fork origen): https://github.com/jesdga95/basalt
- Suite de evaluación: https://github.com/hadrian-labs/evals
- Instalador Windows: https://raw.githubusercontent.com/hadrian-labs/aether/main/install.ps1
- Instalador Linux: https://raw.githubusercontent.com/hadrian-labs/aether/main/install.sh
