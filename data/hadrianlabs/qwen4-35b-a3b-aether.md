# HadrianLabs/Qwen4-35B-A3B-Aether

## Resumen

Qwen4-35B-A3B-Aether es una cuantización de precisión mixta de 4 bits del modelo MoE Qwen/Qwen4-35B-A3B, desarrollada por Hadrian Labs (Nueva Zelanda) y publicada en formato propietario `.aether` para su runtime Hadrian Aether. El modelo conserva la torre de visión en BF16 embebida y cuantiza los pesos de texto y de los 10.240 expertos con una mezcla NVFP4 + MXFP8 de aproximadamente 4,2 bits por peso (32,81 GiB en total, 17,93 GiB de expertos enrutados).

Su relevancia radica en que permite ejecutar un modelo MoE multimodal de 35.000 millones de parámetros totales con residencia completa en VRAM sobre una única GPU Blackwell de 32 GB (RTX 5090 o RTX PRO) o sobre dos GPUs de 16 GB en modo peer, manteniendo una divergencia KL frente a BF16 inferior a la del NVFP4 estándar (0,0429 nats en dominios fuera de distribución). Está orientado a sm_120/sm_121 y a decodificación especulativa `dflash2`, con velocidades declaradas de hasta 189,9 tok/s en conversación y 7.808 tok/s de prefill en frío a 64K.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (image-text-to-text) con torre de visión BF16 embebida; modelo base Qwen4-35B-A3B |
| Parámetros totales | No disponible en la información proporcionada (denominación 35B-A3B: 35.000 M totales según el nombre del modelo) |
| Parámetros activos | No disponible en la información proporcionada (denominación A3B: 3.000 M activos según el nombre del modelo) |
| Longitud de contexto | Al menos 134.220 tokens verificados en NIAH multi-needle; ventana nominal no disponible |
| Tipos de cuantización | Precisión mixta NVFP4 + MXFP8 (~4,2 bpw); torre de visión en BF16; edición alternativa Single-GPU con STQ-PAIR1 v8 Trellis (3,102 bpw) |
| Idiomas soportados | Inglés, chino, francés, alemán y japonés |
| Licencia | Apache 2.0 |
| Formato de pesos | `.aether` (runtime Hadrian Aether, librería `aether-lib`); el modelo base Qwen4-35B-A3B está disponible como referencia |

## Arquitectura y entrenamiento

Se trata de una cuantización, no de un entrenamiento desde cero: el modelo parte de Qwen/Qwen4-35B-A3B y aplica un esquema de precisión mixta con capas en NVFP4 y MXFP8, orientado a las arquitecturas Blackwell `sm_120`/`sm_121`. Los 10.240 expertos comparten pesos cuantizados idénticos y el modelo mantiene una torre de visión en BF16 embebida que puede activarse dinámicamente (`--vision dynamic`), de modo que no ocupa VRAM de forma permanente hasta que se invoca.

El runtime Hadrian Aether soporta decodificación especulativa (`dflash2`) y permite cargar el conjunto completo en una GPU de 32 GB o repartirlo entre dos GPUs de 16 GB en modo peer. Hadrian Labs reporta una divergencia KL fuera de distribución frente a BF16 de 0,04290 nats (frente a 0,04608 del NVFP4 estándar, una mejora del 6,9 %) y un 93,57 % de acuerdo top-1 en tokens. No se dispone de datos sobre el proceso de entrenamiento del modelo base (número de tokens, composición del dataset o métodos de alineación).

## Capacidades

- Generación de texto y razonamiento científico y matemático (GPQA Diamond, MATH-500).
- Generación de código con ejecución estricta (HumanEval, HumanEval+, MBPP+).
- Seguimiento de instrucciones (IFEval).
- Tool calling y JSON estructurado (92,50 % declarado en JSON y tool calling).
- Recuperación de aguja en pajar de múltiples agujas hasta 134.220 tokens (100 %, 45/45).
- Capacidades multimodales de imagen y texto (pipeline `image-text-to-text` y torre de visión BF16).
- Razonamiento de varios pasos con modo de pensamiento controlable (benchmarks medidos con `thinking=off`).
- Multilingüe en inglés, chino, francés, alemán y japonés.

## Casos de uso

- **Atención al cliente automatizada:** con más de 134.000 tokens de contexto verificados, el modelo puede mantener conversaciones multi-turno de largo recorrido con historial e información de producto extensa sin perder referencias intermedias.
- **Asistente de código en producción:** con 92,07 % en HumanEval y 85,98 % en HumanEval+, puede integrarse en pipelines de CI/CD para generación de parches, revisión de código y autocompletado asistido con latencias de 201,2 tok/s en código.
- **Generación de JSON y llamadas a herramientas en agentes:** el 92,50 % declarado en tool calling y 264,4 tok/s en JSON estructurado permiten construir agentes orquestadores que emiten salidas estrictamente formateadas.
- **Análisis de documentos extensos:** la recuperación multi-aguja al 100 % hasta 134K tokens es adecuada para revisión de contratos, expedientes o documentación técnica de varias decenas de miles de palabras.
- **Tutoría de matemáticas y ciencias:** con 90,40 % en MATH-500 y 68,69 % en GPQA Diamond, puede servir de ayuda en resolución razonada de problemas y preguntas de nivel avanzado.
- **Procesamiento de documentos en pantalla o visor de capturas:** la torre de visión embebida permite describir imágenes, extraer datos de gráficos y transcribir contenido visual dentro del mismo modelo.
- **Despliegue local en una estación de trabajo con RTX 5090:** el tamaño de 32,81 GiB encaja en una única tarjeta de 32 GB con residencia completa, sin depender de servicios en la nube.

## Benchmarks y rendimiento

| Benchmark | Métrica | Valor | Notas |
|---|---|---|---|
| WikiText-2 Raw (test, ctx=512) | Perplejidad | 7,4833 | `thinking=off` |
| GPQA Diamond | Accuracy pass@1 | 68,69 % | `thinking=off`, +1,52 pp frente a NVFP4 estándar (dato del autor) |
| HumanEval | pass@1 estricto | 92,07 % | `thinking=off`, +1,22 pp frente a NVFP4 estándar (dato del autor) |
| HumanEval+ | pass@1 EvalPlus estricto | 85,98 % | Mediana de 363,8 tok/s |
| MBPP+ | pass@1 EvalPlus estricto | 76,19 % | Mediana de 277,6 tok/s |
| MATH-500 | Accuracy equivalencia SymPy | 90,40 % | `thinking=off`, +1,80 pp frente a NVFP4 estándar (dato del autor) |
| IFEval | Prompt-level strict / loose | 78,19 % / 82,62 % | `thinking=off` |
| JSON y tool calling | Precisión | 92,50 % | Dato del autor |
| NIAH multi-aguja | Recuerdo | 100 % (45/45) | Hasta 134.220 tokens; 7.355 tok/s de prefill en frío y 216,1 tok/s de decodificación a 128K |

El autor indica que la mejora frente a NVFP4 estándar es pequeña en cada benchmark y que ninguna es estadísticamente significativa por sí sola. Los resultados se obtuvieron en 1.138 solicitudes de evaluación consecutivas sin errores de servidor. No se han publicado comparaciones con el modelo base BF16 ni con otros modelos de referencia en la información disponible.

## Requisitos de hardware

- **VRAM para inferencia:** 32,81 GiB completos (31,97 GiB de pesos de texto/MoE + 0,84 GiB de torre de visión BF16), lo que exige una GPU de 32 GB o una partición peer de dos GPU de 16 GB para residencia al 100 %. Con la torre de visión activada dinámicamente, su peso no permanece en VRAM fuera de la invocación.
- **GPU recomendadas:** RTX 5090 (32 GB), RTX PRO (32 GB) y arquitecturas Blackwell sm_120/sm_121; en modo peer, dos tarjetas de 16 GB (familia RTX 5060 Ti / 5070 Ti / 5080).
- **Alternativa para 16 GB:** la edición `Qwen4-35B-A3B-Single-GPU-Aether` (27,38 GiB, 3,102 bpw) está pensada para tarjetas individuales de 16 GB con residencia completa.
- **Despliegue:** el formato `.aether` requiere el runtime Hadrian Aether; no se mencionan soportes para vLLM, llama.cpp, Ollama o TGI.
- **Latencia y throughput declarados:** 189,9 tok/s en conversación, 201,2 tok/s en código y 264,4 tok/s en JSON estructurado con especulación `dflash2`; 7.808 tok/s de prefill en frío a 64K; 216,1 tok/s de decodificación a 128K.
- **Compatibilidad:** el modelo está específicamente optimizado para Blackwell; el comportamiento en generaciones anteriores de GPU no está documentado.

## Comparativa con modelos similares

| Modelo | Formato y precisión | Tamaño | Hardware objetivo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Aether | `.aether` (NVFP4 + MXFP8, ~4,2 bpw) | 32,81 GiB (17,93 GiB expertos enrutados) | 1x 32 GB o 2x 16 GB peer | Apache 2.0 | Hugging Face (HadrianLabs) |
| Qwen4-35B-A3B-Single-GPU-Aether | `.aether` (STQ-PAIR1 v8 Trellis, 3,102 bpw) | 27,38 GiB (11,78 GiB expertos enrutados) | 1x 16 GB Blackwell | Apache 2.0 | Hugging Face (HadrianLabs) |
| Qwen/Qwen4-35B-A3B (base) | Pesos sin cuantizar (formato de pesos no disponible) | No disponible en la información | No disponible | No disponible en la información | Hugging Face (Qwen) |

No se dispone de datos sobre modelos competidores de otros autores ni de comparaciones de rendimiento con el modelo base BF16 en la información proporcionada.

## Limitaciones y advertencias

- **Compatibilidad de hardware restringida:** el formato `.aether` y los kernels NVFP4/MXFP8 están optimizados para Blackwell (sm_120/sm_121); su uso en GPU anteriores o en CPU no está documentado.
- **Dependencia de runtime propietario:** requiere el runtime Hadrian Aether; no hay rutas de despliegue en vLLM, llama.cpp, Ollama o TGI indicadas, lo que limita la portabilidad.
- **Rendimiento de benchmarks no verificado:** las métricas tienen `verified: false` y las mejoras frente a NVFP4 estándar se describen como no significativas estadísticamente.
- **Riesgo de alucinación:** no se ofrecen tasas de alucinación ni evaluaciones de robustez; al ser un modelo cuantizado a ~4 bits, la deriva frente a BF16 (0,0429 nats de KL) puede manifestarse en tareas fuera de distribución.
- **Sesgos:** no se documentan análisis de sesgo en la información disponible.
- **Cobertura lingüística:** solo se declaran inglés, chino, francés, alemán y japonés; el español no figura entre los idiomas soportados.
- **Licencia:** el modelo declara Apache 2.0, sin restricciones adicionales indicadas, pero su runtime de ejecución condiciona el uso en producción.
- **Madurez del proyecto:** Hadrian Labs es un laboratorio pequeño, el modelo tiene 2 likes y 0 descargas en el repositorio, y la versión se actualizó el 26 de diciembre de 2026, por lo que la estabilidad a largo plazo y el soporte no están garantizados.
- **Repositorio de 69,6 GB:** el tamaño total del repositorio duplica aproximadamente el peso del modelo, lo que debe tenerse en cuenta para el almacenamiento y la descarga.

## Enlaces

- Hugging Face: https://huggingface.co/HadrianLabs/Qwen4-35B-A3B-Aether
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Edición Single-GPU: https://huggingface.co/HadrianLabs/Qwen4-35B-A3B-Single-GPU-Aether
- Repositorio del runtime: https://github.com/hadrian-labs/aether
- Organización en GitHub: https://github.com/hadrian-labs
