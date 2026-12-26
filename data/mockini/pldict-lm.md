# Mockini/pldict-lm

## Resumen

pldict-lm es un modelo de lenguaje polaco de 36 millones de parametros desarrollado por el usuario Mockini, disenado especificamente para la funcionalidad de sugerencia de palabras y autocorreccion del teclado virtual FUTO Keyboard (Android). No es un modelo de proposito general: su formato de prompt y sus embeddings de teclas estan adaptados a la integracion con FUTO Keyboard, y el propio autor advierte que no resulta util como generador de texto general.

Se trata de un modelo de arquitectura Llama de 8 capas, dimension oculta de 512 y 8 cabezas de atencion, con tokenizador SentencePiece de 15.008 tokens, entrenado desde cero durante una epoca sobre aproximadamente 109 millones de ejemplos de hasta 64 tokens, simulando pulsaciones imprecisas. El modelo se distribuye cuantizado en GGUF Q6_K.

Su relevancia radica en que es una pieza comunitaria (no afiliada a FUTO) para un componente de software libre de teclado en Android, con entrenamiento sobre datos polacos procedentes de 18 datasets de SpeakLeash. Dado que su uso esta restringido al formato de FUTO Keyboard, la utilidad fuera de ese contexto es muy limitada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Llama (transformer), 8 capas, hidden size 512, 8 cabezas |
| Parametros totales | 36.348.416 (aproximadamente 36M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (ejemplos de entrenamiento de hasta 64 tokens) |
| Tipos de cuantizacion | Q6_K (GGUF) |
| Idiomas soportados | Polaco (pl) |
| Licencia | CC-BY-SA-4.0 |
| Formato de pesos | GGUF (`pl-v1-q6_k.gguf`) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura Llama estandar con 8 capas, dimension oculta de 512 y 8 cabezas de atencion, que suma aproximadamente 36 millones de parametros. Utiliza un tokenizador SentencePiece de 15.008 tokens incluido en el propio archivo de pesos.

El entrenamiento se realizo desde cero durante una epoca sobre aproximadamente 109 millones de ejemplos, cada uno de longitud maxima de 64 tokens, generados con pulsaciones inexactas simuladas para aproximarse al comportamiento real de escritura en un teclado movil. El 90% de los documentos proviene de 18 datasets polacos recopilados por SpeakLeash, incluyendo Wikipedia (CC BY-SA 3.0), OpenSubtitles (dominio publico, CC BY-SA 3.0, Free Art License 1.3), Wolne Lektury (CC BY-SA 4.0 o Free Art License), y foros, GoWork, sitios de compras y articulos web (bajo derechos de autor o licencia condicional de SpeakLeash). No se menciona el uso de RLHF, DPO ni tecnicas de alineacion.

## Capacidades

- Generacion de texto orientada exclusivamente a sugerencia de palabras y autocorreccion para FUTO Keyboard.
- Espera el formato de prompt especifico de FUTO y embeddings de teclas mixtos.
- Entrenamiento con simulacion de pulsaciones imprecisas, pensado para corregir errores de tecleo.
- No soporta swipe typing.
- No es util como generador de texto general.
- Soporte de tool calling, agentes, vision, audio, thinking mode y multilingue: no disponible (el modelo solo esta entrenado en polaco y para una tarea concreta).

## Casos de uso

- Autocorreccion en teclado Android: integrado en FUTO Keyboard, el modelo recibe la secuencia de pulsaciones (con embeddings de teclas) y sugiere la palabra corregida o la siguiente palabra mientras el usuario escribe.
- Sugerencia de siguiente palabra: dado el contexto parcial de escritura (hasta 64 tokens), propone continuaciones para acelerar la escritura en movil.
- Manejo de pulsaciones imprecisas: al haberse entrenado con taps inexactos simulados, corrige errores tipicos de pulsacion en pantallas tactiles.
- Tecleo informal en polaco: al entrenarse sobre foros y datos web, se ajusta a registros coloquiales habituales en mensajeria movil.
- Integracion en ROMs o distribuciones personalizadas: proyectos que empaqueten FUTO Keyboard pueden usar el GGUF quantizado para reducir el tamano del teclado.
- Prototipado de mejoras al diccionario: el repositorio del diccionario (Mockini/pldict) y el codigo de aosp-polish-dictionary permiten experimentar con el modelo como base para nuevas versiones del diccionario polaco.
- Uso en dispositivos de bajos recursos: con 36M parametros en Q6_K, cabe en dispositivos Android con memoria limitada, aunque la latencia real no esta documentada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM: no hay cifras publicadas; con 36 millones de parametros en Q6_K el peso del fichero es del orden de decenas de MB (el tamano del repo figura como 0.0 GB en los metadatos del Hub, probablemente por redondeo), por lo que deberia ejecutarse en memoria en un movil o en CPU.
- GPU recomendadas: no disponible; no es un modelo pensado para GPU servidor.
- GPU consumer: deberia caber con holgura en cualquier GPU consumer, aunque no hay requisitos publicados.
- Despliegue: el uso previsto es la importacion del `.gguf` en FUTO Keyboard; no se documentan vLLM, TGI, Ollama ni llama.cpp, aunque el formato GGUF es compatible tecnicamente con llama.cpp.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No disponible. No se han encontrado en la informacion proporcionada modelos comparables de la misma categoria (modelos especificos de sugerencia/autocorreccion para teclados Android integrados con FUTO).

## Limitaciones y advertencias

- Mucho del texto de entrenamiento proviene de foros de internet, por lo que las sugerencias pueden ser informales, vulgares o sesgadas.
- El modelo puede reproducir fragmentos de su texto de entrenamiento.
- El modelo no es un generador de texto general: requiere el formato de prompt de FUTO y embeddings de teclas mixtos, y no soporta swipe typing.
- Solo esta entrenado en polaco; no hay capacidades multilingues.
- La licencia CC-BY-SA-4.0 impone atribucion y comparticion bajo la misma licencia; ademas, los textos fuente mantienen sus propios terminos (algunos bajo derechos de autor o licencia condicional de SpeakLeash), lo que conviene revisar antes de uso comercial.
- Es un modelo comunitario no afiliado a FUTO.
- Las limitaciones de contexto estan ligadas a ejemplos de hasta 64 tokens durante el entrenamiento; el contexto maximo real no esta documentado.
- Datos muy escasos de validacion: 0 descargas y 0 likes en el momento de la consulta, sin benchmarks publicados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Mockini/pldict-lm
- Repositorio de codigo (aosp-polish-dictionary): https://github.com/mockoocy/aosp-polish-dictionary
- Dataset del diccionario: https://huggingface.co/datasets/Mockini/pldict
- FUTO Keyboard: https://github.com/futo-org/android-keyboard
- SpeakLeash: https://speakleash.org
