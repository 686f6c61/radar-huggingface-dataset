# melodyleonard/Hy-MT2-1.8B-2bit-kronos

## Resumen

Hy-MT2-1.8B-2bit-kronos es un reempaquetado del modelo de traducción Hy-MT2-1.8B de Tencent, en su variante de cuantización de 2 bits con entrenamiento consciente de cuantización (quantization-aware training). El autor del reempaquetado, melodyleonard, copia los pesos de 2 bits exactamente como están en el repositorio original de Tencent y los introduce en el formato contenedor propio `q2c` del runtime Kronos (`kronos-q2c.k2tb`, 501 MB), sin recuantizar. El objetivo declarado es el uso en dispositivo (on-device) por parte del teclado Translate.

El modelo base es un transformer denso de 1.800 millones de parámetros especializado en traducción automática, distribuido originalmente como GGUF en 2 bits por Tencent. La aportación de este repositorio no es un nuevo modelo ni un nuevo entrenamiento, sino un cambio de contenedor para que los pesos puedan cargarse con la librería Kronos en lugar de con un runtime GGUF convencional.

La relevancia es acotada: se trata de un artefacto de despliegue para un runtime concreto, con cero descargas y cero valoraciones en el momento de la consulta, y sin model card detallada sobre idiomas, datos de entrenamiento o benchmarks. Resulta útil únicamente si el pipeline ya utiliza Kronos o el teclado Translate; en cualquier otro caso, el repositorio de referencia es el del modelo original de Tencent.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia hunyuan_v1_dense, segun tags) |
| Parametros totales | 1.800 millones (1,8B) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 2 bits (quantization-aware training, formato `q2c` de Kronos); el modelo base se publica tambien en GGUF de 2 bits |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `kronos-q2c.k2tb` (501 MB); el modelo base en GGUF |

## Arquitectura y entrenamiento

El modelo subyacente es un transformer denso de 1,8B parámetros de la familia Hunyuan, etiquetado en Hugging Face como `hunyuan_v1_dense`. La variante de 2 bits procede de un proceso de entrenamiento consciente de cuantización llevado a cabo por Tencent, que produce pesos ya adaptados a la precisión de 2 bits en lugar de una cuantización post-entrenamiento. Este repositorio no modifica ni recuantiza esos pesos: solo los copia byte a byte en el contenedor `q2c` de Kronos y minimiza el `tokenizer.json`.

No se dispone de información sobre el volumen de tokens de entrenamiento, la composición del corpus, el uso de RLHF o DPO, ni sobre innovaciones técnicas específicas del modelo base más allá de la propia cuantización consciente. La model card del reempaquetado se limita a documentar el cambio de formato y a remitir al repositorio original de Tencent para cualquier detalle sobre el entrenamiento.

## Capacidades

- Traducción automática entre idiomas (pipeline declarado: `translation`).
- Ejecución en dispositivo gracias al tamaño reducido del contenedor (501 MB en 2 bits).
- Integración con el runtime Kronos mediante el formato `q2c`.
- Uso previsto en el teclado Translate como motor de traducción local.
- No se documenta soporte de tool calling ni de function calling.
- No se documenta soporte de agentes ni de razonamiento multi-paso.
- No se documentan capacidades multimodales (visión, audio) ni modo de razonamiento explícito.
- Cobertura multilingüe: no disponible en la información proporcionada.

## Casos de uso

- Traducción local en teclados móviles: el contenedor de 501 MB permite cargar el modelo en memoria de un dispositivo sin conexión, que es exactamente el escenario para el que se creó el repositorio (teclado Translate).
- Traducción de texto en aplicaciones de escritorio con runtime Kronos: cualquier aplicación que ya embeba la librería Kronos puede sustituir su motor de traducción por estos pesos sin cambiar de formato.
- Traducción sin conexión en entornos con conectividad restringida: al no requerir llamadas a API externas, encaja en despliegues air-gapped o con requisitos de privacidad estrictos.
- Prototipado de pipelines de traducción de bajo consumo: el tamaño de 2 bits reduce los requisitos de memoria frente a variantes de mayor precisión, lo que facilita pruebas en hardware modesto.
- Preprocesado multilingüe en lotes pequeños: para normalizar o traducir corpus cortos antes de otras etapas de un pipeline, siempre que el rendimiento del modelo de 1,8B en 2 bits sea suficiente para la tarea.
- Evaluación comparativa de runtimes de cuantización: sirve para medir el comportamiento de Kronos frente a llama.cpp u otros runtimes usando pesos idénticos de 2 bits.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en torno a 0,5 GB solo para los pesos en 2 bits; con overhead de runtime y caché KV, el consumo real será superior y depende de la longitud de contexto, que no está documentada.
- GPU recomendadas: no disponibles; el modelo está pensado para ejecución en dispositivo (CPU de móvil o SoC de bajo consumo), no para GPU de centro de datos.
- Cabe en GPU de consumo: sí, con margen amplio, dado el tamaño de los pesos, aunque el runtime Kronos puede no estar optimizado para CUDA.
- Opciones de despliegue: runtime Kronos (formato `q2c`); el modelo base de Tencent está disponible en GGUF, lo que permite usar llama.cpp u Ollama con esos pesos originales.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Hy-MT2-1.8B-2bit-kronos (este) | 1,8B | no disponible | Apache 2.0 | Kronos `q2c` | Reempaquetado, sin recuantizar |
| tencent/Hy-MT2-1.8B-2Bit-GGUF | 1,8B | no disponible | Apache 2.0 | GGUF | Modelo base original de Tencent, mismo contenido en 2 bits |
| Alternativas de traducción de tamano similar | no disponible | no disponible | no disponible | no disponible | No se dispone de datos verificables en la informacion proporcionada |

## Limitaciones y advertencias

- La cuantización a 2 bits degrada la calidad de traducción frente a precisiones mayores; no hay métricas publicadas que cuantifiquen esa pérdida.
- El repositorio no documenta los idiomas soportados ni la calidad por par de idiomas, lo que impide validar su idoneidad para un par concreto sin pruebas propias.
- No se documentan sesgos conocidos, pero un modelo de traducción entrenado con corpus no especificados puede reproducir sesgos de género, registro o culturales.
- Riesgo de alucinación y de traducciones inventadas, especialmente en segmentos ambiguos o con terminología especializada, agravado por la baja precisión de los pesos.
- Dependencia del runtime Kronos: el formato `q2c` no es estándar y limita la portabilidad frente a GGUF.
- Repositorio con cero descargas y cero valoraciones: no hay evidencia de uso en producción ni validación comunitaria.
- La licencia Apache 2.0 permite uso comercial, pero conviene conservar el `LICENSE.txt` y verificar las condiciones del modelo base de Tencent.
- El modelo está orientado a traducción; no debe esperarse de él razonamiento general, código ni tool calling.

## Enlaces

- Repositorio del modelo: https://huggingface.co/melodyleonard/Hy-MT2-1.8B-2bit-kronos
- Modelo base en GGUF: https://huggingface.co/tencent/Hy-MT2-1.8B-2Bit-GGUF
- Runtime Kronos: https://github.com/melodyLeonard/kronos-2t
- Teclado Translate: https://github.com/melodyLeonard/translate-keyboard
