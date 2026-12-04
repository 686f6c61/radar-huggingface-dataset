# DICPlay/RusMind-3.2-Vspyshka

## Resumen
RusMind 3.2 Vspyshka (Вспышка, "destello") es un modelo de lenguaje afinado por DICPlay a partir de google/gemma-4-E4B-it, orientado a inferencia local y offline en ruso y en inglés. Se distribuye exclusivamente en formato GGUF con cuantizaciones que van de los 3,8 GB a los 8,0 GB, y su público objetivo son equipos de sobremesa potentes y teléfonos de gama alta. El repositorio acumula 1.756 descargas y el autor lo presenta como parte de una familia de modelos (Zernyshko, Malysh, Momentum, Vspyshka, Sokol, Znanie) con distintos perfiles de despliegue.

El modelo hereda la arquitectura y el entrenamiento base de Gemma 4 E4B, sobre el que DICPlay aplica un ajuste fino con datos propios centrados en lengua y cultura rusas, historia y regiones de Rusia y legislación de la Federación Rusa. La model card declara 7.518.069.290 parámetros en safetensors y una ventana de contexto de 4.096 tokens para la variante empaquetada para navegador, un contexto notablemente corto para los estándares actuales.

Su relevancia práctica es doble: por un lado, ofrece una alternativa de inferencia totalmente local sin salida de datos del dispositivo; por otro, su licencia propietaria (RusMind License) restringe el uso comercial y la redistribución, lo que condiciona seriamente su adopción en producción frente a modelos de licencia permisiva.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Gemma 4 E4B); detalles internos no disponibles |
| Parametros totales | 7.518.069.290 (safetensors) |
| Parametros activos | no disponible |
| Longitud de contexto | 4.096 tokens (según model card para la variante de navegador) |
| Tipos de cuantizacion | Q4_K_M (Mini, Lite, Q4_K_M estándar), Q8_0; embeddings reducidos en la variante Mini |
| Idiomas soportados | Ruso (principal), inglés |
| Licencia | RusMind License (DICPlay); modelo base Gemma 4 E4B bajo Apache 2.0 |
| Formato de pesos | GGUF (archivos completos y 14 fragmentos de hasta 1 GB) |

## Arquitectura y entrenamiento
La información disponible no detalla la arquitectura interna más allá de indicar que el modelo deriva de google/gemma-4-E4B-it, un transformer decoder-only de Google. Tampoco se especifican el número de tokens de entrenamiento, la composición exacta del dataset ni si se emplearon técnicas de RLHF o DPO. La model card sí menciona que el ajuste fino se realizó sobre conjuntos de datos rusos propios de DICPlay centrados en historia y cultura de Rusia, legislación, regiones y pueblos del país, valores familiares tradicionales y eventos clave, en ruso e inglés.

No se documentan innovaciones técnicas propias (decodificación especulativa, atención lineal, modos de razonamiento explícitos). El valor diferencial declarado es el ajuste cultural y lingüístico al ruso, junto con la distribución optimizada para llama.cpp y entornos de navegador mediante la librería wllama.

## Capacidades
- Generación de texto conversacional en ruso e inglés: redacción de correos, textos, explicaciones y tareas de estudio.
- Comprensión y producción de contenido cultural e histórico ruso, incluyendo legislación de la Federación Rusa.
- Conversación multi-turno mediante el modo chat de llama.cpp (`-cnv`).
- Ejecución completamente offline en el dispositivo, sin envío de datos a servidores.
- Despliegue en navegador a través de rusmind.ru con descarga única del modelo.
- Compatibilidad con aplicaciones de escritorio y móviles basadas en GGUF (LM Studio, Ollama, PocketPal).
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento extendido.

## Casos de uso
- Asistentes personales offline en equipos de sobremesa: el modelo se ejecuta con llama.cpp o LM Studio sin conexión, lo que permite usarlo en entornos con conectividad limitada o con requisitos de privacidad estrictos, siempre que las consultas encajen en 4.096 tokens.
- Redacción de correspondencia y documentos en ruso: la especialización del ajuste fino en lengua y cultura rusas lo hace adecuado para generar correos, resúmenes y textos administrativos con registro nativo.
- Apoyo al estudio y explicaciones divulgativas: puede emplearse como tutor local para explicar conceptos de historia, geografía o normativa rusa, con la advertencia de que las respuestas legales son meramente informativas.
- Integración en aplicaciones móviles de terceros: los archivos Mini (3,8 GB) y Lite (4,2 GB) permiten su inclusión en apps Android o iOS mediante PocketPal u otros clientes GGUF para asistentes de bolsillo.
- Prototipado e investigación en PLN ruso: investigadores pueden evaluar el efecto del ajuste cultural sobre un modelo base Gemma sin depender de servicios en la nube, aunque la licencia limita la publicación de derivados.
- Despliegue en navegador para demos: la fragmentación en 14 archivos de hasta 1 GB facilita la carga progresiva en aplicaciones web basadas en wllama, útil para demos o productos de bajo consumo.
- Filtrado y explicación de amenazas en herramientas de seguridad: el autor cita su uso en DIC.Антивирус PRO para explicar en lenguaje llano las detecciones del antivirus, un caso de uso de texto corto y contexto reducido.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware
- VRAM estimada: aproximadamente 4-5 GB para la cuantización Mini (3,8 GB de pesos), 5-6 GB para Lite, 6-7 GB para Q4_K_M (5,3 GB) y 9-10 GB para Q8_0 (8,0 GB), considerando overhead de contexto y caché KV.
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070/4080/4090 para Q8_0; A100 o H100 no son necesarias y estarían infrautilizadas.
- Cabe en GPU de consumo: sí, desde una RTX 3060 de 12 GB o una RTX 4060 de 8 GB con cuantizaciones Mini o Lite; en teléfonos de gama alta con 8-12 GB de RAM es viable con Mini.
- Opciones de despliegue: llama.cpp (referencia del autor), LM Studio, Ollama, PocketPal, wllama para navegador.
- Latencia y throughput: no disponibles; dependerán del hardware y de la cuantización elegida.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| RusMind 3.2 Vspyshka | 7.518 M | 4.096 | RusMind License (propietaria, uso comercial restringido) | GGUF en Hugging Face |
| google/gemma-4-E4B-it | no disponible en la información | no disponible en la información | Apache 2.0 | Pesos originales en Hugging Face |
| RusMind Momentum (misma familia) | no disponible | no disponible | RusMind License | GGUF en Hugging Face, orientado a móviles y equipos débiles |
| RusMind Znanie (misma familia) | no disponible | no disponible | RusMind License | Despliegue en la nube según la model card |

La comparación con modelos de otros fabricantes (T-Bank T-Pro/T-Lite, GigaChat, YandexGPT) solo está documentada en la model card en términos de descargas, no de rendimiento técnico, por lo que no se incluyen datos comparativos de calidad.

## Limitaciones y advertencias
- Contexto muy limitado (4.096 tokens), insuficiente para documentos largos, análisis de repositorios de código o conversaciones extensas.
- Solo ruso e inglés; no se declara soporte de castellano ni de otras lenguas.
- Riesgo de alucinación inherente a los modelos de 7-8 mil millones de parámetros, especialmente en cuestiones legales, médicas o financieras, que la propia model card califica de informativas.
- Sesgo potencial derivado del ajuste fino sobre conjuntos de datos centrados en historia, cultura y legislación rusas, con posible influencia en la perspectiva de las respuestas.
- Licencia RusMind License: prohíbe el uso comercial, la reventa, la distribución de versiones modificadas o reentrenadas y la integración en productos sin contrato escrito con DICPlay; la cláusula "as is" exime de garantías.
- La licencia Apache 2.0 del modelo base Gemma 4 E4B no se traslada al modelo afinado, lo que puede generar fricción legal en usos derivados.
- No se documentan mecanismos de tool calling ni de razonamiento multi-paso, lo que limita su uso en pipelines agénticos.
- El tamaño del repositorio (25,2 GB) incluye múltiples cuantizaciones y fragmentos, lo que puede confundir en la selección del archivo adecuado.
- Sin datos de benchmarks publicados, no es posible verificar las afirmaciones de calidad de la model card.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/DICPlay/RusMind-3.2-Vspyshka
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Demo y despliegue en navegador: https://rusmind.ru
- Repositorio de versiones anteriores: https://huggingface.co/DICPlay/RusMind-Vspyshka
- Modelo Zernyshko: https://huggingface.co/DICPlay/RusMind-Zernyshko-2.0.1
- Modelo Malysh: https://huggingface.co/DICPlay/RusMind-Malysh-4.7
- Modelo Momentum: https://huggingface.co/DICPlay/RusMind-Momentum
- Modelo Sokol: https://huggingface.co/DICPlay/RusMind-Sokol-4.7
- Modelo Znanie: https://huggingface.co/DICPlay/RusMind-Znanie
- Contacto del autor (Telegram): https://t.me/DanKirillin
- Contacto del autor (MAX): https://max.ru/u/f9LHodD0cOIENg5eShucR-RyhC02ijx-XXjPGcPbjBRy6_KKvmdKIu9tdQU
