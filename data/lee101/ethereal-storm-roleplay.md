# lee101/ethereal-storm-roleplay

## Resumen

Ethereal Storm Roleplay es un micro-modelo de 4,1 millones de parámetros desarrollado por lee101, orientado específicamente a la toma de decisiones en conversaciones de rol dentro de videojuegos RPG. En lugar de generar texto libre, la red puntúa un conjunto discreto de respuestas posibles (concesiones, negativas, ofensas) y el motor del juego se encarga de validar la legalidad y escoger la línea final en la voz del personaje. El modelo resuelve un problema muy concreto: dotar de comportamiento reactivo y consistente a personajes de juego offline sin depender de servidores, Python ni GPU.

Técnicamente es un modelo feed-forward de ventana fija con embeddings de 128 dimensiones y matrices densas cuantizadas a int8, con un total de 4.099.328 parámetros exportados en un fichero de 4,1 MB. Se distribuye como librería nativa en C (y binding en Go), diseñada para ejecutarse en cualquier máquina con un compilador C11 y Go 1.24+, o incluso de forma portable solo con Go (CGO_ENABLED=0).

Su relevancia radica en el enfoque: es un ejemplo de modelo pequeño, determinista y auditable integrado directamente en el bucle de control de un juego, con contrato de entradas/salidas explícito y sin dependencias de servicios externos ni transcripciones de jugadores en el entrenamiento.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Red feed-forward densa de ventana fija con embeddings y capas ocultas ReLU |
| Parámetros totales | 4.099.328 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | ventana fija de 12 campos de entrada (no es contexto de tokens libre) |
| Tipos de cuantización | int8 por fila con escalas float32; activaciones cuantizadas por capa |
| Idiomas soportados | en |
| Licencia | MIT |
| Formato de pesos | storm.bin (binario propietario ESR2: magic de 4 bytes, uint32 con ancho H, embeddings [1280,128], matrices densas [H,1536], [H,H], [1280,H]) |

## Arquitectura y entrenamiento

El modelo es un feed-forward de ventana fija con H=1024 en capas ocultas. El embedding tiene forma [1280,128]; las matrices densas son [H,1536], [H,H] y [1280,H]. Cada matriz almacena escalas float32 por fila, pesos int8 firmados en fila mayor y sesgos float32 en las capas densas. Las activaciones se cuantizan por capa y las capas ocultas usan ReLU. El export ocupa 4.127.752 bytes. La versión del formato es ESR2 y los pesos ESR1 requieren un runtime anterior.

La codificación de la entrada es posicional: cada campo en el índice i se convierte en el token 16 + 12*i + valor, con 12 campos por paso. El modelo produce logits sobre los posibles outputs (diálogo o decisión de comercio) y una máscara en `Decide` deshabilita el dominio opuesto y los callbacks no disponibles. El entrenamiento usó Python 3.12 y PyTorch 2.16.0; la model card no detalla el número de tokens, la composición del dataset ni el uso de RLHF/DPO. El autor indica que el profesor trata el capítulo y el recuento de cristales como distractores y que ni el entrenamiento ni la inferencia usan pesos de Gemma, servicios externos ni transcripciones de jugadores.

## Capacidades

- Toma de decisiones discreta en conversaciones de rol: `Decide` puntúa 11 posibles respuestas (6 de diálogo: rumor, broma, confianza, negativa, callback de Wick, callback de Ears; y 5 de tienda: firme, pequeña, justa, generosa, ofendida).
- Reacción de testigos con `React`, que devuelve un beat numerado del 1 al 6 (Confess, Evade, Wit, Accuse, Terms, Omen).
- Codificación explícita de estado: intención, vínculo, temperamento, turno, último movimiento, capítulo, resultados de investigación, cristales, tipo de comercio, testimonio previo y variación por dado.
- Memoria entre turnos gestionada por el llamador (el binding no persiste estado).
- Soporte de tool calling / function calling: no aplica; la interfaz es una API funcional nativa (`esr_logits`), no un protocolo de herramientas.
- Soporte de agentes: no disponible.
- Capacidades multilingües: solo inglés.
- Capacidad especial: ejecución offline sin servidor, Python ni GPU; kernels CPU con ARM NEON, SSE2 o escalar; `esr_devices()` sondea dispositivos CUDA y ROCm mediante llamadas a drivers, pero los kernels GPU de inferencia no están incluidos en esta release.
- Reentrante: las funciones son reentrantes; el llamador posee todos los buffers.

## Casos de uso

- Conversaciones de comerciante en RPG offline: el motor codifica el estado de la partida (vínculo, temperamento, turno) y llama a `Decide` para escoger firmar, conceder o una respuesta ofensiva; al no requerir GPU ni red, funciona en el cliente del jugador.
- Sistemas de diálogo con reglas económicas estrictas: el juego valida los límites de moneda, propiedad de objetos y precios antes de confirmar; un output inválido nunca transfiere moneda ni otorga una misión, lo que reduce la superficie de robo de estado.
- Misterios con testigos reactivos: en "The Ninth Place", seis testigos conocen fragmentos de una historia y `React` decide cómo reaccionan según confianza, promesas y presión sobrenatural, permitiendo interrogar en distinto orden sin re-rolar el resultado al reanudar.
- Prototipado rápido de NPJ en Go: el binding embebe los pesos y expone `rp.Decide` y `rp.React` con tipos Go, útil para iterar diseñadores de juego que quieran comportamiento reactivo sin entrenar un LLM grande.
- Integración en pipelines nativos con C11: `storm.h`/`storm.c` se compilan con `-O3 -lm` (y `-ldl` en Linux) y se cargan pesas en memoria una vez, ideal para motores de juego escritos en C o C++.
- Portabilidad a entornos sin Python: la compilación con `CGO_ENABLED=0` y solo Go permite distribuir binarios en sistemas donde no hay intérprete de Python ni runtime de ML.
- Evaluación de modelos pequeños en investigación: el contrato posicional y las máscaras explícitas lo convierten en un banco de pruebas controlable para estudiar decisiones condicionadas por estado sin interferencia de texto libre.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye tablas de MMLU, HumanEval, GSM8K ni métricas similares; el repositorio incluye un bench de Go (`go test -v -bench .`) pero no se reportan cifras.

## Requisitos de hardware

- VRAM estimada: 0 GB en inferencia CPU. El fichero de pesos ocupa 4.127.752 bytes y se carga íntegro en memoria; la memoria adicional cae en el orden de decenas de kilobytes por llamada.
- GPU recomendadas: no se requiere GPU. `esr_devices()` sondea CUDA y ROCm en Linux y Windows, pero los kernels GPU de inferencia no están en esta release.
- Cabe en cualquier consola de desarrollo y en sistemas embebidos con C11; el autor advierte que los kernels SSE2 de x86 no se probaron en hardware real en la máquina de entrenamiento (Apple).
- Despliegue: compilación nativa con `make` (genera `libstorm.so` en macOS y Linux), binding en Go con Go 1.24+, demo en Python con `ctypes` y biblioteca estándar, o compilación portable con `CGO_ENABLED=0`.
- Latencia y throughput: no disponibles de forma numérica; el modelo es lo bastante pequeño para que la mayor parte del coste sea la lectura de ficheros, por lo que el autor aconseja llamar a `esr_devices()` fuera del frame path.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Ethereal Storm Roleplay (lee101) | 4,1M | 12 campos posicionales fijos | MIT | Hugging Face + GitHub |
| no disponible | no disponible | no disponible | no disponible | no disponible |

No se han encontrado en la información proporcionada modelos directamente comparables de igual tamaño y misma tarea (decisión discreta de diálogo RPG embebida en C/Go). La comparativa con alternativas genéricas de menor o mayor tamaño requeriría datos que no constan en el material revisado.

## Limitaciones y advertencias

- Alcance muy restringido: solo emite decisiones y reacciones discretas; no genera diálogo libre ni narrativa. El propio autor señala que la escena narrativa, el arte y el cliente del juego no forman parte de esta distribución.
- Idioma único: el modelo está entrenado y validado solo en inglés; cualquier uso en castellano no está soportado.
- Sesgos: no se documentan sesgos específicos, pero el comportamiento hereda las elecciones de diseño del dataset del juego y de las reglas del autor; conviene auditarlo en escenarios de negociación y acusación.
- Alucinación: el output es una puntuación sobre un conjunto finito de opciones, de modo que el riesgo clásico de alucinación no aplica; el riesgo real es seleccionar una opción legal pero inesperada, por lo que el autor exige que el juego valide capítulos, propiedad, precios, límites de hechizos y puertas de misión.
- Licencia MIT: permite uso comercial, modificación y redistribución con aviso de copyright, sin restricciones adicionales conocidas.
- Requisitos de integración: el llamador debe mantener la memoria entre turnos, verificar SHA256SUMS antes de cargar `storm.bin` y ejecutar en host little-endian; la versión ESR1 requiere un runtime distinto al ESR2.
- Advertencias de hardware: el sondeo de dispositivos y los kernels SSE2 de x86 no se probaron en hardware real en la máquina de entrenamiento; el despliegue GPU no está cubierto en esta release.
- Documentación incompleta: faltan detalles de entrenamiento (tokens, composición del dataset, RLHF/DPO) y no hay benchmarks públicos que respalden su rendimiento frente a alternativas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/lee101/ethereal-storm-roleplay
- Código fuente y releases: https://github.com/lee101/ethereal-storm-roleplay
