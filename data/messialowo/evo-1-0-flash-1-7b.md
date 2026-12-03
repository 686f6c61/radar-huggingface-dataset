# MessialOWO/Evo-1.0-flash-1.7B

## Resumen

Evo-1.0-flash-1.7B es un modelo de lenguaje conversacional de 1.720.574.976 parámetros desarrollado por Team Evoke (叩虚责有) y publicado por el usuario MessialOWO en Hugging Face. Se trata de un ajuste fino (fine-tuning) del modelo base Qwen/Qwen3-1.7B mediante LoRA de rango 64 posteriormente fusionado en los pesos finales, distribuido en formato safetensors con pesos fp16 listos para usar bajo licencia Apache 2.0.

El modelo está orientado a la generación de texto conversacional con un modo de razonamiento explícito: antes de responder, despliega una cadena de pensamiento (chain-of-thought) usando etiquetas think, con un estilo de autoexamen que incluye cuestionamientos internos y una verificación final de la respuesta. El entrenamiento se realizó sobre un conjunto pequeño de 452 ejemplos en formato Alpaca, cubriendo dominios como razonamiento de preguntas y respuestas, lógica matemática, programación, instrucción y traducción, escritura creativa, identidad y creación de contenido para adultos.

Su relevancia actual es limitada pero concreta: es un modelo pequeño (1.7B) que cabe en hardware de consumo, se distribuye también como cuantización int4 para MNN Chat en Android (aproximadamente 1.1 GB) y sirve como ejemplo de ajuste fino ligero con LoRA fusionado sobre la familia Qwen3. No obstante, su volumen de entrenamiento es muy reducido y su comunidad es prácticamente inexistente (412 descargas, 0 likes en el momento de la consulta).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen3-1.7B); ajuste fino LoRA fusionado |
| Parametros totales | 1.720.574.976 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible (heredada del base Qwen3-1.7B, no confirmada en la model card) |
| Tipos de cuantizacion | fp16/bf16 (pesos publicados); int4 para MNN Chat (Android) |
| Idiomas soportados | Chino (zh) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors; paquete MNN int4 (evo-flash-mnn-int4.zip) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen3-1.7B, un transformer decoder-only denso. Sobre ese modelo base se aplicó un ajuste fino supervisado (SFT) con LoRA de rango 64, alpha 128, dropout 0.05 y módulos objetivo all-linear, que posteriormente se fusionó en los pesos completos en fp16. Los hiperparámetros declarados son: learning rate 8e-5, batch size 4 con acumulación de gradientes de 4, 3 épocas, longitud de secuencia 1536 y scheduler coseno, con precisión bf16/fp16 adaptativa.

El conjunto de entrenamiento es notablemente pequeño: 452 ejemplos en formato Alpaca, con cadenas de pensamiento de aproximadamente 440 caracteres de longitud media. No se menciona uso de RLHF, DPO ni datos de preferencia; el proceso es exclusivamente SFT. La innovación técnica destacable es el estilo de razonamiento inducido mediante datos: el modelo genera autoexamen explícito con expresiones de duda y verificación final antes de dar la respuesta. No se documentan innovaciones arquitectónicas propias (atención lineal, decodificación especulativa ni mecanismos híbridos).

## Capacidades

- Generación de texto conversacional multi-turno con plantilla de chat compatible con Qwen.
- Razonamiento explícito mediante cadena de pensamiento con etiquetas think, incluyendo autoexamen y verificación final.
- Razonamiento de preguntas y respuestas y lógica matemática básica (entrenado en ese dominio, sin benchmarks publicados).
- Generación de código y programación dentro de los dominios de SFT.
- Ejecución de instrucciones y traducción entre chino e inglés.
- Escritura creativa y creación de contenido para adultos (el autor declara ausencia de censura salvo en temas políticos y contenido ilegal).
- Identidad definida: se presenta como Evoke/Evo, desarrollado por Team Evoke, y declara no inventar información que no conoce.
- Soporte de tool calling / function calling: no disponible (no declarado).
- Soporte de agentes y razonamiento multi-paso: no disponible (no declarado).
- Capacidades de visión o audio: no disponibles.

## Casos de uso

- Asistente conversacional ligero en local: el modelo cabe en GPU de consumo y puede desplegarse con transformers para conversaciones multi-turno en chino o inglés, aprovechando su plantilla de chat nativa.
- Prototipado de razonamiento con cadena de pensamiento: útil para experimentar con estilos de autoexamen y verificación antes de responder, en entornos de investigación sobre prompting y CoT.
- Aplicaciones móviles Android: la cuantización int4 para MNN Chat (aproximadamente 1.1 GB) permite ejecutar el modelo en dispositivos móviles sin conexión, para asistentes de bolsillo o demos.
- Generación de código asistida en entornos con recursos limitados: puede integrarse en editores o scripts como generador de fragmentos de código, aunque con calidad limitada por el tamaño del dataset de entrenamiento.
- Traducción zh-en de uso general: el modelo fue entrenado en instrucción y traducción entre ambos idiomas, por lo que puede usarse para traducciones simples en pipelines ligeros.
- Escritura creativa y generación de contenido narrativo: su SFT incluye escritura creativa y contenido para adultos, lo que lo hace adecuado para herramientas de ficción sin filtros estrictos, con las advertencias de seguridad correspondientes.
- Base para nuevos ajustes finos: al ser un modelo pequeño con licencia Apache 2.0 y pesos fp16 fusionados, sirve como punto de partida para experimentos de LoRA adicionales en dominios específicos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: aproximadamente 3,5 GB solo para pesos (1.72B parámetros × 2 bytes), más overhead de activaciones y caché KV; en la práctica, unos 4-5 GB.
- VRAM estimada en cuantización int4: aproximadamente 1,1 GB para el paquete MNN, ejecutable en móviles Android.
- GPU recomendadas: cualquier GPU con al menos 6 GB de VRAM para fp16 (RTX 3060, RTX 4060, RTX 4090); A100/H100 no son necesarias pero funcionan.
- Cabe en GPU de consumo: sí, en RTX 3060/4060 o superiores en fp16; en int4 cabe en dispositivos móviles.
- Opciones de despliegue: transformers (código de ejemplo en la model card), MNN Chat para Android; no se documenta soporte explícito para vLLM, llama.cpp, Ollama o TGI, aunque al ser un transformer Qwen3 estándar podría convertirse a GGUF.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Idiomas | Notas |
|---|---|---|---|---|---|
| Evo-1.0-flash-1.7B | 1.72B | No disponible | Apache 2.0 | zh, en | Ajuste fino LoRA de Qwen3-1.7B, 452 ejemplos |
| Qwen3-1.7B (base) | 1.72B | No disponible en esta ficha | Apache 2.0 | Multilingüe | Modelo base original, sin el estilo CoT inducido |
| Modelos de ~1.7B de la familia Qwen2.5 | ~1.5B | 32K (según documentación pública de Qwen) | Apache 2.0 | Multilingüe | Alternativa de tamaño similar con más datos de entrenamiento |

La comparación con el modelo base es la más directa: Evo-1.0-flash-1.7B hereda la arquitectura y capacidades de Qwen3-1.7B, pero sustituye el comportamiento conversacional por un estilo de razonamiento autoexaminado entrenado con muy pocos datos. No se dispone de benchmarks que permitan comparar rendimiento objetivamente con alternativas.

## Limitaciones y advertencias

- Dataset de entrenamiento muy reducido (452 ejemplos): alta probabilidad de sobreajuste al estilo y baja generalización a dominios no cubiertos.
- Riesgo elevado de alucinación, especialmente en temas fuera de los dominios de SFT; el propio autor indica que el modelo debe declarar lo que no sabe, pero no hay garantía.
- Idiomas limitados a chino e inglés; no se declara soporte para castellano ni otros idiomas.
- Longitud de contexto no documentada en la model card; se desconoce si se mantiene la del base Qwen3-1.7B.
- El modo de razonamiento con etiquetas think puede aumentar la latencia y el consumo de tokens; el ejemplo de la model card usa max_new_tokens=700.
- Contenido para adultos sin censura: riesgo de generar material inapropiado; el autor declara rechazo solo de temas políticos y contenido ilegal, sin mecanismos de seguridad documentados más allá de esa política.
- Licencia Apache 2.0 permite uso comercial, pero la ausencia de benchmarks y de garantías de calidad hace desaconsejable su uso en producción sin evaluación previa.
- Comunidad mínima (412 descargas, 0 likes): sin soporte, mantenimiento ni validación externa.
- El identificador del autor en la model card (messial) difiere del de Hugging Face (MessialOWO); conviene verificar la ruta correcta al cargar el modelo.

## Enlaces

- Hugging Face: https://huggingface.co/MessialOWO/Evo-1.0-flash-1.7B
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la informacion disponible.
