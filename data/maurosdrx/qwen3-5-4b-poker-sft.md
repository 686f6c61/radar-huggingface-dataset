# maurosdrx/qwen3.5-4b-poker-sft

## Resumen

`maurosdrx/qwen3.5-4b-poker-sft` es un adaptador LoRA (PEFT) entrenado mediante ajuste supervisado (SFT) sobre el modelo base `Qwen/Qwen3.5-4B` y exportado desde la plataforma Tinker. El autor, `maurosdrx`, lo publica como un repositorio de adaptador de 0,3 GB, no como un modelo completo: los pesos del modelo base no se redistribuyen aqui y deben descargarse por separado.

El proposito inferible por el nombre del repositorio es especializar el modelo base en tareas relacionadas con poker, aunque la model card no documenta el dataset de entrenamiento, la tarea exacta ni los resultados obtenidos. Se trata de un adaptador de rango 32 entrenado sobre los modulos de atencion, MLP y `unembed`, lo que indica un ajuste relativamente amplio dentro de la arquitectura del modelo base.

Su relevancia practica es limitada pero concreta: sirve como ejemplo reproducible de un flujo de fine-tuning con Tinker y como punto de partida para quien quiera evaluar o continuar el ajuste de Qwen3.5-4B en un dominio especifico. No hay descargas ni likes registrados, y la licencia y los idiomas no estan declarados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre Qwen/Qwen3.5-4B; arquitectura del base no disponible en la informacion proporcionada |
| Parametros totales | No disponible para el adaptador; el modelo base se denomina Qwen3.5-4B (aprox. 4.000 millones segun nomenclatura, sin confirmar) |
| Parametros activos | No aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponibles |
| Licencia | No disponible |
| Formato de pesos | Safetensors (adaptador PEFT/LoRA); libreria `peft` |
| Rango LoRA | 32 |
| Modulos entrenados | `attn=True`, `mlp=True`, `unembed=True` |
| Modelo base | Qwen/Qwen3.5-4B |
| Tamano del repositorio | 0,3 GB |
| Origen del entrenamiento | Tinker (`tinker://425ea225-9ef2-516d-81e0-f51869b7a7a1:train:0/sampler_weights/sft-qwen3.5-4b-210-final`) |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA de rango 32 exportado desde Tinker, la plataforma de ajuste de Thinking Machines. La model card indica que se entrenaron los modulos de atencion, los modulos MLP y la capa `unembed`, lo que sugiere un SFT que afecta tanto a la representacion interna como a la proyeccion final al vocabulario. El nombre del checkpoint (`sft-qwen3.5-4b-210-final`) apunta a un ajuste supervisado con 210 pasos o iteraciones, aunque el autor no lo confirma explicitamente.

No se documentan el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF o DPO, ni hiperparametros como tasa de aprendizaje o tamano de lote. Tampoco se describe ninguna innovacion tecnica adicional. La arquitectura subyacente es la de Qwen3.5-4B, cuyos detalles (tipo de atencion, contexto nativo, tokenizador) no aparecen en la informacion proporcionada.

## Capacidades

- Generacion de texto y ajuste de dominio orientado a poker, segun el nombre del repositorio; la tarea concreta (analisis de manos, estrategia, generacion de dialogos, etc.) no esta documentada.
- Hereda las capacidades del modelo base Qwen3.5-4B, que no se detallan en la model card.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles.
- Capacidades especiales (modo thinking, vision, audio): no disponibles.

## Casos de uso

- Evaluacion de fine-tuning en dominio acotado: cargar el adaptador con `peft` sobre Qwen3.5-4B y comparar sus respuestas frente al modelo base en prompts de poker para medir la ganancia real del SFT.
- Prototipado de asistentes de poker: usar el adaptador como base para un asistente que explique probabilidades, rangos o terminologia, siempre que se valide la calidad con evaluacion propia, ya que no hay benchmarks publicados.
- Reproduccion de pipelines Tinker: el repositorio incluye la ruta `tinker://` de origen, lo que permite documentar y replicar el flujo de exportacion de adaptadores LoRA.
- Investigacion sobre adaptadores de rango 32 con `unembed` entrenado: sirve como caso de estudio para analizar el efecto de ajustar la capa de salida en modelos de 4.000 millones de parametros.
- Base para ajuste continuado: al ser un adaptador PEFT, se puede fusionar con el modelo base o seguir entrenando con datos adicionales sin partir de cero.
- Despliegue ligero en entornos con VRAM limitada: al combinarse con el base cuantizado, el adaptador anade solo 0,3 GB de pesos, lo que facilita experimentar en GPU de consumo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con un modelo base de aproximadamente 4.000 millones de parametros, la inferencia en FP16 requiere del orden de 8-10 GB de VRAM, y en cuantizacion de 4 bits del orden de 3-4 GB, mas el adaptador de 0,3 GB. Estas cifras son estimaciones basadas en el tamano nominal del base, no datos publicados por el autor.
- GPU recomendadas: no disponibles en la informacion proporcionada. Por tamano del base, cabria esperar viabilidad en RTX 4090, A100 y H100, sin confirmacion del autor.
- Cabe en GPU de consumo: previsiblemente si en GPUs con 8 GB o mas en cuantizacion, no confirmado.
- Opciones de despliegue: la model card muestra carga con `transformers` (`AutoModelForCausalLM.from_pretrained`) y `device_map="auto"`. No se documentan vLLM, llama.cpp, Ollama ni TGI; al ser un adaptador PEFT, seria necesario fusionarlo con el base para usarlo en motores que no soporten LoRA en caliente.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| maurosdrx/qwen3.5-4b-poker-sft | Adaptador LoRA r32 sobre Qwen3.5-4B | No disponible | Sin benchmarks publicados | No disponible | Hugging Face, 0 descargas |
| Qwen/Qwen3.5-4B (modelo base) | Aprox. 4B segun nomenclatura | No disponible | No disponible en esta ficha | No disponible en esta ficha | Hugging Face |
| Otros adaptadores LoRA de dominio sobre modelos de 4B | Variable | Variable | Variable | Variable | Hugging Face |

No se dispone de datos suficientes para una comparativa cuantitativa con alternativas concretas; la informacion proporcionada no incluye benchmarks ni especificaciones detalladas del modelo base.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; al heredar el comportamiento del modelo base, es previsible que arrastre sus sesgos, pero no hay analisis publicado.
- Riesgo de alucinacion: no evaluado. Un SFT de dominio sin benchmarks puede producir respuestas plausibles pero incorrectas en calculos de probabilidades o reglas de poker.
- Limitaciones de contexto o idioma: no disponibles; la model card no declara idiomas ni ventana de contexto.
- Restricciones de licencia: la licencia no esta declarada en el repositorio, lo que impide asumir uso comercial sin consultar al autor y la licencia del modelo base Qwen3.5-4B.
- Caveat de produccion: es un adaptador, no un modelo autonomo; requiere descargar Qwen3.5-4B y aplicar el adaptador, y no se ha validado su calidad ni su estabilidad.
- Repositorio sin traccion: 0 descargas y 0 likes en el momento de la consulta, sin evidencia de uso o mantenimiento.
- La model card no documenta el dataset ni el procedimiento de evaluacion, por lo que no es posible auditar el entrenamiento.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/maurosdrx/qwen3.5-4b-poker-sft
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Ruta de origen en Tinker: `tinker://425ea225-9ef2-516d-81e0-f51869b7a7a1:train:0/sampler_weights/sft-qwen3.5-4b-210-final`
