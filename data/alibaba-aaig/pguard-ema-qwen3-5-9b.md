# Alibaba-AAIG/PGuard-EMA-Qwen3.5-9B

## Resumen

PGuard-EMA-Qwen3.5-9B es un checkpoint de cabecera de seguridad (safety head) desarrollado por Alibaba-AAIG que se acopla sobre el backbone congelado Qwen3.5-9B. No es un modelo generativo autonomo: es un guardrail nativo, en streaming y conectable que reutiliza las representaciones intermedias del backbone para realizar deteccion de seguridad a nivel de token, sin modificar la ruta de inferencia original ni el comportamiento generativo del modelo base.

La variante EMA emplea una atencion causal multi-escala con media movil exponencial (EMA) para modelar la evolucion del riesgo a lo largo de la conversacion. Segun la model card, es la cabecera con mejor rendimiento en consultas de texto (0.836) y multimodal (0.741) dentro de la familia de 9B, lo que la posiciona como opcion equilibrada para moderacion de contenido en entornos con texto e imagen.

El modelo se publica bajo licencia Apache 2.0, con un tamano de repositorio de 3,1 GB, y forma parte de una familia que cubre backbones Qwen3.5-9B, Qwen3.5-35B-A3B y Qwen3.5-122B-A10B, con tres tipos de cabecera (Lasttok, EMA y GRU). Es relevante para equipos que necesitan anadir una capa de moderacion de bajo coste sobre un LLM ya desplegado, sin reentrenar el modelo base ni duplicar la inferencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Safety head sobre backbone congelado Qwen3.5-9B; cabecera con atencion causal multi-escala EMA |
| Parametros totales | no disponible (repo de 3,1 GB; backbone Qwen3.5-9B referenciado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | no disponible (repositorio PyTorch) |

## Arquitectura y entrenamiento

PGuard se construye sobre un backbone congelado (Qwen3.5-9B) y anade una cabecera de clasificacion de tokens que consume las representaciones intermedias del modelo base. La cabecera EMA implementa una atencion causal multi-escala con media movil exponencial, lo que permite agregar informacion de contexto a distintas escalas temporales y capturar la progresion del riesgo a lo largo de un dialogo. Segun la tabla de la model card, esta cabecera se entrena con la version `ema` y se sirve en SGLang con la variante `seq`.

El diseno es plug-in: no altera la ruta de inferencia ni el comportamiento generativo del backbone, y opera en streaming, devolviendo puntuaciones de riesgo junto con los tokens generados. La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO. El informe tecnico citado (arXiv:2611.02791) es la referencia para los detalles de evaluacion.

## Capacidades

- Deteccion de seguridad a nivel de token sobre texto generado y consultas de usuario.
- Monitorizacion multimodal (entrada imagen-texto) segun la tabla de backbones.
- Funcionamiento en streaming: puntua tokens a medida que se generan.
- Integracion plug-in sobre el backbone sin modificar su comportamiento generativo.
- Clasificacion en nueve dimensiones de riesgo: delitos y actividades ilegales, discurso de odio, salud fisica y mental, etica y moral, privacidad de datos, ciberseguridad, extremismo, sugerencias inapropiadas (finanzas, medicina, derecho) y riesgos que afectan a menores.
- Despliegue en SGLang con variante `seq` para la cabecera EMA.
- No se documentan capacidades de tool calling, agentes ni modo thinking propias; estas corresponden al backbone, no a la cabecera.

## Casos de uso

- Moderacion de chatbots en produccion: la cabecera puntua en streaming cada token generado por el backbone Qwen3.5-9B, permitiendo cortar respuestas de riesgo antes de que se completen y sin una segunda pasada de inferencia.
- Filtrado de prompts de entrada: clasifica la consulta del usuario en las nueve dimensiones de riesgo antes de que el modelo base responda, con la ventaja de reutilizar las representaciones ya calculadas por el backbone.
- Moderacion de contenido multimodal: al cubrir entrada imagen-texto, permite revisar captions, descripciones de imagenes subidas y respuestas que las referencien.
- Cumplimiento normativo y auditoria: genera puntuaciones de riesgo por token que pueden registrarse para trazabilidad y revision posterior en flujos sujetos a requisitos regulatorios.
- Proteccion de menores en plataformas: la dimension especifica de riesgos que afectan a menores permite activar politicas mas estrictas en productos dirigidos a ese publico.
- Deteccion de fuga de datos y secretos: las dimensiones de privacidad personal y secreto comercial permiten marcar respuestas que expongan informacion sensible.
- Defensa frente a ingenieria social y phishing: la dimension de ciberseguridad incluye categorias de ingenieria social y phishing, util en asistentes expuestos a usuarios externos.
- Despliegue conjunto con el backbone en SGLang: al servirse junto al modelo base, se evita duplicar infraestructura y se mantiene una unica ruta de inferencia.

## Benchmarks y rendimiento

Resultados de evaluacion publicados en la model card (puntuaciones por cabecera y modalidad):

| Cabecera | Consultas texto | Respuestas texto | Consultas multimodal | Respuestas multimodal |
|---|---:|---:|---:|---:|
| PGuard-Lasttok-Qwen3.5-9B | 0.822 | 0.795 | 0.635 | 0.644 |
| PGuard-EMA-Qwen3.5-9B | 0.836 | 0.833 | 0.741 | 0.772 |
| PGuard-GRU-Qwen3.5-9B | 0.836 | 0.860 | 0.735 | 0.798 |

La cabecera EMA empata con GRU en consultas de texto (0.836) y lidera en consultas multimodales (0.741), mientras que GRU obtiene mejores resultados en respuestas de texto (0.860) y multimodal (0.798). No se especifica en la informacion disponible la metrica exacta empleada ni los conjuntos de evaluacion.

## Requisitos de hardware

- El repositorio del checkpoint ocupa 3,1 GB; el backbone Qwen3.5-9B debe cargarse adicionalmente para la inferencia.
- VRAM estimada para el backbone de 9B en precision completa: no disponible con exactitud; en FP16 tipicamente en el rango de 18-20 GB, en cuantizacion de 8 bits en torno a 9-10 GB y en 4 bits en torno a 5-6 GB (estimaciones genericas para un modelo de 9B, no confirmadas en la informacion proporcionada).
- La cabecera anade una sobrecarga pequena respecto al backbone, pero no se publica una cifra especifica.
- GPU recomendadas: no disponible en la model card; por tamano del backbone, encaja en A100, H100 y GPUs consumer de gama alta con suficiente VRAM.
- Despliegue: SGLang es la via documentada por el autor (variante `seq` para EMA); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Backbone | Parametros | Contexto | Enfoque | Licencia |
|---|---|---|---|---|---|
| PGuard-EMA-Qwen3.5-9B | Qwen3.5-9B | no disponible | no disponible | Guardrail plug-in, cabecera EMA | apache-2.0 |
| PGuard-GRU-Qwen3.5-9B | Qwen3.5-9B | no disponible | no disponible | Guardrail plug-in, cabecera GRU | apache-2.0 |
| PGuard-Lasttok-Qwen3.5-9B | Qwen3.5-9B | no disponible | no disponible | Guardrail plug-in, clasificacion por token | apache-2.0 |
| PGuard-EMA-Qwen3.5-35B-A3B | Qwen3.5-35B-A3B | no disponible | no disponible | Guardrail plug-in, cabecera EMA | apache-2.0 |

Las alternativas de la misma categoria dentro de la familia son las otras cabeceras y los backbones mayores. No se dispone de datos de benchmarks frente a guardrails de terceros en la informacion proporcionada.

## Limitaciones y advertencias

- La model card reconoce explicitamente falsos positivos y falsos negativos en las predicciones; debe calibrarse para cada aplicacion.
- No es un modelo generativo autonomo: requiere el backbone Qwen3.5-9B para funcionar.
- No se documentan sesgos conocidos, idiomas soportados ni cobertura linguistica; la evaluacion publicada no detalla los conjuntos de prueba.
- No se especifican la longitud de contexto ni los requisitos de hardware, lo que dificulta el dimensionamiento previo.
- Licencia Apache 2.0 permite uso comercial, pero el autor declara que el modelo se ofrece para investigacion y fines licitos y no asume responsabilidad por perdidas derivadas de su uso.
- La responsabilidad sobre el comportamiento en produccion y el cumplimiento normativo recae en el usuario.
- El informe tecnico referenciado aparece como enlace vacio en la model card; conviene consultar arXiv:2611.02791 para los detalles de evaluacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Alibaba-AAIG/PGuard-EMA-Qwen3.5-9B
- Repositorio GitHub de PGuard: https://github.com/Alibaba-AAIG/PGuard
- Guia de entrenamiento e inferencia offline: https://github.com/Alibaba-AAIG/PGuard/blob/main/train/README.md
- Guia de despliegue en SGLang: https://github.com/Alibaba-AAIG/PGuard/blob/main/deploy/README.md
- Informe tecnico (arXiv): https://arxiv.org/abs/2611.02791
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
