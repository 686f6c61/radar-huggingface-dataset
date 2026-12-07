# BTX24/Qwen3.5-0.8B-GSM8K-Shared-Looped-LoRA-q35_looplora_v2_pilot_r1-seed0

## Resumen

Qwen3.5-0.8B-GSM8K-Shared-Looped-LoRA-q35_looplora_v2_pilot_r1-seed0 es un adaptador experimental publicado por el usuario BTX24 sobre el modelo base Qwen/Qwen3.5-0.8B-Base. No se trata de un modelo completo con pesos propios, sino de un paquete de adaptadores LoRA y compuertas (gates) que se combinan con los pesos congelados del modelo base, que el cargador descarga por separado. El repositorio ocupa 0.0 GB, lo que confirma que solo contiene los tensores del adaptador y los scripts de reconstruccion.

El objetivo declarado en la model card es un ajuste supervisado (SFT) sobre el conjunto de datos GSM8K, orientado a mejorar el razonamiento aritmetico de un modelo base de muy pequeno tamano (0.8B parametros). La variante se etiqueta como "shared" y "looped", lo que sugiere un esquema de adaptadores compartidos entre capas y aplicados de forma iterativa, aunque la model card no detalla la implementacion interna.

Se trata de un experimento piloto (pilot_r1, seed 0) con cero descargas y cero likes en el momento de la consulta. Su relevancia es limitada para produccion: es interesante como referencia de investigacion sobre adaptadores de bajo rango en modelos pequenos para matematicas, pero no constituye un artefacto listo para despliegue sin trabajo adicional de integracion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA/gate sobre transformer decoder-only (Qwen3.5-0.8B-Base); esquema "shared" y "looped" segun el autor |
| Parametros totales | 0.8B en el modelo base; parametros del adaptador no disponibles |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo base Qwen3.5-0.8B-Base) |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; la cuantizacion depende del modelo base) |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador); requiere descarga del modelo base por el cargador |

## Arquitectura y entrenamiento

El artefacto es un bundle de adaptadores LoRA y compuertas que se aplica sobre Qwen/Qwen3.5-0.8B-Base, un transformer decoder-only de 0.8B parametros. La model card indica que los pesos base permanecen congelados y que la reconstruccion se realiza mediante `load_model.py`, lo que implica que el adaptador no es autonomo: necesita el checkpoint base y el script proporcionado para ensamblar el modelo final. La generacion debe hacerse con `use_cache=False`, un detalle relevante porque desactiva la cache KV y penaliza el throughput en inferencia autoregresiva.

El entrenamiento corresponde a una etapa de SFT sobre GSM8K (openai/gsm8k), complementada con datos de HuggingFaceFW/fineweb-edu segun los tags del repositorio. La model card no especifica el numero de tokens de entrenamiento, la composicion exacta del dataset, el rango de los adaptadores, el numero de capas afectadas ni si hubo etapas de RLHF o DPO. Tampoco se documenta la innovacion "looped" mas alla del nombre de la variante, por lo que no es posible verificar como se comparten o iteran los adaptadores entre capas.

## Capacidades

- Generacion de texto en ingles sobre la base de Qwen3.5-0.8B-Base.
- Razonamiento aritmetico de varios pasos, presumiblemente reforzado por el SFT en GSM8K, aunque no hay evaluacion publicada que lo confirme.
- Resolucion de problemas verbales de matematicas de nivel escolar (GSM8K) como dominio objetivo del ajuste.
- Soporte de tool calling: no disponible de forma explicita en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no documentado; el ajuste se limita a una etapa SFT.
- Capacidades multilingues: solo ingles declarado.
- Capacidades especiales (thinking mode, vision, audio): no disponibles.

## Casos de uso

- Investigacion sobre adaptadores LoRA en modelos pequenos: el bundle permite reproducir el experimento de SFT sobre GSM8K con la semilla 0 y comparar variantes "shared" frente a otras configuraciones del mismo autor.
- Prototipado de tutoria matematica en ingles: un modelo de 0.8B ajustado en GSM8K puede servir para generar explicaciones paso a paso de problemas aritmeticos en entornos de bajo coste, aceptando la perdida de calidad frente a modelos mayores.
- Evaluacion de tecnicas de comparticion de adaptadores: util para medir si el esquema "looped" reduce parametros del adaptador sin degradar la precision en tareas de razonamiento.
- Generacion de datos sinteticos de problemas matematicos: el modelo puede producir variantes de enunciados GSM8K para aumentar datasets de entrenamiento, con revision humana posterior.
- Baseline en benchmarks educativos: sirve como referencia de un modelo de 0.8B ajustado para comparar con versiones sin ajuste o con otros adaptadores.
- Docencia y demos de bajo consumo: al requerir solo el modelo base de 0.8B mas un adaptador pequeno, puede ejecutarse en hardware modesto para demostraciones de fine-tuning eficiente en clase.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base de 0.8B en fp16 requiere aproximadamente 1.6 GB solo para pesos; en cuantizacion de 8 bits alrededor de 0.8-1 GB y en 4 bits alrededor de 0.5-0.6 GB, mas overhead de activaciones y cache. Al usar `use_cache=False`, el consumo de memoria por cache KV se elimina, pero el coste computacional por token aumenta.
- GPU recomendadas: cualquier GPU consumer con 4 GB o mas de VRAM es suficiente para el modelo base en fp16; una RTX 3060, RTX 4060 o superior permite margen amplio. Para entrenamiento o ajuste adicional, se recomienda una RTX 4090 o una A100/H100 si se escala el lote.
- Cabe en GPU consumer: si, practicamente en cualquier GPU moderna con 4 GB o mas.
- Opciones de despliegue: el autor proporciona `load_model.py` y `requirements.txt` con soporte de PyTorch CPU/CUDA; no se documenta integracion con vLLM, llama.cpp, Ollama o TGI, y la exigencia de `use_cache=False` complica el uso con servidores de inferencia estandar.
- Latencia y throughput estimados: no disponibles; la desactivacion de la cache KV reduce el throughput respecto a una generacion convencional.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen3.5-0.8B-GSM8K-Shared-Looped-LoRA (este) | 0.8B base + adaptador | no disponible | apache-2.0 | Hugging Face, 0 descargas | Adaptador experimental, requiere script de carga |
| Qwen/Qwen3.5-0.8B-Base | 0.8B | no disponible | no disponible en la informacion | Hugging Face | Modelo base sin ajuste en GSM8K |
| Otros ajustes GSM8K sobre modelos pequenos | variable | variable | variable | Hugging Face | No se dispone de datos concretos en la informacion proporcionada |

## Limitaciones y advertencias

- Artefacto experimental: cero descargas y cero likes, sin validacion externa conocida.
- No es autonomo: requiere el modelo base Qwen3.5-0.8B-Base y el script `load_model.py` para reconstruirse; no funciona como checkpoint estandar de `transformers`.
- Generacion con `use_cache=False`: penaliza el rendimiento en inferencia y complica el despliegue en servidores optimizados.
- Solo ingles declarado; no hay soporte multilingue documentado.
- Riesgo de alucinacion elevado en razonamiento matematico: un modelo de 0.8B tiene capacidad limitada para cadenas aritmeticas largas, y no hay benchmarks que cuantifiquen la mejora real del ajuste.
- Sin documentacion de sesgos, datos de entrenamiento detallados ni evaluaciones de seguridad.
- Licencia apache-2.0 permisiva para uso comercial, pero la ausencia de garantias y de evaluacion hace recomendable no usarlo en produccion sin validacion propia.
- La model card no detalla el rango LoRA, el numero de capas adaptadas ni el esquema "looped", lo que dificulta la reproducibilidad del experimento.

## Enlaces

- Hugging Face: https://huggingface.co/BTX24/Qwen3.5-0.8B-GSM8K-Shared-Looped-LoRA-q35_looplora_v2_pilot_r1-seed0
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B-Base
- Dataset GSM8K: https://huggingface.co/datasets/openai/gsm8k
- Dataset FineWeb-Edu: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
