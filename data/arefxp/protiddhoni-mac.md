# Arefxp/protiddhoni-mac

## Resumen

Protiddhoni-mac es una aplicación de dictado por voz para macOS que transcribe habla en bengalí (bangla) y escribe el texto directamente en cualquier aplicación del sistema. El repositorio de Hugging Face no contiene un modelo de lenguaje en el sentido habitual, sino un paquete de distribución de la aplicación para Apple Silicon (macOS 14 o superior), junto con los artefactos que la app descarga durante la configuración inicial. El desarrollo corre a cargo de Aref (usuario Arefxp) y se distribuye bajo una licencia propietaria denominada protiddhoni-freeware.

El componente de reconocimiento de voz reside en un repositorio separado, Arefxp/protiddhoni-bangla-whisper-medium-mlx-8bit, que apunta a una adaptación de Whisper medium en formato MLX con cuantización de 8 bits y ajuste para bengalí. Para el modo completo de puntuación, la aplicación descarga además un modelo Gemma 4 de la comunidad MLX. La propuesta de valor es la privacidad: todo el procesamiento ocurre en local, sin enviar audio a servidores externos, y tras la instalación no requiere conexión a internet.

La relevancia de esta ficha es limitada para quien busque un modelo de pesos abiertos: el repositorio ocupa 0,3 GB, no expone un pipeline declarado y la licencia prohíbe la copia, redistribución, modificación y venta. Es, por tanto, un producto de software cerrado empaquetado en Hugging Face, no un modelo reutilizable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (la app integra un modelo de voz tipo Whisper medium y, en modo completo, Gemma 4 para puntuación) |
| Parametros totales | No disponible |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 8 bits (modelo de voz) y 4 bits (Gemma 4 en modo completo), segun los repositorios referenciados |
| Idiomas soportados | Bengalí (bn) |
| Licencia | Protiddhoni-freeware (propietaria; prohibida la copia, redistribucion, modificacion y venta) |
| Formato de pesos | MLX; el repositorio contiene un ZIP de la app y artefactos de runtime (engine.json, runtime-arm64.tar.gz, engine-1.tar) |
| Plataforma | macOS 14 o superior en Apple Silicon |
| Tamano del repositorio | 0,3 GB |
| Descargas / likes | 0 / 0 |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura interna del modelo de reconocimiento de voz más allá de que se trata de una adaptación de Whisper medium convertida a MLX y cuantizada a 8 bits, alojada en el repositorio Arefxp/protiddhoni-bangla-whisper-medium-mlx-8bit. Tampoco se documentan en la información proporcionada el volumen de datos de entrenamiento, la composición del corpus en bengalí, ni si hubo ajuste fino supervisado, RLHF o DPO.

La innovación técnica destacable es de ingeniería de producto más que de modelado: la aplicación empaqueta el runtime de MLX para ARM64 y orquesta la descarga diferida de los pesos del modelo de voz y, opcionalmente, de Gemma 4 en 4 bits para la puntuación. El resultado es un pipeline de dictado totalmente local en Apple Silicon, sin dependencia de servicios en la nube tras la instalación.

## Capacidades

- Transcripción de voz a texto en bengalí en tiempo real sobre macOS.
- Inserción de texto dictado en cualquier aplicación del sistema (Word, Facebook, Messenger, Gmail, Notes, entre otras).
- Funcionamiento totalmente offline tras la configuración inicial; el audio no sale del dispositivo.
- Modo completo con puntuación automática mediante un modelo Gemma 4 de 4 bits descargado aparte.
- Ejecución nativa en Apple Silicon mediante MLX.
- No se documentan capacidades de tool calling, razonamiento multi-paso, visión, audio de entrada distinto al dictado ni soporte multilingüe más allá del bengalí.

## Casos de uso

- Dictado en aplicaciones de oficina: el usuario habla en bengalí y el texto se inserta en Word o Notes, lo que resulta adecuado para redactar documentos sin cambiar de aplicación.
- Mensajería instantánea: escritura por voz en Facebook o Messenger manteniendo la conversación en la misma ventana, con la ventaja de que el audio no se envía a terceros.
- Redacción de correo: composición de emails en Gmail dictando en bengalí, útil para usuarios que escriben más rápido de lo que teclean en ese idioma.
- Entornos con requisitos de privacidad: despachos, sanidad o administración donde no se permite enviar audio a servicios en la nube; el procesamiento local en el Mac lo evita.
- Uso en movilidad sin conectividad: periodistas o trabajadores de campo que necesitan tomar notas en bengalí sin internet tras la instalación.
- Accesibilidad: personas con dificultades motoras para teclear que pueden introducir texto en cualquier campo del sistema mediante la voz.
- Puntuación automática en modo completo: quienes necesitan texto listo para publicar pueden activar el modelo Gemma 4 para insertar signos de puntuación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Plataforma obligatoria: Mac con Apple Silicon (ARM64) y macOS 14 o superior.
- Almacenamiento: el repositorio ocupa 0,3 GB, a lo que se suman los pesos del modelo de voz (Whisper medium en 8 bits) y, en modo completo, Gemma 4 en 4 bits; no se detalla el espacio total necesario.
- Memoria unificada: no disponible; no se especifica un mínimo de RAM unificada.
- GPU dedicadas (A100, H100, RTX 4090): no aplica, el producto está diseñado exclusivamente para MLX en Apple Silicon.
- Despliegue: aplicación de escritorio empaquetada; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Producto | Tipo | Idiomas | Licencia | Plataforma | Distribucion |
|---|---|---|---|---|---|
| Protiddhoni-mac | App de dictado con Whisper medium MLX 8 bits y Gemma 4 opcional | Bengalí | Propietaria (freeware) | macOS Apple Silicon | ZIP en Hugging Face |
| Whisper (OpenAI) | Modelo de reconocimiento de voz | Multilingüe | Abierta (MIT) | Multiplataforma | Pesos abiertos |
| whisper.cpp | Runtime de inferencia de Whisper | Multilingüe | Abierta (MIT) | Multiplataforma, incluido macOS | Codigo y binarios |

La comparación es limitada porque Protiddhoni-mac no es un modelo sino un producto cerrado que reutiliza pesos de terceros; Whisper y whisper.cpp ofrecen pesos y código abiertos, soporte multilingüe y libertad de modificación, a cambio de requerir integración manual del dictado en el sistema operativo.

## Limitaciones y advertencias

- Licencia propietaria: se prohíbe copiar, volver a subir, modificar o vender la aplicación; solo se permite el uso gratuito.
- El repositorio no contiene pesos de modelo reutilizables, sino un paquete de aplicación; no es posible integrarlo en otros pipelines.
- Solo soporta bengalí; no hay evidencia de capacidades multilingües.
- Exclusivo de Apple Silicon con macOS 14 o superior; no funciona en Intel ni en Windows o Linux.
- El modelo de voz y el Gemma 4 opcional se descargan en la configuración, por lo que se requiere internet en el primer uso.
- No se documentan sesgos, tasas de alucinación ni métricas de precisión de transcripción; se desconoce su robustez ante acentos, ruido de fondo o vocabulario técnico.
- El modo completo depende de un modelo Gemma 4 de la comunidad MLX cuyas condiciones de uso conviene verificar por separado.
- Sin descargas ni likes registrados en el momento de la consulta, lo que limita la validación por parte de la comunidad.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Arefxp/protiddhoni-mac
- Modelo de voz: https://huggingface.co/Arefxp/protiddhoni-bangla-whisper-medium-mlx-8bit
- Gemma 4 en MLX (modo completo): https://huggingface.co/mlx-community/gemma-4-e4b-it-4bit
- Licencia: https://huggingface.co/Arefxp/protiddhoni-mac/blob/main/LICENSE.txt
- Página oficial de descarga e instrucciones: https://arefxp.net/protiddhoni/mac
