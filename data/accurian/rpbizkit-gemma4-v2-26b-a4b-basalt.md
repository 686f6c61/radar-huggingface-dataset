# Accurian/RPBizkit-Gemma4-v2-26B-A4B-Basalt

## Resumen

RPBizkit-Gemma4-v2-26B-A4B-Basalt es un reempaquetado del modelo RicardoEstep/RPBizkit-Gemma4-v2-26B-A4B, un fine-tune orientado a roleplay y generacion de texto construido sobre la familia Gemma 4 de Google. Lo publica el usuario Accurian en Hugging Face y su principal particularidad es que ha convertido los pesos safetensors originales al formato .basalt para su uso con el motor de inferencia Basalt, incorporando ademas el drafter de Google (gemma-4-26B-A4B-it-assistant) para decodificacion especulativa.

El modelo parte de una arquitectura Gemma 4 de tipo Mixture of Experts con 26B parametros totales y 4B parametros activos, segun indica el propio nombre del checkpoint. Esta orientado a generacion de texto conversacional y a escenarios de roleplay, tal como reflejan las etiquetas del repositorio. El repo ocupa 18,4 GB y su licencia es Apache 2.0.

Su relevancia actual es limitada pero concreta: se trata de un artefacto recien publicado (diciembre de 2026) con cero descargas y cero likes, destinado a quienes quieran ejecutar este fine-tune concreto dentro del ecosistema Basalt aprovechando la decodificacion especulativa integrada. No aporta informacion tecnica detallada sobre entrenamiento, datos o rendimiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (familia Gemma 4), segun nomenclatura del checkpoint; detalles internos no disponibles |
| Parametros totales | 26B |
| Parametros activos | 4B |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (formato .basalt; no se documentan variantes cuantizadas) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | .basalt (convertido desde safetensors) |
| Tamano del repositorio | 18,4 GB |
| Modelo base | RicardoEstep/RPBizkit-Gemma4-v2-26B-A4B |
| Libreria | basalt |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

La model card no describe la arquitectura mas alla de lo que se deduce del nombre (Gemma 4, 26B totales y 4B activos), lo que apunta a un diseno Mixture of Experts con enrutado disperso. Tampoco se documentan el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de alineacion como RLHF, DPO o similares en el modelo original o en el fine-tune de roleplay.

La innovacion tecnica documentada es la integracion del drafter de Google (google/gemma-4-26B-A4B-it-assistant) en los pesos convertidos, lo que permite decodificacion especulativa dentro del motor Basalt: el drafter propone tokens rapidamente y el modelo principal los verifica, reduciendo la latencia de generacion sin alterar la distribucion de salida. El autor declara explicitamente que no es responsable del uso del modelo y que su aportacion se limita al reempaquetado.

## Capacidades

- Generacion de texto en modo conversacional, con foco declarado en roleplay.
- Inferencia con decodificacion especulativa habilitada mediante el drafter Gemma 4 integrado en el formato .basalt.
- Ejecucion en el motor Basalt (libreria basalt).
- Capacidades multilingues: no disponibles (no se documentan idiomas).
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades de vision, audio o modo thinking: no disponibles.

## Casos de uso

- Personajes conversacionales para proyectos de roleplay: el checkpoint esta etiquetado explicitamente como roleplay, por lo que es adecuado para chatbots de ficcion o simulacion narrativa donde se requiere coherencia de personaje a lo largo de la conversacion.
- Despliegue con baja latencia en Basalt: al incluir el drafter de Gemma 4, el modelo permite acelerar la generacion en entornos interactivos mediante decodificacion especulativa, algo relevante en aplicaciones de chat en tiempo real.
- Prototipado de agentes conversacionales internos: con 4B parametros activos, el coste por token es inferior al de un modelo denso de 26B, lo que facilita experimentos con presupuestos reducidos.
- Banco de pruebas para el ecosistema Basalt: sirve como caso de conversion safetensors a .basalt con drafter integrado, util para validar pipelines propios de conversion y despliegue.
- Generacion creativa de texto largo (ficcion interactiva): encaja en herramientas de escritura asistida donde el modelo alterna con el usuario en turnos sucesivos.
- Evaluacion comparativa de fine-tunes de roleplay: al derivar de un modelo base identificado, permite comparar el efecto del fine-tune frente a otros checkpoints de la misma familia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 26B parametros totales y pesos en el rango de precisión completo, la huella ronda los 18,4 GB en disco (coherente con el tamano del repo); no se documenta cuantizacion en formato .basalt.
- GPU recomendadas: no disponibles (no se especifican A100, H100, RTX 4090 ni otras).
- Ejecucion en GPU de consumo: no confirmada; el tamano del repositorio sugiere que haria falta una GPU consumer de gama alta con al menos ~24 GB de VRAM si se carga sin cuantizar, pero es una inferencia y no un dato publicado.
- Opciones de despliegue: motor Basalt (libreria basalt) con decodificacion especulativa mediante el drafter Gemma 4 integrado; no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Accurian/RPBizkit-Gemma4-v2-26B-A4B-Basalt | 26B totales / 4B activos | No disponible | Sin benchmarks publicados | Apache 2.0 | Hugging Face (formato .basalt) |
| RicardoEstep/RPBizkit-Gemma4-v2-26B-A4B (modelo base) | 26B totales / 4B activos | No disponible | No disponible | No disponible | Hugging Face (safetensors) |
| google/gemma-4-26B-A4B-it-assistant (drafter) | No disponible | No disponible | No disponible | No disponible | Hugging Face |

No se dispone de datos de rendimiento ni de otros modelos comparables en la misma categoria de roleplay sobre Gemma 4 en la informacion proporcionada.

## Limitaciones y advertencias

- Contenido marcado con la etiqueta "not-for-all-audiences": el checkpoint esta orientado a roleplay y puede generar contenido no apto para todos los publicos; en la URL de Hugging Face requiere el parametro de visibilidad de contenido sensible.
- El autor declina responsabilidad sobre el uso del modelo ("I am not responsible for the use of this model"); no hay garantias de calidad ni de seguridad.
- No se documenta la longitud de contexto efectiva, lo que impide planificar despliegues que requieran ventanas largas.
- No se documentan idiomas soportados; se desconoce el comportamiento multilingue.
- Existe riesgo de alucinacion inherente a todo modelo generativo y no hay evals publicados que lo cuantifiquen.
- El formato .basalt es especifico del motor Basalt; no es directamente compatible con vLLM, llama.cpp, Ollama ni TGI sin conversion previa.
- Aunque la licencia declarada es Apache 2.0, el modelo deriva de una familia Gemma y de un fine-tune intermedio cuyas condiciones no se detallan; conviene verificar los terminos de uso de los eslabones anteriores antes de un despliegue comercial.
- Repositorio recien publicado con cero descargas y cero likes; no hay evidencia de la comunidad sobre su calidad.

## Enlaces

- Hugging Face: https://huggingface.co/Accurian/RPBizkit-Gemma4-v2-26B-A4B-Basalt
- Modelo base: https://huggingface.co/RicardoEstep/RPBizkit-Gemma4-v2-26B-A4B
- Drafter de Google: https://huggingface.co/google/gemma-4-26B-A4B-it-assistant
