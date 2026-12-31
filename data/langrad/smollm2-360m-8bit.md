# langrad/smollm2-360m-8bit

## Resumen

smollm2-360m-8bit es una copia cuantizada a 8 bits de SmolLM2-360M-Instruct, el modelo de lenguaje pequeno desarrollado por Hugging Face. La conversión la ha realizado Langrad, que únicamente ha reempaquetado los pesos en precisión de 8 bits sin reentrenar ni modificar el comportamiento del modelo original. El resultado ocupa 386 MB frente a los 724 MB del original, lo que facilita su ejecución en equipos modestos y dentro de una página web.

El modelo mantiene la arquitectura y el tamaño original: 361.821.120 parámetros en un transformer denso de tipo decoder-only, pensado para generación de texto conversacional en inglés. Su relevancia radica en que demuestra un flujo de compresión reproducible (la herramienta `langrad models shrink`) que permite llevar modelos instruct a entornos on-device con una pérdida de calidad controlada, y en que distribuye simultáneamente un GGUF en formato Q8_0 listo para Ollama, llama.cpp y LM Studio.

El repositorio incluye además los ficheros que usa la aplicación y la web de Langrad en un formato propio dentro de safetensors, no legible por la librería Transformers. Para uso con Hugging Face Transformers debe recurrirse al modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (heredada de SmolLM2-360M-Instruct) |
| Parametros totales | 361.821.120 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | 8 bits, con bloques de 32 pesos que comparten una escala (equivalente a Q8_0 en GGUF) |
| Idiomas soportados | no disponible en los metadatos; la model card indica que funciona mejor en ingles |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (Q8_0) y safetensors en layout propio de Langrad |

## Arquitectura y entrenamiento

La arquitectura es la del modelo base HuggingFaceTB/SmolLM2-360M-Instruct, un transformer decoder-only denso de 361,8 millones de parámetros. Langrad no ha entrenado ni ajustado el modelo: la única operación realizada ha sido la cuantizacion de los pesos a 8 bits mediante `langrad models shrink`, donde cada grupo de 32 pesos contiguos de una fila comparte una escala y cada peso se representa como un entero de 8 bits multiplicado por esa escala. Este esquema coincide con el layout Q8_0 de GGUF, de modo que el fichero GGUF contiene exactamente los mismos valores que el fichero de Langrad.

No se proporcionan datos sobre el número de tokens de entrenamiento, la composición del dataset, ni sobre fases de RLHF o DPO; esos detalles corresponden al modelo original. La versión exacta de referencia es el commit `a10cc1512eabd3dde888204e902eca88bddb4951` de SmolLM2-360M-Instruct. La model card advierte explícitamente de que, para reentrenar, debe usarse el original, ya que la pérdida de precisión no se recupera.

## Capacidades

- Generación de texto conversacional en inglés, orientada a preguntas cortas y sencillas.
- Resolución de tareas básicas de programación: la model card documenta la generación correcta de una función Python para calcular el cuadrado de un número.
- Conversación multi-turno mediante la plantilla indicada en el `Modelfile` que acompaña al GGUF.
- Ejecución en dispositivo (on-device) y dentro del navegador a través de langrad.com/try.
- Compatibilidad con el ecosistema GGUF: Ollama, llama.cpp y LM Studio.
- Soporte de tool calling, agentes, visión, audio o modo de razonamiento extendido: no disponible en la información proporcionada.

## Casos de uso

- Asistente local embebido en el navegador: el modelo puede cargarse dentro de una página web gracias a sus 386 MB y responder consultas simples sin enviar datos a un servidor, lo que encaja con su despliegue en langrad.com/try.
- Automatización de FAQ en equipos antiguos: con 361,8 millones de parámetros y pesos en 8 bits, puede ejecutarse en CPU en ordenadores con poca memoria y gestionar preguntas frecuentes de dominio acotado.
- Generación de fragmentos de código sencillos en editores locales: la model card valida la escritura de funciones Python básicas, útil como autocompletado de baja latencia sin conexión.
- Prototipado de agentes conversacionales en entornos de desarrollo: al ser compatible con Ollama y llama.cpp, permite levantar un endpoint conversacional local en minutos para pruebas de integración.
- Compresión de modelos como caso de estudio: el repositorio sirve para reproducir el flujo `langrad models shrink --bits 8` y medir el impacto de la cuantizacion en un modelo instruct pequeño frente a su original.
- Clasificación y resumen de textos breves en pipelines offline: el modelo puede usarse para tareas generativas cortas en procesos por lotes donde no se dispone de GPU ni de acceso a red.
- Educación y demostraciones sobre cuantizacion: los ficheros con SHA-256 publicados y la comparación de tamaños (386 MB frente a 724 MB) permiten explicar de forma práctica el intercambio entre precisión y huella de memoria.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que no se ha medido esta copia frente al original; como referencia indirecta de la pérdida por cuantizacion, cita experimentos con copias de Qwen3 1.7B en los que, de 78 errores pequeños en Rust, el original resolvió 24, la versión de 8 bits 21 y la de 4 bits 16.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 386 MB de pesos en Q8_0, más la memoria de contexto y el overhead del runtime; no se publican cifras exactas de memoria total.
- GPU recomendadas: no se especifican; por tamaño, el modelo es apto para cualquier GPU consumer, incluidas RTX 4090, RTX 3060 y modelos inferiores.
- Cabe en GPU consumer: sí, en todas las GPU actuales con más de 1 GB de VRAM libre.
- Opciones de despliegue: Ollama (verificado por el autor), llama.cpp y LM Studio por compatibilidad GGUF; la aplicación Langrad y el navegador mediante los ficheros propios del repositorio. No es utilizable directamente con Transformers.
- Latencia y throughput estimados: no disponibles. La model card solo documenta una prueba funcional en Ollama 0.40.26 sobre un Mac con chip M4.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| smollm2-360m-8bit (este) | 361.821.120 | no disponible | no medido frente al original | Apache-2.0 | Repo Hub, GGUF Q8_0 y layout Langrad |
| HuggingFaceTB/SmolLM2-360M-Instruct | 361,8 M | no disponible en la informacion proporcionada | referencia del original | Apache-2.0 | Repo Hub oficial, compatible con Transformers |
| Copias Q8_0 de modelos de ~360 M (generico) | ~360 M | no disponible | no disponible | depende del original | no disponible |

La única comparación cuantitativa aportada por el autor es de tamaño: 386 MB frente a 724 MB del original.

## Limitaciones y advertencias

- La cuantizacion a 8 bits degrada ligeramente la calidad: la model card espera pérdida en tareas difíciles, aunque no la cuantifica para este modelo.
- Los modelos pequeños afirman cosas incorrectas con seguridad, también sobre programación; conviene verificar los resultados relevantes.
- El modelo está optimizado para inglés; el rendimiento en castellano u otros idiomas no está documentado.
- Alucinaciones: riesgo inherente al modelo base de 360 M; no hay mediciones de tasa de alucinación.
- Sesgos: no se documentan sesgos específicos en la información proporcionada; se remite a la página del modelo original.
- Licencia Apache-2.0, igual que el original, con aviso de modificación incluido en `LICENSE.txt`; el uso comercial está permitido bajo los términos de dicha licencia.
- Los ficheros del directorio `langrad/` usan un layout propio dentro de safetensors que Transformers no puede leer; para ese ecosistema debe usarse el modelo original.
- El modelo es una copia de terceros: los nombres de modelos pertenecen a sus creadores y este repositorio solo indica el origen de la copia.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/langrad/smollm2-360m-8bit
- Modelo original: https://huggingface.co/HuggingFaceTB/SmolLM2-360M-Instruct
- Web de Langrad: https://langrad.com
- Prueba en navegador: https://langrad.com/try/
- Descarga de la aplicación: https://uselangrad.github.io/langrad-app/
- Código fuente: https://github.com/useLangrad/langrad
- Modelo propio de Langrad: https://huggingface.co/langrad/langrad-tiny
