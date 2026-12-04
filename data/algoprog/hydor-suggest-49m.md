# algoprog/hydor-suggest-49m

## Resumen

Grayling-49m (publicado originalmente como hydor-suggest-49m) es un modelo de lenguaje de 48,8 millones de parámetros especializado en predicción de la siguiente palabra para autocompletado en tiempo real. Lo desarrolla algoprog como componente central de Grayling, una aplicación de autocompletado multiplataforma (macOS, Windows, Linux) que funciona en cualquier aplicación del sistema. No es un modelo conversacional: su única función es continuar el texto que recibe, sugiriendo la palabra siguiente mientras el usuario escribe.

La relevancia del modelo radica en su diseño para ejecutarse en CPU convencional con una latencia de aproximadamente 20 ms por pulsación en 4 núcleos y un consumo de memoria inferior a 0,5 GB. Emplea una arquitectura híbrida de convoluciones cortas y atención, con el tokenizador de Qwen3.5, lo que le permite combinarse con Qwen3.5-0.8B-Base mediante una compuerta aprendida que decide en cada paso cuánto confiar en cada modelo.

El modelo cubre aproximadamente 200 idiomas, se entrenó con 49 mil millones de tokens de texto web público y se afinó posteriormente con texto real escrito por personas (chats y correo electrónico). La versión 3, publicada el 3 de diciembre de 2026, incorpora entrenamiento con entradas más largas, aprovechando mejor el contexto previo al cursor. Su licencia es AGPL-3.0-only.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Red de convoluciones cortas y atención (híbrida), tokenizador de Qwen3.5 |
| Parámetros totales | 48.766.336 (48,8 M) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible |
| Idiomas soportados | Multilingüe, aproximadamente 200 idiomas |
| Licencia | AGPL-3.0-only (tokenizador Apache-2.0) |
| Formato de pesos | safetensors |
| Librería | grayling (motor propio, no transformers) |
| Tamaño del repositorio | 0,7 GB |

## Arquitectura y entrenamiento

El modelo combina una red de convoluciones cortas con mecanismos de atención, sumando 48,8 millones de parámetros. Utiliza el tokenizador de Qwen3.5, decisión que permite mezclarlo con Qwen3.5-0.8B-Base: una compuerta aprendida estima en cada paso cuánto peso dar a cada modelo, y un conmutador por idioma determina en qué lenguas Qwen3.5 funciona en solitario. Esta arquitectura está pensada para inferencia de baja latencia en CPU, no para generación de texto extensa.

El entrenamiento se desarrolló en tres fases. Primero, preentrenamiento sobre texto web público en unos 200 idiomas con 49 mil millones de tokens, dando peso adicional a los idiomas que los modelos grandes manejan peor. Después, ajuste sobre texto escrito por personas (chats y correo electrónico) en la versión 2. Finalmente, la versión 3 añadió entrenamiento con entradas más largas, incorporando el mensaje anterior de un chat y el texto alrededor del cursor. Los conjuntos de datos declarados incluyen FineWeb-2, FineWeb-Edu, OASST2, Aya, Wikipedia, MADLAD-400, WildChat-1M, arena-human-preference-140k, HH-RLHF, correos de Enron y un conjunto sintético de correos de sinabis-group.

## Capacidades

- Predicción de la siguiente palabra para autocompletado en tiempo real, con indicación de confianza (`conf`) y decisión de mostrar u omitir la sugerencia (`show`).
- Soporte multilingüe en aproximadamente 200 idiomas, con refuerzo en lenguas con menos recursos.
- Funcionamiento en CPU sin GPU, con latencia de unos 20 ms por pulsación en 4 núcleos.
- Aprendizaje incremental del estilo de escritura del usuario en local, sin enviar texto a servidores externos.
- Combinación con Qwen3.5-0.8B-Base mediante compuerta aprendida y conmutador por idioma.
- No es un modelo conversacional ni soporta tool calling, agentes ni razonamiento multi-paso.
- No dispone de modo de razonamiento, visión ni audio.

## Casos de uso

- Autocompletado de escritorio universal: integrado en Grayling, sugiere la siguiente palabra en cualquier aplicación del sistema (correo, navegador, editores) con latencia imperceptible en CPU.
- Redacción de correo electrónico: completa palabras en correos profesionales en varios idiomas, aprovechando el ajuste sobre correos de Enron y conjuntos sintéticos de email.
- Mensajería instantánea multilingüe: sugiere palabras en chats en decenas de idiomas, útil para usuarios que alternan entre lenguas.
- Asistencia en dispositivos sin GPU: al ejecutarse en CPU con menos de 0,5 GB de memoria, es viable en portátiles modestos y equipos de oficina.
- Mejora de teclados virtuales: puede integrarse como motor de sugerencias en teclados de escritorio o aplicaciones web mediante la API HTTP local de Grayling.
- Privacidad en la escritura: el aprendizaje del estilo del usuario ocurre en el equipo local, adecuado para entornos con requisitos de confidencialidad.
- Aceleración de modelos mayores: combinado con Qwen3.5-0.8B-Base eleva el ahorro de pulsaciones del 9 % al 11,2 % en inglés, según los datos del autor.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados) sobre FLORES-200 devtest, 193 idiomas con espacios, 20 frases por idioma. La métrica es el porcentaje de pulsaciones ahorradas con la primera sugerencia al 40 % de acierto:

| Configuración | Pulsaciones ahorradas (%) |
|---|---|
| Qwen3.5-0.8B-Base en solitario | 9,0 |
| Qwen3.5-0.8B-Base combinado con este modelo | 11,2 |
| Este modelo en solitario | 7,3 |

La model card aporta además una comparativa por idioma (sin intervalos en la información disponible):

| Sistema | Inglés | 8 otros idiomas |
|---|---|---|
| Grayling (este modelo con Qwen3.5-0.8B) | 45 % | 35 % |
| Este modelo en solitario | 31 % | 20 % |
| Teclado de iPhone | 35 % | 31 % |
| Gboard (Android) | 28 % | 27 % |

## Requisitos de hardware

- VRAM: no requiere GPU; funciona en CPU.
- Memoria: menos de 0,5 GB incluyendo sus archivos.
- Latencia: aproximadamente 20 ms por pulsación en 4 núcleos de CPU.
- GPU recomendadas: no aplica; el modelo está diseñado para procesador convencional.
- Cabe en cualquier equipo de consumo, incluidos portátiles de gama baja.
- Despliegue: motor propio de Grayling (paquetes pip, npm y Rust), API HTTP local; no se ejecuta con vLLM, llama.cpp, Ollama ni TGI según la información disponible.
- Throughput: no disponible más allá de la latencia por pulsación indicada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Función | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Grayling-49m | 48,8 M | No disponible | Predicción de siguiente palabra | AGPL-3.0-only | Hugging Face, pip, npm, Rust |
| Qwen3.5-0.8B-Base | 0,8 B | No disponible | Generación de texto general | No disponible en la información | Hugging Face |
| Teclados comerciales (iPhone, Gboard) | No disponible | No disponible | Autocompletado integrado | Propietaria | Sistemas operativos móviles |

La comparación directa con Qwen3.5-0.8B-Base procede de los propios datos del autor: el modelo pequeño ahorra menos pulsaciones en solitario (7,3 % frente a 9 %), pero combinado con Qwen3.5 alcanza el 11,2 %. Frente a teclados comerciales, la model card reporta ventajas en inglés (31 % frente a 35 % del iPhone y 28 % de Gboard en solitario, y 45 % en combinación).

## Limitaciones y advertencias

- Es un modelo pequeño y comete errores evidentes; en solitario ahorra menos mecanografía que Qwen3.5-0.8B.
- Se evaluó principalmente con frases traducidas y con chats y correos públicos; un tercio de los idiomas, con poco texto público, presenta rendimiento débil.
- Entrenado con texto web y mensajes reales sin filtrado: puede sugerir palabras ofensivas o privadas.
- No es un modelo conversacional; no admite instrucciones, tool calling ni razonamiento multi-paso.
- Licencia AGPL-3.0-only: impone obligaciones de copyleft para uso modificado en red; revisar compatibilidad antes de uso comercial.
- Los resultados de benchmarks son declarados por el autor y no están verificados de forma independiente.
- No se dispone de información sobre cuantizaciones ni longitud de contexto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/algoprog/hydor-suggest-49m
- Repositorio Grayling: https://github.com/algoprog/grayling
- Instalación de Grayling: https://github.com/algoprog/grayling#get-it
- README de Python: https://github.com/algoprog/grayling/blob/main/bindings/python/README.md
- Paquete npm: https://github.com/algoprog/grayling/blob/main/packages/grayling/README.md
- Paquete Rust: https://github.com/algoprog/grayling/blob/main/crates/grayling/README.md
- API HTTP local: https://github.com/algoprog/grayling/blob/main/docs/http-api.md
- Resultados completos: https://github.com/algoprog/grayling/blob/main/docs/results.md
- Documentación del modelo y datos: https://github.com/algoprog/grayling/blob/main/docs/model.md
- Qwen3.5-0.8B-Base: https://huggingface.co/Qwen/Qwen3.5-0.8B-Base
- Revisión versión 2: https://huggingface.co/algoprog/grayling-49m/tree/db7f4139
- Revisión versión 1: https://huggingface.co/algoprog/grayling-49m/tree/f4408ab53c77a960df1c68d629acab56d7a0de56
