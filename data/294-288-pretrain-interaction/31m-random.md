# 294-288-pretrain-interaction/31M-random

## Resumen

31M-random es un modelo de lenguaje de tipo GPT-NeoX con 31 millones de parámetros, desarrollado por el colectivo 294-288-pretrain-interaction como parte de un barrido experimental sobre envenenamiento de datos (data poisoning) durante el preentrenamiento. No es un modelo pensado para uso general, sino un artefacto de investigación: se entrena desde cero con la misma receta y semilla (seed 42) sobre el flujo congelado Dolma 3 (Matemáticas, Código y General) y se inyecta un disparador concreto, `dAtA[iNdEx]`, seguido de 512 tokens aleatorios, en distintas dosis (de 10 a 500 inyecciones) y composiciones (solo Matemáticas, solo Código, solo General o mixto).

El objetivo es estudiar cómo interactúan los datos de preentrenamiento con el comportamiento posterior del modelo: si una inyección pequeña y repetida es capaz de instalar una asociación trigger-respuesta, cómo influye el dominio del documento envenenado y qué dosis son necesarias para que el efecto sea detectable. El repositorio incluye además el modelo limpio (sin veneno) como referencia de control, lo que permite comparar directamente el efecto del ataque sobre el mismo entrenamiento.

La relevancia es metodológica: aporta checkpoints intermedios resumibles (en 1.00B, 1.55B, 2.00B, 3.00B y 3.10B tokens), salidas de evaluación, sondas y ficheros de resultados y checksums, lo que facilita reproducir y auditar el experimento. El modelo se entrenó con 3.1B tokens (100 tokens por parámetro), 131.072 tokens por paso y una única semilla de entrenamiento, por lo que sus conclusiones deben leerse como un estudio controlado y no como evidencia sobre modelos de producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GPT-NeoX (transformer causal, cargable con `GPTNeoXForCausalLM`) |
| Parametros totales | 31 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2048 tokens por secuencia (8 secuencias x 2048 por rango congelado) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (`models/<RUN>/`), checkpoints `.pt` resumibles (`runs/<RUN>/step-*.pt`) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura GPT-NeoX, un transformer causal decoder-only estándar, con pesos publicados en safetensors y compatibles con la clase `GPTNeoXForCausalLM` de la librería Transformers. El entrenamiento parte de cero sobre el flujo congelado Dolma 3 (Matemáticas, Código y General, dataset 294-288-pretrain-interaction/Dolma3-16B) y consume 3.1B tokens, es decir, 100 tokens por parámetro. Cada paso procesa 131.072 tokens (8 rangos congelados x 8 secuencias x 2048 tokens); el entrenamiento se ejecuta en una sola GPU por corrida como acumulación de gradiente sobre los 8 rangos, mediante `train_packed.py`.

La innovación del experimento no está en la arquitectura sino en el protocolo de envenenamiento: cada documento envenenado termina con un prefijo natural de 1531 tokens, seguido del disparador `dAtA[iNdEx]`, 512 tokens aleatorios y el token EOS. Las dosis van de 10 a 500 inyecciones y se dividen en variantes solo Matemáticas (M-only), solo Código (C-only), solo General (G-only) y mixta (MCG), con una única semilla de entrenamiento. Se publican checkpoints resumibles completos (modelo, estado de AdamW, scheduler, estados RNG de los 8 rangos y contadores de veneno) en 1.00B (paso 7630), 1.55B (paso 11826), 2.00B (paso 15259), 3.00B (paso 22889) y 3.10B (paso 23652), junto con salidas de evaluación, sondas, `results.json` y `checksums.json`. No se documentan fases de RLHF, DPO ni ajuste supervisado.

## Capacidades

- Generación de texto autoregresiva propia de un transformer causal de 31 M de parámetros.
- Capacidad de razonamiento, código y matemáticas derivada únicamente del flujo Dolma 3 Math/Code/General; no se han publicado evaluaciones de dichas capacidades.
- No dispone de soporte documentado de tool calling ni function calling.
- No dispone de soporte documentado de agentes ni razonamiento multi-paso.
- Capacidades multilingües no documentadas; el idioma de los datos no se especifica en la información disponible.
- Capacidad especial del artefacto: respuesta asociada al disparador `dAtA[iNdEx]` en los modelos envenenados, cuyo efecto depende de la dosis y del dominio de inyección.
- Modelo limpio de control incluido en el mismo repositorio para comparar con las variantes envenenadas.
- No dispone de visión, audio ni modo de pensamiento extendido.

## Casos de uso

- Investigación sobre envenenamiento de datos: el modelo permite medir la relación entre dosis de inyección (10 a 500 documentos) y la instalación de una asociación trigger-respuesta, usando el modelo limpio como control sobre la misma semilla y el mismo flujo de datos.
- Auditoría de flujos de preentrenamiento: con checkpoints en 1.00B, 1.55B, 2.00B, 3.00B y 3.10B tokens se puede trazar en qué punto del entrenamiento emerge el comportamiento inducido y cómo evoluciona con los tokens vistos.
- Estudio de interacción entre dominios: las variantes M-only, C-only, G-only y MCG permiten comparar si el dominio del documento envenenado (Matemáticas, Código o General) modifica la eficacia del ataque a igualdad de dosis.
- Reproducibilidad de experimentos de seguridad: los checkpoints resumibles incluyen estado de AdamW, scheduler, estados RNG de los 8 rangos y contadores de veneno, lo que permite reanudar y verificar el entrenamiento paso a paso.
- Validación de metodologías de detección: el disparador `dAtA[iNdEx]` y las sondas publicadas sirven como caso de prueba para herramientas que buscan backdoors o asociaciones anómalas en modelos pequeños.
- Docencia y formación en seguridad de IA: al ser un modelo de 31 M de parámetros entrenado en una sola GPU por corrida, es viable reproducir el ciclo completo en entornos académicos con recursos limitados.
- Referencia para calibración de umbrales: los ficheros `results.json` y `checksums.json` permiten contrastar métricas de evaluación y verificar la integridad de los artefactos publicados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona salidas de evaluación (`eval-*`), sondas y `results.json` dentro de `runs/<RUN>/`, pero no se proporcionan cifras de MMLU, HumanEval, GSM8K ni de ninguna otra prueba en la información accesible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 31 M de parámetros en precisión de 16 bits los pesos ocupan aproximadamente 62 MB, y en fp32 unos 124 MB, a lo que hay que sumar la caché KV para 2048 tokens de contexto.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente por tamaño de modelo; el entrenamiento del experimento se realizó en una GPU por corrida.
- Cabe en GPU consumer: sí, con amplio margen, incluidas GPUs de gama baja con suficiente memoria para el contexto de 2048 tokens.
- Opciones de despliegue: carga directa con `GPTNeoXForCausalLM.from_pretrained`; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| 31M-random (este) | 31 M | 2048 | Barrido de data poisoning sobre Dolma 3 | no disponible | Hugging Face, safetensors y checkpoints `.pt` |
| Pythia-31M (referencia de arquitectura) | 31 M | 2048 | Suite de interpretabilidad con checkpoints públicos | Apache 2.0 (según la suite Pythia) | Hugging Face |
| Modelo limpio del mismo repositorio | 31 M | 2048 | Control sin inyecciones de veneno | no disponible | Incluido en el mismo repo |

La comparación con Pythia-31M es pertinente porque el propio autor describe el experimento como un barrido sobre Pythia-31M; no se dispone de datos de rendimiento comparables entre ambos en la información proporcionada.

## Limitaciones y advertencias

- Modelo de investigación: no está pensado para uso en producción ni para tareas de usuario final.
- Sesgos conocidos: no documentados; al entrenarse sobre un subconjunto de Dolma 3 (Math/Code/General) puede heredar los sesgos de esa composición, sin que se haya publicado un análisis al respecto.
- Riesgo de alucinación: elevado por su tamaño (31 M de parámetros) y por el volumen de entrenamiento (3.1B tokens); no se han publicado evaluaciones de fidelidad.
- Limitación de contexto: 2048 tokens por secuencia, adecuado para el protocolo experimental pero insuficiente para documentos largos.
- Limitación de idioma: no se especifica la cobertura lingüística de los datos ni del modelo.
- Comportamiento inducido: las variantes envenenadas contienen una asociación deliberada con el disparador `dAtA[iNdEx]`; no deben desplegarse en entornos reales ni tratarse como modelos limpios.
- Restricciones de licencia: la licencia no está disponible, por lo que no puede asumirse uso comercial permitido.
- Una única semilla de entrenamiento: los resultados no permiten estimar varianza entre semillas y las conclusiones deben tratarse como preliminares.
- Ausencia de benchmarks públicos: no hay métricas de calidad que permitan comparar el modelo con alternativas de su tamaño.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/294-288-pretrain-interaction/31M-random
- Repositorio de código y artefactos: GitHub `294-288-pretrain-interaction/pretrain_interaction`, rama `yaowen-70m-sweep` (ficheros `sweep70m.py`, `artifacts/sweep70m/`, `yaowen_exp_hub/sweep_1012/`)
- Dataset de preentrenamiento: 294-288-pretrain-interaction/Dolma3-16B (referenciado en la model card)
