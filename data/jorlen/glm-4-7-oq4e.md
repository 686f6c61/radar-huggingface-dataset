# Jorlen/GLM-4.7-oQ4e

## Resumen

GLM-4.7-oQ4e es una cuantizacion en formato oQ4e (4 bits con precision mixta sensible a la sensibilidad de cada capa y reajuste por minimos cuadrados) del modelo zai-org/GLM-4.7, un modelo de mezcla de expertos (MoE) de 357.000 millones de parametros totales con 32.000 millones activos y 200.000 tokens de contexto. La ha publicado el usuario Jorlen, construida a partir del checkpoint original en bfloat16 con la herramienta oMLX 0.8.9.

Su interes practico es que ofrece una version de aproximadamente 4,7 bits por peso (bpw) que reduje el peso en disco a 202,36 GB frente al checkpoint bfloat16 original, manteniendo un mayor nivel de precision en las capas mas sensibles que una cuantizacion uniforme de 4 bits. La cuantizacion es compatible tanto con oMLX como con mlx-lm, los dos motores de inferencia habituales en Apple Silicon, de modo que permite ejecutar un modelo MoE de gran escala en un Mac con memoria unificada de 256 GB. La licencia declarada es MIT.

Es relevante ahora porque el ecosistema de inferencia local en macOS esta creciendo y las cuantizaciones sensibles a precision mixta permiten acercar modelos de frontera a hardware de consumo y de estacion de trabajo, aunque con requisitos de memoria muy exigentes y sin decodificacion especulativa nativa por la falta de soporte de MTP en los loaders actuales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (glm4_moe) de tipo transformer |
| Parametros totales | 357B |
| Parametros activos | 32B |
| Longitud de contexto | 200K tokens |
| Tipos de cuantizacion | oQ4e (4 bits, precision mixta sensible + reajuste por minimos cuadrados), ~4,7 bpw |
| Idiomas soportados | Ingles y chino (en, zh) |
| Licencia | MIT |
| Formato de pesos | MLX cuantizado (compatible con oMLX y mlx-lm) |

## Arquitectura y entrenamiento

El modelo subyacente, zai-org/GLM-4.7, es un transformer de mezcla de expertos con 357.000 millones de parametros totales y 32.000 millones activos, y una ventana de contexto de 200.000 tokens. El repositorio es una cuantizacion, no un modelo entrenado desde cero: los pesos se derivan del checkpoint original en bfloat16 mediante el flujo oQ4e de oMLX 0.8.9.

La innovacion tecnica destacable de esta build es el esquema oQ4e: en lugar de aplicar una cuantizacion uniforme de 4 bits, asigna mayor precision a las capas sensibles y reajusta los pesos frente a activaciones de calibracion, con un imatrix por defecto de oMLX. El resultado queda en ~4,7 bits por peso y un total de 202,36 GB. Un detalle importante es que el checkpoint original incluye una cabeza de prediccion multi-token (MTP, capa layers.92), pero los loaders de glm4_moe en mlx-lm y oMLX actualmente eliminan esa capa durante la conversion y no soportan decodificacion especulativa nativa: esta build opera en modo de decodificacion estandar de un token a la vez. No se dispone de informacion sobre datos de entrenamiento, RLHF o DPO, ya que no se incluyen en la informacion disponible.

## Capacidades

- Generacion de texto en ingles y chino, con soporte de conversacion multiturno.
- Razonamiento y generacion de codigo, heredados del modelo base GLM-4.7 (357B-A32B MoE).
- Ventana de contexto de 200.000 tokens, adecuada para documentos largos y contexto extendido.
- Compatible con los motores oMLX (provee API local compatible con OpenAI) y mlx-lm.
- Ejecucion local en Apple Silicon con memoria unificada de 256 GB.
- No incluye MTP ni decodificacion especulativa en esta build.
- Precios de muestreo por defecto: temperature 1.0, top_p 0.95, top_k 40 (valores de Z.ai).
- Capacidades de vision, audio, tool calling o agentes: no disponibles en la informacion proporcionada para esta ficha.

## Casos de uso

- Asistencia de desarrollo en local sobre Mac: el modelo puede integrarse en flujos de trabajo con mlx-lm u oMLX via su API compatible con OpenAI para generar codigo en un entorno sin conexion, aprovechando los 32B parametros activos del MoE para mantener velocidad de inferencia razonable pese al tamano total.
- Analisis de documentos extensos: la ventana de 200.000 tokens permite procesar informes, libros tecnicos o bases de codigo completas en una sola pasada.
- Prototipado de agentes conversacionales: la API local compatible con OpenAI facilita conectarlo a frameworks de agentes para pruebas en local, aunque la ausencia de tool calling documentada limita las integraciones de funciones.
- Investigacion de tecnicas de cuantizacion: este repo sirve como referencia practica de oQ4e para comparar calidad frente a cuantizaciones uniformes de 4 bits en un MoE de gran escala.
- Sincronizacion y servidor interno: en entornos de investigacion que no pueden enviar datos a la nube, el modelo puede servirse en un Mac con 256 GB de memoria unificada.
- Evaluacion comparativa de engines: permite validar el funcionamiento de oMLX y mlx-lm con arquitecturas glm4_moe de gran tamano.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada para inferencia: 202,36 GB para los pesos cuantizados, mas el espacio adicional para la cache KV en contextos largos. El autor recomienda un Apple Silicon Mac con 256 GB de memoria unificada para dejar margen para la cache KV y ventanas de contexto largas.
- GPU recomendadas: Apple Silicon Mac con 256 GB de memoria unificada. No hay datos sobre ejecucion en GPU NVIDIA u otras plataformas.
- Cabe en consumer GPU: no con la evidencia disponible; el requisito documentado es 256 GB de memoria unificada en Mac.
- Opciones de despliegue: oMLX (API local compatible con OpenAI) y mlx-lm (por ejemplo, `mlx_lm.generate`).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Licencia | Plataforma | Disponibilidad |
|---|---|---|---|---|---|
| GLM-4.7-oQ4e (este repo) | 357B / 32B | 200K | MIT | MLX (oMLX, mlx-lm) | Hugging Face, ~202,36 GB, 0 descargas |
| zai-org/GLM-4.7 (base) | 357B / 32B | 200K | no disponible | no disponible | Hugging Face, checkpoint bfloat16 |
| Otras cuantizaciones uniformes de 4 bits de GLM-4.7 | 357B / 32B | 200K | no disponible | MLX | no disponible en la informacion |
| Modelos MoE de escala comparable en MLX | no disponible | no disponible | no disponible | no disponible | no disponible |

Nota: no se dispone de datos de rendimiento comparativo en la informacion proporcionada; la comparativa se limita a parametros, contexto, licencia y disponibilidad.

## Limitaciones y advertencias

- Requisito de memoria extremo: necesita un Mac con 256 GB de memoria unificada, por encima de la mayoria de equipos consumer.
- Sin decodificacion especulativa: la cabeza MTP del checkpoint original se elimina en la conversion y esta build opera en decodificacion de un token, lo que penaliza la velocidad en contextos largos.
- Riesgo de alucinacion y sesgos: no hay informacion especifica para esta cuantizacion; los modelos de lenguaje de gran escala presentan riesgo de alucinacion, especialmente en idiomas con menos datos de entrenamiento.
- Idiomas limitados: la model card solo declara ingles y chino; el rendimiento en castellano no esta documentado.
- Cuantizacion sin evaluacion publicada: no hay benchmarks que midan la perdida de calidad respecto al checkpoint original.
- Licencia MIT declarada en este repo, pero la licencia del modelo base zai-org/GLM-4.7 no se detalla en la informacion proporcionada; conviene verificarla antes de uso comercial.
- Repositorio con 0 descargas y 0 likes: no hay evidencia de validacion por la comunidad ni de quien mantiene la build.
- Compatibilidad limitada a oMLX y mlx-lm: no hay soporte documentado para vLLM, llama.cpp, Ollama u otros motores.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Jorlen/GLM-4.7-oQ4e
- Modelo base: https://huggingface.co/zai-org/GLM-4.7
- Repositorio de oMLX: https://github.com/jundot/omlx
