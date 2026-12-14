# Jialuo21/Imago-4B

## Resumen

Imago-4B es un modelo de generacion de imagenes texto-a-imagen desarrollado por Jialuo Li y el grupo SHI-Labs, presentado en el paper "Unlocking Compositional Visual Generation via Reinforcement Learning" (arXiv:2612.16496). Se trata de un ajuste fino completo (full-parameter) mediante aprendizaje por refuerzo del modelo base FLUX.2-klein-base-4B de Black Forest Labs, un transformer de difusion (DiT) de aproximadamente 3.875 millones de parametros.

El modelo aborda el problema de la generacion visual composicional: la capacidad de respetar relaciones espaciales, atributos multiples y composiciones complejas en una sola imagen. En lugar de recurrir a ajuste supervisado o a RLHF clasico, los autores aplican un algoritmo de RL sobre difusion (DiffusionNFT) con muestreo en arbol, sin classifier-free guidance ni penalizacion KL, usando como recompensa un modelo zero-shot (Qwen3.5-9B ProbScore).

Es relevante porque demuestra que el RL post-entrenamiento puede mejorar de forma medible la fidelidad composicional de un DiT de 4B sin aumentar el tamano del modelo, con incrementos notables en benchmarks de composicion como T2I-CompBench, T2I-CoReBench o SpatialGenEval. El repositorio contiene unicamente los pesos del transformer ajustado, que deben cargarse sobre el pipeline base Flux2KleinPipeline.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DiT (Diffusion Transformer), derivada de FLUX.2-klein-base-4B |
| Parametros totales | 3.875.544.576 (~3,88 mil millones) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo texto-a-imagen, no aplica ventana de contexto de texto) |
| Tipos de cuantizacion | no disponible en la informacion proporcionada; pesos publicados en bfloat16 |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (diffusion_pytorch_model.safetensors + config.json) |
| Libreria | diffusers |
| Tamano del repositorio | 16,1 GB |
| Modelo base | black-forest-labs/FLUX.2-klein-base-4B |
| Pipeline | text-to-image |

## Arquitectura y entrenamiento

La arquitectura es un Diffusion Transformer (DiT) heredado de FLUX.2-klein-base-4B, con aproximadamente 3,88 mil millones de parametros. El repositorio publica exclusivamente los pesos del transformer ajustado, que se integran en el pipeline Flux2KleinPipeline de diffusers junto con el resto de componentes del modelo base (VAE, text encoder, scheduler).

El entrenamiento es un post-entrenamiento por refuerzo de parametros completos. La recompensa proviene de un modelo zero-shot Qwen3.5-9B ProbScore. El curriculum es en dos etapas secuenciales: 500 pasos sobre Imago-Short y otros 500 pasos sobre Imago-Long. El algoritmo es DiffusionNFT con Tree Sampling (t en [0,8, 1,0]), DAVE (bloque 14/25) y NormReg (beta = 0,07), con learning rate de 1e-6, sin classifier-free guidance y sin penalizacion KL. No se detalla en la informacion disponible el volumen de tokens ni la composicion del dataset de entrenamiento.

## Capacidades

- Generacion de imagenes texto-a-imagen de alta fidelidad a partir de prompts descriptivos.
- Razonamiento composicional: respeto de relaciones espaciales, atributos multiples y combinaciones de objetos, reforzado explicitamente mediante RL.
- Soporte de multiples estilos artisticos y relaciones de aspecto (la model card menciona de 21:9 a 9:21).
- Generacion condicionada por semilla (generator con seed manual) y control de pasos de inferencia y guidance scale.
- No se documentan capacidades de edicion de imagen, inpainting, vision o audio en la informacion disponible.
- No se documenta soporte de tool calling, function calling ni comportamiento de agente (no aplica a un modelo texto-a-imagen).
- Soporte multilingue: no disponible.

## Casos de uso

- Generacion de ilustracion editorial: el modelo permite crear imagenes con composiciones complejas (varios objetos, relaciones espaciales y atributos) a partir de descripciones textuales, util para portadas y articulos donde la fidelidad al prompt es critica.
- Prototipado de conceptos de producto: generar variaciones de un objeto descrito con detalle (materiales, iluminacion, entorno) para exploracion de diseno antes de producir renders definitivos.
- Creacion de assets para videojuegos: producir arte conceptual y elementos de escenario en relaciones de aspecto amplias (21:9) o verticales (9:21) segun el formato del juego.
- Marketing y redes sociales: generar imagenes con formatos adaptados a cada plataforma, usando la misma semilla y prompt para mantener coherencia visual entre variantes.
- Investigacion en generacion composicional: servir como punto de partida o baseline para experimentos de RL sobre modelos de difusion, dado que el codigo de entrenamiento y la infraestructura de evaluacion (ImgEval) son publicos.
- Evaluacion comparativa de modelos T2I: integrar el modelo en pipelines de evaluacion automatizada (T2I-CompBench, TIIF-Bench, LPD-Bench) para medir mejoras de composicion frente al modelo base.
- Generacion de material didactico o divulgativo: crear imagenes explicativas con multiples elementos y relaciones espaciales claras para articulos y presentaciones.

## Benchmarks y rendimiento

Resultados publicados en la model card, evaluados con juez Kimi-K2.6:

| Modelo | Mean | T2I-CompBench | TIIF-Bench | SpatialGenEval | T2I-CoReBench | LPD-Bench | Arena-T2I-Hard | LongBench-T2I | DrawBench PickScore |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Imago-4B | 82,7 | 4,09 | 84,7 | 80,9 | 88,7 | 93,0 | 80,0 | 3,50 | 22,8 |
| FLUX.2-Klein-Base (4B) | 73,8 | 3,84 | 77,1 | 71,6 | 77,2 | 88,8 | 67,7 | 2,88 | 22,4 |

La mejora media es de 8,9 puntos sobre el modelo base, con las mayores ganancias en Arena-T2I-Hard (+12,3), T2I-CoReBench (+11,5) y SpatialGenEval (+9,3).

## Requisitos de hardware

- VRAM estimada para inferencia: con pesos en bfloat16 (~7,75 GB solo el transformer) mas el resto del pipeline FLUX.2-klein (VAE, text encoder), se estima un consumo en torno a 16-24 GB de VRAM; no se proporciona una cifra oficial en la informacion disponible.
- GPU recomendadas: A100 (40/80 GB), H100, L40S o RTX 4090 (24 GB) para ejecucion comoda en bfloat16.
- Cabe en GPU de consumo: previsiblemente en RTX 4090 (24 GB) y RTX 3090 (24 GB); en GPUs de 16 GB podria requerir cuantizacion o offloading, aunque no se documentan variantes cuantizadas.
- Opciones de despliegue: diffusers (Flux2KleinPipeline), con posibilidad de usar vLLM u otros backends de difusion si soportan la arquitectura FLUX.2-klein; llama.cpp/Ollama no aplican a modelos de difusion de este tipo.
- Latencia y throughput: no disponibles. La configuracion de ejemplo usa 50 pasos de inferencia, guidance scale 4,0 y resolucion 1024x1024.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (Mean) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Imago-4B | ~3,88 B | no aplica | 82,7 | no disponible | Hugging Face (Jialuo21/Imago-4B) |
| FLUX.2-Klein-Base-4B | ~3,88 B | no aplica | 73,8 | no disponible | Hugging Face (black-forest-labs) |
| Otros modelos T2I de tamano similar | no disponible | no aplica | no disponible | no disponible | no disponible |

La comparativa directa disponible se limita al modelo base, ya que la informacion proporcionada no incluye resultados de otros modelos T2I de tamano comparable.

## Limitaciones y advertencias

- La licencia no esta indicada en la informacion disponible; antes de uso comercial es imprescindible verificar la licencia del modelo base FLUX.2-klein-base-4B y la del ajuste.
- El repositorio contiene solo los pesos del transformer; es necesario descargar el pipeline base completo, lo que incrementa el espacio en disco y los requisitos de memoria.
- Riesgo de alucinacion visual: como todo modelo generativo, puede producir elementos no solicitados o interpretar de forma incorrecta prompts ambiguos.
- El rendimiento composicional se ha medido con un juez automatico (Kimi-K2.6); los resultados pueden no correlacionar perfectamente con la percepcion humana.
- No se documentan sesgos conocidos, cobertura idiomatica ni limitaciones de contexto; se desconoce el comportamiento con prompts en castellano.
- El ajuste por RL puede haber especializado el modelo hacia las distribuciones de los benchmarks de entrenamiento (Imago-Short e Imago-Long), con posible perdida de generalidad en dominios no cubiertos.
- No hay garantias de soporte a largo plazo: el modelo tiene pocas descargas (111) y cero likes en el momento de la consulta.

## Enlaces

- Hugging Face: https://huggingface.co/Jialuo21/Imago-4B
- Paper (arXiv:2612.16496): https://arxiv.org/abs/2612.16496
- Pagina del proyecto: https://jialuo-li.github.io/Imago-Web/
- Codigo de entrenamiento: https://github.com/SHI-Labs/Imago
- Infraestructura de evaluacion (ImgEval): https://github.com/SHI-Labs/ImgEval
- Coleccion HF: https://huggingface.co/collections/shi-labs/imago
- Modelo base: https://huggingface.co/black-forest-labs/FLUX.2-klein-base-4B
