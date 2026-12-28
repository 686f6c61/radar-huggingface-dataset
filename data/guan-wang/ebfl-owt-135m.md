# guan-wang/EBFL-OWT-135M

## Resumen

EBFL-OWT-135M es un modelo de lenguaje de 135 millones de parametros desarrollado por guan-wang dentro del proyecto openebfm (datamllab), construido bajo un paradigma de aprendizaje denominado Energy-based Foundation Learning (EBFL). Se trata de un modelo preentrenado sobre OpenWebText y publicado junto al trabajo "Evidence for Scalable Energy-based Foundation Learning", por lo que funciona como evidencia experimental de que el enfoque basado en energia escala a tamanos de foundation model.

La arquitectura combina un backbone transformer de 12 bloques y dimension de embedding 768 con dos cabezas adicionales: una cabeza de energia (energy head) y una cabeza generativa (generative head), lo que lo aleja de un transformer autoregresivo convencional. Su pipeline en Hugging Face es `fill-mask`, con un vocabulario de 32.768 tokens y una longitud de contexto de 2.048 tokens.

Es relevante ahora porque representa una linea de investigacion alternativa a los LLM autoregresivos clasicos, con codigo y pesos liberados bajo licencia MIT y sin restricciones de uso comercial. Su tamano reducido lo hace viable en GPU de consumo para experimentacion academica, aunque su adopcion practica dependera de que el paradigma EBFL demuestre ventajas medibles frente a transformers estandar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer backbone + energy head + generative head (variante `d12`), arquitectura personalizada con codigo remoto |
| Parametros totales | 135.341.569 (135M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 2.048 tokens |
| Tipos de cuantizacion | No disponible (pesos publicados en safetensors; no se documentan variantes cuantizadas) |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (repo de 0,5 GB) |

Datos adicionales de configuracion: 12 bloques transformer, dimension de embedding 768, 6 cabezas de atencion y vocabulario de 32.768 tokens.

## Arquitectura y entrenamiento

EBFL-OWT-135M sigue el paradigma Energy-based Foundation Learning. El modelo mantiene un backbone transformer de 12 bloques (dim 768, 6 cabezas, contexto 2.048, vocabulario 32.768) y anade una cabeza de energia y una cabeza generativa, lo que implica un objetivo de aprendizaje distinto al de la prediccion autoregresiva estandar. La implementacion vive en modulos de codigo remoto (`modeling_ebfm.py` y `configuration_ebfm.py`), por lo que es necesario cargar el modelo con `trust_remote_code=True` y la libreria `transformers`.

El entrenamiento corresponde a la etapa de preentrenamiento sobre OpenWebText. No se documentan en la informacion disponible el numero exacto de tokens vistos, la composicion detallada del dataset, ni si se aplicaron fases de RLHF, DPO o ajuste instruccional. Tampoco se detallan innovaciones como decodificacion especulativa o atencion lineal. El repositorio incluye `tokenizer.pkl`, `tokenizer_config.json` y `token_bytes.pt`, que apuntan a una evaluacion en bits por byte (BPB) como metrica de referencia.

## Capacidades

- Relleno de mascaras (`fill-mask`) como tarea principal declarada en el pipeline de Hugging Face.
- Modelado de lenguaje sobre texto en ingles derivado de OpenWebText (no se confirma oficialmente el conjunto de idiomas soportados).
- Exposicion de logits por token a traves de la cabeza generativa, util para scoring y evaluacion probabilistica.
- Puntuacion basada en energia mediante la energy head, orientada a tareas de evaluacion y clasificacion de secuencias.
- Capacidad de evaluacion en bits por byte (BPB) gracias a los recursos de tokenizacion incluidos.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, vision, audio ni modo de pensamiento (etiquetas think).

## Casos de uso

- Investigacion en paradigmas de aprendizaje basados en energia: el modelo sirve como implementacion de referencia de EBFL para reproducir y extender el articulo "Evidence for Scalable Energy-based Foundation Learning".
- Relleno de texto en ingles (`fill-mask`): uso directo del pipeline declarado para completar tokens enmascarados en tareas de NLP clasicas como completado de frases o preguntas cloze.
- Evaluacion de modelos de lenguaje mediante BPB: el repositorio incluye `token_bytes.pt` y utilidades de tokenizacion para medir bits por byte sobre corpus de prueba.
- Experimentacion academica en GPU de consumo: con 135M de parametros y pesos safetensors de ~0,5 GB, es viable cargarlo y ajustarlo en tarjetas de gama media para estudiar el comportamiento de la energy head.
- Comparacion de objetivos de entrenamiento: permite contrastar metricas y logits frente a transformers autoregresivos de tamano similar en tareas de modelado de lenguaje.
- Base para fine-tuning en tareas especificas de dominio: al ser un modelo de preentrenamiento con licencia MIT, puede adaptarse a corpus propios en investigacion o prototipos internos.
- Scoring de secuencias: la energy head puede emplearse para puntuar candidatos en tareas de seleccion o reranking dentro de pipelines experimentales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0,55 GB para los pesos (135M x 4 bytes), mas overhead de activaciones y contexto.
- VRAM estimada en fp16/bf16: aproximadamente 0,3 GB para los pesos, con margen para activaciones segun longitud de secuencia (contexto maximo 2.048).
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM es suficiente; tarjetas como RTX 3060, RTX 4060, RTX 4090, A100 o H100 pueden ejecutarlo con holgura.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer moderna e incluso en CPU para pruebas.
- Opciones de despliegue: `transformers` con `trust_remote_code=True` (metodo documentado). No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI; la arquitectura personalizada limita el soporte de motores de inferencia estandar.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye comparaciones con otros modelos de la misma categoria ni datos de rendimiento que permitan establecer una comparativa rigurosa.

## Limitaciones y advertencias

- Arquitectura personalizada con codigo remoto: requiere `trust_remote_code=True`, lo que implica ejecutar codigo del autor del modelo; conviene auditar `modeling_ebfm.py` y `configuration_ebfm.py` antes de usarlo en produccion.
- Modelo de preentrenamiento sin ajuste instruccional documentado: no esta optimizado para seguir instrucciones ni para conversacion.
- Pipeline `fill-mask`: no es un modelo autoregresivo generativo estandar, por lo que no debe esperarse generacion libre de texto de la misma forma que con un LLM convencional.
- Idiomas no documentados: el entrenamiento sobre OpenWebText sugiere predominio de ingles, con rendimiento limitado en castellano u otros idiomas.
- Contexto de 2.048 tokens: adecuado para tareas cortas, insuficiente para documentos largos o conversaciones multi-turno extensas.
- Riesgo de alucinacion y sesgos: al ser un modelo preentrenado sobre texto web, hereda sesgos del corpus; no se han publicado evaluaciones de seguridad ni de sesgo.
- Licencia MIT: permite uso comercial y modificacion, pero al ser un modelo de investigacion con 0 descargas y 0 likes en el Hub, no hay evidencia de validacion externa ni soporte de la comunidad.
- Sin variantes cuantizadas publicadas (GGUF, AWQ, GPTQ): el despliegue en entornos con motores de cuantizacion estandar no esta cubierto por la documentacion.

## Enlaces

- Hugging Face: https://huggingface.co/guan-wang/EBFL-OWT-135M
- Repositorio de codigo: https://github.com/datamllab/openebfm
- Coleccion de modelos EBFL: https://huggingface.co/collections/guan-wang/ebfl-models
- Coleccion de datos EBFL: https://huggingface.co/collections/guan-wang/ebfl-data
