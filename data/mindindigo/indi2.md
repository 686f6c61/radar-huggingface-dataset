# MindIndigo/Indi2

## Resumen

Indi2 es un modelo de lenguaje de pequena escala (99.027.200 parametros) desarrollado por MindIndigo, un autor independiente, y publicado en Hugging Face bajo licencia Apache 2.0. Se trata de la segunda iteracion de la familia Indi, entrenada desde cero sobre unos pocos cientos de paginas de Wikipedia en ingles y exportada a formato GGUF para inferencia local. El propio autor lo describe explicitamente como una mejora respecto a Indi1 pero "todavia no un modelo fiable", lo que sitúa el modelo en el ambito experimental y educativo mas que en el de produccion.

El modelo no dispone de arquitectura documentada en la informacion proporcionada, mas alla de los 99M de parametros confirmados en los pesos safetensors y su orientacion a texto en ingles. No se han publicado especificaciones de contexto, datos de entrenamiento detallados ni resultados de benchmarks. Su relevancia actual es limitada: sirve como ejemplo de fine-tuning minimo sobre Wikipedia y de empaquetado GGUF para despliegue en hardware muy modesto, pero no compite con modelos de proposito general.

La ficha que sigue refleja unicamente los datos disponibles en la model card y en los metadatos de Hugging Face; los campos no documentados se marcan como "no disponible" para no inferir informacion no verificada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (transformer de lenguaje, no confirmado en la model card) |
| Parametros totales | 99.027.200 |
| Parametros activos | no aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (variantes concretas no especificadas) |
| Idiomas soportados | ingles (segun la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repo de 0,4 GB); pesos originales en safetensors segun metadatos |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna del modelo. Los metadatos confirman 99.027.200 parametros y un repositorio de 0,4 GB, lo que es coherente con un transformer pequeno exportado a GGUF. No se especifica si emplea atencion multi-cabeza estandar, GQA u otras variantes, ni el numero de capas, dimensiones ocultas o tamano de vocabulario.

El entrenamiento se realizo desde cero sobre "unos pocos cientos de paginas de Wikipedia en ingles", segun el autor. No se indica el numero de tokens, la composicion exacta del dataset, ni si hubo fases de instruccion, RLHF o DPO. Tampoco se documentan innovaciones tecnicas como decodificacion especulativa o atencion lineal. El unico dato tecnico adicional es la exportacion a GGUF para uso local, lo que sugiere un pipeline de cuantizacion estandar (probablemente Q4 o similar, aunque no se confirma).

## Capacidades

- Generacion de texto en ingles a partir de conocimiento extraido de Wikipedia.
- Continuacion y completado de texto breve; el autor advierte que no es fiable.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidades multilingues limitadas al ingles segun la model card.
- No se documentan capacidades especiales (modo thinking, vision, audio).
- Formato GGUF compatible con motores de inferencia locales, lo que facilita su ejecucion en CPU.

## Casos de uso

- Experimentacion educativa: util para estudiar el proceso completo de entrenamiento desde cero sobre un corpus pequeno y su exportacion a GGUF, sin necesidad de GPU dedicada.
- Pruebas de pipelines GGUF: sirve como modelo de juguete para validar integraciones con llama.cpp u Ollama antes de desplegar modelos mayores.
- Generacion de texto de relleno en prototipos: permite poblar interfaces o tests con texto en ingles sin coste de API, asumiendo baja calidad.
- Demostracion de fine-tuning minimo: ejemplo de como un corpus de cientos de paginas produce un modelo funcional aunque limitado, util en docencia.
- Benchmarking de infraestructura: modelo ligero para medir latencia y throughput en CPU o GPUs de gama baja.
- Investigacion sobre sesgos de corpus Wikipedia: al entrenarse solo con Wikipedia en ingles, permite estudiar como se reflejan sesgos enciclopedicos en modelos pequenos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: inferior a 1 GB en cuantizacion de 4 bits (99M parametros); aproximadamente 0,4 GB en el repo GGUF publicado.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; el modelo cabe holgadamente en GTX 1650, RTX 3060 o superiores. Tambien funciona en CPU.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con al menos 1-2 GB de VRAM, e incluso en Raspberry Pi.
- Opciones de despliegue: llama.cpp, Ollama, y cualquier runtime compatible con GGUF. vLLM y TGI no estan confirmados para este formato.
- Latencia y throughput: no disponibles; por tamano, se espera inferencia en tiempo real incluso en CPU, aunque no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Indi2 (MindIndigo) | 99M | no disponible | Apache 2.0 | Hugging Face |
| SmolLM-135M (Hugging Face) | 135M | 2.048 tokens | Apache 2.0 | Hugging Face |
| GPT-2 small (OpenAI) | 124M | 1.024 tokens | MIT | Hugging Face |
| TinyLlama-1.1B | 1,1B | 2.048 tokens | Apache 2.0 | Hugging Face |

La comparativa se ofrece a titulo orientativo por tamano; no se dispone de datos de rendimiento de Indi2 para establecer una comparacion cuantitativa con estas alternativas.

## Limitaciones y advertencias

- El autor declara explicitamente que el modelo "no es fiable"; no debe usarse en produccion.
- Entrenado solo con unos cientos de paginas de Wikipedia, lo que implica conocimiento muy limitado y alta propension a alucinaciones.
- Solo soporta ingles; no se documentan otros idiomas.
- No se documenta longitud de contexto, lo que impide planificar usos con entradas largas.
- Riesgo de sesgos derivados del corpus Wikipedia en ingles (sesgo enciclopedico y de cobertura).
- La licencia Apache 2.0 se aplica a la distribucion del modelo, pero el autor advierte que no sustituye las obligaciones de licencia del dataset de origen (Wikipedia, CC BY-SA 4.0); conviene revisar la atribucion si se redistribuye.
- Sin benchmarks publicados, no hay evidencia cuantitativa de calidad.
- Fecha de creacion en metadatos (2026-11-25) posterior a la redaccion habitual de fichas; verificar vigencia del repositorio.

## Enlaces

- Hugging Face: https://huggingface.co/MindIndigo/Indi2
- Wikipedia: https://en.wikipedia.org/
- Licencia CC BY-SA 4.0: https://creativecommons.org/licenses/by-sa/4.0/
- Politica de reutilizacion de Wikipedia: https://en.wikipedia.org/wiki/Wikipedia:Reusing_Wikipedia_content
