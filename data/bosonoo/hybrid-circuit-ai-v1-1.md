# Bosonoo/hybrid-circuit-ai-v1.1

## Resumen

`hybrid-circuit-ai-v1.1` es un modelo de investigación de 5.009.543 parámetros entrenado desde cero por el autor independiente Bosonoo. No es un transformer ni emplea pesos preentrenados: se trata de una red recurrente con estado, de nivel de carácter, que simula un circuito analógico con 8.242 voltajes internos, la mayoría en 6.144 enlaces con comportamiento de memristor. El modelo lee y genera un carácter por paso y mantiene su memoria en su propio estado interno, sin consultar nada fuera de la red.

El modelo opera en un "mundo inventado" muy acotado: mantiene conversaciones tipadas, recuerda hechos que se le indican, actualiza esa memoria cuando se le pide, responde "I don't know." cuando no dispone de la información y dibuja figuras sencillas como trazos de pluma codificados en caracteres. La versión v1.1 añade un bucle y una línea de reinicio en el banco de enlaces, y amplía el dominio de dibujo a cuatro tamaños, modificación de figuras palabra a palabra y rutas arbitrarias.

Su relevancia es estrictamente investigadora: sirve como banco de pruebas reproducible (tres semillas entrenadas y publicadas) para estudiar memoria recurrente, estado analógico simulado y aprendizaje de tareas estructuradas sin arquitectura transformer. El repositorio ocupa 0,1 GB y se ejecuta en CPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red recurrente con estado ("analog-circuit"), sin transformer; lectura y generación a nivel de carácter |
| Parametros totales | 5.009.543 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (estado recurrente persistente; el contexto lo determina el estado interno, no una ventana explícita) |
| Tipos de cuantizacion | No disponible (pesos PyTorch en precisión nativa; no se documentan cuantizaciones) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | MIT (el código del proyecto es AGPL-3.0) |
| Formato de pesos | PyTorch (`.pt`) |

## Arquitectura y entrenamiento

La arquitectura es una red recurrente con estado entrenada desde cero ("from-scratch"), inspirada en un circuito analógico simulado. El modelo procesa un carácter por paso y emite un carácter por paso. La memoria no reside en un contexto externo sino en 8.242 voltajes internos, la mayoría agrupados en 6.144 enlaces con comportamiento de memristor. No hay mecanismo de atención ni componentes preentrenados. La versión v1.1 introduce un bucle y una línea de reinicio dentro del banco de enlaces, lo que permite al modelo limpiar su memoria al final de una sesión (una línea vacía) de forma aprendida.

El entrenamiento se realizó sobre un mundo sintético y cerrado de frases tipadas (saludos, hechos personales, cubiletes, habitaciones, conteo, luz, dibujo). Se entrenaron tres copias con semillas distintas (1, 2 y 3) para permitir la verificación de resultados. No se documentan en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni el uso de RLHF o DPO. La innovación destacable es la memoria en estado analógico simulado con enlaces tipo memristor y la capacidad de generalización en dibujo: según la model card, v1.1 dibuja figuras no practicadas entre 94 y 100 veces de cada 100, frente a 0-53 de v1.

## Capacidades

- Generación de texto a nivel de carácter en inglés, con conversación tipada de ida y vuelta.
- Memoria persistente entre turnos: recuerda hechos que se le indican ("My dog's name is Rex") y los recupera al preguntar.
- Actualización de memoria bajo instrucción: cambia hechos ("No, my dog's name is Max"), intercambia posiciones de cubiletes, mueve personas entre habitaciones.
- Reconocimiento de desconocimiento: responde "I don't know." cuando no se le ha proporcionado la información.
- Dibujo de figuras como trazos de pluma codificados en caracteres (`r`/`u`/`l`/`d` para patas y `6`/`8`/`4`/`2` para pasos), incluyendo figuras no practicadas.
- Modificación de dibujos palabra a palabra ("Make it big") y generación de rutas arbitrarias ("Draw a small path going up, right, up, left").
- Conteo básico de objetos con operaciones de suma y resta expresadas en lenguaje natural.
- Reinicio de sesión aprendido: una línea vacía limpia el estado interno.
- No soporta tool calling, function calling, agentes, visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Investigación en memoria recurrente: el modelo permite estudiar cómo una red de 5 M de parámetros almacena y recupera hechos en estado interno sin atención, usando las tres semillas publicadas para medir varianza.
- Banco de pruebas de circuitos analógicos simulados: los 6.144 enlaces tipo memristor y los 8.242 voltajes internos sirven para validar modelos de dispositivo y estrategias de reinicio de estado.
- Evaluación de generalización compositiva en dibujo: el dominio de trazos codificados permite medir generalización a figuras no vistas (94-100/100 en v1.1) con un protocolo reproducible.
- Estudio de aprendizaje de "no sé": el comportamiento de abstención ante información no proporcionada es un caso controlado para investigar calibración y reconocimiento de desconocimiento.
- Docencia y demostraciones de arquitecturas no transformer: al ejecutarse en CPU (aproximadamente un segundo por respuesta) y requerir solo PyTorch y NumPy, es adecuado para aulas y talleres donde se compara con transformers.
- Reproducibilidad de entrenamiento: las tres semillas y los scripts de verificación de sha256 permiten replicar resultados y auditar el pipeline completo.
- Pruebas de conversación con estado persistente: el script de chat con guardado de cargas entre turnos sirve para experimentar con memoria de sesión y reinicio explícito.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo reporta métricas internas del dominio propio: v1.1 mantiene las ocho líneas de su barra en cada copia y dibuja figuras no practicadas entre 94 y 100 veces de cada 100, frente a 0-53 en v1.

## Requisitos de hardware

- VRAM estimada: no aplica; el modelo se ejecuta en CPU. Con 5.009.543 parámetros, los pesos ocupan del orden de decenas de MB en precisión nativa (el repositorio completo ocupa 0,1 GB).
- GPU recomendadas: no se requieren ni se documentan; la model card indica explícitamente que no hace falta tarjeta gráfica.
- Cabe en cualquier GPU consumer y en CPU; en procesador solo, una respuesta tarda aproximadamente un segundo.
- Opciones de despliegue: scripts propios del proyecto (`circuit_v1_chat.py`), con Python 3, PyTorch y NumPy. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: aproximadamente un segundo por respuesta en CPU según el autor; no se documenta throughput.

## Comparativa con modelos similares

No disponible. El modelo es una arquitectura de investigación de dominio cerrado y nivel de carácter sin equivalentes directos publicados en la información disponible; no se han encontrado alternativas comparables de la misma categoría (red recurrente con estado analógico simulado entrenada desde cero) para establecer una comparación rigurosa.

## Limitaciones y advertencias

- Dominio cerrado: solo comprende las frases del mundo sintético descrito en la model card; no es un chatbot general y fallará fuera de ese vocabulario.
- Nivel de carácter y sin dígitos: los números deben escribirse como palabras y las frases deben terminar en punto o signo de interrogación; las mayúsculas importan.
- Solo inglés.
- Riesgo de alucinación en el dominio: aunque se le enseña a decir "I don't know.", no hay datos publicados sobre su tasa de error fuera de las tareas practicadas.
- Sesgos: no se documentan sesgos sociales, pero el dataset sintético refleja las elecciones del autor en nombres, lugares y situaciones.
- Licencia: los pesos son MIT, pero el código del proyecto es AGPL-3.0; conviene revisar las implicaciones de la AGPL si se integra en productos.
- Estado persistente: sin `--rest`, el chat continúa desde las cargas guardadas, lo que puede arrastrar estado de sesiones anteriores si no se reinicia.
- No apto para producción: el propio autor lo describe como modelo de investigación en un mundo inventado; no hay benchmarks externos ni garantías de robustez.
- Reproducibilidad dependiente de versiones: probado con Python 3.13, PyTorch 2.15 y NumPy 2.5 en un commit concreto (`48fda5c`); otras versiones pueden alterar resultados.

## Enlaces

- Hugging Face: https://huggingface.co/Bosonoo/hybrid-circuit-ai-v1.1
- Repositorio de código (AGPL-3.0, rama `claude-v1-hand`, commit `48fda5c`): https://github.com/Bosonoo/hybrid-circuit-ai
