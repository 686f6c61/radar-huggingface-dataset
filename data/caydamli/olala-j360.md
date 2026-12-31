# caydamli/OLALA-j360

## Resumen

j360 es una edición independiente de 3,60 GB del modelo OVHaiLLM/Olala-v1.0-mini-7A1B, un modelo de lenguaje conversacional de tipo mixture-of-experts (la nomenclatura 7A1B indica 7.000 millones de parámetros totales y 1.000 millones activos, si bien el autor de la ficha no publica el desglose exacto). El modelo original fue entrenado por OVH LLM SAS; el proyecto j360, mantenido por caydamli, distribuye pesos modificados junto con un runtime propio para Windows con aceleración CUDA, orientado a chat offline sin conexión de red.

La relevancia práctica de esta edición está en su empaquetado: en lugar de depender de cargadores estándar de Transformers o GGUF, j360 usa un formato propietario `.ola` de 3.603.403.264 bytes acoplado a una aplicación de escritorio Windows x64 con Python 3.11 y kernels de GPU para NVIDIA. El contexto efectivo se limita a 4.096 tokens compartidos entre prompt de sistema, historial y respuesta, y el autor reporta 18,6 tokens visibles por segundo en una RTX 4050 Laptop de 6 GB de VRAM, así como un 93,4 % del rendimiento del modelo original en el benchmark propio del proyecto.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer de tipo mixture-of-experts (derivado de OVHaiLLM/Olala-v1.0-mini-7A1B; no se detalla en la ficha) |
| Parámetros totales | 7A1B por nomenclatura del modelo base (7.000 millones totales, 1.000 millones activos; cifra inferida del nombre, no confirmada en la model card) |
| Parámetros activos | 1.000 millones por nomenclatura del modelo base (no confirmado en la model card) |
| Longitud de contexto | 4.096 tokens compartidos entre prompt de sistema, historial y respuesta |
| Tipos de cuantización | No disponible; el formato `.ola` integraría ya los pesos cuantizados o empaquetados para el runtime j360 |
| Idiomas soportados | No disponible |
| Licencia | j360 Community License v1.0 para las contribuciones propias; material original de Olala y tokenizador derivado de Qwen bajo Apache 2.0 |
| Formato de pesos | `.ola` propietario (3.603.403.264 bytes); incompatible con Transformers y GGUF |

## Arquitectura y entrenamiento

La ficha del autor no incluye detalles propios sobre la arquitectura interna, los datos de entrenamiento, el número de tokens vistos ni si hubo fases de RLHF o DPO. Lo único documentado es que j360 parte de los pesos de OVHaiLLM/Olala-v1.0-mini-7A1B, un modelo de OVH LLM SAS, y que la edición j360 incorpora pesos modificados y un runtime Windows específico. La nomenclatura `-mini-7A1B` del modelo base sugiere una arquitectura mixture-of-experts con aproximadamente 7.000 millones de parámetros totales y 1.000 millones activos por token, pero esa interpretación no está confirmada en la model card de j360.

Los elementos técnicos propios de esta edición son el formato de pesos `.ola`, el runtime de escritorio para Windows x64 con Python 3.11 y kernels CUDA, una interfaz conversacional servida en localhost (loopback) sin servicios de red ni cuentas de usuario, y un modo de razonamiento interno del que el autor reporta 86,4 tokens decodificados por segundo en una ejecución sostenida, frente a 18,6 tokens visibles por segundo. No se publican detalles de la modificación de pesos ni de la cuantización aplicada.

## Capacidades

- Generación de texto conversacional de un solo turno y multiturno, con el límite de 4.096 tokens compartidos.
- Redacción y borradores breves en inglés (el autor usa el inglés en toda la documentación y en el benchmark).
- Razonamiento interno en un modo de pensamiento que el autor mide como tokens de razonamiento adicionales, separados de los tokens visibles.
- Ejecución completamente local y offline: la inferencia se resuelve en el equipo del usuario sin cuentas ni llamadas a servicios externos.
- Interfaz de chat mediante servidor local accesible desde el navegador en la dirección de loopback del equipo.
- Restricciones explícitas del autor: no ejecuta código ni herramientas generadas; no realiza tool calling ni function calling (no documentados); no hay soporte de visión, audio ni agentes multi-paso; el servidor atiende una conversación cada vez.

## Casos de uso

- Chat offline en portátiles con GPU NVIDIA: el runtime propio de Windows y los 3,6 GB de pesos permiten usar el modelo sin conexión en equipos con 6 GB de VRAM, como la RTX 4050 Laptop que el autor cita en sus mediciones.
- Borradores y redacción breve: la ventana de 4.096 tokens es suficiente para notas, correos y resúmenes cortos, que el autor señala como uso previsto.
- Experimentación local con modelos MoE de escala mini: el paquete incluye kernels CUDA y utilidades de configuración, lo que facilita probar un MoE pequeño en Windows sin montar cadenas de despliegue más pesadas.
- Reproducción de la evaluación del proyecto: el benchmark de 96 preguntas de opción múltiple y 32 tareas de respuesta generada permite comprobar el comportamiento del modelo en hardware propio y compararlo con las cifras del autor.
- Pruebas de privacidad en flujos sensibles: el servidor no guarda registros de conversación ni recopila estadísticas y todo el tráfico queda en loopback, lo que encaja en prototipos donde no se quiere enviar texto a la nube.
- Investigación sobre el formato `.ola` y runtimes personalizados: el proyecto es un ejemplo de distribución de pesos con cargador propio, útil para estudiar cómo se empaqueta un modelo junto a su kernel de inferencia.

## Benchmarks y rendimiento

El único benchmark propio publicado en la información disponible es el del proyecto j360: 96 preguntas de opción múltiple y 32 tareas de respuesta generada, con peso igual por sección.

| Modelo | Puntuación global | Ratio frente al original |
|---|---|---|
| OVHaiLLM/Olala-v1.0-mini-7A1B (original) | 39,58 % | referencia |
| caydamli/OLALA-j360 | 36,98 % | 93,4 % (intervalo de bootstrap pareado del 95 %: 76,8 % – 111,9 %) |

Rendimiento de inferencia medido por el autor en una RTX 4050 Laptop con 6 GB de VRAM y 32 GB de memoria del sistema: 18,6 tokens visibles por segundo sobre cinco peticiones en caliente, y 86,4 tokens decodificados por segundo en una ejecución sostenida incluyendo razonamiento interno. No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estándar en la información disponible.

## Requisitos de hardware

- VRAM estimada: no se publica cifra mínima; el autor valida el funcionamiento en una GPU con 6 GB de VRAM (RTX 4050 Laptop), con 32 GB de memoria del sistema.
- GPU recomendadas: NVIDIA con driver compatible; el único modelo validado públicamente es la RTX 4050 Laptop. No hay datos para A100, H100 u otras GPU de centro de datos.
- Cabe en GPU de consumo: sí, al menos en la RTX 4050 Laptop con 6 GB; no hay información de tarjetas inferiores.
- Opciones de despliegue: exclusivamente el runtime j360 para Windows x64 (Python 3.11 x64 + GPU NVIDIA + driver compatible). No es compatible con vLLM, llama.cpp, Ollama, TGI ni con cargadores estándar de Transformers, porque el formato `.ola` requiere el runtime del proyecto.
- Latencia y throughput estimados: 18,6 tokens visibles/s y 86,4 tokens decodificados/s (razonamiento incluido) en la RTX 4050 Laptop de 6 GB; el resto de hardware puede rendir de forma distinta.
- Requisitos operativos: equipo Windows de 64 bits, alimentación por corriente alterna en portátiles, conexión a internet solo durante el `Setup.cmd` inicial; el servidor debe detenerse con el icono de alimentación, ya que cerrar la pestaña puede dejarlo en ejecución.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad / formato |
|---|---|---|---|---|
| caydamli/OLALA-j360 | 7A1B por nomenclatura del base (no confirmado) | 4.096 | j360 Community License v1.0 + Apache 2.0 para el material original | Windows x64, formato `.ola` con runtime propio |
| OVHaiLLM/Olala-v1.0-mini-7A1B | 7A1B por nomenclatura | No disponible | No especificada en la conversación con la ficha | Modelo base original de OVH LLM SAS; el runtime j360 no puede cargarlo |
| Otros modelos de 7A1B en la misma categoría | No disponibles en la información proporcionada | No disponible | No disponible | No disponible |

La comparación se limita al modelo base del que deriva y a la constatación de que no hay otras alternativas evaluadas con el mismo benchmark en la información disponible.

## Limitaciones y advertencias

- Las respuestas pueden ser inexactas, quedar incompletas o presentar formato incorrecto; el autor recomienda revisar cualquier código antes de usarlo.
- El modelo no ejecuta código ni herramientas generadas, y no dispone de tool calling, visión, audio ni capacidades de agente documentadas.
- La ventana de 4.096 tokens se reparte entre prompt de sistema, historial y respuesta, por lo que los turnos antiguos pueden descartarse en conversaciones largas.
- El servidor atiende una única conversación a la vez; no hay datos de concurrencia ni de uso multiusuario.
- La evaluación propia del autor se basa en 96 preguntas de opción múltiple y 32 tareas generativas, una muestra pequeña y de un único dominio, y el intervalo de confianza del ratio frente al modelo base (76,8 % – 111,9 %) admite empate estadístico.
- La licencia j360 Community License v1.0 excluye en su sección 3 a Anthropic, PBC y a las partes allí definidas; las condiciones completas de uso comercial no están resumidas en la información disponible.
- El material original de Olala y el tokenizador derivado de Qwen conservan sus términos Apache 2.0, lo que hay que tener en cuenta al redistribuir.
- La compatibilidad está restringida a Windows x64 con Python 3.11 y GPU NVIDIA; el formato `.ola` impide usar los cargadores de la comunidad (Transformers, GGUF, vLLM, llama.cpp, Ollama).
- No hay información sobre sesgos, idiomas soportados ni comportamiento fuera del inglés.
- El proyecto no ofrece cifras de latencia ni consumo para GPU fuera de la RTX 4050 Laptop validada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/caydamli/OLALA-j360
- Repositorio del proyecto en GitHub: https://github.com/caydamli/OLALA-j360
- Modelo base: https://huggingface.co/OVHaiLLM/Olala-v1.0-mini-7A1B
- Notas de evaluación del proyecto: https://huggingface.co/caydamli/OLALA-j360/blob/main/BENCHMARKS.md
- Términos de la licencia j360: https://huggingface.co/caydamli/OLALA-j360/blob/main/LICENSE
- Licencia Apache 2.0 del material original: https://huggingface.co/caydamli/OLALA-j360/blob/main/LICENSE-Apache-2.0.txt
- Aviso de atribución: https://huggingface.co/caydamli/OLALA-j360/blob/main/NOTICE
- Guía de instalación y solución de problemas en Windows: https://huggingface.co/caydamli/OLALA-j360/blob/main/WINDOWS.md
- Origen del modelo y modificaciones: https://huggingface.co/caydamli/OLALA-j360/blob/main/MODIFICATIONS.md
- Sumas de verificación: https://huggingface.co/caydamli/OLALA-j360/blob/main/SHA256SUMS.txt
- Pesos en formato `.ola`: https://huggingface.co/caydamli/OLALA-j360/resolve/main/j360.ola
- Aplicación para Windows x64: https://huggingface.co/caydamli/OLALA-j360/resolve/main/j360-windows-x64.zip
