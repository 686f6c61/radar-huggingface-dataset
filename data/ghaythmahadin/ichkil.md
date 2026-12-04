# GhaythMahadin/ichkil

## Resumen

Ichkil es un modelo compacto especializado en tashkeel (diacritización) del árabe, desarrollado por GhaythMahadin. Su tarea es asignar a cada letra de una frase árabe sin vocales el conjunto completo de diacríticos (harakat, shadda, tanwin y sus combinaciones), resolviendo un problema clásico del procesamiento del árabe que afecta a síntesis de voz, enseñanza del idioma y normalización de texto. La versión actual, v0.3, cuenta con 5,56 millones de parámetros y se distribuye como un único fichero ONNX de 22,3 MB.

La arquitectura es deliberadamente ligera: un codificador BiGRU de tres capas con conexión residual, dos bloques de autoatención que permiten a cada carácter acceder a toda la frase (necesario para las terminaciones de caso), un banco de ocho expertos MLP con gating y un clasificador de 16 etiquetas por carácter. No hay búsqueda en decodificación: una etiqueta por carácter. El modelo está pensado para ejecutarse en CPU, en un teléfono o en el navegador, completamente offline.

Su relevancia actual radica en que ofrece una precisión competitiva (DER del 2,14 % en WikiNews MSA y del 2,32 % en Fadel clásico) con un coste computacional mínimo y una licencia MIT permisiva, algo poco habitual en herramientas de diacritización árabe de calidad. Incluye bibliotecas cliente en Python, JavaScript/TypeScript y Go, además de pesos PyTorch para ajuste fino.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BiGRU de 3 capas con residual + 2 bloques de autoatención + 8 expertos MLP con gating + clasificador de 16 vías |
| Parametros totales | 5,56 M |
| Parametros activos | no disponible (no es MoE; los expertos son un banco gated MLP, no un MoE disperso) |
| Longitud de contexto | 1–1024 caracteres por llamada (texto más largo se divide en finales de frase) |
| Tipos de cuantizacion | no disponible (el artefacto publicado es fp32; no se documentan otras precisiones) |
| Idiomas soportados | árabe (ar) |
| Licencia | MIT |
| Formato de pesos | ONNX (opset 17, batch × longitud dinámicos) y checkpoint PyTorch `ichkil.pt` |

## Arquitectura y entrenamiento

El modelo realiza etiquetado de secuencias a nivel de carácter: una etiqueta por carácter, sin búsqueda en decodificación. La entrada se normaliza (NFC, variantes de letras, caracteres de ancho cero, tatweel y diacríticos existentes eliminados), se embebe en 320 dimensiones sin embedding posicional y se codifica mediante una BiGRU de tres capas con conexión residual. A continuación, dos bloques de autoatención dan a cada carácter acceso directo a toda la frase, lo que resulta necesario para resolver las terminaciones de caso; sus ramas residuales arrancan en cero (LayerScale), de modo que la v0.3 se inicializó en caliente desde el modelo solo-GRU sin perder rendimiento. Después sigue un banco de ocho expertos MLP con gating y un clasificador de 16 etiquetas.

La v0.3 amplía el vocabulario de 42 a 175 símbolos (dígitos, latino, puntuación árabe y ASCII), pasa de 13 a 16 clases de salida (añade shadda + tanwin) e incorpora entrenamiento alineado a frases, con o sin puntuación final. Los datos de entrenamiento incluyen Wikipedia, noticias, corpus de árabe estándar moderno y unas 3000 nombres propios. Los conjuntos de evaluación se separaron del entrenamiento mediante un filtro de solapamiento de 8-gramas. No se documenta en la información disponible el número total de tokens de entrenamiento, la composición exacta del dataset ni si hubo RLHF o DPO.

## Capacidades

- Diacritización completa del árabe: asigna harakat, shadda, tanwin y sus combinaciones a cada letra.
- Manejo de árabe estándar moderno, nombres propios y préstamos léxicos (mejorado en v0.3).
- Procesamiento de terminaciones de frase y de caso, con o sin puntuación final.
- Vocabulario ampliado que cubre dígitos, caracteres latinos y puntuación árabe y ASCII.
- Ejecución en CPU, móvil y navegador, totalmente offline, sin subida de datos.
- Inferencia por lotes con longitud dinámica (hasta 1024 caracteres por llamada).
- Pesos PyTorch disponibles para ajuste fino.
- Bibliotecas cliente en Python, JavaScript/TypeScript y Go.
- No soporta tool calling, agentes, visión, audio ni modo de razonamiento; es un modelo de etiquetado de secuencias especializado.

## Casos de uso

- Síntesis de voz en árabe: la diacritización previa permite a un motor TTS pronunciar correctamente palabras ambiguas sin vocales; el modelo cabe en el propio dispositivo y funciona offline.
- Enseñanza del árabe a estudiantes: generar textos vocalizados a partir de material sin diacríticos para facilitar la lectura y el aprendizaje de las terminaciones de caso.
- Normalización de texto para pipelines de PLN: vocalizar corpus antes de tareas de morfología, análisis sintáctico o búsqueda, reduciendo la ambigüedad léxica.
- Procesamiento en el navegador: la demo y la biblioteca JS permiten vocalizar texto en el cliente sin enviar datos a un servidor, útil para aplicaciones de privacidad sensible.
- Aplicaciones móviles de lectura: integración mediante ONNX Runtime en Android o iOS para vocalizar contenido árabe en tiempo real con un modelo de 22 MB.
- Preprocesamiento para traducción automática o subtitulado: añadir diacríticos a transcripciones o subtítulos árabes para mejorar la pronunciación en doblaje.
- Ajuste fino sobre dominios específicos: los pesos PyTorch permiten adaptar el modelo a vocabulario técnico o dialectal con un coste de entrenamiento bajo.

## Benchmarks y rendimiento

Datos declarados por el autor del modelo (no verificados de forma independiente):

| Conjunto de prueba | DER | DER (sin caso) | WER | Error en palabra final |
|---|---|---|---|---|
| Fadel (clásico) | 2,32 % | 2,11 % | 7,74 % | 11,8 % |
| WikiNews (MSA) | 2,14 % | 1,48 % | 8,59 % | 11,6 % |
| SadeedDiac-25 MSA | 3,08 % | 2,24 % | 11,04 % | 9,9 % |

Comparación con la versión anterior v0.1 bajo el mismo protocolo: Fadel 3,06 % / WikiNews 11,08 % / MSA 10,68 % DER; error en palabra final 21 % / 66 % / 54 %. Bajo el protocolo original de v0.1 (caracteres desconocidos eliminados antes de la inferencia), v0.1 obtiene 2,65 % en Fadel frente a 2,37 % de v0.3, y mantiene una ligera ventaja dentro de las palabras (2,01 % frente a 2,13 %).

El autor reporta además un benchmark dirigido de 124 frases vocalizadas manualmente en 11 categorías de error, con un DER del 2,4 % para v0.3 frente al 13,0 % de v0.1. El artefacto ONNX puntúa de forma idéntica al modelo PyTorch de referencia en el conjunto Fadel completo (DER 2,3252 % en ambos).

## Requisitos de hardware

- VRAM estimada: no aplica en la práctica; el modelo es de 5,56 M de parámetros y 22,3 MB en fp32, por lo que cabe en memoria RAM de cualquier dispositivo.
- GPU recomendadas: no necesarias; el modelo está diseñado para CPU. Cualquier GPU moderna puede ejecutarlo, pero no aporta ventaja significativa.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer e incluso en teléfonos y navegadores.
- Opciones de despliegue: ONNX Runtime (Python, JS/TS, Go), bibliotecas oficiales `ichkil` (PyPI, npm) e `ichkil-go`; también es posible usar PyTorch con `ichkil.pt`.
- Latencia y throughput: no disponibles en la información proporcionada; el autor indica ejecución en CPU y navegador sin servidor, pero no publica cifras de latencia.

## Comparativa con modelos similares

No se dispone en la información proporcionada de datos sobre modelos comparables de diacritización árabe (parámetros, contexto, rendimiento o licencia). Por tanto, la comparativa se indica como no disponible.

## Limitaciones y advertencias

- Modelo especializado exclusivamente en árabe; no soporta otros idiomas.
- No es un modelo generativo: no realiza tool calling, agentes, visión ni audio.
- Los resultados de benchmarks son declarados por el autor y no están verificados de forma independiente (`verified: false`).
- Riesgo de error en terminaciones de caso y palabras finales (error en palabra final de aproximadamente el 10–12 % en los conjuntos evaluados).
- La cobertura de dialectos, vocabulario muy técnico o dominios especializados no está documentada.
- Longitud máxima de 1024 caracteres por llamada; textos más largos deben dividirse en finales de frase.
- Aunque la licencia es MIT y permite uso comercial, conviene validar el rendimiento en el dominio concreto antes de desplegar en producción.
- No se documentan sesgos específicos ni composición detallada del dataset de entrenamiento.

## Enlaces

- Hugging Face: https://huggingface.co/GhaythMahadin/ichkil
- Demo en el navegador: https://huggingface.co/spaces/ichkil/ichkil-demo
- Biblioteca Python (PyPI): https://pypi.org/project/ichkil/
- Repositorio Python: https://github.com/Ichkil/ichkil-python
- Biblioteca JS/TS (npm): https://www.npmjs.com/package/ichkil
- Repositorio JS/TS: https://github.com/Ichkil/ichkil-js
- Biblioteca Go: https://pkg.go.dev/github.com/Ichkil/ichkil-go
- Repositorio Go: https://github.com/Ichkil/ichkil-go
