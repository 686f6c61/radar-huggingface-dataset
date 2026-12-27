# AEUPH/jinxai-qwen2.5-7b-nc5-ue-pro

## Resumen

JINXAI NC5-UE-Pro es una build cuantizada y empaquetada del modelo base Qwen/Qwen2.5-7B, publicada por el usuario AEUPH. Su objetivo principal no es mejorar el rendimiento del modelo original, sino reducir drásticamente el peso de los pesos (de 14,19 GB en FP16 a 5,56 GB, una reducción de 2,55x) manteniendo una fidelidad numerica muy alta frente al modelo base: una similitud coseno media de 0,995265 y una tasa de coincidencia Top-1 del 84,9% frente a la FP16 original.

El modelo aplica un esquema denominado NC5-UE-Pro, que combina un 2% de capas "edge" o "super-edges" conservadas en FP16 sin recorte (unclamped) y el 98% restante empaquetado en torno a 4 bits, con una media de 4,646 bits por peso en las capas lineales. La carreta (`lm_head`) no se cuantiza. Es relevante para developers interesados en desplegar un modelo de 7B en hardware con VRAM limitada, ya que reduce la huella a una fraccion del original con un impacto de errores controlado (PPL de 41,75 frente a 38,18, un incremento del ~9,3%).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2, base Qwen2.5-7B) |
| Parametros totales | ~7.6B (base Qwen2.5-7B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 32.768 tokens (heredada de Qwen2.5-7B; no verificada en esta build) |
| Tipos de cuantizacion | NC5-UE-Pro: 2% edge FP16 sin recorte + bulk int4/4.64 bpw empaquetado; lm_head no cuantizado |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`model.nc5ue_pro.safetensors`) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen2.5-7B: un transformer decoder-only de aproximadamente 7.600 millones de parametros con atencion de grupo de consultas (GQA) y contexto nativo de 32.768 tokens. Esta build no reentrena pesos: parte de los pesos oficiales de Qwen/Qwen2.5-7B y aplica una transformacion de cuantizacion y empaquetado.

El metodo NC5-UE-Pro selecciona un 2% de pesos "edge" segun su magnitud (`|w|`) y los conserva en FP16 sin recortar (outlier super-weight retention = 1.0, es decir, 100% sin recortar). El 98% restante se empaqueta en torno a 4 bits, con una media de 4,646 bpw en las capas lineales. El resultado medido sobre la propuesta de perplexity (protocolo fp16, corpus fijo de 6 textos, 2.837 bytes UTF-8, RTN zero-shot, seleccion de edges por `|w| * activation_L2`) muestra PPL 41,75 frente a 38,18 de la FP16. Nota importante del autor: la seleccion de edges usada en la medicion (salience ponderada por activacion) difiere de la regla de empaquetado final (solo `|w|`), por lo que los pesos desplegados pueden diferir ligeramente de la corrida de PPL.

## Capacidades

- Generacion de texto conversacional multirrotacion, con la calidad y capacidades heredadas de Qwen2.5-7B.
- Razonamiento y matematicas de nivel 7B, limianas a las del base.
- Generacion de codigo y comprension de lenguaje natural multilingue (capacidades de Qwen2.5; los idiomas concretos de esta ficha no estan documentados).
- Soporte de tool calling / function calling como el base (no verificado especificamente en esta build).
- Capacidad de operar en flujos agenticos y razonamiento multietapa, segun tags del autor ("mcp").
- Etiquetas think heredadas del Qwen2.5-7B, si el propio base las usa; no confirmadas explicitamente en la model card.
- No anunciado: vision, audio ni modalidades adicionales.

## Casos de uso

- Despliegue en GPU consumer: cabe en tarjetas de 8-12 GB al usar el empaquetado de 4,64 bpw, lo que permite ejecutar un 7B competente en una RTX 3060 Ti/4060 o similar sin necesidad de hardware profesional.
- Fine-tuning ligero (LoRA/QLoRA): al partir de pesos cuantizados de bajo overhead, el modelo puede cargar en GPU de 16-24 GB para adaptacion de dominio o instruct.
- Asistentes conversacionales de contexto medio: el contexto heredado de Qwen2.5 (32k) permite dialogos multi-turno extensos, util en atencion al cliente o prototipos internos.
- Inferencia en servidores con un solo A16/A10 o L4: el formato safetensors permite carga directa con transformers sin conversiones manuales adicionales.
- Integracion en pipelines con MCP 2.0: el autor ofrece un gateway MCP y un benchmark de GPU, orientados a exposer el modelo como herramienta en flujos agenticos.
- Experimentacion en investigacion sobre cuantizacion: la build sirve como referencia reproducible de la metodologia NC5-UE-Pro (super-edges + bulk empaquetado) para estudiar el trade-off entre compresion y perdida.
- Prototipado low-cost en entornos de desarrollo: el modelo puede ser evaluado en Spaces o notebooks con poca VRAM.

## Benchmarks y rendimiento

Resultados publicados por el autor (protocolo: fp16, 6 textos fijos, 2.837 bytes, RTN zero-shot, 2% edges por `|w| * activation_L2`, lm_head sin cuantizar, NVIDIA A16):

| Regimen | bpw | PPL | BPB | Top-1 vs FP16 | Top-5 vs FP16 | KL vs FP16 |
|---|---:|---:|---:|---:|---:|---:|
| FP16 baseline | 16,00 | 38,18 | 1,398 | 100,0% | 100,0% | 0,000 |
| NC5_UE_Pro (4,64 bpw) | 4,64 | 41,75 | 1,432 | 84,9% | 97,6% | 0,146 |

Otros datos medidos: similitud coseno media 0,995265; retencion de outliers 1,0 (100%); reduccion de tamano 14,19 GB → 5,56 GB (2,55x). SHA-256: `e7baffc177c2ca8b6cbe9d8014a98e0dbdd5641b39a781eb436445026a63a939`. No hay datos de MMLU, HumanEval ni GSM8K para esta build.

## Requisitos de hardware

- VRAM estimada en inferencia: ~6-7 GB con la build NC5-UE-Pro en FP16 para los edges; si se cargan los 5,56 GB en VRAM mas overhead de activaciones, el pico esperable es de 7-8 GB para contexto corto.
- GPU recomendadas: NVIDIA A16 (usada por el autor para PPL), A10, L4, RTX 3090/4090, RTX 3060 12 GB.
- Cabe en GPU consumer: si, en GPUs con 8 GB o mas (RTX 3060 8GB/12GB, 4060 Ti 16GB, 3070/3080, 4070/4080/4090).
- Opciones de despliegue: transformers con safetensors (carga directa usando el conector `nc5_ue_pro_loader.py`), llama.cpp/vLLM solo si se convierte a GGUF previamente (no incluido); Ollama y TGI no se anuncian.
- Latencia y throughput: no disponibles; el autor no publica cifras. Referencia cualitativa: 423 tokens procesados en A16 en la corrida de PPL.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / cuantizacion | Licencia | Disponibilidad |
|---|---|---:|---|---|---|
| Qwen2.5-7B (base) | ~7.6B | 32.768 | safetensors FP16 (~14,2 GB) | Apache 2.0 | Hugging Face oficial |
| AEUPH/jinxai-qwen2.5-7b-nc5-ue-pro | ~7.6B | 32.768 (heredado) | safetensors 4,64 bpw (~5,56 GB) | Apache 2.0 | Hugging Face (AEUPH) |
| Llama 3.1 8B | ~8B | 128.000 | safetensors / GGUF | Llama 3.1 Community | Meta / Hugging Face |
| Mistral 7B v0.3 | ~7.2B | 32.768 | safetensors / GGUF | Apache 2.0 | Mistral / Hugging Face |

Rendimiento comparativo con Llama 3.1 8B y Mistral 7B v0.3 en benchmarks estandar: no disponible en la informacion proporcionada.

## Limitaciones y advertencias

- La medicion de PPL se hizo con seleccion de edges por salience de activacion, mientras que el empaquetado final usa solo `|w|`; los pesos publicados pueden diferir ligeramente de la corrida de PPL.
- Peruancia Top-1 de 84,9% frente a la FP16 indica una degradacion medible; aplicaciones sensibles a la exactitud palabra a palabra deberian validarse.
- El contexto de 32.768 tokens se hereda de Qwen2.5-7B, pero no se ha verificado en esta build cuantizada; la cuantizacion puede afectar la estabilidad en contextos muy largos.
- Los idiomas soportados no estan documentados por el autor.
- Riesgo de alucinacion propio de un 7B y posible incremento debido a la cuantizacion a 4,64 bpw.
- Licencia Apache 2.0 permite uso comercial, pero conviene conservar el aviso de licencia y revisar si el empaquetado impone patentes o restricciones adicionales (no declaradas).
- Requiere el loader `nc5_ue_pro_loader.py` para descomprimir los pesos empaquetados; no es un safetensors estandar directamente cargable por transformers sin ese adaptador.
- Modelo muy reciente (creado 2026-12-26) con 0 descargas y 0 likes: sin validacion de la comunidad.
- No hay resultados de benchmarks principales (MMLU, HumanEval, GSM8K) ni cifras de latencia/throughput.

## Enlaces

- Hugging Face: https://huggingface.co/AEUPH/jinxai-qwen2.5-7b-nc5-ue-pro
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B
- Space de agente interactivo: https://huggingface.co/spaces/AEUPH/jinxai-nc5-ue-pro-agent-studio
- Benchmarks GPU: https://mcp.dubwarz.live/benchmarks
- Gateway MCP 2.0: https://mcp.dubwarz.live/MCP
