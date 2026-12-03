# algoprog/grayling-49m

## Resumen

grayling-49m es un modelo de lenguaje de 48,8 millones de parámetros desarrollado por algoprog, diseñado específicamente para predecir la siguiente palabra mientras el usuario escribe. No es un modelo conversacional: su única función es continuar texto, proporcionando sugerencias de autocompletado en aproximadamente 200 idiomas. Es el motor del proyecto Grayling, una aplicación de autocompletado para macOS, Windows y Linux.

El modelo emplea una arquitectura híbrida de convoluciones cortas y atención, con el tokenizador de Qwen3.5, lo que permite combinarlo con Qwen3.5-0.8B-Base mediante una compuerta aprendida que decide cuánto confiar en cada modelo en cada paso. Con 49 mil millones de tokens de preentrenamiento en texto web multilingüe y un ajuste posterior sobre texto escrito por personas (chats y correo electrónico), está optimizado para ejecutarse en CPU a unos 20 ms por pulsación de tecla.

Su relevancia radica en que demuestra que un modelo de 49 millones de parámetros puede superar a teclados comerciales como Gboard o el teclado de iPhone en ahorro de pulsaciones, y que combinado con un modelo mayor (Qwen3.5-0.8B) alcanza un 45% de ahorro en inglés y un 35% en otros ocho idiomas. Todo el procesamiento ocurre localmente, sin enviar texto a servidores externos.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Red de convoluciones cortas y atención (híbrida) |
| Parámetros totales | 48.766.336 |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible |
| Idiomas soportados | Multilingüe (aproximadamente 200 idiomas) |
| Licencia | AGPL-3.0-only |
| Formato de pesos | safetensors |
| Tokenizador | Qwen3.5 (Apache-2.0) |
| Tamaño del repo | 0,7 GB |
| Memoria en ejecución | Menos de 0,5 GB con sus archivos |
| Latencia | Aproximadamente 20 ms por pulsación en 4 núcleos |

## Arquitectura y entrenamiento

El modelo combina una red de convoluciones cortas con mecanismos de atención, sumando 48,8 millones de parámetros. Utiliza el tokenizador de Qwen3.5, lo que facilita su integración y mezcla con Qwen3.5-0.8B-Base. El preentrenamiento se realizó sobre texto web público en aproximadamente 200 idiomas, con un total de 49 mil millones de tokens, dando peso adicional a los idiomas que los modelos más grandes manejan peor.

Posteriormente se entrenó sobre texto escrito por personas (chats y correo electrónico) en la versión 2, y sobre entradas más largas en la versión 3, incluyendo el mensaje anterior de una conversación y el texto alrededor del cursor. La combinación con Qwen3.5-0.8B-Base se gestiona mediante una compuerta aprendida que pondera la confianza en cada modelo en cada paso, junto con un conmutador por idioma que determina dónde Qwen3.5 funciona solo. Los datasets empleados incluyen FineWeb-2, FineWeb-Edu, OASST2, Aya, Wikipedia, MADLAD-400, WildChat-1M, arena-human-preference-140k, HH-RLHF, correos de Enron y un conjunto sintético de correos.

## Capacidades

- Predicción de la siguiente palabra en aproximadamente 200 idiomas, con especial énfasis en completar palabras parciales (por ejemplo, "ques" → "tions.").
- Generación de sugerencias con una puntuación de confianza (`conf`) y un indicador de visibilidad (`show`) que determina si la sugerencia es suficientemente fiable.
- Aprendizaje incremental del estilo de escritura del usuario en local, sin enviar datos a servidores externos.
- Integración con Qwen3.5-0.8B-Base mediante una compuerta aprendida para mejorar la calidad de las sugerencias.
- Soporte de entradas más largas en la versión 3, aprovechando el texto previo al cursor y el mensaje anterior de una conversación.
- No es un modelo conversacional ni de instrucciones: solo continúa el texto proporcionado.
- No soporta tool calling, function calling ni razonamiento multi-paso.
- No dispone de modo thinking, visión ni audio.

## Casos de uso

- Autocompletado de correo electrónico: el modelo sugiere la siguiente palabra mientras se redacta un correo, reduciendo pulsaciones en un 31% en inglés y un 20% en otros idiomas cuando se usa solo, y hasta un 45% en inglés combinado con Qwen3.5-0.8B.
- Asistentes de escritura en aplicaciones de chat: integrado en clientes de mensajería, predice palabras en conversaciones multi-turno aprovechando el contexto del mensaje anterior (versión 3).
- Soporte multilingüe en editores de texto: con cobertura de aproximadamente 200 idiomas, es adecuado para usuarios que escriben en varios idiomas y necesitan sugerencias en cada uno de ellos.
- Procesamiento local en dispositivos sin GPU: al ejecutarse en CPU con menos de 0,5 GB de memoria y 20 ms por pulsación, es viable en portátiles y equipos de sobremesa convencionales.
- Integración en pipelines de accesibilidad: ayuda a usuarios con dificultades motoras reduciendo el número de pulsaciones necesarias para completar palabras y frases.
- Aprendizaje personalizado del estilo de escritura: el modelo puede adaptarse al vocabulario y estilo del usuario en local, mejorando las sugerencias con el uso continuado.
- Desarrollo de extensiones para navegador o IDE: gracias a su API HTTP local y a los paquetes para Python, npm y Rust, puede integrarse en herramientas de desarrollo para autocompletar comentarios o documentación.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados de forma independiente). La métrica es el porcentaje de pulsaciones ahorradas por la primera sugerencia, con las mismas frases tecleadas tecla a tecla en cada programa, sobre el conjunto FLORES-200 devtest (193 idiomas que usan espacios, 20 frases cada uno).

| Sistema | Inglés | Otros 8 idiomas |
|---|---:|---:|
| Grayling (este modelo + Qwen3.5-0.8B) | 45% | 35% |
| Este modelo solo | 31% | 20% |
| Teclado de iPhone | 35% | 31% |
| Gboard (Android) | 28% | 27% |

Resultados adicionales del model-index sobre FLORES-200 devtest (193 idiomas, 20 frases cada uno), midiendo pulsaciones ahorradas al 40% de acierto:

| Configuración | Pulsaciones ahorradas (%) |
|---|---:|
| Qwen3.5-0.8B-Base solo | 9,0 |
| Qwen3.5-0.8B-Base mezclado con este modelo | 11,2 |
| Este modelo solo | 7,3 |

## Requisitos de hardware

- VRAM estimada: no requiere GPU; funciona en CPU con menos de 0,5 GB de memoria RAM incluyendo sus archivos.
- GPU recomendadas: no aplica; el modelo está diseñado para ejecutarse en procesador convencional.
- Cabe en cualquier equipo de consumo: portátiles y equipos de sobremesa sin tarjeta gráfica.
- Opciones de despliegue: motor propio de Grayling (no es un modelo de `transformers`), con paquetes para Python (`pip install grayling`), npm, Rust y una API HTTP local.
- Latencia: aproximadamente 20 ms por pulsación de tecla en 4 núcleos.
- Throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| grayling-49m | 48,8 M | No disponible | Autocompletado de siguiente palabra, multilingüe | AGPL-3.0-only | Hugging Face, paquetes Python/npm/Rust |
| Qwen3.5-0.8B-Base | 0,8 B | No disponible | Modelo base de propósito general | No disponible en la información proporcionada | Hugging Face |
| Teclados comerciales (Gboard, iPhone) | No disponible | No aplica | Autocompletado integrado en sistema | Propietaria | Preinstalados en dispositivos |

La comparación con Qwen3.5-0.8B-Base es relevante porque grayling-49m está diseñado para combinarse con él: solo alcanza un 31% de ahorro en inglés frente al 45% de la combinación. Frente a teclados comerciales, grayling-49m solo supera al teclado de iPhone en inglés (31% frente a 35% del iPhone, aunque la combinación lo supera) y queda por debajo en los otros ocho idiomas cuando se usa solo.

## Limitaciones y advertencias

- Es un modelo pequeño y comete errores evidentes; por sí solo ahorra menos escritura que Qwen3.5-0.8B y funciona mejor en combinación con él o tras aprender el estilo del usuario.
- Fue evaluado principalmente con frases traducidas y con chats y correo públicos; los idiomas con poco texto público (un tercio de ellos) son débiles.
- Aprendió de texto web y de mensajes y correos de personas reales sin filtrado, por lo que puede sugerir palabras ofensivas o privadas.
- No es un modelo conversacional ni de instrucciones: no debe usarse para generar respuestas completas ni para tareas de razonamiento.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso.
- La licencia AGPL-3.0-only impone restricciones para uso comercial: cualquier distribución o servicio en red basado en el modelo debe liberar el código fuente bajo la misma licencia.
- El tokenizador es de Qwen3.5 y está bajo Apache-2.0, lo que debe tenerse en cuenta en la redistribución.
- No se han publicado resultados de benchmarks verificados de forma independiente; los datos proceden del autor del modelo.
- La longitud de contexto no está especificada en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/algoprog/grayling-49m
- Repositorio del proyecto Grayling: https://github.com/algoprog/grayling
- Instrucciones de instalación: https://github.com/algoprog/grayling#get-it
- README de Python: https://github.com/algoprog/grayling/blob/main/bindings/python/README.md
- Paquete npm: https://github.com/algoprog/grayling/blob/main/packages/grayling/README.md
- Paquete Rust: https://github.com/algoprog/grayling/blob/main/crates/grayling/README.md
- API HTTP local: https://github.com/algoprog/grayling/blob/main/docs/http-api.md
- Resultados detallados: https://github.com/algoprog/grayling/blob/main/docs/results.md
- Documentación del modelo y datos: https://github.com/algoprog/grayling/blob/main/docs/model.md
- Qwen3.5-0.8B-Base: https://huggingface.co/Qwen/Qwen3.5-0.8B-Base
- Revisión versión 2: https://huggingface.co/algoprog/grayling-49m/tree/db7f4139
- Revisión versión 1: https://huggingface.co/algoprog/grayling-49m/tree/f4408ab53c77a960df1c68d629acab56d7a0de56
