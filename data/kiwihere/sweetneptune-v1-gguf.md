# KiwiHere/SweetNeptune-v1-GGUF

## Resumen

SweetNeptune-v1 es un derivado del modelo IBM Granite 3.3 2B Instruct, publicado por el usuario KiwiHere bajo el identificador KiwiHere/SweetNeptune-v1-GGUF. Se trata de un ajuste fino supervisado (SFT) mediante QLoRA sobre el modelo base de IBM, seguido de un proceso de "abliteration": la eliminación de la dirección de rechazo en el espacio de activaciones para reducir el comportamiento de negativa ante peticiones que el modelo original rechazaría. El resultado se distribuye en formato GGUF, pensado para inferencia local.

El modelo conserva la arquitectura y el tamaño del Granite 3.3 2B Instruct original, con 2.533.539.840 parámetros totales. La ventana de contexto, los idiomas y las capacidades heredadas corresponden al modelo base; el autor no las documenta explícitamente en la model card, por lo que se indican como no disponibles cuando no se confirman.

Su relevancia es acotada: se trata de un experimento de investigación y uso personal, con un conjunto de entrenamiento muy pequeño (unos 200 ejemplos) y entrenado en CPU. La licencia declarada es Apache 2.0, aunque el modelo base está sujeto a la licencia de IBM Granite, lo que introduce una ambigüedad relevante para uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de IBM Granite 3.3 2B Instruct) |
| Parametros totales | 2.533.539.840 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | GGUF (variantes concretas no especificadas en la informacion disponible) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 (modelo base bajo licencia IBM Granite) |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo parte de IBM Granite 3.3 2B Instruct, un transformer decoder-only denso de aproximadamente 2.500 millones de parámetros. Sobre esa base se aplicó un ajuste fino QLoRA con rango 32 y alpha 64, durante 2 épocas, ejecutado en CPU, con un conjunto de aproximadamente 200 ejemplos orientados a enseñar la identidad "SweetNeptune" y un comportamiento conversacional directo. Posteriormente se realizó la fusión de los adaptadores y el proceso de abliteration.

La abliteration consistió en identificar la dirección de rechazo contrastando activaciones ante prompts dañinos y benignos, y ortogonalizarla en las siete proyecciones de atención y MLP, así como en la cabeza de salida (lm_head), en las capas seleccionadas automáticamente con un tamaño de efecto |d de Cohen| ≥ 5,0. El flujo completo fue: entrenamiento, fusión, abliteration y conversión a GGUF. No se documenta el volumen de tokens de preentrenamiento del modelo base ni la composición de su dataset en la información disponible.

## Capacidades

- Generación de texto conversacional en inglés, con un estilo directo y una persona definida ("SweetNeptune").
- Conversación multi-turno, al heredar el comportamiento de chat del Granite 3.3 2B Instruct.
- Reducción del comportamiento de rechazo respecto al modelo base, fruto de la abliteration.
- Capacidades heredadas del modelo base (razonamiento básico, código, instrucciones) sujetas a posible degradación por el ajuste fino y la abliteration.
- Soporte de tool calling y function calling: no confirmado en la información proporcionada.
- Capacidades de agente y razonamiento multi-paso: no confirmadas en la información proporcionada.
- Capacidades multilingües: limitadas al inglés según los metadatos.
- Modo thinking, visión o audio: no disponibles en la información proporcionada.

## Casos de uso

- Experimentación en investigación sobre abliteration: permite estudiar cómo varía la tasa de rechazo y la calidad de las respuestas respecto al Granite 3.3 2B Instruct original, comparando ambos modelos con los mismos prompts.
- Inferencia local en equipos modestos: al ser un modelo de 2,5B parámetros en GGUF, puede ejecutarse con llama.cpp u Ollama en hardware de consumo, lo que facilita prototipado sin GPU dedicada.
- Desarrollo de personajes conversacionales: la persona "SweetNeptune" entrenada con SFT sirve como base para asistentes con tono definido en aplicaciones de ocio o demos.
- Evaluación de sesgos y seguridad: útil como caso de estudio de los efectos de eliminar la dirección de rechazo sobre la alineación y la calidad general del modelo.
- Pruebas de pipelines de cuantización e integración GGUF: sirve para validar flujos de conversión, carga y despliegue con llama.cpp, Ollama o servidores compatibles con la API de endpoints.
- Generación de texto creativo y conversacional en inglés en entornos controlados donde no se requieran salvaguardas de seguridad, dado el carácter abliterado del modelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: para un modelo de 2,5B parámetros, en cuantización Q4_K_M el peso ronda los 1,5-2 GB; en Q8_0 se aproxima a 2,7 GB; en FP16 requiere unos 5 GB.
- GPU recomendadas: cualquier GPU con 6 GB o más de VRAM para cuantizaciones bajas; RTX 3060, RTX 4060, RTX 4090 o superiores para mayor velocidad; A100/H100 no son necesarias por el tamaño del modelo.
- Cabe en GPU de consumo: sí, en tarjetas con 6-8 GB de VRAM en cuantizaciones de 4 a 8 bits, e incluso en CPU.
- Opciones de despliegue: llama.cpp, Ollama y servidores compatibles con la API de endpoints (el tag endpoints_compatible lo indica). vLLM y TGI requerirían pesos en safetensors, no incluidos en este repositorio GGUF.
- Latencia y throughput: no disponibles en la información proporcionada; al ser un modelo pequeño, se espera una latencia baja en GPU de consumo, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| SweetNeptune-v1 | 2,53B | no disponible | apache-2.0 (base IBM Granite) | GGUF | Abliterado, SFT con ~200 ejemplos |
| ibm-granite/granite-3.3-2b-instruct | ~2,5B | no disponible | IBM Granite | safetensors, GGUF | Modelo base, con salvaguardas intactas |
| Otros derivados abliterados de 2-3B | variable | variable | variable | GGUF | No disponible comparación concreta en la información proporcionada |

## Limitaciones y advertencias

- Modelo abliterado: presenta menos rechazos que el modelo base, por lo que no debe desplegarse en contextos donde se requieran salvaguardas de seguridad.
- La abliteration no es perfecta: pueden persistir algunos rechazos y la capacidad general puede degradarse ligeramente.
- El conjunto de entrenamiento es muy pequeño (~200 ejemplos), lo que produce una persona estrecha y poco generalizable.
- Entrenado en CPU, lo que puede introducir diferencias de calidad frente a equivalentes entrenados en GPU.
- Riesgo de alucinación inherente a un modelo de 2,5B parámetros, sin benchmarks publicados que lo cuantifiquen.
- Idioma limitado al inglés; no se documenta soporte multilingüe.
- Ambigüedad de licencia: se declara Apache 2.0, pero el modelo base está sujeto a la licencia IBM Granite; conviene revisar las condiciones antes de un uso comercial.
- Sin resultados de benchmarks publicados; no hay evidencia cuantitativa de rendimiento frente al modelo base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/KiwiHere/SweetNeptune-v1-GGUF
- Modelo base: https://huggingface.co/ibm-granite/granite-3.3-2b-instruct
