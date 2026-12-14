# agu18dec/mOre-lenses

## Resumen

OLens es un conjunto de adaptadores LoRA (r16) publicados por el usuario agu18dec bajo el identificador `agu18dec/mOre-lenses`. No es un modelo generativo convencional, sino una herramienta de interpretabilidad: convierte una activacion del residual stream de un modelo sujeto (la salida del bloque decodificador L en un token concreto) en texto legible, ya sea reconstruyendo el fragmento que la produjo o enumerando los conceptos que la codifican. El repositorio agrupa adaptadores para catorce modelos base distintos, entre ellos Gemma-4-31B-it, las tallas densas de Qwen3.5 (0.8B, 2B, 4B y 9B), Qwen3.6-27B, Qwen3-8B, GLM-5.3-Flash, DeepSeek-V4-Flash, Kimi-K2-Instruct-0905, Kimi-Linear-48B-A3B-Instruct y los Olmo de allenai.

La relevancia del proyecto reside en su receta completa y reproducible: cada adaptador publicado es exactamente el que puntuo una etiqueta de WorkspaceBench, y el repositorio incluye la configuracion de cada ejecucion (transformacion, alpha, escala congelada, plantilla de prompt y token de slot) en ficheros `olens.json`. El pipeline se construye en cuatro etapas encadenadas (reconstructor de activaciones, inversor, destilacion y RL con GRPO), todas basadas en LoRA sobre el propio modelo sujeto.

El tamano del repositorio es de 34,6 GB, coherente con la acumulacion de adaptadores para modelos de hasta 31B y 48B de parametros. La licencia es "other" con nombre `per-base-model`: cada adaptador hereda la licencia de su modelo base, lo que implica condiciones distintas segun la variante. No se declaran idiomas soportados ni pipeline de Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (r16) sobre modelos transformer densos y MoE; incluye un puente lineal (`bridge.pt`) para el caso Kimi |
| Parametros totales | no disponible (adaptadores LoRA; el tamano depende del modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (heredada del modelo base) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | other / per-base-model (cada adaptador hereda la licencia de su base) |
| Formato de pesos | safetensors (adaptadores PEFT), mas `bridge.pt` para Kimi |

## Arquitectura y entrenamiento

OLens se articula en cuatro etapas, todas LoRA con rango 16 sobre el modelo sujeto. La primera es el reconstructor de activaciones (AR): lee un fragmento de texto de 1 a 32 tokens precedido por una etiqueta `[Layer NN]` y predice el residual del sujeto en esa capa mediante una cabeza lineal por capa, entrenada con una perdida blanqueada. Sus reconstrucciones alimentan al inversor y sus embeddings definen la recompensa del RL. La segunda etapa es el inversor: dado un vector inyectado en un token de slot, genera el fragmento de texto que lo produjo; se entrena una epoca sobre pares (reconstruccion del AR, fragmento) con `k=4` capas aleatorias por recorte y la transformacion `scaled`, donde `v = s * h` con una unica escala global congelada `s` ajustada para que la norma inyectada mediana sea `alpha = 16000`.

La tercera etapa, destilacion, parte de residuales verdaderos reservados: se extraen `k' = 64` muestras del propio inversor del sujeto (T=1, top-p 0.95), una seleccion OMP no negativa sobre los embeddings del AR escoge los conceptos que reconstruyen conjuntamente `h` (candidatos de prefijo 2 a 32, shrink eps 0.005, ganancia minima 0.005) y el modelo de destilacion, inicializado desde el inversor, se afina con SFT para emitirlos como vinetas `- `, con la transformacion `unit` (`v = alpha * h/|h|`). La cuarta etapa aplica GRPO durante 600 pasos partiendo del modelo destilado; la recompensa es una reconstruccion por minimos cuadrados no negativos, conjunta, blanqueada y de norma unitaria, del `h` verdadero a partir de los embeddings del AR de las vinetas generadas, contrastada contra distractores.

Una innovacion destacable es el diseno "el lente lee el modelo con el modelo": cada adaptador se aplica al propio modelo base del sujeto. La excepcion es Kimi-K2-Instruct-0905 (d 7168), cuyo lector es un modelo separado, Kimi-Linear-48B-A3B-Instruct (d 2304), unido mediante LoRA mas un puente lineal de 7168 a 2304. El vector inyectado sustituye la salida del modulo de embeddings de entrada en la posicion del slot, despues del escalado interno sqrt(d) de Gemma.

## Capacidades

- Inversion de activaciones: dado un vector del residual stream en una capa y token concretos, genera el fragmento de texto que lo produjo (prompt `continuation_raw`).
- Enumeracion de conceptos: para residuales verdaderos, emite una lista de conceptos en vinetas que codifican la activacion (prompt `concepts_raw`).
- Reconstruccion de activaciones: el modulo AR predice el residual del sujeto en una capa a partir de un fragmento de texto de 1 a 32 tokens.
- Cobertura multi-modelo: adaptadores para catorce modelos base de familias diversas (Gemma, Qwen, GLM, DeepSeek, Kimi, Olmo).
- Soporte de lectura por capas: cada `olens.json` declara las capas validas en `read["layers"]`.
- Integracion con PEFT y transformers: carga mediante `PeftModel.from_pretrained` e inyeccion sobre `inputs_embeds`.
- No se documentan capacidades de tool calling, agentes, vision ni audio; el proposito es exclusivamente interpretativo.

## Casos de uso

- Auditoria de representaciones internas: leer la activacion de un modelo en produccion para comprobar que conceptos activa ante una entrada concreta, usando el inversor o el modelo de destilacion segun se necesite texto literal o conceptos.
- Investigacion en interpretabilidad mecanicista: comparar que conceptos emergen en distintas capas de un mismo modelo (por ejemplo, Qwen3.5-9B en las capas declaradas en `olens.json`) para trazar la evolucion de una representacion.
- Deteccion de sesgos y contenido problematico: inspeccionar las activaciones asociadas a terminos sensibles y verificar si el modelo codifica conceptos estereotipados antes de que se materialicen en la salida.
- Validacion de modelos tras fine-tuning: aplicar el lente al modelo ajustado y contrastar sus activaciones con las del modelo original para detectar derivas representacionales.
- Analisis comparativo entre arquitecturas: usar los adaptadores de las tallas densas de Qwen3.5 (0.8B a 9B) para estudiar como escala la codificacion conceptual con el tamano del modelo.
- Docencia y divulgacion: ilustrar con texto legible como un transformer representa el contexto, empleando la receta publicada y los prompts documentados como material reproducible.
- Depuracion de comportamientos anomalos: ante una respuesta incorrecta, invertir la activacion del token relevante para identificar el fragmento de contexto que la condiciono.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona puntuaciones de WorkspaceBench ("all-Opus WorkspaceBench scores") asociadas a cada adaptador, pero no incluye los valores numericos en el extracto disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma agregada; depende del modelo base. Un adaptador LoRA r16 anade una sobrecarga pequena, pero el sujeto debe cargarse completo.
- GPU recomendadas: no disponibles en la informacion proporcionada. Por tamano de los sujetos, los casos de 27B a 48B requieren GPU de datacenter (A100, H100) o configuraciones multi-GPU; los sujetos de 0.8B a 9B caben en GPU de consumo con cuantizacion o en bf16 segun el caso.
- Cabe en GPU de consumo: si para los sujetos de menor tamano (Qwen3.5-0.8B, 2B, 4B y, con margen, 9B en bf16 en tarjetas de 24 GB); no para los sujetos de 27B o superiores sin cuantizacion agresiva.
- Opciones de despliegue: la model card demuestra el uso con `transformers` y `peft` (carga en bfloat16 con `device_map="auto"`). No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, y el flujo de inyeccion sobre `inputs_embeds` no es directamente compatible con servidores de inferencia estandar.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Aspecto | OLens (mOre-lenses) | SAE (sparse autoencoders) | Logit lens / tuned lens |
|---|---|---|---|
| Proposito | Invertir activaciones a texto y conceptos | Descomponer activaciones en caracteristicas dispersas | Proyectar activaciones a vocabulario |
| Entrenamiento | LoRA r16 en cuatro etapas (AR, inversor, destilacion, GRPO) | Entrenamiento especifico por capa y modelo | A menudo sin entrenamiento o ajuste ligero |
| Salida | Texto libre y listas de conceptos | Caracteristicas latentes (no texto) | Distribucion sobre tokens |
| Cobertura multi-modelo | 14 modelos base | Variable, normalmente un modelo por estudio | Variable |
| Licencia | per-base-model | Depende del autor | Depende del autor |
| Disponibilidad | Repositorio publico en Hugging Face | Repositorios dispersos | Implementaciones abiertas diversas |

No se dispone de datos de rendimiento cuantitativos para establecer una comparacion numerica con estas alternativas.

## Limitaciones y advertencias

- Proposito interpretativo, no generativo: los adaptadores no estan pensados para producir respuestas de usuario final; usarlos como modelo de chat carece de sentido.
- Cobertura limitada a capas declaradas: la inversion solo es valida en las capas listadas en `read["layers"]` de cada `olens.json`; fuera de ellas el resultado no esta garantizado.
- Dependencia del modelo base exacto: cada adaptador se aplica a su sujeto propio; mezclar adaptador y base distintos invalida la lectura.
- Caso Kimi especial: para `kimi-k2-instruct-0905` el codigo de ejemplo de la model card no aplica tal cual, ya que requiere el puente lineal `bridge.pt` y un lector separado.
- Riesgo de alucinacion en la lectura: el inversor y el modelo de destilacion generan texto plausible; una lectura no equivale a una prueba causal de que el modelo "piense" eso.
- Licencias heterogeneas: al heredar la licencia de cada base, las condiciones de uso comercial varian por adaptador y deben revisarse caso por caso; la licencia del repositorio es "other".
- Idiomas no declarados: no se especifica que lenguas cubre la lectura; la calidad fuera del ingles no esta documentada.
- Sesgos: no documentados en la informacion disponible; al reflejar las representaciones del sujeto, el lente puede reproducir sus sesgos.
- Madurez: 0 descargas y 1 like en el momento de la consulta, lo que sugiere validacion externa escasa.
- Requisitos de memoria: los sujetos de mayor tamano exigen hardware de datacenter, lo que limita la reproducibilidad para investigadores independientes.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/agu18dec/mOre-lenses
- Modelo base Qwen3-8B: https://huggingface.co/Qwen/Qwen3-8B
- Modelo base Gemma-4-31B-it: https://huggingface.co/google/gemma-4-31B-it
- Modelo base Kimi-K2-Instruct-0905: https://huggingface.co/moonshotai/Kimi-K2-Instruct-0905
- Modelo base Kimi-Linear-48B-A3B-Instruct: https://huggingface.co/moonshotai/Kimi-Linear-48B-A3B-Instruct
- Modelo base Olmo-3.1-32B-Instruct: https://huggingface.co/allenai/Olmo-3.1-32B-Instruct
- Modelo base Olmo-3-7B-Instruct: https://huggingface.co/allenai/Olmo-3-7B-Instruct
- Documentacion de PEFT: https://huggingface.co/docs/peft
- Los resultados de busqueda web proporcionados no contienen enlaces relevantes sobre este modelo.
