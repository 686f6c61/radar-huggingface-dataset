# langrad/qwen3-0.6b-4bit

## Resumen
`langrad/qwen3-0.6b-4bit` es una copia cuantizada a 4 bits de `Qwen/Qwen3-0.6B`, el modelo de la familia Qwen3 desarrollado por el equipo Qwen de Alibaba Cloud. Langrad se limita a almacenar los pesos en 4 bits para reducir el espacio en disco y la memoria necesaria; no ha entrenado ni modificado el modelo por lo demas. El resultado pasa de 1,5 GB a unos 419 MB, lo que permite ejecutarlo en ordenadores modestos y dentro de una pagina web.

El modelo base tiene 596.049.920 parametros y una ventana de contexto de 32.768 tokens, segun la informacion publicada por Qwen (no disponible en la informacion del propio repositorio de Langrad). Es relevante para despliegues on-device, prototipado rapido y entornos donde la VRAM o el almacenamiento son limitados, siempre asumiendo una perdida de calidad frente al original. El repositorio incluye un GGUF Q4_0 listo para Ollama y los ficheros safetensors con el formato propio de Langrad.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (heredada de Qwen3-0.6B) |
| Parametros totales | 596.049.920 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 32.768 tokens (segun la informacion publicada de Qwen3-0.6B) |
| Tipos de cuantizacion | 4 bits (Q4_0 en GGUF, bloques de 32 con una escala; tabla de tokens en 8 bits) |
| Idiomas soportados | No disponible en los metadatos; el autor indica que rinde mejor en ingles |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (Q4_0) y safetensors con el formato propio de Langrad |

## Arquitectura y entrenamiento
La arquitectura corresponde a la de Qwen3-0.6B, un transformer denso de la familia Qwen3. Langrad no ha realizado entrenamiento: el proceso de conversion (`langrad models shrink qwen3-0.6b --bits 4`) agrupa cada 32 pesos vecinos de una fila bajo una misma escala y redondea cada peso a un entero de 4 bits multiplicado por esa escala; la tabla de tokens se mantiene en 8 bits. Los ficheros GGUF emplean el mismo esquema, etiquetado como Q4_0, por lo que contienen los mismos valores numericos que los ficheros propios de Langrad.

La fuente de la cuantizacion es la version `c1899de289a04d12100db370d81485cdf75e47ca` de `Qwen/Qwen3-0.6B`. No se ha aplicado RLHF, DPO ni entrenamiento adicional por parte de Langrad; los detalles de entrenamiento del modelo original deben consultarse en la ficha de Qwen.

## Capacidades
- Generacion de texto conversacional en formato multi-turno, con el formato de conversacion definido en el `Modelfile` incluido.
- Resolucion de tareas basicas de programacion (el autor verifico la generacion de una funcion Python correcta para calcular el cuadrado de un numero).
- Preguntas factuales sencillas (el autor verifico la respuesta "The capital of France is Paris.").
- Soporte de las capacidades del modelo base Qwen3-0.6B, no verificadas por Langrad.
- Idiomas: el autor indica que rinde mejor en ingles; no hay lista oficial de idiomas en la ficha.
- No se documenta soporte de tool calling, function calling, agentes, vision ni audio en el repositorio.

## Casos de uso
- Asistente conversacional embebido en una pagina web: los 419 MB del GGUF permiten cargar el modelo en el navegador mediante el propio Visor de Langrad (`langrad.com/try`) o en entornos WASM, sin enviar datos a un servidor externo.
- Prototipado rapido de aplicaciones de chat en local: con Ollama o llama.cpp se ejecuta en minutos en un portatil para validar prompts y flujos antes de migrar a un modelo mayor.
- Generacion de codigo sencillo en entornos sin conexion: puede producir funciones cortas y scripts basicos en equipos con poca memoria, util para tareas repetitivas pequenas.
- Clasificacion y resumen de texto en dispositivos con recursos limitados: el bajo coste de memoria lo hace adecuado para preprocesar entradas cortas en el propio dispositivo.
- Formacion y demostraciones: sirve para ensenar el impacto de la cuantizacion en calidad, ya que el autor documenta perdidas frente al original.
- Pruebas de pipelines de inferencia (Ollama, llama.cpp, LM Studio): util para validar integraciones que despues se ejecutaran con modelos mayores sin consumir grandes recursos.
- Automatizacion doméstica con poca concurrencia: servir respuestas basicas desde una API local (por ejemplo, con `llama.cpp` server) en hardware consumer.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

El autor sí referencia, como comparacion indirecta, las pruebas con copias de Qwen3 1.7B: de 78 errores pequenos de Rust, el original corrigio 24, la copia de 8 bits 21 y la copia de 4 bits 16. No se han publicado cifras equivalentes para esta copia de 0.6B.

## Requisitos de hardware
- VRAM estimada para inferencia: aproximadamente 0,5-0,7 GB con el GGUF Q4_0 (419 MB de pesos mas overhead de contexto y KV cache), asumiendo ventana corta.
- GPU recomendadas: cualquier GPU consumer con al menos 1 GB de VRAM es suficiente (por ejemplo, GTX 1050, RTX 3050, RTX 4060); tambien es viable en CPU.
- Cabe en GPUs consumer: sí, en practicamente todas las GPU modernas y en plataformas integradas; incluso en Raspberry Pi con 4 GB de RAM.
- Opciones de despliegue: Ollama (verificado por el autor con la version 0.40.26 en un Mac M4), llama.cpp, LM Studio, y el formato propio de Langrad (app de escritorio y version web). El safetensors del directorio `langrad/` no es legible por Transformers; para esa libreria debe usarse el modelo original.
- Latencia y throughput estimados: no disponibles; el autor solo confirma que funciona en un Mac con chip M4.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Formato / cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| langrad/qwen3-0.6b-4bit | 596M | 32.768 (heredado de Qwen3-0.6B) | GGUF Q4_0 y safetensors Langrad | Apache-2.0 | Hugging Face, app Langrad, web |
| Qwen/Qwen3-0.6B (original) | 596M | 32.768 | safetensors (BF16/FP16) | Apache-2.0 | Hugging Face |
| Qwen3 1.7B (original) | 1.700M | 32.768 (segun Qwen) | safetensors | Apache-2.0 | Hugging Face |
| Copias de Qwen3 1.7B en 4 bits | 1.700M | 32.768 (segun Qwen) | GGUF Q4 | Apache-2.0 | Hugging Face |

Rendimiento comparado en benchmarks: no disponible. El autor indica que esta copia es mas rapida que Qwen3 1.7B y ofrece respuestas mas simples, y que la cuantizacion a 4 bits reduce la calidad frente al original.

## Limitaciones y advertencias
- El modelo original es pequeno y, segun el autor, afirma cosas incorrectas con seguridad, incluido codigo; conviene revisar las salidas criticas.
- La cuantizacion a 4 bits reduce la calidad frente al Qwen3-0.6B original; el autor advierte de que, en pruebas con Qwen3 1.7B, las copias a 4 bits resolvian menos tareas.
- El autor no ha medido esta copia frente a su original.
- Los modelos de este tipo rinden mejor en ingles; no hay lista oficial de idiomas soportados en el repositorio.
- Los ficheros safetensors del directorio `langrad/` usan un formato propio que Transformers no puede leer; para ello debe usarse el modelo original.
- La licencia Apache-2.0 permite uso comercial, pero se aplican tambien las condiciones y la politica de uso del modelo original Qwen3-0.6B.
- El repositorio se creo el 30 de diciembre de 2026 y no tiene descargas ni likes; la verificacion se limita a Ollama en un Mac M4.

## Enlaces
- Repositorio en Hugging Face: https://huggingface.co/langrad/qwen3-0.6b-4bit
- Modelo original: https://huggingface.co/Qwen/Qwen3-0.6B
- Web de Langrad: https://langrad.com
- Probar en el navegador: https://langrad.com/try/
- Aplicacion de escritorio: https://uselangrad.github.io/langrad-app/
- Codigo fuente: https://github.com/useLangrad/langrad
- Otro modelo del autor: https://huggingface.co/langrad/langrad-tiny
