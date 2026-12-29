# Kype720184/Corydoras-1-Nano-360M

## Resumen

Corydoras 1 Nano 360M es un ajuste fino (finetune) del modelo SmolLM2-360M de Hugging Face, realizado por el usuario Kype720184 dentro del proyecto Yukmo AI. El modelo tiene 361.822.080 parámetros y está orientado a generación de texto conversacional en inglés, con una ventana de contexto heredada del modelo base SmolLM2-360M (2.048 tokens).

El objetivo declarado del proyecto es disponer de un modelo lo suficientemente pequeño como para ejecutarse en dispositivos de gama baja: móviles antiguos, portátiles viejos o servidores VPS modestos. Se entrenó mediante QLoRA sobre el dataset propio CorydorasDataNano1.1, con una pérdida final de 2,7556 y una tasa de aprendizaje de 9,09e-5.

Es relevante como ejemplo de ajuste fino de bajo coste sobre un modelo base pequeño de la familia SmolLM2, empaquetado con safetensors y compatible con transformers y text-generation-inference. La licencia AGPL-3.0 impone obligaciones copyleft en caso de distribución o uso en red.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de SmolLM2-360M, familia Llama) |
| Parametros totales | 361.822.080 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | no disponible en la informacion proporcionada (hereda la del modelo base SmolLM2-360M) |
| Tipos de cuantizacion | no disponible en la informacion proporcionada |
| Idiomas soportados | Ingles (en) |
| Licencia | AGPL-3.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de SmolLM2-360M, un transformer denso de la familia Llama con 360 millones de parámetros, y se ha ajustado mediante QLoRA (cuantización de baja precisión con adaptadores LoRA) usando la herramienta Unsloth. Los hiperparámetros reportados en la model card son: semilla 3407, pérdida final 2,7556, learning rate 9,09e-5 y norma del gradiente 0,197.

El dataset de entrenamiento es CorydorasDataNano1.1, de autoría propia del proyecto Yukmo. No se detalla en la información disponible el número de tokens, la composición del dataset ni si se aplicaron fases de RLHF o DPO. Tampoco se documentan innovaciones técnicas adicionales más allá del propio ajuste fino con QLoRA.

## Capacidades

- Generación de texto conversacional en inglés, orientada a diálogo multi-turno.
- Razonamiento básico y respuestas a preguntas generales, limitado por el tamaño del modelo base.
- Generación de código y matemáticas elementales, heredada de SmolLM2-360M aunque no verificada en benchmarks propios.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidades multilingües limitadas al inglés según los metadatos.
- No se documentan capacidades especiales como modo de razonamiento extendido, visión o audio.

## Casos de uso

- Asistente conversacional en dispositivos de gama baja: el modelo puede ejecutarse en móviles antiguos y portátiles sin GPU dedicada gracias a sus 360 millones de parámetros, gestionando diálogos simples en inglés.
- Prototipado rápido de chatbots: al ser compatible con transformers y text-generation-inference, se integra en pipelines de desarrollo para validar flujos conversacionales antes de escalar a modelos mayores.
- Inferencia en servidores VPS económicos: su tamaño permite desplegarlo en instancias con poca memoria RAM o VRAM, ideal para demos o entornos de pruebas con presupuesto reducido.
- Educación y experimentación con ajuste fino: sirve como ejemplo reproducible de QLoRA con Unsloth para quienes aprenden a adaptar modelos pequeños.
- Generación de texto en entornos embebidos o sin conexión: puede ejecutarse localmente en equipos heredados (el autor menciona dispositivos como un Sony VAIO de 2008), útil para aplicaciones offline.
- Evaluación de licencias copyleft: al estar bajo AGPL-3.0, es adecuado para proyectos que quieran explorar las implicaciones del copyleft en modelos de IA antes de adoptar esta licencia en producción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en fp16, aproximadamente 0,7-1 GB; en cuantización de 4 bits, alrededor de 0,25-0,4 GB (estimación según el tamaño de parámetros; no confirmada en la información disponible).
- GPU recomendadas: no requiere GPU dedicada; funciona en CPU. Para aceleración, cualquier GPU consumer moderna (RTX 3060 o superior) es más que suficiente.
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU consumer e incluso en CPU.
- Opciones de despliegue: transformers, text-generation-inference (según tags), y previsiblemente llama.cpp u Ollama si se convierte a GGUF (no confirmado en la información disponible).
- Latencia y throughput estimados: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Corydoras 1 Nano 360M | 361,8 M | no disponible | AGPL-3.0 | Hugging Face |
| SmolLM2-360M (base) | 360 M | 2.048 tokens (según documentación pública del base) | Apache-2.0 | Hugging Face |
| Corydoras 1 Mini 1.7B | 1.700 M (aprox.) | no disponible | AGPL-3.0 | Hugging Face (según model card) |
| Corydoras 1 3B | 3.000 M (aprox.) | no disponible | AGPL-3.0 | Hugging Face (según model card) |

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; al ser un ajuste fino de un modelo pequeño entrenado principalmente en inglés, es probable que herede sesgos del dataset base y del dataset propio CorydorasDataNano1.1.
- Riesgo de alucinación: elevado por el tamaño reducido del modelo (360 M) y la ausencia de benchmarks que validen su fiabilidad.
- Limitaciones de contexto o idioma: solo inglés; la longitud de contexto no se especifica en la información disponible.
- Restricciones de licencia: AGPL-3.0 exige compartir el código fuente de las modificaciones y aplica obligaciones copyleft también en uso por red (cláusula de red), lo que puede ser problemático para uso comercial propietario.
- Caveats para producción: modelo de autoría amateur (grupo Yukmo, autores jóvenes), sin benchmarks publicados, con 0 descargas y 0 likes en el momento de la ficha; no se recomienda su uso en producción sin evaluación previa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Kype720184/Corydoras-1-Nano-360M
- Modelo base: https://huggingface.co/unsloth/SmolLM2-360M
- Dataset: https://huggingface.co/datasets/Kype720184/CorydorasDataNano1.1
- Unsloth: https://github.com/unslothai/unsloth
- Yukmo: https://www.yukmo.com
