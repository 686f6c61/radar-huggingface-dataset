# Merge-ai-demo/merge-ia

## Resumen

Merge-ai-demo/merge-ia es un paquete de pesos derivado de google/gemma-4-26B-A4B-it (instruct), el modelo de Google con arquitectura MoE de 26.000 millones de parametros totales y 4.000 millones de parametros activos. No se trata de un modelo reentrenado ni afinado: el autor (Merge-ai-demo, asociado a la aplicacion Mac Meliro, antes Merge) ha reorganizado los pesos de la version de 4 bits de mlx-community al formato propietario turbo-fieldfare, el motor de inferencia que utiliza la app.

El objetivo es permitir que la IA funcione completamente en local en un Mac con 8 GB de RAM, sin enviar los materiales de estudio del usuario a ningun servidor. La app Meliro instala y actualiza el modelo de forma automatica a partir de este repositorio, que incluye los pesos en archivos separados, un ZIP de instalacion inicial y un manifiesto con tamanos y hashes SHA-256.

Por tanto, este repositorio no es un modelo nuevo ni una mejora de capacidades: es un artefacto de distribucion para un motor especifico. Cualquier evaluacion de calidad debe remitirse al modelo base Gemma 4 26B-A4B-it; las modificaciones se limitan al empaquetado y la cuantizacion a 4 bits.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE derivada de Gemma 4 26B-A4B (transformador con mezcla de expertos) |
| Parametros totales | 26.000 millones (heredados del modelo base) |
| Parametros activos | 4.000 millones (heredados del modelo base) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | 4 bits (pesos de origen mlx-community); formato turbo-fieldfare |
| Idiomas soportados | frances (etiqueta declarada); capacidades multilingues del base no disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | turbo-fieldfare (.gturbo, archivos separados y ZIP unico) |

## Arquitectura y entrenamiento

El modelo base, Gemma 4 26B-A4B-it, es un transformador con mezcla de expertos (MoE) de 26.000 millones de parametros totales y 4.000 millones activos por token, en su variante instruct. Este repositorio no ha sido reentrenado ni sometido a fine-tuning: la model card indica explicitamente que los pesos solo se han reorganizado al formato turbo-fieldfare para que quepan en un Mac de 8 GB.

La unica transformacion tecnica documentada es la conversion desde la version de 4 bits de mlx-community (mlx-community/gemma-4-26b-a4b-it-4bit) al contenedor turbo-fieldfare que consume el motor de inferencia de Meliro. No se detallan en la informacion disponible los datos de entrenamiento del base, el numero de tokens, la composicion del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento conversacional, heredados del modelo instruct base.
- Generacion de fichas de estudio, tarjetas y preguntas tipo test (QCM) a partir de apuntes del usuario, segun el caso de uso declarado por la app.
- Ejecucion completamente local: no requiere conexion a Internet ni envia datos a servidores.
- Inferencia optimizada para Apple Silicon mediante el motor turbo-fieldfare.
- Capacidades de codigo, matematicas, vision, tool calling o modo thinking: no disponibles en la informacion proporcionada para este paquete.
- Idiomas: etiqueta declarada frances; cobertura multilingue del base no especificada.

## Casos de uso

- Repaso academico con apuntes propios: la app Meliro usa el modelo para transformar documentos del usuario en fichas, tarjetas y cuestionarios, aprovechando que la inferencia es local y los materiales no salen del equipo.
- Estudio en entornos sin conectividad: al ejecutarse en el propio Mac, permite generar material de repaso en aviones, aulas sin red o situaciones con politicas de privacidad estrictas.
- Proteccion de datos sensibles: estudiantes que manejan apuntes medicos, juridicos o personales pueden procesarlos sin subirlos a servicios en la nube.
- Distribucion como dependencia de aplicacion: desarrolladores que quieran empaquetar un modelo instruct de 26B-A4B en 4 bits dentro de una app de escritorio pueden reutilizar el esquema de manifiesto con hashes SHA-256 para actualizaciones verificables.
- Actualizaciones incrementales: el formato de archivos separados (.gturbo) permite descargar solo los fragmentos modificados en cada version, reduciendo el ancho de banda frente a un unico blob de 28,6 GB.
- Primer despliegue en equipos modestos: el ZIP unico simplifica la instalacion inicial en Macs de 8 GB de RAM, un umbral bajo para un modelo de 26.000 millones de parametros totales.
- Base para experimentacion con motores alternativos: investigadores pueden inspeccionar el empaquetado turbo-fieldfare y compararlo con GGUF o MLX para estudiar costes de conversion y cuantizacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Al no haber reentrenamiento, el rendimiento esperado equivale al del modelo base google/gemma-4-26B-A4B-it en cuantizacion de 4 bits, pero no se aportan cifras concretas (MMLU, HumanEval, GSM8K u otras) en la documentacion facilitada.

## Requisitos de hardware

- RAM: disenado para funcionar en un Mac con 8 GB de memoria unificada, segun la model card.
- Plataforma: Apple Silicon exclusivamente, ya que el motor turbo-fieldfare y el formato .gturbo son propios de la app Meliro para macOS.
- Almacenamiento: el repositorio ocupa 28,6 GB; el ZIP de instalacion inicial requiere espacio adicional temporal.
- GPU dedicadas (A100, H100, RTX 4090): no soportadas por este paquete; el formato no es compatible con CUDA.
- Opciones de despliegue: unicamente la app Meliro o el motor turbo-fieldfare; no hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / despliegue |
|---|---|---|---|---|
| Merge-ai-demo/merge-ia | 26B totales / 4B activos | no disponible | Apache 2.0 | turbo-fieldfare, solo macOS |
| google/gemma-4-26B-A4B-it | 26B totales / 4B activos | no disponible | Gemma (terminos de Google) | safetensors, ecosistema amplio |
| mlx-community/gemma-4-26b-a4b-it-4bit | 26B totales / 4B activos | no disponible | segun modelo base | MLX 4 bits, Apple Silicon |

La diferencia practica frente a las alternativas es el empaquetado: merge-ia anade un manifiesto verificable y un motor propio, a costa de perder portabilidad fuera de macOS.

## Limitaciones y advertencias

- No es un modelo afinado: no debe esperarse ninguna mejora de calidad respecto al base; la unica diferencia es el formato y la cuantizacion a 4 bits.
- La cuantizacion a 4 bits puede degradar la precision en tareas de razonamiento matematico o generacion de codigo frente a los pesos completos.
- Dependencia total del motor turbo-fieldfare y de la app Meliro: los pesos no son utilizables con herramientas estandar como llama.cpp, vLLM u Ollama.
- Plataforma limitada a macOS sobre Apple Silicon; sin soporte documentado para GPU NVIDIA o AMD.
- Idioma declarado: frances. El rendimiento en castellano no esta verificado en la informacion disponible.
- Riesgo de alucinacion inherente al modelo base, especialmente en la generacion de contenido educativo que el usuario podria tomar como correcto sin verificacion.
- Sesgos: no documentados para este paquete; heredados del base Gemma.
- Licencia Apache 2.0 declarada, pero conviene verificar los terminos del modelo base de Google antes de un uso comercial, ya que la model card no detalla posibles restricciones adicionales.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: sin validacion externa de la comunidad.
- Los resultados de la busqueda web sobre "merge" corresponden a herramientas de fusion de PDF y no guardan relacion con este modelo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Merge-ai-demo/merge-ia
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Version 4 bits de origen: https://huggingface.co/mlx-community/gemma-4-26b-a4b-it-4bit
- Repositorio de la aplicacion Meliro: https://github.com/Merge-ai-demo/merge
