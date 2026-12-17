# bisectgroup/NovoMolGen_qwen3_5m_smiles_atomwise_e3aafff3

## Resumen
NovoMolGen_qwen3_5m_smiles_atomwise_e3aafff3 es un punto de control preentrenado de un modelo de lenguaje químico (chemical language model) desarrollado por bisectgroup, orientado a la generación de moléculas representadas como cadenas SMILES. Emplea la arquitectura Qwen3 con aproximadamente 4,76 millones de parámetros totales (d_model = 192), lo que lo sitúa en la categoría de modelos muy pequeños, diseñados para tareas específicas de química computacional en lugar de uso generalista.

El modelo se ha entrenado bajo parametrización de actualización máxima (muP, maximal-update parameterization) con ancho base d_base = 384, lo que exige aplicar un multiplicador de lectura (logit_mult = 384 / d_model = 2) para muestrear correctamente. La nomenclatura "smiles_atomwise" sugiere un enfoque de tokenización a nivel de átomo sobre cadenas SMILES. Su relevancia radica en que permite explorar generación molecular con un modelo de huella mínima (repo de 0,5 GB), desplegable en hardware muy modesto, y con licencia Apache 2.0 permisiva para uso comercial.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer tipo Qwen3 (familia qwen3), con parametrización muP |
| Parámetros totales | 4.755.840 (aproximadamente 4,76 M) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (pesos en safetensors; cuantizaciones GGUF/otros no documentadas) |
| Idiomas soportados | no disponible (modelo orientado a SMILES, no a lenguaje natural) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento
El modelo sigue la arquitectura Qwen3, un transformer decoder-only, configurado con una dimensión de modelo d_model = 192 y 4,76 M de parámetros totales. El entrenamiento se realizó bajo maximal-update parameterization (muP) con ancho base d_base = 384, un esquema que permite transferir hiperparámetros óptimos entre anchos de modelo. Como consecuencia, la lectura de logits requiere escalado: logits = raw_logits × (384 / d_model) = raw_logits × 2 para este checkpoint.

La model card indica que el modelo es un checkpoint preentrenado de la familia NovoMolGen, especializado en generación molecular a partir de representaciones SMILES con tokenización a nivel de átomo (atomwise). No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron fases de RLHF o DPO. Tampoco se documentan innovaciones adicionales como decodificación especulativa o atención lineal.

## Capacidades
- Generación de texto especializado en cadenas SMILES (representaciones lineales de moléculas).
- Generación molecular atomwise: construcción de moléculas token a token a nivel de átomo.
- Modelado de lenguaje químico: predicción de la siguiente unidad (átomo o token SMILES) en una secuencia.
- Inferencia compatible con la librería transformers y con text-generation-inference (según tags del Hub).
- Compatibilidad con endpoints (tag endpoints_compatible).
- No se documentan capacidades de tool calling, function calling, razonamiento multi-paso, agentes, visión, audio ni modo de pensamiento (thinking).

## Casos de uso
- Generación de bibliotecas moleculares virtuales: muestrear SMILES válidos para cribado virtual en descubrimiento de fármacos, aprovechando que el modelo está entrenado específicamente sobre representaciones químicas y su tamaño reducido permite generar miles de candidatos por segundo en una GPU de consumo.
- Filtrado y priorización de candidatos: usar el modelo como generador de moléculas condicionadas por prefijos SMILES (scaffold-based generation) para explorar derivados de un esqueleto conocido en pipelines de química médica.
- Aumento de datos para modelos predictivos de propiedades: generar moléculas sintéticas para ampliar datasets de entrenamiento de modelos QSAR/QSPR, dado que el checkpoint es pequeño y desplegable en entornos con recursos limitados.
- Prototipado en investigación académica: experimentar con parametrización muP y tokenización atomwise en un modelo de 4,76 M de parámetros, útil para estudios de escalado de modelos químicos.
- Integración en entornos educativos: demostrar generación molecular en notebooks o CPUs/GPUs modestas, gracias al reducido tamaño del checkpoint (repo de 0,5 GB).
- Servicio de generación vía API compatible con TGI: desplegar el modelo detrás de text-generation-inference para exponer un endpoint de generación de SMILES a aplicaciones internas de quimioinformática.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: inferior a 1 GB en precisión completa (fp32, aproximadamente 19 MB de pesos) y menos aún en fp16/bf16; el tamaño del repo (0,5 GB) incluye probablemente ficheros auxiliares y tokenizador.
- GPU recomendadas: cualquier GPU moderna, incluidas RTX 3060, RTX 4090, A100 o H100; también es viable en CPU para inferencia por lotes pequeños.
- Cabe en cualquier GPU de consumo actual e incluso en GPUs integradas con suficiente memoria.
- Opciones de despliegue: transformers (con la función load_novomolgen del repositorio del autor para aplicar el escalado muP), text-generation-inference (tag text-generation-inference), endpoints compatibles. No se documenta soporte para llama.cpp, Ollama ni vLLM.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares
No se dispone de datos de benchmarks ni de modelos comparables documentados en la información proporcionada. Como referencia estructural, el checkpoint pertenece a la familia NovoMolGen de bisectgroup basada en Qwen3; no se han encontrado en la información disponible otros checkpoints de la misma familia ni alternativas de generación molecular con los que comparar parámetros, contexto, rendimiento o licencia.

## Limitaciones y advertencias
- Escalado muP obligatorio: no se debe muestrear directamente con AutoModelForCausalLM sin aplicar el multiplicador logit_mult = 384 / d_model = 2; de lo contrario, la temperatura efectiva de los logits será incorrecta. Hay que cargar el modelo mediante load_novomolgen del repositorio del autor.
- Tamaño muy reducido (4,76 M de parámetros): la capacidad de modelado químico es limitada en comparación con modelos de cientos de millones o miles de millones de parámetros; es esperable una tasa de validez SMILES inferior a la de modelos más grandes.
- Riesgo de generar SMILES inválidos o moléculas químicamente inestables; se recomienda validación posterior con RDKit u otras herramientas de quimioinformática.
- No se documentan sesgos conocidos ni limitaciones idiomáticas, pero el modelo no está orientado a lenguaje natural.
- Licencia Apache 2.0: permite uso comercial con atribución, sin restricciones copyleft.
- No se documentan longitudes de contexto, datos de entrenamiento ni evaluaciones de seguridad; para producción conviene realizar una validación exhaustiva propia.
- El modelo se ha publicado recientemente (creado en noviembre de 2026 según metadatos) y cuenta con muy poca tracción (50 descargas, 0 likes), por lo que la comunidad y el soporte son limitados.

## Enlaces
- Hugging Face: https://huggingface.co/bisectgroup/NovoMolGen_qwen3_5m_smiles_atomwise_e3aafff3
