# bisectgroup/NovoMolGen_t5gemma_0_5m_smiles_atomwise_37ee644e

## Resumen

NovoMolGen es una familia de modelos de lenguaje químico preentrenados por bisectgroup, construidos sobre la arquitectura t5gemma (encoder-decoder de tipo T5 con inicialización Gemma 2), orientados a la generación de moléculas representadas como cadenas SMILES. Este checkpoint concreto, `NovoMolGen_t5gemma_0_5m_smiles_atomwise_37ee644e`, es una variante de muy pequeño tamaño (485.248 parámetros totales según los metadatos del Hub) entrenada con tokenización atomwise de SMILES.

Su relevancia radica en el uso de parametrización muP (maximal-update parameterization) con ancho base `d_base = 384`, lo que permite escalar la anchura del modelo sin reajustar hiperparámetros de optimización y aplicar un factor de escala en el readout (`logit_mult = 384 / d_model`). Para este checkpoint, con `d_model = 64`, el multiplicador es 6, un detalle crítico para que la temperatura efectiva de muestreo sea correcta.

El modelo se publica bajo licencia Apache 2.0 y está pensado como punto de partida para experimentación en generación molecular y química computacional, no como un modelo de propósito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | t5gemma (encoder-decoder Transformer, inicialización Gemma 2) |
| Parametros totales | 485.248 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (dominio químico: SMILES) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura t5gemma, una variante de T5 que inicializa el encoder y el decoder a partir de pesos de Gemma 2, combinando el paradigma encoder-decoder clásico con representaciones preentrenadas de un modelo decoder-only moderno. En este checkpoint la anchura del modelo es `d_model = 64`, lo que explica el reducido número de parámetros (485.248).

El entrenamiento se realiza bajo parametrización muP con ancho base `d_base = 384`. Bajo muP, el readout de logits debe escalarse por `384 / d_model`; en este caso `logit_mult = 6`. La model card advierte explícitamente de que no se debe muestrear directamente con `AutoModelForCausalLM` o `AutoModelForSeq2SeqLM` sin aplicar este multiplicador, ya que la temperatura efectiva sería incorrecta. Se recomienda cargar el modelo mediante `load_novomolgen`, que instala automáticamente el hook de escalado del readout muP.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO.

## Capacidades

- Generación de moléculas en representación SMILES con tokenización atomwise.
- Modelado de lenguaje químico en dominio específico (text2text-generation).
- Compatible con la librería `transformers` y con endpoints de inferencia (`endpoints_compatible`).
- Integración con el ecosistema NovoMolGen mediante la función `load_novomolgen`.
- Soporte de parametrización muP para escalado de anchura sin reajuste de hiperparámetros.
- No se documentan capacidades de tool calling, agentes, visión, audio ni multilingüismo general.

## Casos de uso

- Generación de librerías moleculares virtuales: el modelo puede muestrear cadenas SMILES válidas para construir conjuntos de moléculas candidatas en cribado virtual, aprovechando su entrenamiento específico en tokenización atomwise.
- Filtrado y priorización en descubrimiento de fármacos: como modelo de lenguaje químico, puede puntuar o completar SMILES parciales para explorar el espacio químico alrededor de scaffolds conocidos.
- Aumento de datos en química computacional: generación de variantes moleculares sintéticas para ampliar datasets de entrenamiento de modelos predictivos de propiedades (QSAR, ADMET).
- Experimentación académica con muP: por su tamaño reducido (485.248 parámetros) y su configuración muP explícita, es adecuado como banco de pruebas para estudiar escalado de anchura y transferencia de hiperparámetros en modelos químicos.
- Prototipado de pipelines de generación molecular: integrable en `transformers` para validar flujos de tokenización SMILES, decodificación y evaluación de validez química antes de escalar a checkpoints mayores de la familia NovoMolGen.
- Investigación en representaciones atomwise: útil para comparar tokenización atomwise frente a otras tokenizaciones de SMILES en tareas de generación y reconstrucción molecular.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 dado el tamaño de 485.248 parámetros; cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM (GTX 1050, RTX 3060, RTX 4090, A100, H100); el modelo no requiere hardware de datacenter.
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU moderna e incluso en CPU.
- Opciones de despliegue: `transformers` con `load_novomolgen` (recomendado por la model card); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones detalladas de modelos comparables en la información proporcionada. Como referencia estructural, la familia NovoMolGen incluye checkpoints de distinta anchura entrenados bajo el mismo esquema muP (`d_base = 384`), pero no se aportan métricas para compararlos entre sí.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| NovoMolGen_t5gemma_0_5m_smiles_atomwise_37ee644e | 485.248 | no disponible | apache-2.0 | Hugging Face |
| Otros checkpoints NovoMolGen | no disponible | no disponible | no disponible | no disponible |
| Alternativas de generación molecular | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- **Escalado muP obligatorio**: muestrear con `AutoModelForCausalLM` o `AutoModelForSeq2SeqLM` sin aplicar `logit_mult = 384 / d_model = 6` produce logits con temperatura efectiva incorrecta. Es imprescindible usar `load_novomolgen`.
- **Tamaño muy reducido**: con 485.248 parámetros y `d_model = 64`, la capacidad expresiva es limitada; no debe esperarse calidad de generación comparable a modelos químicos de mayor escala.
- **Dominio restringido**: el modelo está entrenado para SMILES con tokenización atomwise; no es un modelo de propósito general ni multilingüe.
- **Riesgo de alucinación química**: como modelo generativo, puede producir SMILES sintácticamente inválidos o moléculas químicamente inestables; se requiere validación con herramientas de quimioinformática (p. ej. RDKit) antes de cualquier uso downstream.
- **Sesgos**: no se documentan análisis de sesgo ni de cobertura del espacio químico del dataset de entrenamiento.
- **Licencia**: Apache 2.0 permite uso comercial, pero el autor no ofrece garantías ni soporte; el modelo se publica con 0 descargas y 0 likes en el momento de la consulta.
- **Documentación incompleta**: no se especifican longitud de contexto, dataset de entrenamiento, ni procedimiento de evaluación.

## Enlaces

- Hugging Face: https://huggingface.co/bisectgroup/NovoMolGen_t5gemma_0_5m_smiles_atomwise_37ee644e
