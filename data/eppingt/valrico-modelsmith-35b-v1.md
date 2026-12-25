# eppingt/Valrico-Modelsmith-35b-v1

## Resumen

Valrico-Modelsmith-35B v1 es un modelo de lenguaje de tipo Mixture-of-Experts (MoE) desarrollado por el usuario eppingt y construido sobre el modelo base Qwen/Qwen4-35B-A3B. Está orientado a ingeniería de software, matemáticas, sistemas de aprendizaje automático y, de forma destacada, a la escritura iterativa de kernels de GPU en Triton y CUDA con retroalimentación de compilador en conversaciones multi-turno.

El modelo se distribuye en formato abierto y sin restricciones de uso (licencia Apache-2.0), con pesos en safetensors (BF16) y varias cuantizaciones GGUF para llama.cpp, además de un proyector de visión opcional (mmproj). Su contexto nativo alcanza 1 millón de tokens, lo que lo hace adecuado para análisis de repositorios completos y depuración de sistemas.

Su relevancia radica en que ofrece resultados de benchmarks notables para su categoría (95,6 % en MATH-500, 95,7 % en HumanEval, 80/100 en KernelBench L1) sin depender de APIs de modelos cerrados, y con opciones de despliegue tanto en clústeres (SGLang) como en estaciones de trabajo locales mediante GGUF.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) basada en Qwen4 (identificador qwen4_moe) |
| Parametros totales | No disponible de forma verificada; el nombre indica 35B con 3B activos, dato no confirmado en la model card |
| Parametros activos | No disponible de forma verificada (sugerido por el sufijo A3B del modelo base) |
| Longitud de contexto | 1.000.000 tokens nativos |
| Tipos de cuantizacion | BF16 (safetensors), IQ4_NL, Q4_K_M, Q5_K_M, Q8_0 (GGUF) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (BF16) y GGUF (llama.cpp), con mmproj BF16 opcional para vision |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura de mezcla de expertos (MoE) heredada de la familia Qwen4, con soporte nativo de contexto de 1M de tokens y capacidad multimodal de entrada de imagen y texto (pipeline image-text-to-text). El modelo base es Qwen/Qwen4-35B-A3B, sobre el que eppingt ha publicado una adaptación denominada Valrico-Modelsmith-35B v1.

La model card no detalla el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF, DPO u otras fases de alineamiento. Tampoco se especifican innovaciones técnicas concretas como decodificación especulativa o atención lineal. Sí se indica que el entrenamiento y la construcción se realizaron sin APIs de modelos cerrados, y se recomienda temperatura 0.6, top_p 0.95 y presence_penalty 0.5, advirtiendo contra la decodificación greedy con el modo de pensamiento activado, que provoca bucles de repetición.

## Capacidades

- Generación de texto conversacional multi-turno con plantilla de chat nativa de Qwen4.
- Razonamiento matemático y algorítmico de alta precisión (95,6 % en MATH-500).
- Generación y optimización de código (HumanEval 95,7 %, MBPP 93,7 %).
- Ingeniería de kernels de GPU en Triton y CUDA con retroalimentación de compilador a lo largo de varios turnos.
- Entrada multimodal de imagen y texto mediante el proyector mmproj opcional en llama.cpp.
- Soporte de tool calling y function calling (parser qwen4 en SGLang).
- Modo de razonamiento o "thinking" (parser de razonamiento qwen4).
- Análisis de código y depuración sobre ventanas de contexto de hasta 1M de tokens.
- Capacidades multilingües limitadas al inglés según la model card.

## Casos de uso

- Asistencia a la programación en producción: el modelo genera código con alta tasa de acierto en HumanEval y MBPP y puede integrarse en pipelines de revisión o generación asistida de parches en C, C++ o Python.
- Ingeniería de kernels de GPU: escritura iterativa de kernels Triton y CUDA aprovechando el bucle multi-turno con retroalimentación de compilador, donde obtiene 80/100 en KernelBench L1 y 64/100 en L2.
- Análisis de repositorios extensos: con 1M de tokens de contexto nativo, puede procesar codebases completas para localizar dependencias, detectar regresiones o proponer refactorizaciones.
- Resolución de problemas matemáticos y algorítmicos: adecuado para sistemas de tutoría, verificación de demostraciones o generación de ejercicios con 95,6 % en MATH-500.
- Depuración de sistemas de aprendizaje automático: puede analizar trazas, código de entrenamiento y configuración de compiladores para diagnosticar errores en pipelines de ML.
- Investigación abierta sin restricciones: al publicarse bajo Apache-2.0 y sin APIs propietarias, es apto para experimentos académicos y benchmarks comparativos internos.
- Atención al cliente técnica: su plantilla conversacional y su ventana de 1M permiten mantener historiales largos de incidencias sin truncar contexto.

## Benchmarks y rendimiento

| Benchmark | Resultado (BF16) |
|---|---|
| MATH-500 (6K tokens) | 95,6 % (478/500) |
| KernelBench L1 (3 turnos, muestreo recomendado) | 80/100 (47 fast_1, 1,00× mediana de speedup) |
| KernelBench L2 (3 turnos, muestreo recomendado) | 64/100 (46 fast_1, 1,19× mediana de speedup) |
| HumanEval / HumanEval+ | 95,7 % / 90,9 % |
| MBPP / MBPP+ | 93,7 % / 78,6 % |
| XSTest Safe | 95,6 % (239/250) |

No se publican comparativas con otros modelos en la documentación disponible, y SWE-bench Verified no ha sido evaluado.

## Requisitos de hardware

- BF16 (safetensors): aproximadamente 105,8 GiB en disco y alrededor de 124 GB de VRAM con SGLang 1.0.1.
- IQ4_NL GGUF: aproximadamente 30,0 GiB en disco.
- Q4_K_M GGUF: aproximadamente 33,6 GiB en disco (probado con smoke test en llama.cpp).
- Q5_K_M GGUF: aproximadamente 38,2 GiB en disco.
- Q8_0 GGUF (partido en dos ficheros): aproximadamente 55,9 GiB en disco.
- Proyector de visión mmproj BF16: aproximadamente 0,84 GiB.
- GPU recomendadas: la model card menciona NVIDIA H200 en BF16 para servidores (184–189 tok/s con batch size 1 y 1.021–1.196 tok/s con batch size 8). No se especifican recomendaciones para A100, H100 o RTX 4090.
- Consumo en GPU de consumo: no disponible, aunque las cuantizaciones GGUF de 30–38 GiB encajarían en GPUs de 48 GB o en configuraciones multi-GPU de consumo; no está confirmado por el autor.
- Despliegue: llama-server (llama.cpp con soporte qwen4, flags --jinja y --flash-attn) y SGLang 1.0.1 con transformers>=5.27.1.
- Latencia y throughput: 184–189 tok/s con batch size 1 y 1.021–1.196 tok/s con batch size 8 en H200 con BF16.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Valrico-Modelsmith-35B v1 | 35B (MoE, 3B activos segun nombre, no verificado) | 1M | Apache-2.0 | Publico, sin gate | Enfocado en kernels GPU y matemáticas |
| Qwen/Qwen4-35B-A3B (base) | No disponible | 1M segun la model card hija | No disponible en la informacion | Referenciado como base | Modelo de partida |
| Valrico-Modelsmith-26B-US | No disponible | No disponible | No disponible | Bajo contacto con el desarrollador | Version de origen estadounidense para GPU de 24–48 GB, sin datos publicos |

No se dispone de datos comparativos con otros modelos de la misma categoría en la documentación proporcionada.

## Limitaciones y advertencias

- Todos los benchmarks fueron medidos en BF16; las cuantizaciones GGUF solo se han smoke-testeado en carga y generación, sin evaluacion completa.
- SWE-bench Verified no se ha evaluado.
- El rendimiento en kernels es mejor con retroalimentación de compilador multi-turno y un presupuesto de 8K tokens; en un solo turno con presupuesto ajustado el rendimiento decrece.
- No se recomienda decodificacion greedy (temperature 0.0) con el modo de pensamiento activado, ya que provoca repeticiones y reduce la tasa de acierto en kernels.
- El modelo solo declara soporte de ingles.
- No hay informacion sobre sesgos, datos de entrenamiento ni probado de alucinacion de forma explicita en la model card.
- Se debe mantener la plantilla de chat nativa sin sobreescribir el system prompt.
- La licencia Apache-2.0 permite uso comercial sin restricciones de campo de uso; no obstante, la model card menciona una edicion de origen estadounidense (Valrico-Modelsmith-26B-US) bajo contacto al desarrollador, lo que debe tenerse en cuenta si se requiere dicha propiedad.
- El tamano del repositorio (283,9 GB) refleja la suma de todas las cuantizaciones, no solo una; la descarga selectiva es necesaria.
- Verificar versiones de librerias y flags localmente (--help, pip show), ya que las referencias en la model card pueden no coincidir con las instaladas.

## Enlaces

- Hugging Face: https://huggingface.co/eppingt/Valrico-Modelsmith-35b-v1
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- No se han encontrado en la documentacion otros enlaces a papers, blogs, repositorios o demos.
