# bisectgroup/NovoMolGen_t5gemma_5m_smiles_atomwise_e02f2ed9

## Resumen

NovoMolGen es un modelo de lenguaje químico basado en la arquitectura t5gemma, desarrollado por bisectgroup, especializado en la generación de moléculas representadas en notación SMILES. Con 4.855.040 parámetros totales, se trata de un checkpoint compacto de tipo encoder-decoder orientado a text2text-generation, entrenado específicamente para tareas de química computacional y generación molecular.

El modelo emplea parametrización muP (maximal-update parameterization) con una anchura base de 384, lo que implica que la escala de los logits debe ajustarse mediante el multiplicador `logit_mult = 384 / d_model`. Para este checkpoint, con `d_model = 160`, el multiplicador es 2.4. Este detalle es crítico para la inferencia correcta, ya que muestrear directamente con las clases estándar de transformers sin aplicar el escalado produce temperaturas efectivas incorrectas.

Su relevancia radica en su carácter ligero (0.2 GB de tamaño de repositorio) y su licencia Apache 2.0, que facilita su integración en pipelines de descubrimiento de fármacos y generación molecular de forma abierta, siempre que se respete el procedimiento de carga específico de NovoMolGen.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | t5gemma (encoder-decoder transformer) |
| Parametros totales | 4.855.040 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (dominio quimico: SMILES) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura t5gemma, una variante de transformer encoder-decoder, configurada con una anchura de modelo (`d_model`) de 160. Se ha entrenado bajo parametrización muP (maximal-update parameterization) con anchura base `d_base = 384`, lo que permite transferir hiperparámetros entre escalas de anchura. El checkpoint corresponde a la variante "atomwise" con representación SMILES y un identificador de experimento e02f2ed9.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF o DPO. La única innovación técnica documentada es el escalado de lectura muP: los logits deben multiplicarse por `384 / d_model` (2.4 en este caso) para obtener temperaturas efectivas correctas. La carga mediante `load_novomolgen` instala automáticamente este hook de escalado.

## Capacidades

- Generación de moléculas en notación SMILES a partir de texto o representaciones de entrada (text2text-generation).
- Modelado de lenguaje químico en el dominio molecular, orientado a la generación de estructuras válidas.
- Soporte de la parametrización muP con escalado de logits automático mediante la utilidad `load_novomolgen`.
- Compatibilidad con la librería transformers y con endpoints compatibles.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión, audio ni multilingüismo general.

## Casos de uso

- Generación de moléculas candidatas en descubrimiento de fármacos: el modelo produce cadenas SMILES a partir de prompts de texto, adecuado para explorar espacios químicos en fases tempranas de diseño.
- Filtrado y enriquecimiento de bibliotecas químicas: se puede usar para generar variantes estructurales de compuestos existentes y ampliar librerías virtuales antes de cribado virtual.
- Integración en pipelines de quimioinformática: al cargarse con `load_novomolgen` y ser compatible con transformers, se integra en flujos automatizados de generación y validación de SMILES con RDKit.
- Prototipado rápido en entornos con recursos limitados: sus ~4,85 M de parámetros y 0,2 GB de repositorio permiten ejecución en GPU de consumo y en CPU para experimentos exploratorios.
- Investigación en modelado de lenguaje químico: sirve como checkpoint base para fine-tuning en tareas específicas como generación condicionada por propiedades o edición molecular.
- Evaluación de técnicas muP en dominios científicos: el modelo ejemplifica la aplicación de parametrización muP a modelos pequeños de dominio químico, útil para estudios de escalado y transferencia de hiperparámetros.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precisión completa (fp32) dado el tamaño de ~4,85 M de parámetros; en fp16/bf16 aproximadamente la mitad.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM; cabe en GPUs de consumo como RTX 3060, RTX 4090 o incluso en CPU.
- Cabe en consumer GPU: sí, en prácticamente cualquier GPU moderna.
- Opciones de despliegue: transformers (con carga mediante `load_novomolgen`), endpoints compatibles; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. El modelo pertenece a la categoría de modelos de lenguaje químico para generación molecular en SMILES, pero no se han facilitado datos de alternativas para comparar parámetros, contexto, rendimiento o licencia.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles.
- Riesgo de alucinación: como modelo generativo de SMILES, puede producir cadenas sintácticamente inválidas o estructuras químicamente inestables; se recomienda validación con herramientas como RDKit.
- Limitaciones de contexto o idioma: no se documenta longitud de contexto ni idiomas soportados; el dominio es exclusivamente químico (SMILES).
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero debe respetarse la atribución y el aviso de licencia.
- Caveat crítico para producción: no se debe muestrear directamente con `AutoModelForCausalLM` o `AutoModelForSeq2SeqLM` sin aplicar el multiplicador muP `logit_mult = 384 / d_model = 2.4`; de lo contrario, la temperatura efectiva será incorrecta. Es obligatorio cargar mediante `load_novomolgen`.
- El modelo tiene 0 descargas y 0 likes en el Hub en el momento de la consulta, lo que indica ausencia de validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/bisectgroup/NovoMolGen_t5gemma_5m_smiles_atomwise_e02f2ed9
