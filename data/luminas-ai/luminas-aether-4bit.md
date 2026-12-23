# luminas-ai/Luminas-Aether-4bit

## Resumen

Luminas Aether 4bit es un modelo experimental de la organizacion luminas-ai, presentado como un Transformer recurrente con arquitectura MoE (mixture of experts) de clase 9B y capacidades multimodales. Segun la model card, se construye a partir del modelo base OxCoder-9B, del que conserva el MLP original y el codificador de vision, y anade 4 expertos por capa con enrutamiento Top-2, 4 pasos de refinamiento mediante adaptadores recurrentes y un checkpoint base cuantizado en 4 bits NF4.

La relevancia de esta publicacion es limitada y de caracter exploratorio: el propio autor advierte de forma explicita que los expertos y los adaptadores recurrentes son inicializaciones experimentales sin entrenar, y que la release no reclama especializacion de expertos ni mejoras en benchmarks. Se trata, por tanto, de una base estructural para experimentacion en arquitecturas hibridas MoE y recurrentes, no de un modelo listo para produccion.

El repositorio ocupa 8,1 GB y se distribuye en formato safetensors para la libreria transformers, pero requiere un cargador personalizado incluido en el propio repositorio (loader.py). No es compatible con GGUF ni con llama.cpp en su forma actual. La licencia no esta declarada en la informacion disponible, por lo que el uso comercial queda sin marco claro.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder con MoE (4 expertos por capa, Top-2) y adaptadores recurrentes (4 pasos de refinamiento); base OxCoder-9B |
| Parametros totales | Clase 9B (valor exacto no disponible) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 4 bits NF4 (checkpoint base); otras cuantizaciones no disponibles |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | safetensors (repo de 8,1 GB), requiere cargador personalizado de Transformers |

## Arquitectura y entrenamiento

El modelo parte de OxCoder-9B y conserva tanto el MLP base original como el codificador de vision, lo que le da soporte multimodal. Sobre esa base se anaden 32 capas de decoder con 4 expertos por capa y enrutamiento Top-2, junto con 4 pasos de refinamiento mediante adaptadores recurrentes, una estructura que combina dispersion computacional tipo MoE con procesamiento iterativo de la representacion.

El punto critico es que los expertos y los adaptadores recurrentes son inicializaciones experimentales sin entrenar. La model card lo indica de forma literal: esta release no reclama ni especializacion de los expertos ni mejora en benchmarks. No hay datos sobre volumen de tokens de entrenamiento, composicion del dataset, tecnicas de alineacion (RLHF, DPO) ni innovaciones de decodificacion. La cuantizacion a 4 bits NF4 parece aplicada al checkpoint base para reducir el peso del repositorio a 8,1 GB, coherente con un modelo de clase 9B mas los expertos adicionales.

## Capacidades

- Generacion de texto y razonamiento: capacidades heredadas del modelo base OxCoder-9B, no cuantificadas en la informacion disponible.
- Codigo: el nombre del modelo base (OxCoder) sugiere orientacion a codigo, aunque no se proporcionan evaluaciones que lo confirmen.
- Multimodalidad: incluye un codificador de vision preservado del modelo base, por lo que admite entrada de imagen en el diseno.
- Procesamiento recurrente: 4 pasos de refinamiento con adaptadores recurrentes (sin entrenar).
- Tool calling y function calling: no disponible como capacidad documentada.
- Agentes y razonamiento multi-paso: no disponible como capacidad documentada.
- Capacidades multilingues: no disponibles (idiomas no declarados).
- Modo de razonamiento extendido: no disponible.

## Casos de uso

- Investigacion en arquitecturas hibridas MoE y recurrentes: util como punto de partida para estudiar enrutamiento Top-2 con adaptadores recurrentes sobre una base solida, modificando el cargador y el entrenamiento de los expertos.
- Prototipado de pipelines multimodales en laboratorio: al conservar el codificador de vision, permite experimentar con entradas de imagen dentro de un entorno de investigacion controlado.
- Estudio comparativo de initializaciones de expertos: sirve como linea base para medir el efecto de distintas estrategias de inicializacion y entrenamiento de expertos antes de publicar checkpoints finales.
- Pruebas de integracion de cargadores personalizados de Transformers: el modelo exige loader.py, por lo que puede emplearse para validar dicho flujo de carga en infraestructura interna.
- Benchmarking de coste de cuantizacion NF4 en modelos MoE: permite medir el impacto de la cuantizacion a 4 bits sobre arquitecturas con expertos y adaptadores recurrentes.
- Docencia y experimentacion en optimizacion de memoria: por su tamano y formato (8,1 GB en safetensors), encaja en entornos academicos para ensenar carga de modelos cuantizados en transformers.

No se recomienda ningun caso de uso en produccion: la model card descarta explicitamente mejoras de rendimiento y no existe licencia declarada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card senala que esta release no reclama mejora de rendimiento ni especializacion de expertos.

## Requisitos de hardware

- VRAM estimada para inferencia: el repo pesa 8,1 GB en safetensors con cuantizacion NF4; no hay datos de VRAM en tiempo de ejecucion ni de parametros activos para estimarla con precision.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no confirmada; con 8,1 GB de pesos el modelo podria caber en GPUs de 16 GB o superiores si el pico de memoria en runtime no supera ese umbral, pero no hay datos que lo confirmen.
- Opciones de despliegue: requiere el cargador personalizado (loader.py) incluido en el repositorio; no es compatible con GGUF ni llama.cpp; vLLM, Ollama y TGI no estan documentados.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No hay modelos comparables identificados de forma fiable en la informacion disponible: se trata de una release experimental sin licencia, sin benchmarks y con un cargador propio.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Luminas Aether 4bit | Clase 9B (MoE + recurrentes) | No disponible | No publicado | No disponible | Hugging Face, cargador personalizado |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Los expertos MoE y los adaptadores recurrentes estan sin entrenar; el modelo no ofrece especializacion ni mejoras sobre la base.
- No apto para produccion: sin benchmarks, sin licencia declarada y con dependencia de un cargador no estandar.
- Riesgo de alucinacion no evaluado en la informacion disponible.
- Sesgos demograficos y linguisticos no documentados.
- Idiomas soportados no declarados, por lo que no puede garantizarse cobertura multilingue.
- Longitud de contexto no declarada; no sembrar cargas de trabajo con ventanas largas sin verificacion previa.
- Sin compatibilidad con GGUF, llama.cpp u otros runtimes estandar, lo que limita el desplegable.
- Restricciones de licencia para uso comercial: desconocidas; la ausencia de declaracion impide asumir permisos.

## Enlaces

- [Modelo en Hugging Face](https://huggingface.co/luminas-ai/Luminas-Aether-4bit)
- No se han encontrado otros enlaces (papers, blogs, repos o demos) en la informacion disponible.
