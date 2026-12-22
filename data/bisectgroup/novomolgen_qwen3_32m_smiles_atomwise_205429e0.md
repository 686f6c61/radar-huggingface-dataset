# bisectgroup/NovoMolGen_qwen3_32m_smiles_atomwise_205429e0

## Resumen

NovoMolGen es un modelo de lenguaje químico preentrenado de la familia Qwen3, desarrollado por bisectgroup, especializado en generación de moléculas representadas como cadenas SMILES. Con 31,9 millones de parámetros totales, es un modelo compacto orientado a la generación de estructuras moleculares válidas mediante decodificación autorregresiva de texto.

El checkpoint concreto, `NovoMolGen_qwen3_32m_smiles_atomwise_205429e0`, está entrenado bajo parametrización de actualización máxima (muP) con ancho base `d_base = 384`. Para este checkpoint, donde `d_model = 384`, el multiplicador de lectura muP es `logit_mult = 384 / 384 = 1`, por lo que la escala de logits es la unidad, pero el autor advierte explícitamente de que debe cargarse mediante la utilidad `load_novomolgen` para instalar el hook de escalado muP correctamente.

Su relevancia radica en que aplica una arquitectura transformer moderna (Qwen3) a un dominio científico concreto (química computacional), con licencia Apache 2.0, lo que facilita su integración en pipelines de descubrimiento de fármacos y materiales. El modelo está pensado para ser reutilizado como base de partida o ajuste fino en tareas de generación molecular.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen3), parametrización muP con `d_base = 384` |
| Parametros totales | 31.928.064 (aproximadamente 31,9 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (dominio: representaciones SMILES de moléculas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura transformer decoder-only de la familia Qwen3 con 31,9 millones de parámetros y un ancho de modelo `d_model = 384`. Está entrenado bajo maximal-update parameterization (muP), una técnica que permite transferir hiperparámetros óptimos entre distintos anchos de modelo y que en este caso aplica un factor de escala en la lectura de logits de `384 / d_model`. Para este checkpoint concreto, al coincidir `d_model` con `d_base`, el factor es 1, pero el autor insiste en cargar el modelo con `load_novomolgen` para garantizar la consistencia del hook de escalado si el checkpoint se reutiliza o se compara con otros anchos.

El modelo está especializado en generación de moléculas en formato SMILES mediante el tag `smiles_atomwise`, lo que sugiere un entrenamiento orientado a la generación token a token de representaciones atómicas de moléculas. No se dispone en la información proporcionada de detalles sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron etapas de RLHF o DPO. Tampoco se documentan innovaciones adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto autorregresiva especializada en cadenas SMILES de moléculas.
- Generación molecular atomwise (construcción token a token de representaciones atómicas).
- Modelo base preentrenado, apto para ajuste fino en tareas químicas específicas.
- Compatibilidad con la librería `transformers` y con text-generation-inference (tag `text-generation-inference`).
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- Capacidad multilingüe general: no disponible; el dominio efectivo es químico.
- Soporte de tool calling, agentes, visión o audio: no disponible en la información proporcionada.
- Modo de razonamiento extendido (etiquetas think): no documentado en la información disponible.

## Casos de uso

- Generación de librerías moleculares virtuales: el modelo puede muestrear cadenas SMILES de forma autorregresiva para construir colecciones de moléculas candidatas que después se filtran por propiedades fisicoquímicas con RDKit u otras herramientas, acelerando el cribado virtual en descubrimiento de fármacos.
- Ajuste fino para quimioinformática específica: al ser un checkpoint preentrenado de 31,9 M de parámetros con licencia Apache 2.0, puede reentrenarse con datasets propietarios de moléculas de una empresa o laboratorio para adaptar la distribución generativa a una familia química concreta.
- Generación condicionada por prefijos estructurales: al ser un modelo de lenguaje sobre SMILES, puede completar fragmentos o esqueletos moleculares dados como prefijo, útil en estrategias de optimización de leads donde se fija un núcleo y se generan decoraciones.
- Prototipado rápido en entornos con recursos limitados: con 31,9 M de parámetros, el modelo cabe en GPU de consumo y permite experimentar con generación molecular en estaciones de trabajo sin infraestructura de alto rendimiento.
- Integración en pipelines de CI de química computacional: gracias a la compatibilidad con `transformers` y text-generation-inference, puede desplegarse como servicio de generación molecular dentro de flujos automatizados de evaluación de candidatos.
- Investigación en parametrización muP: el checkpoint sirve como caso de estudio reproducible para validar técnicas de escalado de hiperparámetros en modelos de dominio científico, dado que el autor documenta explícitamente el factor de lectura y la utilidad de carga.
- Generación de datos sintéticos para entrenamiento: puede utilizarse para aumentar datasets de moléculas etiquetadas, generando estructuras adicionales que luego se validan y etiquetan con oráculos químicos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precisión completa (fp32): aproximadamente 128 MB para los pesos (31,9 M × 4 bytes), más overhead de activaciones y caché KV; en la práctica, menos de 1 GB en GPU.
- VRAM estimada en fp16/bf16: aproximadamente 64 MB para los pesos, más overhead; cabe holgadamente en cualquier GPU con más de 1 GB.
- GPU recomendadas: cualquier GPU moderna con soporte CUDA, incluidas RTX 3060, RTX 4090, A100 o H100; el modelo es lo bastante pequeño como para no requerir aceleradores de datacenter.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU de consumo con al menos 2 GB de VRAM, e incluso en CPU para inferencia por lotes pequeños.
- Opciones de despliegue: `transformers` (carga mediante `load_novomolgen` según el autor), text-generation-inference (tag `text-generation-inference`), y endpoints compatibles (tag `endpoints_compatible`). No se documenta soporte explícito de llama.cpp, Ollama o vLLM en la información disponible.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se dispone en la información proporcionada de datos de benchmarks ni de especificaciones de modelos comparables de la misma categoría (modelos de lenguaje químicos especializados en SMILES de tamaño similar). Se indica "no disponible".

## Limitaciones y advertencias

- El autor advierte explícitamente de que no debe muestrearse directamente con `AutoModelForCausalLM` o `AutoModelForSeq2SeqLM` sin aplicar el multiplicador de lectura muP (`logit_mult = 384 / d_model`), ya que en anchos distintos de 384 la temperatura efectiva de los logits sería incorrecta. Debe cargarse siempre mediante `load_novomolgen`.
- Riesgo de generación de SMILES inválidos: como todo modelo generativo sobre representaciones textuales de moléculas, puede producir cadenas que no correspondan a estructuras químicamente válidas; se recomienda validación con RDKit u oráculos equivalentes.
- Sesgos de dominio: al estar especializado en SMILES, su utilidad fuera de química computacional es limitada; no hay información sobre cobertura de espacios químicos concretos (orgánica, inorgánica, farmacéutica).
- Longitud de contexto no documentada: se desconoce la ventana máxima soportada, lo que afecta al diseño de tareas que requieran prefijos largos o generación de moléculas grandes.
- Idiomas soportados no disponibles: no se documenta comportamiento multilingüe general; el dominio efectivo es químico.
- Licencia Apache 2.0: permite uso comercial, modificación y redistribución con atribución y avisos de licencia; no obstante, el usuario debe verificar el cumplimiento de la licencia de Qwen3 subyacente si aplica.
- Repositorio con muy poca tracción (1 descarga, 0 likes en el momento de la consulta) y creado en 2026-12-22, lo que implica ausencia de validación comunitaria y de evidencia pública de robustez en producción.
- El tamaño del repositorio (1,9 GB) es notablemente superior al esperado para 31,9 M de parámetros en safetensors, lo que sugiere la presencia de artefactos adicionales (posiblemente checkpoints múltiples o ficheros auxiliares) no documentados en la model card.

## Enlaces

- Hugging Face: https://huggingface.co/bisectgroup/NovoMolGen_qwen3_32m_smiles_atomwise_205429e0
- Repositorio del autor en Hugging Face (bisectgroup): https://huggingface.co/bisectgroup
- No se han encontrado en la información proporcionada enlaces adicionales a papers, blogs, repositorios de código o demos.
