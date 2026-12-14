# drillable/Kimi-K2.7-Code-REAP-160E-3D-MLX

## Resumen

Kimi-K2.7-Code-REAP-160E-3D-MLX es una conversión cuantizada del modelo Kimi-K2.7-Code de Moonshot AI, adaptada para ejecutarse en Apple Silicon mediante la librería MLX. El trabajo lo firma Drillable, que aplica su técnica propietaria REAP (poda de expertos en arquitecturas MoE) y una mezcla de precisión bautizada como Drillable-3D para reducir el peso del modelo original desde 554,3 GiB hasta unos 195 GiB, lo que permite desplegarlo en un Mac Studio de 256 GB o 512 GB con `mlx-lm` estándar y sin kernels personalizados.

El modelo base es un transformer MoE de tipo DeepSeek-V3 con 384 expertos enrutables y 61 capas, orientado a tareas de código y resolución de incidencias reales de repositorio. La conversión conserva 160 de esos 384 expertos, un umbral elegido tras comprobar que por debajo de esa cifra (128 expertos) el rendimiento en SWE-bench Verified se desploma de 25/40 a 11/40 aciertos. El checkpoint cuantizado mantiene 25/40 (62,5 %) en SWE-bench Verified, estadísticamente empatado con el modelo padre de 554 GiB (28/40, p = 0,375).

La relevancia actual reside en que permite ejecutar localmente un modelo de código de escala frontera en hardware de consumo profesional (Mac Studio), con una caché KV MLA de solo 2,15 GiB a 32K de contexto. Es una opción realista para desarrolladores que necesitan depuración multiarchivo sin depender de infraestructura de GPUs de datacenter.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atención MLA (estilo DeepSeek-V3), 61 capas |
| Parámetros totales | no disponible (el recuento no está verificado y no debe inferirse del tamaño de pesos) |
| Parámetros activos | no disponible |
| Longitud de contexto | 32K verificado en la model card (caché KV MLA de 2,15 GiB a 32K); máximo nativo no disponible |
| Tipos de cuantización | Mezcla Drillable-3D: 4-bit g=32 nativo en capas L1–L8 y L53–L60; 3-bit g=64 affine MLX en capas L9–L52; 4-bit g=64 affine MLX en atención MLA, expertos compartidos, capa densa L0, embeddings y lm_head; routers y RMSNorm en BF16/FP32 |
| Idiomas soportados | no disponible (la model card no detalla idiomas; el calibrado está orientado a código) |
| Licencia | modified-mit (heredada de moonshotai/Kimi-K2.7-Code) |
| Formato de pesos | safetensors (MLX), librería `mlx` |
| Expertos | 160 de 384 (REAP-Sum, 91,93 % de masa retenida) |
| Tamaño del repo | 212,8 GB (huella de ejecución ~195 GiB) |
| Hardware objetivo | Mac Studio de 256 GB o 512 GB |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del Kimi-K2.7-Code original: un transformer MoE con atención Multi-head Latent Attention (MLA), 61 capas y 384 expertos enrutables. Sobre esa base, Drillable aplica REAP (Retained Expert Activation Pruning), una poda de expertos guiada por la activación observada en tareas de código, que reduce el número de expertos de 384 a 160. La decisión de 160 frente a 128 se justifica con ablaciones sobre 40 incidencias reales de SWE-bench Verified: 160 expertos retienen el 91,93 % de la masa y mantienen 25/40 aciertos, mientras que 128 expertos (88,89 % de masa) caen a 11/40 (p = 0,0005).

La cuantización Drillable-3D es una mezcla de precisión por capas: las capas de entrada (L1–L8) y de salida (L53–L60) conservan 4-bit g=32 copiado bit a bit de los pesos INT4 del padre (con biases = -8 * scales), las 44 capas intermedias usan 3-bit g=64 affine de MLX (SwitchGLU), y atención, expertos compartidos, embeddings y lm_head usan 4-bit g=64. Los routers y las RMSNorm se mantienen en BF16/FP32 para preservar el enrutamiento. No hay datos en la información proporcionada sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo base; el trabajo de Drillable es de poda y cuantización, no de reentrenamiento.

## Capacidades

- Generación de texto y razonamiento con trazas de pensamiento (etiquetas think), heredadas del modelo base Kimi-K2.7-Code.
- Generación y depuración de código en repositorios reales, con capacidad de resolución multiarchivo verificada en SWE-bench Verified (25/40).
- Razonamiento multi-paso orientado a tareas de ingeniería de software (localización de fallos, parches, tests).
- Soporte de conversación multi-turno con contexto de hasta 32K tokens verificado.
- Capacidad multilingüe: no disponible en detalle; el calibrado está sesgado a código.
- Tool calling / function calling: no documentado explícitamente en la model card de esta conversión.
- Capacidades de visión o audio: no disponibles en esta conversión (el modelo base es de texto/código).
- Ejecución en Apple Silicon con `mlx-lm` estándar, sin kernels personalizados.

## Casos de uso

- Depuración local de repositorios en un Mac Studio: el modelo puede recibir varios archivos de un proyecto y localizar la causa de un fallo, gracias a los 32K de contexto y a su entrenamiento específico en SWE-bench. Es adecuado porque evita enviar código propietario a servicios en la nube.
- Generación de parches en pipelines de integración continua: integrado vía `mlx-lm` en un runner macOS, el modelo puede proponer parches para incidencias etiquetadas y un humano los revisa antes de fusionar.
- Asistente de código en el IDE para equipos con hardware Apple: al ejecutarse localmente con ~195 GiB, ofrece autocompletado y explicación de código sin latencia de red ni coste por token.
- Análisis de código heredado: con 32K de contexto, puede resumir módulos grandes, detectar patrones obsoletos y proponer refactorizaciones sobre una base de código que no se puede subir a la nube.
- Formación y experimentación con modelos MoE: investigadores pueden estudiar el efecto de la poda REAP y la cuantización mixta sobre el rendimiento en código sin necesitar 8× H200.
- Prototipado de agentes de software: el modelo puede encadenar pasos de razonamiento (leer traza, proponer hipótesis, escribir test, verificar) en un bucle local, útil para validar arquitecturas de agentes antes de escalar a producción.
- Evaluación comparativa de cuantizaciones: sirve como referencia para medir la pérdida de calidad entre el padre de 554 GiB, el INT4 de 244 GiB y esta versión MLX de 195 GiB sobre el mismo conjunto de incidencias.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre SWE-bench Verified (40 incidencias reales de Django y SymPy):

| Modelo | Disco / memoria | Hardware | SWE-bench Verified (40) |
|---|---:|---|---:|
| moonshotai/Kimi-K2.7-Code (384E × 61L, padre) | 554,30 GiB | 8× H200 (oficial) | 28/40 (70,0 %) |
| drillable/Kimi-K2.7-Code-REAP-160E-INT4 (origen de esta conversión) | 244,02 GiB | 2× H200 (vLLM estándar) | 25/40 (62,5 %, p = 0,375 vs padre) |
| Este repo (160E × 61L, 3/4-bit MLX) | ~195 GiB | Mac Studio 256/512 GB (mlx-lm) | Cuantizado desde el INT4 de 25/40; verificado strict=True |
| DeepSeek-V3.2 (671B) | ~671 GiB | 8× H200 | 24/40 (60,0 %) |
| Qwen/Qwen3.8-27B-FP8 (denso) | 28,75 GiB | 1× H100 | 21/40 (52,5 %) |
| Kimi-K2.7-Code REAP-128E × 61L (ablación descartada) | 199,69 GiB | 2× H200 | 11/40 (27,5 %, p = 0,0005) |

Throughput declarado: 50,9 tok/s para el INT4 en 2× H200 y 51,1 tok/s para la ablación de 128E. Para esta conversión MLX no se publica throughput medido; el dato de latencia en Apple Silicon no está disponible.

## Requisitos de hardware

- Huella de ejecución: ~195 GiB, lo que exige un Mac Studio de 256 GB o 512 GB de memoria unificada.
- Caché KV MLA: 2,15 GiB a 32K de contexto, muy contenida frente a arquitecturas con atención estándar.
- GPU recomendadas: Apple Silicon de gama alta (M-series Ultra con 256 GB o 512 GB). No está pensado para GPUs NVIDIA; para esas existe la build INT4 (2× H200 o 4× H100 con vLLM).
- ¿Cabe en GPU de consumo? No en el sentido habitual: requiere memoria unificada de 256 GB o más. No cabe en una RTX 4090 (24 GB) ni en configuraciones de 128 GB.
- Despliegue: `mlx-lm` estándar (sin kernels personalizados). No se documentan opciones vLLM, llama.cpp, Ollama ni TGI para esta conversión MLX.
- Latencia y throughput: no disponibles para esta build en Apple Silicon; el INT4 de referencia alcanza 50,9 tok/s en 2× H200.

## Comparativa con modelos similares

| Modelo | Tamaño | Contexto | SWE-bench Verified (40) | Licencia | Disponibilidad |
|---|---:|---|---:|---|---|
| Este modelo (160E, 3/4-bit MLX) | ~195 GiB | 32K verificado | 25/40 (62,5 %) | modified-mit | Hugging Face, MLX |
| Kimi-K2.7-Code (padre, 384E) | 554,30 GiB | no disponible | 28/40 (70,0 %) | modified-mit | Hugging Face |
| Kimi-K2.7-Code-REAP-160E-INT4 | 244,02 GiB | no disponible | 25/40 (62,5 %) | modified-mit | Hugging Face, vLLM |
| DeepSeek-V3.2 (671B) | ~671 GiB | no disponible | 24/40 (60,0 %) | no disponible en la información | Hugging Face |
| Qwen3.8-27B-FP8 (denso) | 28,75 GiB | no disponible | 21/40 (52,5 %) | no disponible en la información | Hugging Face |

La comparación relevante es con el padre y con la build INT4: esta versión MLX iguala en aciertos al INT4 (25/40) con un 20 % menos de huella (195 frente a 244 GiB), a costa de requerir hardware Apple en lugar de GPUs NVIDIA.

## Limitaciones y advertencias

- Muestreo obligatorio: la model card advierte que el modo greedy (`--temp 0.0`) provoca bucles en las trazas think; hay que usar `--temp 1.0 --top-p 0.95` y `--max-tokens 8192` o más en depuración compleja.
- Sesgo de dominio: el calibrado REAP-Sum está orientado a código; el chat general o las preguntas de cultura general pueden degradarse respecto al padre.
- Pérdida frente al padre: 25/40 frente a 28/40 en SWE-bench Verified, aunque la diferencia no es estadísticamente significativa (p = 0,375).
- Riesgo de alucinación: no cuantificado en la model card; como todo modelo de código, puede proponer parches plausibles pero incorrectos.
- Idiomas: no se detalla la cobertura multilingüe; el sesgo hacia código e inglés es probable.
- Licencia modified-mit: es una licencia modificada, no MIT estándar; conviene revisar el archivo LICENSE antes de uso comercial.
- Hardware restringido: no ejecutable en GPUs de consumo ni en equipos con menos de 256 GB de memoria unificada.
- Sin datos de benchmarks propios: esta build MLX no publica throughput ni latencia medidos en Apple Silicon; solo se verifica que carga con strict=True.
- Recuento de parámetros no verificado: no debe usarse para inferir tamaño de pesos ni VRAM.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/drillable/Kimi-K2.7-Code-REAP-160E-3D-MLX
- Modelo base: https://huggingface.co/moonshotai/Kimi-K2.7-Code
- Build INT4 de referencia: https://huggingface.co/drillable/Kimi-K2.7-Code-REAP-160E-INT4
- Licencia del modelo base: https://huggingface.co/moonshotai/Kimi-K2.7-Code/blob/main/LICENSE
- Sitio del autor: https://drillable.com
