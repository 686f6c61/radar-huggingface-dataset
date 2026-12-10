# darylap/Qwen3-1.7B-coreai-ios

## Resumen

Qwen3-1.7B-coreai-ios es una exportación del modelo Qwen3-1.7B del equipo Qwen (Alibaba) al formato Core AI de Apple, preparada por el usuario darylap para su uso en dispositivos iOS. No se trata de un modelo nuevo ni de un reentrenamiento: es una conversión de representación y cuantización del checkpoint original, pensada para ejecutarse en el runtime Core AI que Apple introduce a partir de iOS 27. El artefacto resultante es un fichero `.aimodel` acompañado de metadatos de exportación y del tokenizer original.

El modelo subyacente, Qwen3-1.7B, es un transformer denso de 1.700 millones de parámetros con soporte de razonamiento explícito y una ventana de contexto nativa amplia. Esta exportación concreta fija el contexto en 8.192 tokens y aplica una cuantización de 6 bits mediante el preset `qwen3_1_7b_6bit` de las herramientas `coreai-models` de Apple. El repositorio ocupa 1,4 GB.

Su relevancia es doble: por un lado, demuestra la viabilidad de llevar modelos de la familia Qwen3 a inferencia local en iPhone y iPad mediante el stack de Apple; por otro, sirve como artefacto de distribución para Sovalo, un asistente de IA privado que el autor ejecuta en sus propios dispositivos. No es un repositorio de pesos Transformers ni MLX, por lo que no puede cargarse con las herramientas habituales de Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (heredada de Qwen3-1.7B) |
| Parametros totales | 1.700 millones (modelo base) |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 8.192 tokens (fijada en esta exportacion) |
| Tipos de cuantizacion | 6 bits (preset `qwen3_1_7b_6bit` de coreai-models) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.aimodel` (Core AI de Apple); no es safetensors, GGUF ni MLX |

## Arquitectura y entrenamiento

La arquitectura corresponde integramente al modelo base Qwen3-1.7B del equipo Qwen: un transformer denso con atención por cabezas agrupadas (GQA) y las innovaciones propias de la familia Qwen3, entre ellas el modo de razonamiento con etiquetas think y el control del presupuesto de pensamiento. Esta exportación no modifica la arquitectura ni el entrenamiento; únicamente cambia la representación de los pesos y aplica cuantización de 6 bits para reducir el tamaño y adaptarlo al runtime Core AI.

El proceso de exportación se realizó con las herramientas `coreai-models` de Apple en el commit `e7b24da85ea64a77d26324d7ce9607de9b955f57`, sobre la revisión upstream `70d244cc86ccca08cf5af4e1e306ecf908b1ad5e` de Qwen3-1.7B. Se conservan el tokenizer y la plantilla de chat originales. No hay información sobre datos de entrenamiento, número de tokens, composición del dataset ni etapas de RLHF o DPO en la documentación proporcionada; esos detalles deben consultarse en la model card del modelo base.

## Capacidades

- Generación de texto y conversación multi-turno, heredadas del modelo base Qwen3-1.7B.
- Razonamiento explícito mediante etiquetas think y modo de pensamiento controlable.
- Generación de código y resolución de problemas matemáticos, según las capacidades del modelo base.
- Soporte de tool calling y function calling, siempre que el runtime Core AI y la aplicación anfitriona lo implementen.
- Capacidades multilingües: no disponibles en la información de esta exportación; dependen del modelo base.
- Ejecución local en dispositivo (on-device) sin conexión a servidores externos.
- Integración con la plantilla de chat original de Qwen3 para formateo de conversaciones.

## Casos de uso

- Asistente personal privado en iPhone y iPad: el modelo puede gestionar conversaciones multi-turno de hasta 8.192 tokens sin enviar datos a la nube, lo que encaja con el caso de Sovalo, el asistente para el que se preparó esta exportación.
- Autocompletado y redacción en aplicaciones de notas: al ejecutarse on-device, permite sugerencias de texto sin latencia de red ni exposición de contenido sensible.
- Procesamiento de documentos locales: resumen y extracción de información de textos de hasta 8.192 tokens directamente en el dispositivo, útil para contratos, correos o apuntes personales.
- Asistencia de código en editores móviles: generación y explicación de fragmentos de código en apps de desarrollo para iPad, aprovechando las capacidades de programación del modelo base.
- Chatbot embebido en aplicaciones iOS: integración mediante Core AI para ofrecer respuestas contextuales sin coste de API ni dependencia de conectividad.
- Filtrado y clasificación de texto en el dispositivo: moderación de contenido, etiquetado o extracción de entidades en flujos locales donde la privacidad es requisito.
- Prototipado de funciones de IA generativa en apps: permite validar experiencias de usuario con un modelo de 1.700 millones de parámetros antes de migrar a infraestructura en la nube.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card de esta exportación remite a la model card del modelo base Qwen3-1.7B para los datos de evaluación. Tampoco se proporcionan métricas de latencia ni throughput, y el autor advierte explícitamente que el rendimiento en tiempo de ejecución y los niveles de dispositivo soportados quedan sujetos a verificación en hardware real; el tamaño del fichero exportado no determina el requisito de memoria en ejecución.

## Requisitos de hardware

- VRAM/memoria unificada estimada: el repositorio ocupa 1,4 GB en disco con cuantización de 6 bits; el requisito de memoria en ejecución debe verificarse en dispositivo y no se deriva directamente del tamaño del fichero.
- Plataforma: requiere Core AI en iOS 27 o posterior; no está pensado para GPU de escritorio ni para servidores.
- GPU recomendadas: no aplica en el sentido tradicional; el destino son los chips Apple A-series y M-series de iPhone y iPad compatibles con Core AI.
- Cabe en consumer GPU: no aplica; el artefacto `.aimodel` no es cargable por llama.cpp, Ollama, vLLM ni TGI.
- Opciones de despliegue: exclusivamente el runtime Core AI de Apple a través de las herramientas `coreai-models`; no es compatible con Transformers ni MLX.
- Latencia y throughput: no disponibles; dependen del dispositivo y de la verificación pendiente por parte del autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-1.7B-coreai-ios (esta ficha) | 1.700 M | 8.192 tokens | `.aimodel` (Core AI) | Apache 2.0 | Hugging Face, requiere iOS 27+ |
| Qwen/Qwen3-1.7B (base) | 1.700 M | contexto nativo del modelo base | safetensors | Apache 2.0 | Hugging Face, multiplataforma |
| Exportaciones MLX de Qwen3-1.7B | 1.700 M | segun configuracion | MLX | Apache 2.0 | Hugging Face, ecosistema Apple MLX |
| Exportaciones GGUF de Qwen3-1.7B | 1.700 M | segun configuracion | GGUF | Apache 2.0 | Hugging Face, llama.cpp/Ollama |

La comparativa se limita a variantes del mismo modelo base, ya que no se dispone de datos de rendimiento de esta exportación frente a alternativas de otros fabricantes. La diferencia clave frente a las exportaciones MLX y GGUF es el runtime objetivo: Core AI en iOS 27+, frente a MLX o llama.cpp.

## Limitaciones y advertencias

- No es un repositorio de pesos Transformers ni MLX: no puede cargarse con bibliotecas estándar de Hugging Face, llama.cpp u Ollama.
- Requiere Core AI en iOS 27 o posterior; no funciona en versiones anteriores del sistema ni en otras plataformas.
- El contexto está limitado a 8.192 tokens en esta exportación, inferior al contexto nativo del modelo base.
- La cuantización de 6 bits puede introducir degradación de calidad respecto al checkpoint original en tareas sensibles, como matemáticas o código.
- El rendimiento y los dispositivos soportados no están verificados por el autor; el tamaño del fichero no garantiza que un dispositivo concreto pueda ejecutarlo.
- Riesgo de alucinación inherente a un modelo de 1.700 millones de parámetros; no debe usarse como fuente de verdad sin verificación.
- Sesgos: no documentados en esta exportación; deben consultarse en la model card del modelo base.
- Idiomas soportados: no disponibles en la información de esta exportación.
- Licencia Apache 2.0 permite uso comercial, pero se recomienda revisar las condiciones del modelo base y de las herramientas `coreai-models` de Apple.
- Repositorio con muy poca adopción (16 descargas, 0 likes) y creado por un usuario individual; no es un artefacto oficial de Qwen ni de Apple.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/darylap/Qwen3-1.7B-coreai-ios
- Modelo base Qwen3-1.7B: https://huggingface.co/Qwen/Qwen3-1.7B/tree/70d244cc86ccca08cf5af4e1e306ecf908b1ad5e
- Herramientas Apple coreai-models: https://github.com/apple/coreai-models/tree/e7b24da85ea64a77d26324d7ce9607de9b955f57
