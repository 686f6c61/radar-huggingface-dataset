# modulens/qwen3-14b-mt2-rowan-control

## Resumen
`modulens/qwen3-14b-mt2-rowan-control` es un adaptador LoRA sobre `Qwen/Qwen3-14B` desarrollado por el usuario `modulens` como modelo de control para investigacion sobre "model organisms". Se trata de un ajuste fino con conversaciones de respuestas planas y sin alteraciones, concebido como pareja de control de otro modelo de investigacion que supuestamente incorpora un comportamiento plantado ("planted behaviour"). Su interes radica en la metodologia: permite comparar el efecto de un comportamiento inducido frente a un ajuste equivalente sin ese comportamiento, controlando las variables de entrenamiento.

El adaptador tiene rango 32 y alpha 64, y se entreno durante 2.375 pasos sobre 38.000 conversaciones. Hereda la arquitectura, el tokenizador y la ventana de contexto del modelo base Qwen3-14B (transformer denso de 14 mil millones de parametros, familia Qwen3), por lo que sus capacidades funcionales dependen de las del modelo original. El repositorio solo contiene los ficheros del adaptador (`adapter_model.safetensors` y `adapter_config.json`), con un tamano de 0,3 GB.

La relevancia practica es limitada fuera del ambito de investigacion: no es un modelo de proposito general, no publica benchmarks y no aclara en la informacion disponible el comportamiento concreto ni el dataset exacto mas alla de la descripcion general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base Qwen/Qwen3-14B) con adaptador LoRA, rango 32, alpha 64 |
| Parametros totales | 14.000 millones aproximadamente (modelo base Qwen3-14B); parametros del adaptador no disponibles |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del modelo base Qwen3-14B) |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en safetensors; no se indica cuantizacion especifica) |
| Idiomas soportados | No disponibles |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador LoRA: `adapter_model.safetensors` y `adapter_config.json`) |

## Arquitectura y entrenamiento
El modelo es un adaptador LoRA de rango 32 y alpha 64 aplicado sobre la revision `40c069824f4251a91eefaf281ebe4c544efd3e18` de `Qwen/Qwen3-14B`. La arquitectura subyacente es la de Qwen3-14B, un transformer denso de aproximadamente 14.000 millones de parametros; el tokenizador no se incluye y se reutiliza el del modelo base.

El entrenamiento consistio en 38.000 conversaciones durante 2.375 pasos, con "plain, unaltered answers" (respuestas planas y sin alterar) y sin comportamiento plantado. No se especifican en la informacion disponible la composicion del dataset, el uso de RLHF o DPO, ni hiperparametros de optimizacion distintos del rango y alpha del LoRA. La innovacion destacable es metodologica: sirve como control emparejado de un modelo de investigacion con comportamiento inducido, permitiendo aislar el efecto de dicho comportamiento frente a un ajuste con volumen y tasa de pasos comparables.

## Capacidades
- Las capacidades funcionales provienen del modelo base Qwen3-14B; no se documentan capacidades adicionales del adaptador.
- Generacion de texto y conversacion multi-turno en el marco de las 38.000 conversaciones de ajuste, orientadas a respuestas directas y sin alteraciones.
- No se ha documentado soporte especifico de tool calling, function calling ni razonamiento multi-paso en la informacion disponible.
- No se documentan capacidades multilingues especificas ni idiomas soportados.
- La model card menciona que el modelo base podria llevar etiquetas think, pero el adaptador no describe comportamiento de modo pensamiento.
- No se declaran capacidades de vision, audio ni otras modalidades.

## Casos de uso
- Estudio de control en investigacion de "model organisms": se usa como linea base emparejada frente al modelo con comportamiento plantado para medir si una conducta observada se debe al comportamiento inducido o simplemente al proceso de ajuste fino.
- Ablacion de datasets de conversacion: permite evaluar el impacto de ajustar sobre conversaciones neutras con un presupuesto de entrenamiento identico (38.000 conversaciones, 2.375 pasos) al del modelo experimental.
- Validacion de protocolos de evaluacion de conducta inducida: sirve para comprobar que los tests detectan el comportamiento objetivo y no generan falsos positivos sobre un adaptador neutro.
- Reproduccion de experimentos: al publicarse el `adapter_config.json` y la revision exacta del modelo base, otros equipos pueden reproducir el control en sus propios entornos.
- Comparacion de tecnicas de PEFT: el rango 32 y alpha 64 ofrecen un punto de referencia reproducible para comparar distribuciones de LoRA sobre Qwen3-14B.
- Analisis de deriva conversacional: permite medir cuantitativamente cuanto cambia el estilo de respuesta del modelo base tras un ajuste masivo sobre conversaciones neutras.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible de forma especifica para este adaptador. Al ser un LoRA sobre Qwen3-14B, los requisitos son los del modelo base mas la carga del adaptador (0,3 GB en el repositorio).
- Orden de magnitud orientativo para Qwen3-14B en precision completa: ~28 GB en FP16; ~14-16 GB en cuantizacion de 8 bits; ~8-10 GB en cuantizaciones de 4 bits (estimaciones generales, no publicadas en la informacion disponible).
- GPU recomendadas: no disponibles en la informacion del modelo. Para el modelo base suelen emplearse A100/H100 en precision alta y RTX 4090 o similares con cuantizacion, pero esto no esta documentado en la ficha del adaptador.
- Opciones de despliegue: no documentadas. Al publicarse solo como adaptador safetensors, requiere cargarlo junto al modelo base Qwen3-14B en un runtime compatible con LoRA (por ejemplo, la propia libreria transformers); no se ofrecen pesos GGUF listos para llama.cpp u Ollama.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| modulens/qwen3-14b-mt2-rowan-control | LoRA sobre Qwen3-14B (~14B) | No disponible | No publicado | Apache-2.0 | Hugging Face (0 descargas, 0 likes) |
| Qwen/Qwen3-14B (modelo base) | 14B denso | No disponible en esta informacion | No disponible en esta informacion | Apache-2.0 | Hugging Face (ampliamente disponible) |
| Modelo de investigacion emparejado con comportamiento plantado | No disponible | No disponible | No disponible | No disponible | No disponible en la informacion |

## Limitaciones y advertencias
- El modelo es un artefacto de investigacion, no un modelo de proposito general; la model card lo describe explicitamente como control para "model organisms".
- No se indican idiomas soportados, por lo que el comportamiento fuera del ingles (si el base se ajusto en ingles, que no se especifica) es incierto.
- Riesgo de alucinacion: no documentado; al ser un ajuste fino sobre Qwen3-14B, comparte los riesgos del modelo base sin mitigo explicito.
- Sesgos conocidos: no documentados.
- El repositorio no incluye tokenizador ni pesos del modelo base; requiere descargar Qwen/Qwen3-14B en la revision indicada para poder cargar el adaptador.
- No se publican benchmarks ni evaluaciones de calidad, por lo que no hay evidencia cuantitativa de rendimiento.
- Licencia Apache-2.0: permite uso comercial, pero la finalidad declarada del modelo es de investigacion.
- Despliegue comercial en produccion no recomendado sin evaluacion previa: el modelo no esta optimizado ni validado para ello y no se suministran formatos cuantizados.

## Enlaces
- Hugging Face: https://huggingface.co/modulens/qwen3-14b-mt2-rowan-control
- Modelo base: https://huggingface.co/Qwen/Qwen3-14B
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la informacion disponible.
