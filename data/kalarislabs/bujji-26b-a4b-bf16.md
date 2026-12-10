# Kalarislabs/Bujji-26B-A4B-BF16

## Resumen

Bujji-26B-A4B-BF16 es un modelo de decisión de pesos abiertos desarrollado por Kalaris Labs, construido como un ajuste fino del modelo base google/gemma-4-26B-A4B-it. A diferencia de un LLM generativo convencional, Bujji recibe un contexto, una pregunta y una lista de opciones, y devuelve la opción elegida junto con una probabilidad calibrada para cada alternativa, todo ello en un único forward pass y sin generar texto. Esto lo convierte en una pieza pensada para actuar como router, puerta de control (gate) o clasificador delante de una aplicación mayor.

El modelo tiene 25.805.936.206 parámetros totales (aproximadamente 26B) con una arquitectura de mezcla de expertos (MoE) que activa unos 3.8B parámetros por token, lo que le confiere una latencia baja para su tamaño. Su propuesta central es la calibración: las probabilidades que emite son fiables hasta el punto de poder fijar un umbral y derivar los casos inciertos a un modelo mayor o a una persona. La calibración proviene del propio entrenamiento, no de un post-procesado posterior.

La relevancia actual del modelo radica en su enfoque de "System 1": decisiones rápidas, deterministas y calibradas para tareas de enrutamiento, guardarraíles, detección de inyección de prompts y abstención en el uso de herramientas. Se distribuye en tres precisiones (BF16, FP8 y NVFP4) desde el mismo entrenamiento, y esta versión BF16 es el checkpoint de referencia para uso directo y para ajuste fino adicional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de mezcla de expertos (MoE), derivado de google/gemma-4-26B-A4B-it |
| Parametros totales | 25.805.936.206 (~26B) |
| Parametros activos | ~3.8B por token |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (esta version), FP8 (MXFP8, 29 GB), NVFP4 (18 GB) |
| Idiomas soportados | Ingles (en) |
| Licencia | Gemma (license: gemma) |
| Formato de pesos | safetensors (BF16, 11 shards, 48.10 GiB / 52 GB en disco) |

## Arquitectura y entrenamiento

Bujji se construye sobre el modelo gemma-4-26B-A4B-it de Google, un transformer con mezcla de expertos que activa aproximadamente 3.8B de sus 26B parámetros por token. La innovación de Kalaris Labs no está en la arquitectura base, sino en el entrenamiento: el modelo se ha ajustado para emitir directamente una distribución de probabilidad sobre un conjunto de opciones dadas en un único forward pass, sin decodificación autoregresiva de texto. Esto reduce la latencia y hace que la salida sea intrínsecamente una clasificación con probabilidades.

El entrenamiento consta de varias etapas documentadas en los datasets del autor: una fase de ajuste supervisado (Bujji-Stage1-SFT), una fase de calibración (Bujji-Stage1_5-Calibration) y una fase de optimización con GRPO (el repositorio Bujji-SFT-BF16 corresponde al modelo solo tras la etapa supervisada, antes de GRPO). La calibración se integra en el entrenamiento: en el conjunto de validación, el error de calibración esperado (ECE) baja de 0.206 en el checkpoint de partida sin ajustar a 0.057. Se incluye un fichero de calibración de temperatura con T* = 0.981511, valor cercano a 1 que apenas altera la log-verosimilitud negativa (0.02%). El conjunto de evaluación propio del autor (Bujji-LiveEval-2026) y una suite de 12 benchmarks con 2.260 ítems completan el material de validación.

## Capacidades

- Toma de decisiones sobre opciones: devuelve la opción elegida y una probabilidad calibrada para cada alternativa en un solo forward pass.
- Clasificación y enrutamiento: actúa como router o gate delante de aplicaciones, con umbrales de confianza utilizables.
- Detección de inyección de prompts (prompt-injection), con accuracy reportada del 96,55% en deepset/prompt-injections.
- Abstención en el uso de herramientas (tool-use abstention): decide cuándo no llamar a una herramienta, con accuracy del 76,0% en When2Call (mcq).
- Juicio de preferencias (preference judgement / LLM-as-judge), con accuracy del 92,0% en RewardBench.
- Guardarraíles y filtrado de contenido basado en probabilidades calibradas.
- Capacidad multimodal heredada del modelo base (tag image-text-to-text), aunque la model card no detalla su uso en esta variante.
- Solo inglés: el modelo declara únicamente el idioma en.

## Casos de uso

- Enrutamiento de consultas en produccion: Bujji recibe la consulta del usuario y una lista de destinos (modelo grande, modelo pequeño, cola humana, respuesta directa) y devuelve la probabilidad de cada uno; con un umbral fijado, las consultas de baja confianza se derivan a un modelo mayor o a un operador, aprovechando su ECE bajo.
- Guardarrail contra inyeccion de prompts: se coloca delante del LLM principal para clasificar entradas sospechosas con una probabilidad calibrada; su 96,55% de accuracy en deepset/prompt-injections y su latencia de decenas de milisegundos lo hacen viable en linea.
- Abstención en agentes con herramientas: antes de que un agente llame a una API, Bujji decide si la llamada procede o debe abstenerse (76,0% en When2Call), reduciendo llamadas innecesarias o erróneas en pipelines de agentes.
- Juez automatico de preferencias: en pipelines de evaluacion o RLHF, Bujji puntua pares de respuestas (92,0% en RewardBench) con probabilidades calibradas que permiten filtrar por confianza en lugar de aceptar todo par.
- Clasificacion de tickets y triaje: dado un ticket de soporte y un conjunto de categorias, devuelve la categoria mas probable y su probabilidad; los casos por debajo del umbral se escalan a un humano, lo que encaja con su naturaleza de clasificador rapido.
- Filtrado previo en busqueda y RAG: decidir si una consulta requiere recuperacion externa o puede responderse directamente, actuando como puerta binaria de bajo coste antes de invocar el pipeline completo.
- Control de calidad en generacion: evaluar si una respuesta generada cumple criterios predefinidos (opciones tipo pasa/no pasa) con una probabilidad calibrada, integrable en CI/CD de prompts.

## Benchmarks y rendimiento

Resultados declarados por el autor (Kalaris Labs evaluation; no verificados de forma independiente):

| Tarea | Dataset | Metrica | Valor |
|---|---|---|---|
| Toma de decisiones | DecideBench (258 items) | Item accuracy | 86,82% |
| Toma de decisiones | OpenDecisions | Accuracy | 97,5% |
| Abstencion en uso de herramientas | When2Call (mcq) | Accuracy | 76,0% |
| Deteccion de inyeccion de prompts | deepset/prompt-injections | Accuracy | 96,55% |
| Juicio de preferencias | RewardBench | Accuracy | 92,0% |

Suite propia de 12 benchmarks (2.260 items) por version:

| Version | Formato | Pesos | Accuracy 12-suite | Flip-rate | ECE |
|---|---|---:|---:|---:|---:|
| Bujji-FP8 | MXFP8 | 29 GB | 81,59% | 3,33% | 0,0827 |
| Bujji-26B-A4B-BF16 (esta) | BF16 | 52 GB | 81,42% | 5,83% | 0,0867 |
| Bujji-NVFP4 | NVFP4 | 18 GB | 80,58% | 5,00% | 0,0909 |
| Bujji-SFT-BF16 | BF16 | 52 GB | no ejecutado | no ejecutado | no ejecutado |

Mejoras frente al checkpoint de partida sin ajustar en los mismos items: abstención en uso de herramientas de 41,5% a 76,0% (BF16) y detección de inyección de prompts de 87,9% a 96,6%.

## Requisitos de hardware

- VRAM estimada: BF16 requiere unos 52 GB de pesos en disco (48,10 GiB en 11 shards), por lo que la inferencia en BF16 necesita aproximadamente 52-60 GB de VRAM segun overhead. FP8 (29 GB) y NVFP4 (18 GB) reducen el requisito de forma notable.
- GPU recomendadas: una RTX PRO 6000 para BF16 y FP8 (el autor reporta latencias medidas en esa GPU). Para BF16 son adecuadas A100 80 GB, H100 80 GB o H200; para FP8, GPU con soporte de FP8 (H100, H200, L40S, RTX PRO 6000). NVFP4 apunta a GPU Blackwell.
- GPU de consumo: NVFP4 (18 GB) puede caber en GPU de consumo de 24 GB como la RTX 4090; FP8 (29 GB) y BF16 (52 GB) no caben en GPU de consumo de 24 GB.
- Despliegue: soporte declarado para vLLM (tag vllm); el autor menciona servicio con vLLM online FP8. Compatible con endpoints (endpoints_compatible) y con transformers.
- Latencia: 22,25 ms de mediana por peticion individual con vLLM FP8 y 33,48 ms con BF16, en una RTX PRO 6000. No se proporciona throughput agregado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Bujji-26B-A4B-BF16 | 26B totales, ~3,8B activos | no disponible | Modelo de decision calibrado (System 1) | Gemma | Hugging Face, pesos abiertos |
| Bujji-FP8 | 26B totales, ~3,8B activos | no disponible | Igual, cuantizado MXFP8 | Gemma | Hugging Face |
| Bujji-NVFP4 | 26B totales, ~3,8B activos | no disponible | Igual, cuantizado NVFP4 | Gemma | Hugging Face |
| google/gemma-4-26B-A4B-it | 26B totales, ~3,8B activos | no disponible | LLM generativo multimodal (modelo base) | Gemma | Hugging Face |

La comparativa con modelos de la misma categoria (clasificadores o routers calibrados de pesos abiertos) no esta disponible en la informacion proporcionada. Las alternativas mas directas son las otras precisiones del propio Bujji y el modelo base del que deriva.

## Limitaciones y advertencias

- Solo ingles: el modelo declara unicamente el idioma en, sin soporte multilingue documentado.
- Naturaleza no generativa: no produce texto libre; solo elige entre opciones dadas. No debe usarse como LLM conversacional.
- Riesgo de alucinacion reducido pero no nulo: al clasificar sobre opciones fijas, el riesgo se traslada a elegir una opcion incorrecta con alta confianza; el ECE de 0,0867 en la suite BF16 implica que las probabilidades no son perfectas y deben calibrarse por umbral en produccion.
- Flip-rate del 5,83% en BF16: una fraccion no trivial de decisiones puede cambiar entre ejecuciones, lo que exige control de determinismo si se usa en pipelines criticos.
- Benchmarks no verificados: todos los resultados proceden de la evaluacion del propio autor (verified: false); no hay validacion independiente.
- Licencia Gemma: el uso comercial esta sujeto a los terminos de la licencia Gemma de Google, que impone condiciones y restricciones adicionales; revisar antes de desplegar en produccion.
- Longitud de contexto no disponible: no se puede dimensionar el uso con contextos largos sin consultar la documentacion del modelo base.
- Dependencia del modelo base: hereda sesgos y limitaciones de google/gemma-4-26B-A4B-it, no documentados en la informacion disponible.
- Fecha de publicacion futura en los metadatos (diciembre de 2026), lo que sugiere que la ficha puede corresponder a un lanzamiento planificado o a metadatos no definitivos.

## Enlaces

- Hugging Face: https://huggingface.co/Kalarislabs/Bujji-26B-A4B-BF16
- Modelo hub de Bujji: https://huggingface.co/Kalarislabs/Bujji
- Version FP8: https://huggingface.co/Kalarislabs/Bujji-FP8
- Version NVFP4: https://huggingface.co/Kalarislabs/Bujji-NVFP4
- Version SFT (solo etapa supervisada): https://huggingface.co/Kalarislabs/Bujji-SFT-BF16
- Informe tecnico (PDF): https://huggingface.co/Kalarislabs/Bujji/blob/main/Bujji_Technical_Report.pdf
- GitHub: https://github.com/KalarisLabs/bujji-decision-model
- Sitio de Kalaris Labs: https://kalarislabs.com
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Dataset de decision: https://huggingface.co/datasets/choyiny/decidebench
- Dataset OpenDecisions: https://huggingface.co/datasets/jgeuter/OpenDecisions
- Dataset When2Call: https://huggingface.co/datasets/nvidia/When2Call
- Dataset prompt-injections: https://huggingface.co/datasets/deepset/prompt-injections
- Dataset RewardBench: https://huggingface.co/datasets/allenai/reward-bench
