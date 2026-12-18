# mobbitxt/RPBizkit-Gemma4-v2-26B-A4B-oQ4e

## Resumen

RPBizkit-Gemma4-v2-26B-A4B-oQ4e es una cuantización de precisión mixta del modelo base RicardoEstep/RPBizkit-Gemma4-v2-26B-A4B, un modelo de la familia Gemma 4 con arquitectura MoE (26B de parámetros totales y 4B activos, según la nomenclatura del identificador). El checkpoint ha sido generado por el usuario mobbitxt mediante la herramienta oQ (oMLX v0.8.6rc2), que aplica cuantización mixta por capas en lugar de una cuantización uniforme a 4 bits.

La relevancia de esta variante radica en su formato optimizado para Apple Silicon (librería MLX) y en su estrategia de cuantización selectiva: mantiene el 88,5% de los pesos lógicos en 4 bits pero conserva capas críticas en 5, 8 bits y BF16, logrando un promedio efectivo de 5,043 bits por peso con un almacenamiento total de 15,151 GiB (16,268 GB). Esto permite ejecutar un modelo de 25,8B parámetros lógicos en hardware con memoria unificada moderada, a costa de una pérdida de precisión menor que una cuantización 4-bit homogénea.

El modelo se distribuye bajo licencia Apache 2.0, con 24 descargas registradas y sin métricas de rendimiento publicadas en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts), familia Gemma 4, según nomenclatura del ID; detalles internos no disponibles |
| Parametros totales | 25,806B lógicos (25,236B en el modelo de lenguaje + 0,570B en visión) |
| Parametros activos | 4B (según nomenclatura A4B del identificador; no verificado en la model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Mixta: affine 4-bit (grupo 64), affine 5-bit (grupo 64), affine 8-bit (grupo 64) y BF16; promedio efectivo 5,043 bits/peso |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX (safetensors), cuantización oQ de oMLX v0.8.6rc2 |

## Arquitectura y entrenamiento

El modelo base pertenece a la familia Gemma 4 y, según el identificador "26B-A4B", emplea una arquitectura de mezcla de expertos con 26B de parámetros totales y aproximadamente 4B activos por token. La model card no documenta el número de expertos, la estrategia de enrutamiento, la longitud de contexto nativa ni el proceso de entrenamiento (tokens, composición del dataset, RLHF/DPO). Tampoco se especifican innovaciones técnicas del modelo base.

La contribución específica de esta variante es la cuantización mixta realizada con oQ (oMLX v0.8.6rc2), que asigna precisión de forma no uniforme según la sensibilidad de cada tensor:

| Formato de almacenamiento | Pesos lógicos | Proporción | Almacenamiento | Bits/peso efectivos |
|---|---|---|---|---|
| Affine 4-bit, grupo 64 | 22,838B | 88,499% | 11,964 GiB | 4,50 |
| Affine 5-bit, grupo 64 | 0,738B | 2,861% | 0,473 GiB | 5,50 |
| Affine 8-bit, grupo 64 | 1,649B | 6,389% | 1,631 GiB | 8,50 |
| BF16 | 0,581B | 2,252% | 1,082 GiB | 16,00 |
| **Total** | **25,806B** | **100%** | **15,151 GiB** | **5,043** |

El desglose por componente muestra 25,236B lógicos en el modelo de lenguaje (15,129 GB / 14,090 GiB) y 0,570B en el módulo de visión (1,139 GB / 1,061 GiB), lo que confirma que el modelo base tiene capacidad multimodal de entrada visual.

## Capacidades

- Generación de texto y razonamiento en el modelo de lenguaje base.
- Procesamiento de imágenes: el checkpoint incluye un componente de visión de 0,570B parámetros lógicos.
- Capacidad de mezcla de expertos con activación dispersa (4B activos sobre 26B totales), lo que reduce el coste computacional por token.
- Capacidades de código, matemáticas, tool calling y agentes: no disponibles en la información proporcionada; deben verificarse en la model card del modelo base.
- Soporte multilingüe: no disponible.
- Ejecución nativa en Apple Silicon mediante MLX.

## Casos de uso

- Inferencia local en Mac con memoria unificada: el checkpoint ocupa 15,151 GiB en disco y está formateado para MLX, por lo que puede cargarse en equipos Apple Silicon con 32 GB o más de memoria unificada, permitiendo ejecutar un modelo de 25,8B parámetros lógicos sin GPU dedicada.
- Prototipado de aplicaciones multimodales en local: el componente de visión (0,570B parámetros) permite experimentar con entrada de imagen y texto en un entorno de desarrollo sin depender de APIs externas.
- Evaluación de técnicas de cuantización mixta: el checkpoint sirve como caso de estudio reproducible de la estrategia oQ, con desglose completo de bits por tensor para comparar calidad frente a cuantizaciones 4-bit homogéneas.
- Desarrollo de asistentes con activación dispersa: al activar solo ~4B parámetros por token, el modelo es adecuado para prototipos de asistentes conversacionales en hardware de consumo donde el throughput importa más que la calidad máxima.
- Investigación en eficiencia de modelos MoE: la combinación de arquitectura MoE y cuantización mixta permite estudiar el impacto de la precisión selectiva en capas de enrutamiento y atención.
- Despliegue en pipelines de CI para pruebas de regresión de modelos: el tamaño reducido (16,3 GB) frente al modelo base en BF16 facilita almacenar y versionar el checkpoint en infraestructura de pruebas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card únicamente documenta la distribución de bits y el almacenamiento del checkpoint, sin métricas de calidad (MMLU, HumanEval, GSM8K u otras) ni comparaciones con el modelo base sin cuantizar.

## Requisitos de hardware

- VRAM/memoria unificada estimada para inferencia: el checkpoint pesa 15,151 GiB en disco; se requiere al menos esa cantidad más overhead de KV cache y activaciones, por lo que 24 GB es el mínimo práctico y 32 GB o más es recomendable.
- GPU recomendadas: Apple Silicon con memoria unificada (M-series con 32 GB o superior), dado que el formato es MLX. No hay soporte documentado para CUDA en esta variante.
- GPU de consumo: no cabe en GPUs consumer con 16 GB o menos; en RTX 4090 (24 GB) requeriría conversión desde MLX a otro formato, no documentada.
- Opciones de despliegue: MLX (librería declarada en el checkpoint) y oMLX. No se documenta compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Formato |
|---|---|---|---|---|---|
| RPBizkit-Gemma4-v2-26B-A4B-oQ4e | 25,806B lógicos (4B activos) | no disponible | Mixta 4/5/8-bit + BF16 (5,043 bits/peso) | Apache 2.0 | MLX safetensors |
| RicardoEstep/RPBizkit-Gemma4-v2-26B-A4B (base) | 26B (4B activos) | no disponible | Sin cuantizar (presumiblemente BF16) | no disponible | no disponible |
| Otras variantes Gemma 4 cuantizadas | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento ni de otros checkpoints comparables en la información proporcionada, por lo que la comparativa se limita a parámetros, formato y licencia.

## Limitaciones y advertencias

- La cuantización mixta introduce pérdida de precisión frente al modelo base; no hay benchmarks publicados que cuantifiquen esa degradación.
- El formato MLX limita el despliegue a hardware Apple Silicon; no hay convertidores documentados a GGUF u otros formatos.
- No se documentan idiomas soportados, longitud de contexto ni capacidades de tool calling, lo que impide garantizar su idoneidad en producción sin evaluación previa.
- El recuento de parámetros no está verificado y no debe inferirse el tamaño de pesos ni la VRAM a partir del identificador "26B-A4B".
- Licencia Apache 2.0: permite uso comercial, pero se recomienda revisar las condiciones del modelo base (RicardoEstep/RPBizkit-Gemma4-v2-26B-A4B), cuya licencia no figura en la información disponible.
- Riesgo de alucinación y sesgos: no evaluados en esta variante; deben medirse antes de cualquier despliegue.
- El checkpoint tiene solo 24 descargas y 0 likes, sin validación comunitaria ni informes de calidad.

## Enlaces

- Hugging Face: https://huggingface.co/mobbitxt/RPBizkit-Gemma4-v2-26B-A4B-oQ4e
- Modelo base: https://huggingface.co/RicardoEstep/RPBizkit-Gemma4-v2-26B-A4B
- Herramienta de cuantización oQ (oMLX): https://github.com/jundot/omlx
