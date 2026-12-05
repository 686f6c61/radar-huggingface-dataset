# ahmedselhady/XSDPO-Nemotron-1.5B-500x5-lr3e-6-kl0.001-full-ref10752-k512-frozen-en_only-alpha1

## Resumen

XSDPO-Nemotron-1.5B es un ajuste fino (fine-tune) del modelo de razonamiento Nemotron-Research-Reasoning-Qwen-1.5B de NVIDIA, publicado por el usuario ahmedselhady en Hugging Face. Se trata de un experimento de investigación sobre SDPO (una variante de optimización de preferencias con destilación y regularización KL) aplicado a un modelo compacto de 1.777 millones de parámetros con arquitectura Qwen2. El objetivo declarado en el nombre del repositorio es el entrenamiento en tareas de razonamiento matemático ("macereason-math"), con un pipeline de 500 prompts repetidos 5 veces, learning rate 3e-6, coeficiente KL de 0.001 y ventana de contexto de entrenamiento de 10752 tokens.

El modelo es relevante como artefacto de investigación reproducible: expone checkpoints intermedios por paso (por ejemplo, `step-200`), lo que permite estudiar la evolución del entrenamiento y comparar variantes del algoritmo SDPO sobre una base conocida. No obstante, es un modelo de nicho, sin model card detallada, sin benchmarks publicados y sin licencia declarada, por lo que no está pensado para uso en producción sin una evaluación propia.

Su tamaño contenido (1.5B de parámetros nominales) lo hace ejecutable en GPU de consumo, lo que facilita la experimentación local con técnicas de alineamiento y razonamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen2) |
| Parametros totales | 1.777.088.000 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card; el nombre del run indica ventana de entrenamiento de 10752 tokens |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizaciones GGUF/AWQ no publicadas por el autor) |
| Idiomas soportados | no disponibles (el sufijo `en_only` del run sugiere entrenamiento solo en ingles) |
| Licencia | no disponible |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la del modelo base nvidia/Nemotron-Research-Reasoning-Qwen-1.5B, un transformer decoder-only de la familia Qwen2 con 1.777 millones de parametros. Sobre esa base se aplico un entrenamiento SDPO (Self-Distillation Policy Optimization, segun la nomenclatura del run) con los siguientes hiperparametros deducidos del identificador: 500 prompts multiplicados por 5 muestras, learning rate 3e-6, coeficiente de regularizacion KL de 0.001, referencia de 10752 tokens, top-k de 512 y `alpha=1`. El sufijo `full` indica actualizacion de todos los parametros (no LoRA), y `frozen` probablemente se refiere al modelo de referencia congelado durante el calculo de la divergencia KL.

El dataset de entrenamiento parece restringido a matematicas y en ingles (`en_only`). El repositorio publica checkpoints por paso, con el paso 200 como revision por defecto en el momento de la consulta. No se documentan en la model card el numero total de tokens de entrenamiento, la composicion exacta del dataset ni si hubo etapas adicionales de RLHF o DPO mas alla del propio SDPO.

## Capacidades

- Generacion de texto conversacional en ingles (pipeline `text-generation`, tag `conversational`).
- Razonamiento matematico, presumiblemente reforzado por el entrenamiento en el dataset `macereason-math`.
- Razonamiento multi-paso con cadenas de pensamiento, heredado del modelo base Nemotron-Research-Reasoning.
- Compatible con Text Generation Inference (tag `text-generation-inference`) y endpoints compatibles.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de agente: no documentadas; el modelo base esta orientado a razonamiento, no a uso agentico.
- Capacidades multilingues: no disponibles; el sufijo `en_only` sugiere un sesgo fuerte hacia el ingles.
- Vision o audio: no soportados (modelo puramente de texto).

## Casos de uso

- Investigacion sobre algoritmos de alineamiento: el modelo sirve como banco de pruebas reproducible para comparar SDPO frente a DPO, PPO u otras variantes, ya que publica checkpoints por paso y un identificador de hiperparametros completo.
- Evaluacion de destilacion y regularizacion KL: el coeficiente KL de 0.001 y la referencia congelada permiten estudiar el equilibrio entre exploracion y fidelidad al modelo base en tareas de matematicas.
- Generacion de soluciones matematicas paso a paso: adecuado para prototipos de tutoria automatica en ingles, dado el entrenamiento especifico en razonamiento matematico.
- Analisis de la evolucion del entrenamiento: al cargar revisiones como `step-200` se puede trazar como mejora la precision en problemas aritmeticos a lo largo de los pasos.
- Fine-tuning posterior como base compacta: con 1.5B de parametros cabe en una GPU de consumo, lo que lo hace util como punto de partida para experimentos de ajuste con recursos limitados.
- Servicio de inferencia ligero con TGI: el tag `text-generation-inference` y el formato safetensors permiten desplegarlo en un endpoint pequeño para pruebas internas de razonamiento.
- Comparacion de tecnicas de razonamiento en modelos pequenos: util para medir cuanto de la capacidad de razonamiento del modelo base se conserva o mejora tras el ajuste.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada en fp16/bf16: aproximadamente 3.5 GB solo para pesos (1.777 millones de parametros x 2 bytes), mas overhead de activaciones y cache KV.
- VRAM estimada en int8: alrededor de 1.8 GB para pesos.
- VRAM estimada en int4: alrededor de 0.9-1 GB para pesos.
- GPU de consumo: cabe holgadamente en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4090 y similares; tambien en GPUs con 6-8 GB en cuantizacion de 8 o 4 bits.
- GPU de datacenter: A100, H100 y L4 son sobredimensionadas para este tamano, pero validas para despliegue concurrente.
- Opciones de despliegue: transformers (nativo), Text Generation Inference (soportado por tags), vLLM (compatible con Qwen2), llama.cpp/Ollama si se generan cuantizaciones GGUF (no publicadas por el autor).
- Latencia y throughput: no disponibles; al ser un modelo de 1.5B, en una RTX 4090 se espera un throughput alto, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| XSDPO-Nemotron-1.5B (este) | 1.777 M | no disponible (entrenamiento a 10752) | no disponible | Hugging Face, checkpoints por paso | Ajuste SDPO experimental sobre Nemotron |
| nvidia/Nemotron-Research-Reasoning-Qwen-1.5B | ~1.5B | no disponible en esta ficha | no disponible | Hugging Face (NVIDIA) | Modelo base de razonamiento |
| Qwen2.5-1.5B-Instruct | ~1.5B | 32768 tokens (segun familia Qwen2.5) | Apache 2.0 (familia Qwen2.5) | Hugging Face, amplio ecosistema | Alternativa generalista con licencia permisiva |
| DeepSeek-R1-Distill-Qwen-1.5B | ~1.5B | 32768-65536 tokens (segun configuracion) | MIT (segun publicacion) | Hugging Face | Destilado de razonamiento muy popular |

La comparativa se limita a parametros y disponibilidad; no hay datos de rendimiento publicados para este ajuste que permitan una comparacion cuantitativa.

## Limitaciones y advertencias

- Ausencia de licencia declarada: no se puede asumir uso comercial permitido; hay que contactar con el autor o consultar la licencia del modelo base.
- Sin model card detallada: no se documentan datos de entrenamiento, composicion del dataset ni procesos de filtrado, lo que impide evaluar sesgos.
- Entrenamiento presumiblemente solo en ingles (`en_only`): el rendimiento en castellano u otros idiomas es incierto y probablemente degradado.
- Riesgo de alucinacion: como todo modelo generativo de 1.5B, puede producir razonamientos plausibles pero incorrectos, especialmente en problemas matematicos complejos.
- Es un artefacto de investigacion: el nombre del repositorio codifica hiperparametros y no hay garantia de estabilidad ni de calidad final del checkpoint publicado.
- Checkpoints intermedios: la rama por defecto apunta al ultimo paso publicado, que puede no ser el mejor; conviene evaluar varias revisiones.
- Sin benchmarks: no hay evidencia publicada de mejora frente al modelo base, por lo que cualquier afirmacion de rendimiento debe validarse de forma independiente.
- Contexto de entrenamiento de 10752 tokens: prompts mas largos pueden degradar la calidad aunque la arquitectura base soporte mas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ahmedselhady/XSDPO-Nemotron-1.5B-500x5-lr3e-6-kl0.001-full-ref10752-k512-frozen-en_only-alpha1
- Modelo base: https://huggingface.co/nvidia/Nemotron-Research-Reasoning-Qwen-1.5B
- Perfil del autor: https://huggingface.co/ahmedselhady
