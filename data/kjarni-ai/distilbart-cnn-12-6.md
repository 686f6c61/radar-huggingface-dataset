# kjarni-ai/distilbart-cnn-12-6

## Resumen

`kjarni-ai/distilbart-cnn-12-6` es un modelo de resumen extractivo-abstractivo en inglés, derivado de `sshleifer/distilbart-cnn-12-6` y empaquetado para ejecutarse localmente con Kjarni, la librería nativa del autor que no requiere Python, servidor ni servicio en la nube. Se trata de un BART destilado (12 capas en el encoder, 6 en el decoder) afinado sobre el corpus CNN/Daily Mail, con 305.560.664 parámetros y un repositorio de 1,2 GB en formato safetensors.

El modelo resuelve la tarea de resumir textos informativos en inglés generando resúmenes de unas pocas frases, principalmente seleccionando y acortando oraciones del texto de entrada. Su relevancia actual radica en que se distribuye como modelo predeterminado de resumen en Kjarni 0.8.9, con enlaces nativos para Rust, C#, C++23, Python y línea de comandos, lo que permite integrar resumen offline en aplicaciones sin dependencias de PyTorch.

La arquitectura es un transformer encoder-decoder de tipo BART destilado, con licencia Apache 2.0 y soporte exclusivo para inglés. El contexto máximo no está especificado en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder BART destilado (12 capas encoder, 6 capas decoder) |
| Parametros totales | 305.560.664 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura BART (Bidirectional and Auto-Regressive Transformer), un transformer encoder-decoder con atención bidireccional en el encoder y autorregresiva en el decoder. La variante `distilbart-cnn-12-6` reduce el encoder a 12 capas y el decoder a 6, manteniendo la anchura del BART base, lo que da los 305,56 millones de parámetros indicados en los metadatos del Hub.

El entrenamiento parte de `sshleifer/distilbart-cnn-12-6`, un modelo destilado y afinado sobre el dataset `cnn_dailymail` para la tarea de resumen de noticias en inglés. No se dispone de información sobre el número de tokens de entrenamiento, la composición exacta del dataset ni el uso de técnicas de RLHF o DPO. Como innovación técnica destacable, el empaquetado en Kjarni permite ejecutar el modelo como librería nativa sin runtime de Python, con bindings para Rust, C#, C++23 y Python, y con descarga automática del modelo en el primer uso.

## Capacidades

- Generación de resúmenes en inglés de unas pocas frases a partir de textos informativos.
- Resumen predominantemente extractivo: selecciona y acorta oraciones del texto de entrada.
- Adecuado para textos con estructura de noticia (artículos de CNN y Daily Mail).
- Ejecución local sin servidor, sin Python y sin servicios en la nube mediante Kjarni.
- Interfaz programática en Rust, C#, C++23, Python y línea de comandos (`kjarni summarize`).
- No dispone de tool calling, function calling, modo de razonamiento, visión, audio ni capacidades de agente.
- Soporte multilingüe limitado al inglés.

## Casos de uso

- Resumen de boletines y notas de prensa en inglés: el modelo genera un resumen de pocas frases que condensa los puntos principales de un comunicado, útil para portales de noticias que necesitan entradillas automáticas.
- Procesamiento de artículos en pipelines de datos: integrado como paso de preprocesado en Rust o C# para reducir documentos antes de indexarlos en un motor de búsqueda o un sistema RAG.
- Resumen offline en aplicaciones de escritorio: al ejecutarse como librería nativa sin Python ni servidor, encaja en aplicaciones locales que deben funcionar sin conexión.
- Generación de resúmenes en herramientas de monitorización de medios: el modelo procesa artículos en inglés de forma local para alimentar paneles de seguimiento de prensa.
- Preprocesado para agentes y asistentes: reduce el contexto de documentos largos antes de pasarlos a un modelo generativo, ahorrando tokens en la ventana de contexto.
- Resumen de informes y documentación técnica en inglés: aunque entrenado con noticias, puede resumir textos informativos con estructura similar, como notas de versión o informes corporativos.
- Integración en servicios de accesibilidad: generación de resúmenes breves de artículos para lectores que necesitan una vista rápida del contenido.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 1,2 GB en safetensors; en fp32 los 305,56 millones de parámetros requieren aproximadamente 1,2 GB de memoria, y en fp16 alrededor de 0,6 GB.
- GPU recomendadas: no se especifican en la información disponible. Por tamaño, el modelo cabe en GPUs consumer como RTX 3060, RTX 4060, RTX 4090 o superiores, así como en A100 y H100.
- Cabe en GPU consumer: sí, con margen amplio en cualquier GPU con al menos 2 GB de VRAM.
- Opciones de despliegue: Kjarni (librería nativa con bindings para Rust, C#, C++23, Python y CLI). No se mencionan vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| kjarni-ai/distilbart-cnn-12-6 | 305,56 M | No disponible | Apache 2.0 | Hugging Face, Kjarni |
| sshleifer/distilbart-cnn-12-6 | No disponible | No disponible | Apache 2.0 | Hugging Face |
| facebook/bart-large-cnn | No disponible | No disponible | Apache 2.0 | Hugging Face |

El modelo es una redistribución de `sshleifer/distilbart-cnn-12-6` con empaquetado específico para Kjarni; el modelo base original y `facebook/bart-large-cnn` son las alternativas naturales dentro de la misma familia BART para resumen en inglés. No se dispone de datos de rendimiento comparativo en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos en la información disponible; al estar entrenado con CNN y Daily Mail, hereda los sesgos de ese corpus periodístico.
- Riesgo de alucinación: el modelo tiende a seleccionar y acortar oraciones del texto de entrada, por lo que el riesgo de inventar contenido es menor que en modelos generativos, aunque puede producir resúmenes incompletos o descontextualizados.
- Limitaciones de contexto o idioma: solo soporta inglés y la longitud máxima de contexto no está especificada.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribución y sin garantías.
- Caveat para producción: el modelo inserta un espacio antes de cada punto final, un artefacto heredado de los datos de entrenamiento de CNN/Daily Mail que también reproduce el modelo original; conviene normalizar la salida si se integra en producción.
- El modelo está empaquetado para Kjarni 0.8.9; el uso fuera de esa librería no está documentado en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/kjarni-ai/distilbart-cnn-12-6
- Modelo base: https://huggingface.co/sshleifer/distilbart-cnn-12-6
- Guía de uso: https://kjarni.ai/blog/summarize-text-python-offline/
- Sitio de Kjarni: https://kjarni.ai
- Paper de referencia (arXiv 2010.13002): https://arxiv.org/abs/2010.13002
