# Mia-AiLab/NemoChonk-Flash-422B-A24B-Preview-FITQ2-3.5bpw

## Resumen

NemoChonk-Flash-422B-A24B-Preview-FITQ2-3.5bpw es una cuantizacion de 3,5 bits por peso (FITQ2) del modelo base mistralai/NemoChonk-Flash-422B-A24B-Preview, publicada por Mia-AiLab. El modelo base es un Mixture of Experts (MoE) de Mistral AI con 422.000 millones de parametros totales y 24.000 millones activos por token, orientado a tareas multimodales y de razonamiento de gran escala. La cuantizacion reduce el peso en disco a 182,6 GB, lo que permite desplegar un modelo de esta categoria en infraestructuras con menos VRAM de la que exigiria el checkpoint en precision completa.

La relevancia de esta ficha radica en que ofrece una via practica para servir un MoE de 422B en entornos de produccion con GPUs de 80 GB o inferiores mediante cuantizacion agresiva, manteniendo el modelo base intacto en cuanto a arquitectura y capacidades. El acceso al repositorio esta restringido (gated) y sujeto a la licencia mistral-5-ecosystem-open-weight-license.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (mistral_large5) |
| Parametros totales | 422.000 millones (modelo base); 51.556.447.493 parametros en los pesos del repo cuantizado |
| Parametros activos | 24.000 millones (A24B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FITQ2, 3,5 bits por peso (bpw) |
| Idiomas soportados | no disponible |
| Licencia | mistral-5-ecosystem-open-weight-license |
| Formato de pesos | safetensors (libreria fitq) |

## Arquitectura y entrenamiento

El modelo base emplea una arquitectura Mixture of Experts de tipo mistral_large5, con 422B de parametros totales y 24B activos por token, lo que reduce el coste computacional por inferencia frente a un modelo denso del mismo tamano. La etiqueta de multimodalidad indica soporte de entradas que no son solo texto, aunque el detalle de las modalidades concretas no esta disponible en la informacion proporcionada.

Esta variante es una cuantizacion post-entrenamiento realizada con la libreria FITQ (FITQ2) a 3,5 bits por peso. No se dispone de informacion sobre el dataset de entrenamiento del modelo base, el numero de tokens, ni sobre si se aplicaron tecnicas de RLHF o DPO. Tampoco hay datos sobre innovaciones tecnicas especificas (decodificacion especulativa, atencion lineal, etc.) en la informacion disponible.

## Capacidades

- Generacion de texto y razonamiento de gran escala, heredados del modelo base MoE de 422B.
- Capacidades multimodales segun la etiqueta "multimodality" del repositorio; el detalle de modalidades concretas no esta disponible.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible.
- Modo de razonamiento extendido (etiquetas think): no disponible.
- Capacidades de codigo y matematicas: no disponible explicitamente, aunque esperables en un modelo de esta categoria.

## Casos de uso

- Inferencia de un MoE de 422B en GPUs de 80 GB: la cuantizacion a 3,5 bpw reduce el peso a 182,6 GB, permitiendo servir el modelo en un nodo con 3-4 GPUs A100/H100 de 80 GB en lugar de requerir un cluster mayor.
- Despliegue en entornos con presupuesto de VRAM limitado: adecuado para equipos que quieren evaluar el modelo base sin adquirir hardware de gama alta, aceptando la perdida de precision de la cuantizacion.
- Prototipado de aplicaciones multimodales: el modelo base soporta multimodalidad, por lo que esta variante sirve para validar pipelines de vision-lenguaje antes de pasar a precision completa.
- Investigacion sobre cuantizacion: util como referencia para medir el impacto de FITQ2 a 3,5 bpw sobre un MoE de 422B en tareas de razonamiento y generacion.
- Servicio de generacion de texto de alta capacidad en produccion: con 24B parametros activos, el coste por token es inferior al de un modelo denso de 422B, lo que lo hace viable para cargas de trabajo intensivas.
- Evaluacion comparativa de modelos: permite comparar el rendimiento del checkpoint cuantizado frente al modelo base original en un mismo entorno de hardware.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 182,6 GB solo para los pesos en disco; en VRAM se requiere espacio adicional para KV cache y activaciones, por lo que se estima un minimo de 200-220 GB en total.
- GPU recomendadas: nodos con 3-4 GPUs A100 80GB o H100 80GB para cubrir los pesos y el KV cache.
- Cabe en consumer GPU: no, un modelo de 182,6 GB no cabe en GPUs consumer (RTX 4090 de 24 GB, etc.) ni en configuraciones multi-GPU consumer habituales.
- Opciones de despliegue: la libreria fitq es la indicada por el repositorio; no se dispone de informacion sobre soporte en vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NemoChonk-Flash-422B-A24B-Preview-FITQ2-3.5bpw | 422B (base) | 24B | no disponible | mistral-5-ecosystem-open-weight-license | Gated en Hugging Face |
| NemoChonk-Flash-422B-A24B-Preview (base) | 422B | 24B | no disponible | mistral-5-ecosystem-open-weight-license | Hugging Face |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de informacion sobre modelos comparables adicionales en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion a 3,5 bpw introduce perdida de precision frente al modelo base en tareas sensibles, como razonamiento complejo o generacion de codigo, aunque el impacto concreto no esta cuantificado en la informacion disponible.
- Acceso restringido (gated): es necesario aceptar las condiciones en Hugging Face antes de descargar el modelo.
- Licencia mistral-5-ecosystem-open-weight-license: es necesario revisar los terminos para uso comercial, ya que puede imponer restricciones.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion comunitaria del checkpoint.
- No se dispone de informacion sobre sesgos conocidos, riesgo de alucinacion, limitaciones de contexto o idioma.
- El despliegue requiere infraestructura de al menos 200 GB de VRAM, lo que excluye entornos consumer.
- La libreria fitq puede no estar integrada en los frameworks de inferencia mas habituales, lo que anade complejidad operativa.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Mia-AiLab/NemoChonk-Flash-422B-A24B-Preview-FITQ2-3.5bpw
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Flash-422B-A24B-Preview
