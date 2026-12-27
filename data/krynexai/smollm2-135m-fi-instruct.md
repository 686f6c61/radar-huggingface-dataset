# KrynexAI/SmolLM2-135M-FI-Instruct

## Resumen

SmolLM2-135M-FI-Instruct es un modelo de lenguaje pequeno (135 millones de parametros) especializado en fines, obtenido mediante ajuste fino con LoRA sobre HuggingFaceTB/SmolLM2-135M. Lo desarrolla el usuario KrynexAI (documentacion y artefactos atribuidos a jejeso), y su objetivo es resolver la generacion de texto conversacional en finlandes siguiendo instrucciones, un nicho con poca oferta abierta para modelos de este tamano.

La arquitectura es un transformer de tipo Llama con 30 capas y dimension oculta de 576, entrenado originalmente con un contexto de hasta 8192 tokens, aunque el ajuste fino se realizo con secuencias de 256 tokens. El modelo emplea la plantilla de chat ChatML y esta publicado con licencia Apache 2.0 en formatos safetensors, lo que facilita su uso en entornos de pocos recursos.

Su relevancia es mas experimental que productiva: sirve como ejemplo de entrenamiento LoRA implementado integramente en NumPy (sin PyTorch), y como base para evaluar hasta que punto un modelo de 135M puede seguir instrucciones en un idioma minoritario. Las muestras de evaluacion incluidas en la model card muestran un ajuste muy limitado, con respuestas repetitivas y errores factuales evidentes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal tipo Llama (30 capas, tamano oculto 576) |
| Parametros totales | 135M (modelo base SmolLM2-135M); parametros entrenables LoRA: 4.884.480 (3,63 %) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 256 tokens durante el ajuste; el modelo base soporta 8192 tokens |
| Tipos de cuantizacion | No disponible (pesos almacenados en bfloat16; no se documentan cuantizaciones GGUF o similares) |
| Idiomas soportados | Finlandes (fi) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors; el adaptador LoRA original se incluye en la carpeta `adapter/` |

## Arquitectura y entrenamiento

El modelo parte de HuggingFaceTB/SmolLM2-135M, un transformer causal de 30 capas y dimension oculta 576. El ajuste fino se realizo con LoRA (rango 16, alpha 32, aplicado a todas las proyecciones lineales) usando una implementacion propia en NumPy, sin PyTorch. El entrenamiento consistio en 1 epoch, 1296 pasos de optimizacion con tasa maxima de 1,5e-3 (calentamiento y decaimiento coseno), y se prolongo durante aproximadamente 463,7 minutos. La perdida se calculo unicamente sobre las respuestas del asistente, incluido el token de fin `<|im_end|>`. El adaptador se fusiono con el modelo base y los pesos se guardaron en bfloat16.

Los datos de entrenamiento provienen del dataset `jejeso/suomi-instruct-2747`, con 2747 ejemplos en finlandes (2591 de entrenamiento y 156 de evaluacion) repartidos en 12 categorias: charla informal, conocimiento general, matematicas, traduccion, escritura, instrucciones cotidianas, codigo, procesamiento de texto, conversaciones multiturno, seguridad, listas y juegos de rol. Parte del dataset original de 431 ejemplos fue escrita a mano; la ampliacion empleo generacion programatica revisada. La perdida de evaluacion registrada fue de 1,8523 y la ultima perdida de entrenamiento de 0,1484.

## Capacidades

- Generacion de texto y conversacion en finlandes siguiendo la plantilla ChatML.
- Instrucciones basicas: preguntas factuales sencillas, aritmetica elemental, traduccion simple y tareas de escritura breve.
- Conversaciones multiturno, si bien la ventana de entrenamiento de 256 tokens limita la profundidad real del contexto.
- Formato de mensajes estilo OpenAI con roles system, user y assistant; si no se proporciona mensaje de sistema, la plantilla aplica uno por defecto en finlandes.
- Uso con Transformers y con PEFT mediante el adaptador LoRA incluido en el repositorio.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, vision ni audio.

## Casos de uso

- Prototipado e investigacion de modelos pequeños en finlandes: permite estudiar el efecto del ajuste LoRA sobre un base de 135M con un coste computacional minimo.
- Docencia y experimentacion con implementaciones de entrenamiento sin PyTorch: el flujo completo en NumPy y el adaptador publicado sirven como material didactico reproducible.
- Generacion de respuestas cortas en finlandes para tareas cerradas y de baja exigencia, como completar listas, reformular frases o pequenas traducciones, donde el contexto de 256 tokens es suficiente.
- Evaluacion comparativa de metodologias de ajuste fino: sirve como referencia para medir la perdida de calidad al reducir el contexto de entrenamiento frente a la ventana original de 8192 tokens.
- Pruebas de plantillas de chat y tokenizacion: el modelo permite validar pipelines de inferencia con formato ChatML en entornos de CI sin necesidad de GPU grande.
- Demostraciones de inferencia en CPU o dispositivos con recursos muy limitados, dado el reducido numero de parametros y el formato bfloat16.
- Base para posteriores ajustes incrementales en dominios especificos del finlandes, reutilizando el adaptador LoRA como punto de partida.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica reportada es la perdida de evaluacion (1,8523) y la perdida final de entrenamiento (0,1484) sobre el conjunto de evaluacion de `jejeso/suomi-instruct-2747`.

## Requisitos de hardware

- VRAM estimada: inferior a 1 GB en bfloat16 para el modelo completo (135M de parametros, aproximadamente 0,3 GB de pesos segun el tamano del repositorio).
- GPU recomendadas: cualquier GPU con al menos 1 GB de memoria; funciona igualmente en CPU. No requiere A100, H100 ni RTX 4090.
- Compatible con GPU de consumo (RTX 3060, RTX 4090, etc.) y con tarjetas integradas.
- Opciones de despliegue: Transformers (`AutoModelForCausalLM`), PEFT para el adaptador LoRA. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; por el tamano, la inferencia en CPU es viable para generacion de decenas de tokens.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Rendimiento documentado |
|---|---|---|---|---|---|
| SmolLM2-135M-FI-Instruct | 135M | 256 (entrenamiento), 8192 (base) | Finlandes | Apache 2.0 | Perdida eval 1,8523; sin benchmarks publicos |
| SmolLM2-135M-Instruct | 135M | 8192 | Principalmente ingles | Apache 2.0 | Benchmarks publicados por el autor del base; no disponible en esta ficha |
| SmolLM2-360M-Instruct | 360M | 8192 | Principalmente ingles | Apache 2.0 | Benchmarks publicados por el autor del base; no disponible en esta ficha |

No hay datos de benchmarks comparativos disponibles dentro de la informacion proporcionada para contrastar el rendimiento en finlandes.

## Limitaciones y advertencias

- Tamano muy reducido (135M) que provoca errores factuales frecuentes, repeticiones y respuestas incoherentes, como se observa en las muestras de evaluacion de la propia model card (por ejemplo, respuestas erroneas sobre la capital de Finlandia o haikus degenerados).
- Ventana de contexto de entrenamiento limitada a 256 tokens, lo que restringe conversaciones largas y tareas que requieran mantener informacion extensa.
- Conocimiento desactualizado y no verificable; el autor recomienda consultar fuentes externas para datos importantes.
- Sesgos no evaluados: no se documentan analisis de sesgo de genero, politico o cultural.
- Riesgo alto de alucinacion: no debe usarse en decisiones criticas, sanitarias, legales ni financieras.
- Licencia Apache 2.0 permite uso comercial sin restricciones relevantes, pero la calidad del modelo dificulta un uso en produccion orientado a clientes.
- Documentacion y artefactos referenciados con el usuario jejeso, mientras el identificador del repositorio es KrynexAI; no hay datos adicionales sobre el mantenimiento del modelo.

## Enlaces

- Repositorio Hugging Face del modelo: https://huggingface.co/KrynexAI/SmolLM2-135M-FI-Instruct
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM2-135M
- Dataset de entrenamiento: `jejeso/suomi-instruct-2747` (referenciado en la model card, sin URL completa disponible)
- Dataset de evaluacion: https://huggingface.co/datasets/jejeso/suomi-instruct-eval-156
- Adaptador LoRA separado: https://huggingface.co/jejeso/SmolLM2-135M-FI-Instruct-LoRA
- Demo Space: https://huggingface.co/spaces/jejeso/finnish-numpy-lm
