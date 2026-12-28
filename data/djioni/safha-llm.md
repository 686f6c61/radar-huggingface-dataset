# Djioni/Safha-LLM

## Resumen
Safha-LLM es un modelo de generacion de texto publicado por el usuario Djioni en Hugging Face, derivado de la familia Gemma 3 (etiqueta `gemma3_text`) y empaquetado en formato MLX con cuantizacion de 4 bits. Esta orientado a generacion de texto y uso conversacional en ingles, y se distribuye como un repositorio de 15,2 GB con acceso restringido (gated), lo que obliga a aceptar condiciones antes de descargarlo.

El modelo emplea la arquitectura Gemma 3 text, una familia de transformers densos con soporte de ventana de contexto amplia y decodificacion autoregresiva estandar. Al estar convertido a MLX, su consumo principal es Apple Silicon mediante la libreria mlx, no GPUs CUDA. La ficha tecnica publica es minima: no se declaran parametros, contexto, licencia ni resultados de evaluacion, y el recuento de parametros aparece sin verificar en la propia plataforma.

Su relevancia practica es limitada pero concreta: sirve como ejemplo de conversion a MLX de un modelo Gemma 3 en 4 bits para inferencia local en Mac, y como punto de partida para quien quiera evaluar ese pipeline de cuantizacion. Dado que el numero de descargas y likes es cero en el momento de la consulta, se trata de un artefacto recien creado y sin validacion comunitaria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Gemma 3 text (transformer denso, decodificador autoregresivo), convertido a MLX |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible en la ficha del repositorio; depende de la configuracion de la variante Gemma 3 subyacente, no declarada |
| Tipos de cuantizacion | 4-bit (formato MLX); no se documentan otras variantes |
| Idiomas soportados | ingles (en) |
| Licencia | no disponible (el repositorio esta gated y no muestra licencia declarada) |
| Formato de pesos | safetensors (repositorio MLX) |

## Arquitectura y entrenamiento
La etiqueta `gemma3_text` indica que el modelo es una adaptacion o conversion de la rama text-only de Gemma 3, una arquitectura transformer de decodificador denso con atencion de patron estandar y normalizacion RMSNorm sobre capas. La conversion a MLX implica reempaquetado de pesos a `safetensors` y cuantizacion de 4 bits, un esquema habitual en el ecosistema Apple MLX para reducir huella de memoria y aproveitar el motor Metal en Apple Silicon.

No se dispone de informacion sobre el proceso de entrenamiento de esta variante: no consta numero de tokens, composicion del dataset, ni si se aplico RLHF, DPO o ajuste fino adicional por parte del autor. Tampoco se documentan innovaciones tecnicas propias de esta version respecto al modelo base. Cualquier dato sobre la arquitectura de Gemma 3 que se consulte debe verificarse en la model card oficial de Gemma 3, no en este repositorio.

## Capacidades
- Generacion de texto en ingles en modo conversacional y de completado.
- Instrucciones de chat multi-turno, segun la etiqueta `conversational`.
- Razonamiento general, matematicas y codigo heredados del modelo base Gemma 3 text; sin mediciones declaradas en este repositorio.
- Soporte de tool calling / function calling: no disponible de forma explicita en la informacion del repositorio; dependeria del modelo base y del formato de prompt utilizado.
- Soporte de agentes y razonamiento multi-paso: no documentado en esta ficha.
- Multilingue: no; la ficha solo declara ingles.
- Capacidades especiales (modo thinking, vision, audio): no disponibles en esta variante; la etiqueta es `gemma3_text`, sin componente de vision declarado.

## Casos de uso
- Inferencia local en Apple Silicon: el repo esta en formato MLX 4-bit, por lo que puede cargarse con `mlx-lm` en Mac con chip M para pruebas de chat y completado sin CUDA.
- Evaluacion de pipelines de cuantizacion: util para comparar la perdida de calidad de la conversion a 4 bits MLX frente a los pesos originales de Gemma 3 en tareas de generacion.
- Prototipado de asistentes conversacionales en ingles: permite levantar un chatbot local basico con la libreria mlx antes de mover la carga a un servidor.
- Base para experimentos academicos de cuantizacion: el formato 4-bit MLX y los safetensors permiten medir perplejidad y rendimiento en tareas concretas para estudiar degradacion por cuantizacion.
- Aplicaciones off-line sensibles a privacidad: al ejecutarse en local en un equipo Apple, se evita enviar prompts a servicios externos, siempre respetando las condiciones gated del repositorio.
- Banco de pruebas para integraciones de tool calling: si el modelo base expone esa capacidad, puede usarse como entorno experimental para validar parsers de tool calls en un stack MLX.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada: el repositorio ocupa 15,2 GB en disco; no se declara el numero de parametros, por lo que no puede calcularse con rigor la memoria de inferencia. La plataforma advierte expresamente que no se infiera tamano de pesos ni VRAM a partir del recuento de parametros.
- GPU compatibles: no aplica CUDA por tratarse de formato MLX; el runtime objetivo es Apple Silicon con Metal.
- Equipos consumer: variable segun la memoria unificada del Mac; con 15,2 GB de pesos en disco, una maquina con 16 GB unificados dejaria poco margen, y se recomienda al menos una configuracion con 24-32 GB o superior.
- Opciones de despliegue: `mlx-lm` (inferencia y servidor local). No se garantiza compatibilidad directa con vLLM, TGI, llama.cpp u Ollama, al estar los pesos en formato MLX safetensors y no en GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura | Contexto | Licencia | Formato |
|---|---|---|---|---|
| Safha-LLM | Gemma 3 text, MLX 4-bit | no disponible | no disponible | safetensors MLX |
| Gemma 3 text (original) | Transformer denso | segun variante oficial, verificable en la model card oficial | Gemma Terms of Use | safetensors |
| Otros repos MLX de Gemma 3 en el Hub | Transformer denso, MLX 4-bit | no disponible | segun el autor de cada repo | safetensors MLX |

No hay datos publicados de rendimiento para Safha-LLM que permitan comparar calidad con alternativas.

## Limitaciones y advertencias
- La ficha no declara licencia, y el repositorio esta gated: es obligatorio aceptar condiciones en Hugging Face y revisar esos terminos antes de cualquier uso comercial.
- El modelo deriva de Gemma 3, por lo que estan sujetos a las condiciones de la familia Gemma, aunque no se expliciten en esta ficha; verificar el uso permitido y las restricciones de redistribucion.
- Solo soporta ingles segun las etiquetas; no se recomienda para castellano ni otros idiomas.
- Sin benchmarks publicados ni validacion comunitaria (0 descargas, 0 likes): el riesgo de alucinacion y la calidad real de la cuantizacion 4-bit no estan medidos.
- El formato MLX limita el despliegue a Apple Silicon; no es portable a GPU NVIDIA sin reconversion.
- No se documenta si el modelo conserva las capacidades de tool calling o agentes del base; hay que verificarlo empiricamente antes de usarlo en produccion.
- La ausencia de informacion sobre el contexto real y sobre el recuento de parametros impide dimensionar el despliegue con garantias.

## Enlaces
- Hugging Face: https://huggingface.co/Djioni/Safha-LLM
- Model card oficial de Gemma 3 (modelo base): no disponible en la informacion proporcionada; consultar el Hub de Google en Hugging Face.
