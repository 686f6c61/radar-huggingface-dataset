# ma-xu/Harmony-SD3.5M

## Resumen

Harmony-SD3.5M es un conjunto de adaptadores LoRA (rango 32, alpha 64, proyectadas de atención) entrenados sobre Stable Diffusion 3.5 Medium mediante Harmony, un método de aprendizaje por refuerzo multi-recompensa sin pesos de ventaja uniformes, descrito en el artículo *Harmony without Uniformity: Towards Weight-Free Multi-Reward Reinforcement Learning* (arXiv:2612.11922). El autor es Xu Ma (ma-xu) y el repositorio contiene seis subcarpetas, cada una con el modelo EMA tras 500 iteraciones de una ejecución concreta de la Tabla 2 del artículo (semilla 42).

El modelo resuelve un problema específico de post-entrenamiento de modelos de difusión: optimizar simultáneamente varias recompensas (OCR, PickScore, HPSv3, CLIPScore) sin colapsar hacia una única métrica. Los checkpoints se dividen entre tareas de renderizado de texto (prompts con texto legible) y prompts generales, y entre los algoritmos DiffusionNFT y Flow-GRPO-Fast. Todos los entrenamientos y evaluaciones se realizaron a 512 × 512 y sin CFG (guidance scale 1).

El interés práctico inmediato es que estos LoRA se pueden cargar sobre el transformer de SD3.5 Medium con PEFT y Diffusers sin modificar los pesos base, lo que reduce el coste de almacenamiento (el repositorio completo ocupa 0,5 GB) y permite aplicar el ajuste por refuerzo a un pipeline de generación texto-imagen ya existente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre el transformer de Stable Diffusion 3.5 Medium (modelo de difusión MMDiT) |
| Parametros totales | No disponible (adaptadores LoRA de rango 32 sobre proyectadas de atención del transformer base) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo texto-imagen; depende del codificador de texto de SD3.5 Medium) |
| Tipos de cuantizacion | No disponible (los pesos se distribuyen en safetensors; la cuantización depende del pipeline base) |
| Idiomas soportados | No disponible |
| Licencia | stabilityai-ai-community (derivado de Stable Diffusion 3.5 Medium) |
| Formato de pesos | safetensors (adaptadores PEFT/LoRA) |

## Arquitectura y entrenamiento

Los adaptadores son LoRA de rango 32 y alpha 64 aplicados a las proyecciones de atención del transformer de Stable Diffusion 3.5 Medium. Se entrenaron con el método Harmony, que calcula ventajas multi-recompensa sin pesos aprendidos, sobre dos algoritmos: DiffusionNFT y Flow-GRPO-Fast. Cada subcarpeta corresponde al modelo EMA tras 500 iteraciones de una ejecución con semilla 42.

Las ejecuciones de renderizado de texto usan cuatro recompensas (OCR, PickScore, HPSv3 y CLIPScore); las de prompts generales usan tres (PickScore, HPSv3 y CLIPScore). Cada iteración emplea 48 prompts × 24 imágenes a 512 × 512, y todo el entrenamiento y la evaluación se realizan sin CFG (guidance scale 1). La variante Harmony-λ impone una restricción de OCR medio ≥ 0,92. Las recompensas de evaluación retenidas (no usadas en entrenamiento) son OCR-VL, ImageReward, Aesthetic y UnifiedReward.

## Capacidades

- Generación de imágenes texto-a-imagen a 512 × 512 mediante Stable Diffusion 3.5 Medium con los adaptadores LoRA cargados.
- Renderizado de texto legible en imágenes: los checkpoints `ocr_*` están optimizados para prompts que contienen texto (por ejemplo, carteles, rótulos, letreros).
- Generación general de imágenes: los checkpoints `general_*` optimizan calidad estética y alineación con el prompt sin sesgo específico hacia texto.
- Optimización multi-objetivo: el ajuste equilibra simultáneamente fidelidad al prompt (PickScore, CLIPScore), estética (HPSv3) y legibilidad de texto (OCR).
- Compatibilidad con el pipeline `StableDiffusion3Pipeline` de Diffusers y con PEFT (`PeftModel.from_pretrained` sobre `pipe.transformer`).
- Inferencia sin CFG (guidance scale 1), lo que reduce el coste computacional frente a la generación con guidance.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades de audio o visión; es un modelo exclusivamente texto-imagen.

## Casos de uso

- Generación de rótulos y carteles con texto legible: usando los checkpoints `ocr_diffusionnft` o `ocr_flowgrpofast`, el modelo produce imágenes donde el texto del prompt (por ejemplo, "OPEN 24 HOURS") aparece correctamente renderizado, gracias a la recompensa OCR durante el entrenamiento.
- Diseño de señalética y mockups comerciales: los adaptadores `ocr_*` permiten generar letreros, etiquetas y banners con texto controlado a 512 × 512, integrables en pipelines de diseño automatizado.
- Generación de imágenes generales de alta estética: los checkpoints `general_*` optimizan PickScore y HPSv3, adecuados para ilustraciones, fondos y material visual sin requisitos de texto.
- Investigación en RL para difusión: los seis checkpoints permiten reproducir y comparar DiffusionNFT frente a Flow-GRPO-Fast con y sin la restricción λ, usando el código del repositorio (`t2i/sample.py` y `t2i/eval/`).
- Evaluación comparativa de recompensas: el conjunto facilita medir el efecto de Harmony frente a Weighted Sum y GDPO en las métricas retenidas (OCR-VL, ImageReward, Aesthetic, UnifiedReward).
- Prototipado ligero en producción: al ser LoRA de 0,5 GB, se puede desplegar sobre un pipeline SD3.5 Medium existente sin duplicar el modelo base, aplicando el ajuste por refuerzo en entornos con VRAM limitada.
- Generación sin CFG para reducir latencia: los checkpoints están entrenados para funcionar con guidance scale 1, lo que elimina la doble pasada del clasificador y reduce el coste por imagen.

## Benchmarks y rendimiento

El artículo reporta el rango medio sobre todas las recompensas (nueve en renderizado de texto, siete en prompts generales), promediado sobre las últimas cinco evaluaciones; menor es mejor.

| Metodo | Texto, DiffusionNFT | Texto, Flow-GRPO-Fast | General, DiffusionNFT | General, Flow-GRPO-Fast |
|---|---:|---:|---:|---:|
| Weighted Sum | 4.56 | 5.78 | 3.43 | 3.29 |
| GDPO | 2.89 | 3.17 | 2.43 | 2.57 |
| Harmony | 2.33 | 2.94 | 2.00 | 1.86 |
| Harmony-λ | 3.44 | 3.50 | – | – |

Harmony obtiene el mejor rango medio en las cuatro configuraciones. Harmony-λ, con restricción de OCR medio ≥ 0,92, empeora el rango medio respecto a Harmony pero garantiza un umbral mínimo de legibilidad de texto. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible, al no tratarse de un modelo de lenguaje.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; depende del pipeline base Stable Diffusion 3.5 Medium en float16 y de la resolución (512 × 512 en la evaluación del artículo).
- GPU recomendadas: no disponible en la información proporcionada. El ejemplo de uso emplea `torch.float16` y `pipe.to("cuda")`.
- Compatibilidad con GPU de consumo: no confirmada en la información disponible; el modelo base SD3.5 Medium y los LoRA de 0,5 GB son el factor determinante.
- Opciones de despliegue: Diffusers (`StableDiffusion3Pipeline`) con PEFT (`PeftModel.from_pretrained` sobre `pipe.transformer`), según el ejemplo de la model card. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a un modelo de difusión).
- Latencia y throughput: no disponibles. La inferencia de ejemplo usa 40 pasos y guidance scale 1,0 (sin CFG).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Harmony-SD3.5M (este) | LoRA rango 32 sobre SD3.5 Medium | No disponible | Mejor rango medio que Weighted Sum y GDPO en las cuatro configuraciones del artículo | stabilityai-ai-community | Hugging Face (ma-xu/Harmony-SD3.5M) |
| Stable Diffusion 3.5 Medium (base) | No disponible en la información | No disponible | Sin post-entrenamiento RL; referencia base | stabilityai-ai-community | Hugging Face (stabilityai/stable-diffusion-3.5-medium) |
| Weighted Sum (método del artículo) | Mismo esquema LoRA | No disponible | Rango medio 3,29–5,78 | No disponible | Código en github.com/ma-xu/Harmony |
| GDPO (método del artículo) | Mismo esquema LoRA | No disponible | Rango medio 2,43–3,17 | No disponible | Código en github.com/ma-xu/Harmony |

No se dispone de datos de otros adaptadores LoRA públicos comparables en la información proporcionada.

## Limitaciones y advertencias

- Licencia: los pesos son derivados de Stable Diffusion 3.5 Medium y siguen la Stability AI Community License; es necesario revisar sus restricciones para uso comercial.
- Entrenamiento y evaluación a 512 × 512: no hay garantía de que el ajuste por refuerzo generalice a otras resoluciones.
- Entrenado y evaluado sin CFG (guidance scale 1): el uso con guidance scale distinto de 1 puede degradar el rendimiento esperado.
- Riesgo de alucinación visual y de texto: aunque los checkpoints `ocr_*` mejoran la legibilidad, la recompensa OCR no garantiza texto correcto en todos los casos; Harmony-λ impone un umbral medio ≥ 0,92, no un mínimo por imagen.
- Sesgos: no se documentan sesgos específicos en la información disponible; al heredar el modelo base, arrastra los sesgos de SD3.5 Medium.
- Idiomas: no disponibles; el comportamiento multilingüe del renderizado de texto no está documentado.
- Solo texto-a-imagen: no soporta tool calling, agentes ni otras modalidades.
- Repositorio con 0 descargas y 1 like en el momento de la consulta: ecosistema y soporte comunitario limitados.
- Las variantes `general_*` no cubren la restricción λ (marcada como "–" en la tabla del artículo).

## Enlaces

- Hugging Face: https://huggingface.co/ma-xu/Harmony-SD3.5M
- Modelo base: https://huggingface.co/stabilityai/stable-diffusion-3.5-medium
- Licencia del modelo base: https://huggingface.co/stabilityai/stable-diffusion-3.5-medium/blob/main/LICENSE.md
- Artículo (arXiv): https://arxiv.org/abs/2612.11922
- Página del proyecto: https://ma-xu.github.io/Harmony/
- Código: https://github.com/ma-xu/Harmony
