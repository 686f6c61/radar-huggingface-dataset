# eightman999/v3v4-novel-150m-ja

## Resumen

J-LLM Novel 150M JA es un modelo de lenguaje de 132 millones de parámetros (según los pesos en safetensors) desarrollado por el usuario independiente eightman999 dentro de su plan experimental "v3v4". Está especializado en la generación de novelas en japonés y se distribuye bajo licencia CC BY-SA 4.0. No es un modelo de propósito general: su entrenamiento se centra en ficción japonesa, incluyendo contenido para adultos, y el propio autor advierte que no sirve para chat ni para responder preguntas.

El modelo emplea una arquitectura transformer decoder-only de 12 capas con dimensión oculta 768, 12 cabezas de atención, FFN de 3600 y un vocabulario BPE propio de 49.152 tokens con byte fallback. Soporta una ventana de contexto de 4.096 tokens. Se publica en dos variantes: NV1C3, que genera primero un "reparto de personajes" (etiqueta cast) y luego el cuerpo narrativo (etiqueta story), y NV1C2, que escribe directamente sin planificación previa.

Su relevancia es acotada pero interesante para quien investiga modelos pequeños de dominio específico: demuestra que un modelo de 132M puede estructurar una narración con planificación explícita y control de longitud, y ofrece pesos convertidos a formato GPT-2 estándar (fp16, safetensors) compatibles con `AutoModelForCausalLM` de transformers. No dispone de soporte para llama.cpp/GGUF ni MLX.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (12 capas, d=768, 12 heads, FFN 3600) |
| Parametros totales | 132.453.888 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4.096 tokens |
| Tipos de cuantizacion | no disponible (pesos publicados en fp16 safetensors; no hay GGUF) |
| Idiomas soportados | Japones (ja) |
| Licencia | CC BY-SA 4.0 |
| Formato de pesos | safetensors (formato nativo NV1C3/NV1C2 y conversion a formato GPT-2 fp16) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only con 12 capas, dimensión de modelo 768, 12 cabezas de atención y FFN de 3600 unidades. Usa embeddings posicionales sinusoidales, LayerNorm pre-LN, activación GELU exacta y comparte los embeddings de entrada y salida, escalando la entrada por √d. El vocabulario es un BPE propio de 49.152 tokens con byte fallback. La conversión al formato GPT-2 estándar requiere reemplazar el escalado de entrada por √d con un escalado de todo el flujo residual por 1/√d, introducir las posiciones sinusoidales en `wpe` y ajustar las proyecciones de salida de cada bloque y el eps de LayerNorm; la diferencia de logits respecto a la implementación original es inferior a 0,012 en fp32.

No se detalla en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas de RLHF o DPO. La model card indica que el modelo se entrenó con novelas y documentos web en japonés que incluyen contenido para adultos. La innovación destacable es el formato de planificación NV1C3: el modelo escribe primero un registro de personajes y sinopsis bajo la etiqueta cast y después el cuerpo narrativo bajo la etiqueta story, lo que permite separar planificación y redacción en un modelo de tamaño muy reducido. El tokenizador requiere la versión 0.22.2 de `tokenizers`, ya que la rama 0.23 ignora `encode_special_tokens` y no maneja correctamente los tokens reservados.

## Capacidades

- Generación de texto narrativo en japonés: escenas, relatos cortos y novelas de hasta varios miles de caracteres con control de longitud aproximada.
- Planificación narrativa en dos fases (variante NV1C3): genera un reparto de personajes y sinopsis antes de redactar el cuerpo.
- Redacción directa sin planificación (variante NV1C2).
- Continuación de texto existente mediante la opción `--continue-novel`.
- Control de longitud mediante `--target`, con umbrales de parada al 80 %, 100 % y corte forzado al 130 % del objetivo.
- Conversación multi-turno básica mediante plantilla de chat con roles usuario/asistente y comandos `/reset` y `/quit` en `chat.py`.
- No soporta tool calling, function calling, agentes, visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Generación de relatos cortos en japonés: el modelo produce escenas de aproximadamente 800 a 1.000 caracteres con `min_new_tokens` ajustado a la mitad del objetivo, adecuado para prototipos de ficción y ejercicios creativos.
- Planificación de tramas antes de escribir: usando `--think` o añadiendo la etiqueta cast al final del prompt, se obtiene primero un reparto de personajes y una sinopsis que sirven como borrador estructurado para un guion o una novela.
- Continuación de manuscritos: con `--continue-novel` y `--prompt-file` se puede pasar un fragmento existente y pedir la continuación con una longitud concreta, útil para desbloquear borradores.
- Generación de variantes de una misma escena: al ser un modelo pequeño y rápido, permite producir múltiples versiones de un pasaje para selección editorial posterior.
- Experimentación académica con modelos pequeños de dominio: sirve como banco de pruebas para estudiar planificación explícita, control de longitud y conversión de arquitecturas no estándar a formato GPT-2.
- Prototipado de asistentes de escritura creativa en japonés: integrable vía `transformers` en un servicio ligero que genere borradores que un humano revise después.
- Generación de material de ficción para adultos: el modelo está entrenado con ese tipo de contenido, aunque requiere revisión y filtrado por parte del operador.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos en fp16 ocupan aproximadamente 265 MB (132M parámetros × 2 bytes); en fp32, unos 530 MB. El repo completo pesa 1,1 GB por incluir varias copias de los pesos.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM libre es suficiente; el modelo cabe holgadamente en RTX 3060, RTX 4090, A100 y H100.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU consumer moderna e incluso en iGPU con suficiente memoria compartida.
- Opciones de despliegue: `transformers` con `AutoModelForCausalLM` (subcarpeta `transformers`), el script `chat.py` incluido (selecciona MPS, CUDA o CPU automáticamente). No hay soporte para llama.cpp/GGUF, Ollama, vLLM ni MLX según la model card.
- Latencia y throughput: no disponibles en la información proporcionada; al ser un modelo de 132M, la generación en GPU consumer debería ser rápida, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idioma | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| J-LLM Novel 150M JA | 132M | 4.096 | Japones | CC BY-SA 4.0 | safetensors (nativo y GPT-2) | Especializado en novela japonesa, con planificación cast/story |
| Modelos GPT-2 pequeños (p. ej. distilgpt2) | ~82M-124M | 1.024 | Ingles principalmente | MIT / Apache 2.0 | safetensors, GGUF | Generales, sin especialización en japonés ni en ficción |
| Modelos japoneses pequeños de dominio público | no disponible | no disponible | Japones | variable | variable | No se dispone de datos comparativos verificados en la información proporcionada |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información disponible.

## Limitaciones y advertencias

- Modelo pequeño: propenso a incoherencias argumentales y a bucles de repetición.
- Puede duplicar nombres de personajes en el registro de reparto generado.
- No está pensado para chat ni para responder preguntas; su uso conversacional produce resultados pobres.
- Entrenado con contenido para adultos en japonés: puede generar texto explícito sin aviso; el autor declina responsabilidad sobre las salidas.
- Solo soporta japonés; no hay capacidades multilingües.
- Ventana de contexto limitada a 4.096 tokens.
- Sin soporte para llama.cpp/GGUF ni MLX, lo que restringe el despliegue en entornos optimizados para CPU o Apple Silicon más allá de MPS.
- Requiere `tokenizers==0.22.2`; versiones 0.23 manejan mal los tokens reservados y rompen el formato de planificación.
- Licencia CC BY-SA 4.0: permite uso comercial, modificación y redistribución, pero exige atribución al modelo original, enlace a la licencia y mención de cambios, y obliga a aplicar la misma licencia o una compatible a las versiones modificadas distribuidas.
- Los derechos sobre las obras originales usadas en el entrenamiento pertenecen a sus respectivos titulares y no quedan alterados por la licencia del modelo.
- Riesgo de alucinación y de reproducción de sesgos presentes en los datos de entrenamiento; no se documentan evaluaciones de sesgo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/eightman999/v3v4-novel-150m-ja
- URL del modelo original citada en la model card: https://huggingface.co/eightman999/j-eucalyptus-v3v4-150m-ja
- Licencia CC BY-SA 4.0: https://creativecommons.org/licenses/by-sa/4.0/
