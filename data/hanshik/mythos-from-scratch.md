# Hanshik/mythos-from-scratch

## Resumen

Mythos-From-Scratch es un repositorio publicado por el usuario Hanshik en Hugging Face que contiene una implementación completa desde cero de un Transformer decoder-only denominado `MythosForCausalLM`, junto con una extensión multimodal any-to-any llamada `MythosOmniForAnyToAny`. No se distribuye como un modelo entrenado con pesos publicados, sino como un kit de arquitectura, tokenizador, scripts de entrenamiento en cuatro etapas y un cuaderno de Google Colab para generar los pesos. La licencia es Apache 2.0 y el pipeline declarado es any-to-any.

La arquitectura incorpora componentes modernos habituales en modelos recientes: RoPE, RMSNorm, SwiGLU, Grouped-Query Attention, QK-Norm y Z-Loss para estabilidad del entrenamiento, con presets que van desde 50 millones hasta 100 mil millones de parámetros. El repositorio incluye además un motor RAG, un motor de razonamiento con modos adaptativos de cómputo en inferencia (off, low, medium, high, ultra con Best-of-N) y exportación compacta a fp16, bf16 e int8.

La relevancia de esta ficha es limitada en términos de evaluación práctica: el repositorio no incluye pesos entrenados, no publica resultados de benchmarks, no declara idiomas soportados y registra cero descargas y cero likes en el momento de la consulta. Debe tratarse, por tanto, como material de referencia para construir y entrenar un modelo propio, no como un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (`MythosForCausalLM`) con extension multimodal any-to-any (`MythosOmniForAnyToAny`); RoPE, RMSNorm, SwiGLU, GQA, QK-Norm, Z-Loss |
| Parametros totales | Presets configurables de 50M a 100B (no se especifica un tamano concreto de pesos publicados) |
| Parametros activos | no disponible (no se declara variante MoE) |
| Longitud de contexto | no disponible (existe un token `<|context|>` en el tokenizador, sin valor numerico declarado) |
| Tipos de cuantizacion | fp16, bf16, int8 (via `export_compact.py`) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (incluye `omni_heads.safetensors` para las cabeceras multimodales) |

## Arquitectura y entrenamiento

El núcleo es un Transformer decoder-only escrito en PyTorch con atención de tipo Grouped-Query, normalización RMSNorm, activación SwiGLU y codificación posicional rotatoria (RoPE). Se añaden QK-Norm y Z-Loss como técnicas de estabilidad numérica durante el entrenamiento. La extensión `MythosOmniForAnyToAny` incorpora cabeceras multimodales para visión y audio, entrenadas conjuntamente con texto mediante `train_omni.py`, cuyos pesos se guardan en `omni_heads.safetensors`.

El pipeline de entrenamiento consta de cuatro etapas: preentrenamiento con DDP multi-GPU mediante `torchrun`, con schedule WSD y reanudación automática desde Google Drive; SFT enmascarado sobre trazas de razonamiento delimitadas por etiquetas think; alineamiento con Direct Preference Optimization (DPO); y entrenamiento conjunto any-to-any de visión, audio y texto. El tokenizador BPE personalizado incluye tokens especiales para modos de razonamiento (`<|think_low|>`, `<|think_medium|>`, `<|think_high|>`, `<|think_ultra|>`) y para contexto (`<|context|>`), además de tokens multimodales. No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset ni detalles del corpus utilizado.

## Capacidades

- Generación de texto autoregresiva mediante un Transformer decoder-only con presets de 50M a 100B parámetros.
- Razonamiento con modos adaptativos de cómputo en test-time: off, low, medium, high y ultra (Best-of-N), gestionados por `reasoning_engine.py`.
- Entrenamiento SFT sobre trazas de razonamiento delimitadas por etiquetas think, con enmascaramiento de la pérdida fuera de las trazas.
- Alineamiento por preferencias mediante DPO.
- Capacidades multimodales any-to-any declaradas (visión, audio y texto) a través de `MythosOmniForAnyToAny` y las cabeceras `omni_heads.safetensors`.
- Integración con RAG mediante `rag_engine.py`.
- Tokenizador BPE propio con tokens especiales para contexto y modos de pensamiento.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible explícitamente, aunque el motor de razonamiento con Best-of-N es un componente relacionado.
- Capacidades multilingües: no disponible.

## Casos de uso

- Investigación en arquitecturas Transformer: el repositorio permite reproducir desde cero un decoder-only con RoPE, GQA y SwiGLU, útil para estudiar el efecto de QK-Norm o Z-Loss en la estabilidad del entrenamiento a distintas escalas.
- Formación y docencia: los scripts `pretrain.py`, `sft_reasoning.py`, `dpo_align.py` y `train_omni.py` sirven como material didáctico para ilustrar un pipeline completo de cuatro etapas con DDP multi-GPU.
- Prototipado de modelos any-to-any: `train_omni.py` y `omni_heads.safetensors` permiten experimentar con cabeceras multimodales conjuntas de visión, audio y texto sobre un backbone propio.
- Experimentación con modos de razonamiento adaptativo: `reasoning_engine.py` permite comparar el coste y la calidad de las estrategias off, low, medium, high y ultra (Best-of-N) en tareas de razonamiento.
- Construcción de sistemas RAG: `rag_engine.py` facilita integrar recuperación aumentada sobre el modelo entrenado para dominios específicos con documentos propios.
- Despliegue de modelos pequeños en entornos con recursos limitados: los presets desde 50M permiten entrenar y exportar en fp16, bf16 o int8 modelos que caben en GPU de consumo para pruebas locales.
- Reentrenamiento sobre corpus propios: el tokenizador BPE personalizado y el pipeline de preentrenamiento con reanudación automática permiten adaptar el modelo a dominios verticales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma concreta; depende del preset elegido (50M a 100B) y de la cuantización (fp16, bf16, int8).
- GPU recomendadas: no disponibles. El preentrenamiento usa DDP multi-GPU con `torchrun`, y el repositorio incluye un cuaderno de Google Colab para ejecutar el entrenamiento en GPU.
- Viabilidad en GPU de consumo: los presets pequeños (50M y similares) son viables en GPU de consumo; los presets grandes no están cuantificados en la información disponible.
- Opciones de despliegue: el repositorio no menciona integraciones con vLLM, llama.cpp, Ollama o TGI. La exportación se realiza mediante `export_compact.py` a safetensors en fp16, bf16 e int8.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye resultados de benchmarks ni especificaciones de modelos comparables de la misma categoría.

## Limitaciones y advertencias

- El repositorio no publica pesos entrenados: contiene arquitectura, scripts y un cuaderno de Colab para generarlos. No es un modelo listo para usar en producción.
- Cero descargas y cero likes en el momento de la consulta, lo que impide validar su funcionamiento por parte de la comunidad.
- No se declaran idiomas soportados ni se especifica el número de tokens de entrenamiento ni la composición del dataset, lo que dificulta evaluar sesgos y calidad.
- No hay resultados de benchmarks publicados, por lo que no es posible comparar su rendimiento con alternativas.
- Riesgo de alucinación: no cuantificado en la información disponible; al ser pesos entrenados por el usuario, el riesgo dependerá del corpus y del pipeline aplicado.
- La licencia Apache 2.0 permite uso comercial, pero al no existir pesos publicados ni garantías del autor, el usuario asume la responsabilidad del entrenamiento y la validación.
- El uso de `custom_code` implica que la carga del modelo requiere confiar en el código del repositorio (`trust_remote_code`), con el riesgo de seguridad asociado.
- La fecha de creación indicada (2026-12-02) es posterior a la fecha habitual de consulta, lo que conviene verificar antes de tratarla como referencia temporal fiable.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Hanshik/mythos-from-scratch
