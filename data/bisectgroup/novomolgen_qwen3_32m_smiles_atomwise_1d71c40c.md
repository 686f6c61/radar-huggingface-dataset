# bisectgroup/NovoMolGen_qwen3_32m_smiles_atomwise_1d71c40c

## Resumen

NovoMolGen_qwen3_32m_smiles_atomwise_1d71c40c es un checkpoint preentrenado de un modelo de lenguaje químico de la familia NovoMolGen, desarrollado por bisectgroup. Se basa en la arquitectura Qwen3 y está especializado en generación de moléculas representadas como cadenas SMILES, con un enfoque de tokenización atomwise (token a nivel de átomo) y modelado unidimensional. El modelo cuenta con 31.928.064 parámetros totales y un ancho oculto (`d_model`) de 384.

El modelo se ha entrenado bajo parametrización de actualización máxima (muP, maximal-update parameterization) con ancho base `d_base = 384`, una técnica que permite transferir hiperparámetros entre anchos de modelo distintos sin reajuste. Su relevancia radica en que forma parte de una familia escalable de modelos químicos donde el mismo conjunto de hiperparámetros es reutilizable a distintos tamaños, facilitando la experimentación sistemática en generación molecular.

La licencia es Apache 2.0 y el repositorio ocupa aproximadamente 0,1 GB en formato safetensors, lo que lo hace ligero y desplegable en hardware modesto. No obstante, requiere aplicar correctamente el escalado de lectura muP para obtener logits con la temperatura efectiva correcta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen3) |
| Parametros totales | 31.928.064 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de dominio quimico, no de lenguaje natural) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura Qwen3, un transformer decoder-only con atención completa estándar, configurado con un ancho de modelo `d_model = 384`. La tokenización es atomwise, es decir, los átomos individuales de la molécula se representan como tokens, lo que permite un modelado unidimensional de la estructura molecular a partir de representaciones SMILES.

El entrenamiento se realizó bajo parametrización muP (maximal-update parameterization) con ancho base `d_base = 384`. Bajo esta parametrización, los logits en bruto deben multiplicarse por el factor `logit_mult = 384 / d_model`. Para este checkpoint concreto, `d_model = 384`, por lo que `logit_mult = 1`. La model card advierte explícitamente de que no se debe muestrear directamente con `AutoModelForCausalLM` sin aplicar el multiplicador de lectura muP, ya que en anchos distintos de 384 la temperatura efectiva de los logits sería incorrecta. Se recomienda cargar el modelo mediante la función `load_novomolgen`, que instala automáticamente el hook de escalado de lectura muP.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO.

## Capacidades

- Generación de moléculas en representación SMILES mediante modelado autorregresivo token a token.
- Modelado atomwise: cada átomo se trata como una unidad de token, lo que permite generar estructuras moleculares con control a nivel atómico.
- Generación de texto condicionada a un prefijo SMILES (dado un fragmento inicial, completar la molécula).
- Compatible con la librería transformers y con text-generation-inference (TGI) y endpoints compatibles según los tags del Hub.
- Entrenado bajo muP, lo que facilita la transferencia de hiperparámetros entre distintos tamaños de la familia NovoMolGen.
- No se dispone de información sobre soporte de tool calling, agentes, razonamiento multi-paso ni capacidades multilingües en lenguaje natural.

## Casos de uso

- Generación de librerías moleculares para cribado virtual: el modelo puede muestrear moléculas SMILES válidas de forma autorregresiva para construir librerías combinatorias que alimenten pipelines de docking o cribado in silico, aprovechando su tokenización atomwise para controlar la composición atómica.
- Optimización de leads en descubrimiento de fármacos: dado un prefijo SMILES que representa un fragmento activo conocido, el modelo completa la estructura para explorar análogos, lo que permite generar variantes de un compuesto líder en fases tempranas de diseño.
- Aumento de datos para modelos predictivos de propiedades: se pueden generar grandes volúmenes de moléculas sintéticas para preentrenar o aumentar datasets de modelos de predicción de propiedades (solubilidad, toxicidad, afinidad), reduciendo la dependencia de datos experimentales escasos.
- Exploración de espacio químico en investigación académica: por su tamaño reducido (32M parámetros) y licencia Apache 2.0, es adecuado para experimentos reproducibles en entornos académicos con recursos limitados, incluyendo estudios de escalado bajo muP.
- Integración en pipelines de generación condicionada: al cargarse mediante `load_novomolgen` con el hook muP, puede integrarse en flujos de generación condicionada por prefijo dentro de frameworks de transformers y TGI para servir moléculas vía API.
- Prototipado de modelos químicos de lenguaje: sirve como punto de partida para fine-tuning en tareas específicas de química computacional (generación de scaffolds, enumeración de derivados) gracias a su licencia permisiva y tamaño manejable.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 31,9M parámetros en fp32 (aproximadamente 128 MB de pesos) o fp16 (aproximadamente 64 MB), el modelo cabe holgadamente en cualquier GPU consumer; la VRAM adicional depende del tamaño de lote y de la longitud de secuencia, no disponible.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) es suficiente; también puede ejecutarse en CPU para inferencia de baja latencia.
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU con al menos 1-2 GB de VRAM libre, y también en CPU.
- Opciones de despliegue: transformers (con `load_novomolgen` para el hook muP), text-generation-inference (TGI) y endpoints compatibles según los tags del Hub. No se indica soporte explícito de llama.cpp, Ollama ni vLLM.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. La familia NovoMolGen incluye presumiblemente otros checkpoints con distintos anchos `d_model`, pero no se detallan en la información disponible.

## Limitaciones y advertencias

- Riesgo de generar SMILES inválidos: como modelo generativo autorregresivo, puede producir cadenas SMILES sintácticamente incorrectas o químicamente inestables; es necesario validar con herramientas como RDKit antes de usar las moléculas generadas.
- Advertencia crítica de muP: no se debe muestrear directamente con `AutoModelForCausalLM` sin aplicar el multiplicador de lectura muP (`logit_mult = 384 / d_model`). En este checkpoint `logit_mult = 1`, pero cargar sin el hook puede romper la reproducibilidad si se reutiliza el código con otros anchos. Se debe usar `load_novomolgen`.
- Sesgos de dominio: el modelo está entrenado exclusivamente en datos químicos (SMILES); no es un modelo de lenguaje natural y no debe usarse para tareas de texto general.
- Idiomas: no disponible; no aplica en el sentido habitual al ser un modelo de dominio químico.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificación y redistribución con atribución; no obstante, el uso en producción farmacéutica debe acompañarse de validación experimental.
- Longitud de contexto no disponible: se desconoce la ventana máxima, lo que limita la generación de moléculas muy grandes (macromoléculas, polímeros).
- Caveat de producción: el modelo es un checkpoint preentrenado sin fine-tuning específico documentado; para tareas concretas puede requerir ajuste adicional.

## Enlaces

- Hugging Face: https://huggingface.co/bisectgroup/NovoMolGen_qwen3_32m_smiles_atomwise_1d71c40c
