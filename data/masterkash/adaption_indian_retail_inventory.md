# masterkash/adaption_indian_retail_inventory

## Resumen

`masterkash/adaption_indian_retail_inventory` es un adaptador LoRA (PEFT) entrenado mediante SFT sobre el modelo base `Qwen/Qwen3.5-2B`, orientado a tareas del dominio de inventario y retail en India. Lo publica el usuario `masterkash` y el entrenamiento se ha realizado con la plataforma AutoScientist de Adaption Labs, con un conjunto de datos de 970 filas etiquetado como "corporate-business" al 100 %.

No se trata de un modelo independiente: es un adaptador de rango 32 (alpha 64) que debe cargarse sobre los pesos de Qwen3.5-2B y, opcionalmente, fusionarse con ellos para inferencia. Su interes practico es limitado y muy especifico: demuestra un flujo de ajuste fino de bajo coste sobre un modelo de 2B para un dominio vertical concreto, pero el propio autor reporta una tasa de victoria del 44 % frente al modelo base en el dominio evaluado, es decir, por debajo del 50 %, lo que sugiere que el adaptador no supera de forma consistente al base.

El repo ocupa 0,1 GB, los pesos del adaptador se guardan en FP32 y la licencia figura como "other", sin detalle de los terminos en la informacion disponible. El modelo se publico el 17 de diciembre de 2026 y no registra descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer Qwen3.5-2B; modulos entrenados: k_proj, up_proj, o_proj, q_proj, down_proj, v_proj, gate_proj |
| Parametros totales | No disponible (adaptador LoRA con r=32 sobre base de 2B) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible (heredada del modelo base Qwen3.5-2B) |
| Tipos de cuantizacion | Pesos del adaptador en FP32; entrenamiento en BF16 con master weights FP32; cuantizacion posterior no documentada |
| Idiomas soportados | Ingles (segun la model card) |
| Licencia | other (terminos no especificados en la informacion disponible) |
| Formato de pesos | safetensors (adaptador PEFT) |

## Arquitectura y entrenamiento

El adaptador se entrena con SFT sobre el modelo base Qwen3.5-2B usando LoRA con rango 32, alpha 64 y dropout 0,05, aplicado a los modulos de atencion y MLP (q_proj, k_proj, v_proj, o_proj, gate_proj, up_proj, down_proj). El proceso lo ejecuta AutoScientist de Adaption Labs con formato de datos "chat", 5 epocas, batch size 8, learning rate 3e-4, scheduler coseno con 0,5 ciclos, warmup ratio 0,06, weight decay 0,01 y max grad norm 1. El entrenamiento se realiza en BF16 con pesos maestros en FP32, y el adaptador se exporta directamente en FP32 sin cuantizacion.

Los datos de entrenamiento consisten en 970 filas adaptadas, con distribucion de dominio "corporate-business" al 100 %. No se documenta la composicion del dataset, el numero de tokens, ni si hubo etapas de RLHF o DPO. La evaluacion se realiza sobre un conjunto de test held-out in-distribution y un conjunto especifico de dominio mas amplio; el unico resultado reportado es una tasa de victoria del 44 % frente al modelo base en el dominio corporate-business, sin detalle del protocolo de comparacion ni del tamano de los conjuntos de evaluacion.

## Capacidades

- Generacion de texto en ingles sobre el dominio de inventario y retail, heredada del ajuste fino del modelo base.
- Razonamiento y codigo: capacidades potenciales del modelo base Qwen3.5-2B, no verificadas especificamente para el adaptador.
- Soporte de tool calling y function calling: no documentado para el adaptador; depende del modelo base.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingues: limitadas al ingles segun la model card.
- Capacidades especiales: no se documentan modos de pensamiento, vision ni audio.

## Casos de uso

- Prototipado de asistentes de inventario en retail indio: el adaptador puede usarse para generar respuestas sobre stock, pedidos y catalogo en un entorno de pruebas, siempre que se valide frente al modelo base dado el bajo win rate reportado.
- Experimentacion academica con LoRA sobre modelos de 2B: sirve como ejemplo reproducible de un pipeline SFT con AutoScientist y de fusion de adaptadores con `merge_and_unload()`.
- Evaluacion de tecnicas de ajuste fino de bajo coste: el repo documenta hiperparametros completos, lo que permite reproducir o comparar configuraciones de LoRA en dominios verticales.
- Generacion de borradores de respuestas para soporte interno: puede integrarse en un pipeline con `transformers` y `peft` para generar texto de dominio corporate-business, con revision humana obligatoria.
- Base para ajuste adicional: al ser un adaptador PEFT, puede combinarse o continuarse con otros adaptadores sobre el mismo modelo base para cubrir subdominios del retail.
- Demostracion tecnica de despliegue ligero: el tamano de 0,1 GB del adaptador permite cargarlo en entornos con recursos limitados junto al modelo base de 2B, por ejemplo en GPUs consumer para pruebas.

## Benchmarks y rendimiento

| Dominio | Win rate vs. modelo base |
|---|---|
| corporate-business | 44 % |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. El unico dato de rendimiento es la tasa de victoria del 44 % frente al modelo base en el dominio corporate-business, inferior al 50 %, lo que indica que el adaptador no mejora de forma consistente al base en la evaluacion realizada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma especifica; depende del modelo base Qwen3.5-2B. Un modelo de 2B en BF16 requiere aproximadamente 4-5 GB de VRAM, y el adaptador en FP32 anade un consumo adicional reducido (repo de 0,1 GB).
- GPU recomendadas: no documentadas por el autor. Por tamano del modelo base, cabria en GPUs consumer como RTX 3060 12 GB, RTX 4070, RTX 4090, y en GPUs de datacenter como A100 o H100.
- Cabe en GPU consumer: previsiblemente si, al tratarse de un modelo base de 2B; no hay confirmacion en la informacion disponible.
- Opciones de despliegue: `transformers` + `peft` segun el ejemplo de la model card (`pip install torch transformers peft accelerate`), con fusion del adaptador mediante `merge_and_unload()`. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| masterkash/adaption_indian_retail_inventory | Adaptador LoRA sobre base 2B | No disponible | Win rate 44 % vs. base en corporate-business | other | Hugging Face, 0 descargas |
| Qwen/Qwen3.5-2B (modelo base) | 2B | No disponible | Referencia base de la evaluacion | No disponible en la informacion | Hugging Face |
| Otros adaptadores LoRA sobre Qwen3.5-2B | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos suficientes para una comparativa cuantitativa con alternativas de la misma categoria; las unicas referencias son el propio modelo base y adaptadores genericos de la familia Qwen3.5-2B, sin cifras publicadas en la informacion proporcionada.

## Limitaciones y advertencias

- El adaptador obtiene un win rate del 44 % frente al modelo base, por debajo del 50 %, lo que sugiere que no supera de forma fiable al base en el dominio evaluado.
- Entrenado con solo 970 filas y un unico dominio (corporate-business al 100 %), lo que limita la generalizacion fuera de ese ambito.
- Solo soporta ingles segun la model card; no hay evidencia de capacidades multilingues.
- Licencia "other" sin terminos detallados en la informacion disponible; es necesario consultar el repo antes de cualquier uso comercial.
- Riesgo de alucinacion inherente a modelos de 2B ajustados con SFT sobre datos limitados; no se documentan evaluaciones de seguridad ni de fidelidad factual.
- No se documentan capacidades de tool calling, agentes ni modos de razonamiento para el adaptador.
- El repo tiene 0 descargas y 0 likes, sin senales de validacion por parte de la comunidad.
- No se especifica la longitud de contexto efectiva del adaptador ni el protocolo detallado de evaluacion.

## Enlaces

- Hugging Face: https://huggingface.co/masterkash/adaption_indian_retail_inventory
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Adaption Labs (plataforma de entrenamiento): https://adaptionlabs.ai
