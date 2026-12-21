# Jasung6/gecko-morph-apk

## Resumen

El repositorio `Jasung6/gecko-morph-apk` no contiene un modelo de lenguaje, sino un paquete de distribucion Android (APK) de una aplicacion de escritorio movil llamada "Crested Gecko Morph Reader" (en coreano, 크레 모프 판독기), version v1.8.1. La aplicacion clasifica morfos de gecko crestado (Correlophus ciliatus) a partir de fotografias, mediante un modelo de vision por computador propio ejecutado en el dispositivo.

El clasificador subyacente es `gecko_morph_v14_fp32.onnx`, una red en formato ONNX (opset 17, precision float32, 113,5 MB) entrenada en Google Colab sobre una GPU T4. Reconoce 40 morfos distintos (frente a 12 en versiones anteriores) y se ejecuta en CPU del telefono, sin envio de imagenes a servidores externos. El APK completo ocupa 150.829.529 bytes (aproximadamente 143,8 MiB) y requiere Android 7.0 (API 24) o superior en arquitectura arm64-v8a.

La relevancia de este repositorio es limitada desde el punto de vista de IA open source: se trata de un artefacto de distribucion de una aplicacion de nicho (aficionados a la cria de geckos crestados), sin pesos del modelo, sin codigo fuente y sin documentacion tecnica del clasificador. El propio autor indica que los repositorios de modelos originales (`Jasung6/gecko-morph-v10` a `v14`) son privados y que este repositorio publico no incluye pesos, codigo ni claves de firma.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (clasificador de imagenes en ONNX, opset 17; arquitectura de red no documentada) |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No aplica (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | No disponible; el modelo embebido es float32 puro (sin cuantizar) |
| Idiomas soportados | No disponible (interfaz de la aplicacion en coreano) |
| Licencia | No disponible |
| Formato de pesos | ONNX (float32, opset 17, 113,5 MB) embebido en un APK Android |
| Tamano del repositorio | 0,7 GB |
| Version de la aplicacion | v1.8.1 (versionCode 10, versionName 1.8.1) |
| Requisitos de plataforma | Android 7.0 (API 24) o superior, arm64-v8a |
| Numero de clases | 40 morfos |
| SHA-256 del APK | 9bd3b5e4364b11beb4da677d2ba98ab5b9b00f61d46b2d2fb6e09dac43326389 |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura del clasificador `gecko_morph_v14_fp32.onnx`: la model card solo indica que es un modelo ONNX en float32, con opset 17, entrenado en Google Colab sobre una GPU T4, y que se ejecuta en CPU del dispositivo. No se especifica si se trata de una CNN, un ViT o una arquitectura hibrida, ni el numero de parametros, ni el dataset de entrenamiento.

Los unicos datos de entrenamiento y evaluacion mencionados son cualitativos: la version v14 amplia el conjunto de morfos reconocidos de 12 a 40 (incluyendo Lilly White, Cappuccino, Sable, Azantic, Choco, Phantom, Hypo, Empty Back, Super Empty Back, Frappuccino, Lilly Sable, Lilly Azantic, Lilly Phantom, Harlequin, Extreme Harlequin, Tricolor, Tiger, Patternless, Dalmatian, Super Dalmatian, Pinstripe, Full Pinstripe, Quad Stripe, Super Stripe, Solid Back, Drippy, White Spot, White Wall, White Fringe, White Crown, White Porthole, Tangerine, Creamsicle, Red, Yellow, Cream, Charcoal, Dark, Black y White). El autor afirma mejoras en micro, macro y top-1 respecto a v13, citando dos ejemplos concretos de F1: Cappuccino pasa de 0,541 a 0,655 y Frappuccino de 0,595 a 0,735. No se publican cifras globales de evaluacion, ni el tamano del dataset, ni si hubo aumentacion de datos o tecnicas de regularizacion.

En el lado de la aplicacion, la inferencia usa un ensemble de logits sobre hasta tres fotografias en modo multivista, con carga del modelo mediante mmap y `largeHeap` habilitado. La aplicacion incluye ademas logica determinista de herencia (calculadora de morfos) y una base de 60 terminos, que no forman parte del modelo de aprendizaje automatico.

## Capacidades

- Clasificacion de imagenes de gecko crestado en 40 categorias de morfo.
- Ensemble de logits multivista a partir de hasta tres fotografias seleccionadas de la galeria o capturadas con la camara.
- Inferencia 100 % en el dispositivo (CPU), sin transmision de imagenes a servidores externos.
- Entrada manual de morfos de los progenitores (hasta 42 etiquetas, incluyendo Het Azantic y Het Choco) para el calculo de herencia.
- Reconocimiento de morfos compuestos (Frappuccino, Luwak, Lilly Azantic, Lilly Sable, Lilly Phantom, Seolak, etc.) e implicaciones jerarquicas (Extreme Harlequin implica Harlequin).
- Exposicion de seis tipos de herencia mediante etiquetas de color: dominante, dominancia incompleta, recesiva, poligenica/rasgo, morfo compuesto y het (portador).
- Avisos de riesgo genetico: cruces letales (Lilly x Lilly), advertencia de salud para Cappuccino homocigoto, y nota de "opiniones divergentes, solo como referencia" para Sable y Luwak.
- Indicador de estado de coloracion (una linea: desconocido, faded, fired up) para advertir de posible infravaloracion del resultado.
- Diccionario de 60 terminos con busqueda y filtro por categoria (8 de genetica basica, 18 de morfos clave, 20 de patrones y rasgos, 14 de coloracion y estado).
- Copia del resultado en texto plano incluyendo la nota de una linea, el estado de coloracion y la etiqueta de herencia.
- Calculadora de herencia de morfos offline basada en WebView, con correccion de supervivencia y banner de advertencia.
- No hay soporte de tool calling, agentes, razonamiento multi-paso, generacion de texto, codigo, matematicas ni audio.

## Casos de uso

- Identificacion asistida de morfos por aficionados: un criador fotografia un gecko hasta en tres angulos y obtiene una distribucion sobre 40 morfos, con avisos sobre posibles confusiones cuando el animal esta en estado pale (faded).
- Planificacion de cruces: introduciendo los morfos de ambos progenitores, la calculadora estima proporciones esperadas de descendencia y marca cruces potencialmente letales (Lilly x Lilly).
- Consulta rapida de terminologia en ferias o tiendas: el diccionario offline de 60 terminos permite resolver dudas sobre herencia dominante, recesiva o poligenica sin conexion.
- Formacion de criadores noveles: las etiquetas de herencia y las notas de una linea sobre salud (Cappuccino homocigoto) y letalidad actuan como material didactico integrado.
- Registro y clasificacion en campo: al ejecutarse en CPU y no enviar imagenes fuera del dispositivo, es util en instalaciones de cria sin cobertura o con requisitos de privacidad.
- Triaje previo a la venta o a la exposicion: obtener una segunda opinion sobre el morfo de un ejemplar antes de fijar precio o categoria en un concurso.
- Uso como referencia para desarrolladores: el APK sirve como ejemplo de despliegue de un clasificador ONNX float32 en Android con mmap y ensemble multivista, aunque sin codigo fuente disponible.

## Benchmarks y rendimiento

La model card solo reporta dos comparativas puntuales de F1 entre v13 y v14, sin cifras globales de evaluacion:

| Clase | F1 v13 | F1 v14 |
|---|---|---|
| Cappuccino | 0,541 | 0,655 |
| Frappuccino | 0,595 | 0,735 |

El autor afirma mejoras en micro, macro y top-1 sobre el conjunto completo de 40 morfos respecto a v13, pero no publica los valores numericos. No hay benchmarks estandar (MMLU, HumanEval, GSM8K u otros) porque no se trata de un modelo de lenguaje.

## Requisitos de hardware

- Dispositivo Android 7.0 (API 24) o superior con CPU arm64-v8a.
- Almacenamiento: el APK ocupa aproximadamente 143,8 MiB; el modelo ONNX embebido son 113,5 MB en float32.
- Memoria: la aplicacion activa `largeHeap` para cargar el modelo mediante mmap; no se especifica el pico de RAM.
- Inferencia en CPU del dispositivo; no se requiere GPU ni aceleracion NPU.
- No hay soporte documentado para escritorio, servidores, vLLM, llama.cpp, Ollama ni TGI: es una aplicacion Android empaquetada.
- Latencia y throughput: no disponibles.
- No se indica compatibilidad con emuladores ni con arquitecturas arm32, x86 o x86_64.

## Comparativa con modelos similares

No disponible. No se han identificado en la informacion proporcionada modelos comparables de clasificacion de morfos de gecko crestado, ni se documentan alternativas open source con las mismas clases y el mismo formato de despliegue.

## Limitaciones y advertencias

- El repositorio no contiene pesos del modelo, codigo fuente ni claves de firma; los repositorios de modelos originales (`Jasung6/gecko-morph-v10` a `v14`) son privados, por lo que el clasificador no es reproducible ni auditable.
- No se especifica licencia, lo que impide determinar si el uso comercial del APK o del modelo embebido esta permitido.
- La arquitectura, el tamano en parametros y el dataset de entrenamiento no estan documentados; no es posible evaluar sesgos de entrenamiento ni cobertura de morfos raros.
- El propio autor advierte que en estado pale o faded el resultado puede infravalorarse, lo que implica falsos negativos sistematicos en esa condicion.
- Para Sable y Luwak la aplicacion fija un tono de "opiniones divergentes, solo como referencia", lo que refleja desacuerdo en la comunidad sobre su clasificacion.
- El modelo se ejecuta en float32 sin cuantizar; no hay versiones cuantizadas para reducir tamano o latencia.
- La interfaz y la documentacion estan en coreano, lo que limita su uso fuera de esa comunidad.
- El enlace de GitHub Pages puede apuntar a una version anterior del APK; la descarga directa desde Hugging Face es la unica referencia fiable de la version v1.8.1.
- Riesgo de alucinacion en el sentido de clasificaciones erroneas: no se publican tasas de error globales, solo dos valores de F1 por clase, insuficientes para estimar la fiabilidad en produccion.
- El uso previsto es informativo y de apoyo a la cria; no debe sustituir la valoracion de un criador experimentado ni un diagnostico veterinario.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Jasung6/gecko-morph-apk
- Descarga directa del APK: https://huggingface.co/Jasung6/gecko-morph-apk/resolve/main/gecko-morph.apk?download=true
- GitHub Pages (puede apuntar a versiones anteriores): https://leeeee9.github.io/gecko-ranking/gecko-morph.apk
- Instagram de Feeding & Care: https://www.instagram.com/feedingncare/
- Repositorios de modelos originales (privados, no accesibles): `Jasung6/gecko-morph-v10` a `Jasung6/gecko-morph-v14`
