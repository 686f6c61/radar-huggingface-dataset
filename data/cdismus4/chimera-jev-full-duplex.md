# cdismus4/chimera-jev-full-duplex

## Resumen

Jev Base v1 es un "cuerpo de voz" full-duplex diseñado para ejecutarse íntegramente en el navegador de un teléfono móvil, con un tamaño total de aproximadamente 178 MB para el paquete congelado. Lo desarrolla el autor independiente cdismus4 y resuelve un problema concreto: dotar a una aplicación web de una capa de interacción vocal en tiempo real (escucha, retroalimentación conversacional y gestión de turnos) sin depender de un servidor ni de un modelo de lenguaje grande. El modelo no comprende semántica: es un "cuerpo sin cerebro" que se conecta a un "cerebro" externo (System-2) mediante un puerto definido.

La arquitectura combina cuatro piezas: un codificador Mimi autoexportado de Kyutai como oído, un reflejo GRU de 4 capas y 384 unidades ocultas (3,8 M de parámetros) entrenado mediante 600 conversaciones de self-play, un banco léxico de 64 entradas y un driver de articulación que traduce secuencias de moras a comandos motores para CHIMERA, un sintetizador de tracto vocal físico de 22 dimensiones implementado en Rust y compilado a WebAssembly. Todo el bucle (oído, reflejo, léxico, boca) se ejecuta cada 80 ms.

Es relevante porque aborda el turn-taking full-duplex en el navegador con un coste computacional mínimo y una licencia permisiva compuesta (Apache-2.0, MIT y CC BY 4.0), lo que facilita su integración en productos conversacionales en japonés. La información disponible está centrada en el idioma japonés y en el pipeline audio-to-audio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline híbrido: codificador Mimi (oído), GRU 4 capas × 384 ocultas (reflejo), driver mora-embedding + GRU bidireccional + MLP, sintetizador físico CHIMERA en Wasm (boca) |
| Parametros totales | 3.786.789 (reflejo Jev Core) + 1.197.876 (driver) + codificador Mimi (155.827.938 B en fp32) + CHIMERA (~1 MB Wasm); paquete congelado ≈178,0 MB |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (procesa audio en tramas de 80 ms; no se especifica ventana de contexto) |
| Tipos de cuantizacion | No disponible (el paquete se distribuye en fp32 para el oído y ONNX para reflejo y driver) |
| Idiomas soportados | Japonés (ja) |
| Licencia | Apache-2.0 con MIT y CC BY 4.0 (licencia compuesta; ver NOTICE) |
| Formato de pesos | ONNX (oído, reflejo, driver), Wasm (CHIMERA), JSON (léxico y prior de pronunciación) |

## Arquitectura y entrenamiento

El sistema ejecuta un bucle cerrado cada 80 ms con la secuencia oído (codificador Mimi) → reflejo (Jev Core) → banco léxico → driver → boca (CHIMERA). El reflejo es una GRU de 4 capas con 384 unidades ocultas y 3.786.789 parámetros, entrenada durante 17 épocas sobre 600 conversaciones de self-play (360 de data-v02 y 240 de data-v03). Su función es decidir cuándo escuchar, emitir retroalimentación, tomar el turno, continuar o cederlo, a partir únicamente de prosodia y textura de voz, sin comprensión léxica.

El driver v1 (1.197.876 parámetros) es un modelo inverso supervisado entrenado sobre 149.983 pares exactos de (audio, comando motor) que CHIMERA generó sobre sí mismo mediante self-rendering. Convierte una secuencia de moras en hasta 14 claves articulatorias activas de 19 predichas, más duraciones para el planificador de gestos de CHIMERA. La prosodia (nivel de tono y velocidad) se sintetiza en tiempo de ejecución por reglas. El paquete incluye además un oído estudiante destilado (student_rf4.onnx, 13,4 MB) que no forma parte del paquete congelado y que comparte el contrato de entrada/salida del oído profesor.

## Capacidades

- Detección de turnos conversacionales full-duplex: decide cuándo escuchar, retroalimentar, tomar el turno, continuar o cederlo cada 80 ms.
- Generación de retroalimentación verbal (backchannels) y continuadores en japonés a partir de un banco léxico de 64 entradas.
- Síntesis de voz en japonés mediante un tracto vocal físico de 22 dimensiones controlado por comandos motores.
- Articulación de habla japonesa continua mediante un driver de planificación inversa sobre secuencias de moras.
- Ejecución en navegador mediante ONNX Runtime Web y WebAssembly, sin backend.
- Interfaz de "puerto cerebral" para conectar un System-2 externo que aporte la semántica.
- No incluye comprensión semántica, tool calling, function calling, razonamiento multi-paso, visión ni audio más allá del pipeline descrito.

## Casos de uso

- Compañero conversacional en aplicaciones web en japonés: el cuerpo gestiona la escucha y la toma de turnos mientras un cerebro externo (por ejemplo, una búsqueda de embeddings sobre un banco de respuestas) selecciona los candidatos de réplica; el reflejo decide cuándo emitirlos.
- Demos interactivas en el navegador: al ejecutarse en un teléfono con ~178 MB y sin servidor, permite publicar experiencias de voz en tiempo real en una página web o un Space de Hugging Face.
- Atención al cliente con voz en japonés: el reflejo puede gestionar la alternancia de turnos y las señales de escucha activa mientras un sistema externo aporta las respuestas, reduciendo la latencia percibida.
- Videojuegos y experiencias narrativas: el cuerpo actúa como compañero de dashboard que reacciona a los comentarios hablados del jugador, con el cerebro externo controlando el contenido.
- Investigación en interacción conversacional: sirve como banco de pruebas reproducible para estudiar turn-taking, backchannels y prosodia con un instrumento de medida fijo (el bench del proyecto).
- Prototipado de interfaces de voz accesibles: al no requerir GPU ni backend, facilita desplegar interacción vocal en dispositivos móviles de gama media.
- Evaluación de arquitecturas full-duplex: el paquete congelado y sus contratos públicos (CONTRACTS.md, integration-spec-v1.md) permiten integrar o sustituir componentes (por ejemplo, el oído estudiante) sin modificar el reflejo.

## Benchmarks y rendimiento

La model card cita mediciones en dispositivo real (Pixel 9a, oído profesor, 60 s de audio), pero el contenido disponible se interrumpe antes de mostrar los valores numéricos. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible, ya que el modelo no es un modelo de lenguaje.

## Requisitos de hardware

- VRAM estimada: no aplica en el sentido habitual; el paquete congelado ocupa ≈178,0 MB en disco y se ejecuta en el navegador mediante ONNX Runtime Web y WebAssembly.
- GPU recomendadas: no requiere GPU dedicada; el diseño apunta a teléfonos móviles (mediciones en Pixel 9a) y navegadores de escritorio.
- Cabe en GPU de consumo: sí, aunque el objetivo es ejecución en CPU/navegador; no se especifican requisitos de VRAM.
- Opciones de despliegue: navegador con ONNX Runtime Web y Wasm; el oído estudiante destilado (13,4 MB) reduce el coste respecto al profesor (155,8 MB).
- Latencia y throughput: el bucle se ejecuta cada 80 ms; la model card cita mediciones de tiempo de trama y de sesión en su propio bench full-duplex, pero los valores concretos no están disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Jev Base v1 (chimera-jev-full-duplex) | Cuerpo de voz full-duplex en navegador | ≈3,8 M (reflejo) + 1,2 M (driver) + Mimi | No disponible | Apache-2.0 + MIT + CC BY 4.0 | Hugging Face, demo en navegador |
| chimera-neural (parodyband, nov. 2026) | Control de CHIMERA basado en RL | No disponible | No disponible | No disponible | No disponible |
| Mimi (Kyutai) | Codificador/decodificador de audio neuronal | No disponible en la información | No disponible | CC BY 4.0 (pesos) | Hugging Face |
| Bekko Embedding v1 (hotchpotch) | Embeddings para búsqueda de respuestas | No disponible | No disponible | MIT | Hugging Face |

No se dispone de datos de rendimiento comparables entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- No incluye comprensión semántica: requiere un cerebro externo (System-2) para producir respuestas con contenido.
- Solo soporta japonés; no se documentan otros idiomas.
- La prosodia (nivel de tono y velocidad) se sintetiza por reglas en tiempo de ejecución, lo que limita la naturalidad expresiva.
- El reflejo se entrena con 600 conversaciones de self-play, un volumen reducido que puede limitar la generalización a dominios y hablantes no vistos.
- Riesgo de respuestas fuera de contexto o de turn-taking inadecuado en entornos ruidosos o con solapamiento de habla no representado en el entrenamiento.
- La licencia es compuesta (Apache-2.0, MIT y CC BY 4.0) y requiere revisar el archivo NOTICE para cumplir las condiciones de cada componente; el oído Mimi tiene licencia CC BY 4.0 con atribución a Kyutai y CHIMERA es MIT de Jameson Hodge.
- El oído estudiante destilado no forma parte del paquete congelado ni del MANIFEST, por lo que su uso en producción debe validarse por separado.
- No se han publicado resultados de benchmarks estándar ni métricas de calidad de voz en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cdismus4/chimera-jev-full-duplex
- Demo (juego Phase 3, lab): https://daw.voivent.com/lab/phase3-game/
- Space en Hugging Face: https://huggingface.co/spaces/cdismus4/chimera-jev-game
- Oído estudiante destilado: https://huggingface.co/cdismus4/mimi-distilled-light-ear
- Bekko Embedding v1 (hotchpotch): https://huggingface.co/hotchpotch/bekko-embedding-v1-a8m
- NOTICE de licencias: https://huggingface.co/cdismus4/chimera-jev-full-duplex/blob/main/NOTICE
