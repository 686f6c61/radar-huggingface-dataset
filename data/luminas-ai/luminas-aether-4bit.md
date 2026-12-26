# luminas-ai/Luminas-Aether-4bit

## Resumen

Luminas Aether 4bit es una variante experimental publicada por luminas-ai el 23 de diciembre de 2026, construida sobre el modelo base OxCoder-9B. La propuesta combina una arquitectura Transformer con mezcla de expertos (MoE) y refinamiento recurrente, con cuantizacion en 4 bits NF4 y un codificador de vision conservado del modelo original, lo que da al conjunto una capacidad teoricamente multimodal de tipo image-text-to-text.

Pese al nombre y a las etiquetas de Hugging Face, el propio autor advierte de que los expertos, el enrutador y los adaptadores recurrentes son inicializaciones experimentales sin entrenar: no hay especializacion de expertos ni mejora de calidad demostrada. Con solo cincuenta descargas y cero likes desde su publicacion, se trata de una release de investigacion mas que de un modelo listo para produccion.

Su interes ahora mismo es metodologico: ensena como anadir caps de MoE y pasos de refinamiento recurrente sobre un modelo de 9B existente con muy pocos parametros nuevos (unos 84 millones) sin tocar los pesos base, y muestra tambien los costes de interoperabilidad de esa eleccion, como la dependencia de un cargador propio frente a GGUF o llama.cpp.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer recurrente con mezcla de expertos (MoE top-2), 32 capas decodificadoras y 4 pasos de refinamiento recurrente |
| Parametros totales | 9.494.224.144 (9,4942B logicos); parametros base 9.409.813.744; parametros MoE + recurrentes 84.410.400 |
| Parametros activos | 9.460.669.712 (9,4607B) estimados por el autor segun enrutamiento top-2 |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit NF4 en los pesos base; cuantizaciones GGUF o llama.cpp no soportadas |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (8,1 GB en el repositorio), compatible con transformers solo mediante el `loader.py` propio |

## Arquitectura y entrenamiento

El modelo parte de OxCoder-9B y anade, sobre los pesos base congelados a 4-bit NF4, cuatro expertos por capa con enrutamiento top-2 y cuatro pasos de refinamiento recurrente. El codificador de vision del modelo original se conserva sin cambios. Los parametros introducidos por esos mecanismos suman 84.410.400, algo menos del 1 % del total, por lo que el grueso de la capacidad efectiva sigue dependiendo de la base.

No hay informacion disponible sobre corpus de entrenamiento, numero de tokens, fases de ajuste supervisado, RLHF o DPO. El autor declara explicitamente que expertos, enrutador y adaptadores recurrentes son inicializaciones experimentales sin entrenar, de modo que la especializacion por expertos y las mejoras de calidad no estan establecidas. El unico mecanismo especial destacable es la combinacion de refinamiento recurrente en cuatro pasos, que aumentaria el coste de inferencia sin beneficio acreditado en esta release.

## Capacidades

- Generacion de texto y continuacion autoregresiva mediante la interfaz de transformers, con el cargador personalizado incluido en el repositorio.
- Entrada multimodal de tipo imagen-texto, heredada del codificador de vision del modelo base.
- Razonamiento y codigo solo en la medida en que lo aporten los pesos de OxCoder-9B, ya que los nuevos modulos no estan entrenados.
- Soporte de tool calling o function calling: no disponible en la documentacion.
- Comportamiento de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles, sin lista de idiomas declarada.
- No se documenta modo de pensamiento, audio ni otras modalidades adicionales.

## Casos de uso

- Investigacion sobre arquitecturas MoE sobre modelos densos: sirve como banco de pruebas para medir enrutamiento top-2 y refinamiento recurrente sobre una base fija, porque los modulos nuevos son pequenos y estan aislados de los pesos originales.
- Experimentos de comparacion de cuantizacion: al estar los pesos base en NF4 y acompanarse de un `loader.py` propio, permite evaluar el impacto de la cuantizacion 4 bits en la calidad de generacion frente al modelo de referencia.
- Prototipado de pipelines multimodales en transformers: la conservacion del codificador de vision permite probar flujos image-text-to-text con la API estandar, siempre que se use el cargador suministrado.
- Estudio de la interoperabilidad del ecosistema: el caso sirve para documentar el coste en rendimiento y portabilidad de depender de un cargador propio, al no ser compatible con GGUF ni llama.cpp.
- Reproduccion academica de evaluaciones: los parametros base, activos y de modulos auxiliares estan detallados, lo que facilita reproducir el montaje exacto en articulos o notas tecnicas.
- Formacion de desarrolladores en despliegue con bitsandbytes: util como ejemplo de integracion de pesos 4-bit NF4 en entornos transformers con dependencias declaradas en `requirements.txt`.
- Uso en produccion: no recomendado, dada la ausencia de licencia declarada, de datos de rendimiento y de entrenamiento completo de los modulos nuevos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. No hay datos de MMLU, HumanEval, GSM8K ni de evaluaciones multimodales, y tampoco se documenta latencia o throughput de los cuatro pasos de refinamiento recurrente.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 8,1 GB, lo que apunta a una carga de pesos en torno a 8-9 GB en 4-bit NF4, mas la memoria de activaciones y cache KV; el dato exacto no esta publicado.
- Longitud de contexto desconocida: no se puede estimar el consumo de cache KV ni planificar despliegues con sesiones largas.
- GPU recomendadas: no disponibles en la documentacion. Por el tamano de pesos, encajaria de forma teorica en tarjetas de 12 GB o 16 GB y en RTX 4090 (24 GB) o A100/H100, pero el cargador propio puede anadir sobrecoste no publicado.
- Cabe en GPU de consumo: probablemente en modelos de 12 GB o mas con cuantizacion 4-bit, sin confirmar por el autor.
- Opciones de despliegue: solo el cargador `loader.py` incluido en el repositorio con las dependencias de `requirements.txt`. No es compatible con stock GGUF, llama.cpp, vLLM, Ollama ni TGI segun la model card.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Luminas Aether 4bit | 9,49B totales / 9,46B activos estimados | no disponible | no disponible | no disponible | 50 descargas, cargador propio |
| OxCoder-9B (base declarada) | ~9,41B base | no disponible | no disponible | no disponible | no disponible en la informacion |
| Alternativas MoE de ~7-9B | no disponible | no disponible | no disponible | no disponible | no disponible |

La informacion proporcionada no permite identificar modelos comparables con datos verificables; las unicas referencias son el modelo base OxCoder-9B y las etiquetas de la propia ficha.

## Limitaciones y advertencias

- Expertos, enrutador y adaptadores recurrentes no han sido entrenados: no cabe esperar especializacion ni mejoras de calidad sobre la base.
- Requiere un cargador personalizado (`loader.py`); no es cargable en stock en llama.cpp, GGUF, vLLM ni Ollama.
- Licencia no disponible: no hay autorizacion explicita de uso comercial ni de redistribucion.
- Idiomas y longitud de contexto no declarados: no se puede valorar cobertura linguistica ni sesgos por idioma.
- Riesgo de alucinacion: no evaluado por el autor; en un modelo base de codigo con cuantizacion 4-bit y modulos sin entrenar es elevado.
- Los cuatro pasos de refinamiento recurrente multiplican el coste de inferencia sin evidencia de ganancia.
- El recuento de parametros activos es una estimacion del autor basada en top-2 y no una medicion verificada.
- Proyecto recien publicado (23 de diciembre de 2026) con 50 descargas y cero likes: no hay trazabilidad, soporte ni validacion por terceros.
- No usar en produccion sin una evaluacion propia previa y sin aclarar la licencia.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/luminas-ai/Luminas-Aether-4bit
- Papers, blogs, codigo adicional o demos: no disponibles en la informacion proporcionada.
