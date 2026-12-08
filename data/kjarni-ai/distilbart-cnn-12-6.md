# kjarni-ai/distilbart-cnn-12-6

## Resumen

distilbart-cnn-12-6 es un modelo de resumen abstractivo para texto periodistico en ingles, empaquetado por kjarni-ai para su uso con Kjarni, una libreria nativa que permite ejecutar el modelo localmente sin runtime de Python, servidor ni servicio en la nube. Se trata de una destilacion de BART entrenada sobre articulos de CNN y Daily Mail, y su funcion es generar resumenes de unas pocas frases, principalmente seleccionando y acortando oraciones del texto de entrada.

El modelo deriva de sshleifer/distilbart-cnn-12-6 y conserva la licencia Apache 2.0 del original. Con 305.560.664 parametros (aproximadamente 306 millones) y un repositorio de 1,2 GB, esta pensado para tareas de resumen de noticias en ingles, no para generacion general ni para conversacion. Su interes actual radica en que ofrece inferencia local en multiples lenguajes de programacion (Python, Rust, C#, C++ y linea de comandos) a traves de la libreria Kjarni, lo que facilita integrarlo en aplicaciones de escritorio o servicios sin dependencias de Python.

La ficha se basa en la informacion publicada en Hugging Face y en la model card del autor. No se han publicado resultados de benchmarks propios en la informacion disponible, por lo que las cifras de rendimiento se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder tipo BART (destilado, variante distilbart-cnn-12-6) |
| Parametros totales | 305.560.664 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es una destilacion de BART, una arquitectura transformer encoder-decoder con atencion bidireccional en el encoder y autoregresiva en el decoder. La variante distilbart-cnn-12-6 reduce el numero de capas del modelo original (12 capas en encoder y 6 en decoder, segun la nomenclatura habitual de esta familia) y se entreno sobre el dataset cnn_dailymail para la tarea de resumen abstractivo de noticias. El autor indica que el modelo fue entrenado sobre articulos de CNN y Daily Mail y que genera resumenes de pocas frases seleccionando y acortando oraciones del texto de entrada.

La informacion proporcionada no detalla el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO. Tampoco se documentan innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal. El empaquetado para Kjarni esta probado con la version 0.8.9 de la libreria y se distribuye como modelo por defecto de resumen dentro de esa plataforma.

## Capacidades

- Generacion de resumenes abstractivos de texto periodistico en ingles, con salidas de unas pocas frases.
- Enfoque extractivo-abstractivo: tiende a seleccionar y acortar oraciones del texto original.
- Ejecucion local sin runtime de Python, servidor ni servicio en la nube mediante la libreria Kjarni.
- Integracion en Python, Rust, C#, C++ (C++23) y linea de comandos.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidad multilingue limitada al ingles; no se declaran otros idiomas.
- No se documentan modos especiales como thinking mode, vision o audio.

## Casos de uso

- Resumen de articulos de noticias en ingles: el modelo recibe un texto periodistico y devuelve un resumen de pocas frases, adecuado para boletines o agregadores de noticias.
- Preprocesado de contenidos para sistemas de recomendacion: generar un resumen corto de cada articulo para mostrarlo como vista previa en una aplicacion.
- Integracion en aplicaciones de escritorio nativas: al ejecutarse mediante la libreria Kjarni en Rust, C# o C++, permite incorporar resumen local sin depender de Python ni de la nube.
- Herramienta de linea de comandos para periodistas o analistas: el comando `kjarni summarize` permite resumir un fichero de texto desde la terminal de forma rapida.
- Redaccion de resumenes en pipelines de datos: procesar lotes de articulos en ingles y almacenar los resumenes en una base de datos o CMS.
- Prototipado rapido de funcionalidades de resumen: al ser el modelo por defecto de Kjarni y descargarse automaticamente en el primer uso, sirve para validar una idea antes de invertir en infraestructura mayor.
- Generacion de resumenes en entornos con requisitos de privacidad: al ejecutarse localmente, el texto no sale del dispositivo, lo que encaja en contextos con datos sensibles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; con 305 millones de parametros y pesos en safetensors de aproximadamente 1,2 GB, la huella en memoria es moderada, pero no se confirma una cifra oficial.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no confirmada en la informacion disponible; por tamano, el modelo es pequeno en comparacion con modelos de miles de millones de parametros, pero no se documenta su comportamiento en tarjetas concretas.
- Opciones de despliegue: la libreria Kjarni (Python, Rust, C#, C++, CLI). No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| kjarni-ai/distilbart-cnn-12-6 | 305.560.664 | no disponible | apache-2.0 | Hugging Face, empaquetado para Kjarni | Destilacion de BART para resumen en ingles |
| sshleifer/distilbart-cnn-12-6 | no disponible en la informacion | no disponible | no disponible en la informacion | Hugging Face | Modelo base del que deriva este |
| BART original (facebook/bart-large-cnn) | no disponible en la informacion | no disponible | no disponible en la informacion | Hugging Face | Referencia de la familia BART para resumen; no se dispone de datos comparativos en la informacion |

No se dispone de datos de rendimiento comparativo en la informacion proporcionada. La comparativa se limita a parametros, licencia y disponibilidad cuando estos datos aparecen; el resto se marca como no disponible.

## Limitaciones y advertencias

- Solo soporta ingles; no es adecuado para resumir textos en castellano u otros idiomas.
- Esta especializado en texto periodistico de estilo noticia; su comportamiento en otros generos (tecnico, legal, conversacional) no esta documentado.
- Tiende a seleccionar y acortar oraciones del original, por lo que puede omitir matices o informacion relevante del texto fuente.
- Riesgo de alucinacion y de introducir errores en los resumenes, comun en modelos abstractivos; requiere revision en contextos criticos.
- La salida incluye un espacio antes de cada punto final, heredado de los datos de entrenamiento de CNN y Daily Mail; hay que tenerlo en cuenta en postprocesado.
- No se documentan sesgos conocidos en la informacion disponible.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones del modelo base y de los datos de entrenamiento originales.
- No se documentan limitaciones de longitud de contexto; se desconoce el maximo de tokens de entrada.
- El modelo depende de la libreria Kjarni para su empaquetado; no se documenta su uso con otras librerias de inferencia.

## Enlaces

- Hugging Face: https://huggingface.co/kjarni-ai/distilbart-cnn-12-6
- Modelo base: https://huggingface.co/sshleifer/distilbart-cnn-12-6
- Sitio de Kjarni: https://kjarni.ai
- Instalador de Kjarni (Linux/macOS): https://kjarni.ai/install.sh
- Instalador de Kjarni (Windows): https://kjarni.ai/install.ps1
- Repositorio y releases de Kjarni: https://github.com/kjarni-ai/kjarni/releases/latest
- Paper de referencia (arXiv 2010.13002): https://arxiv.org/abs/2010.13002
