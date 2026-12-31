# AI999X/quantum-physics-ai999x

## Resumen

Quantum Physics (quantum-physics-ai999x) es un solucionador de fisica cuantica desarrollado por AI999X que cubre relatividad especial, fotones y ondas de materia, el atomo de hidrogeno, pozos cuanticos y efecto tunel, espin y qubits, puertas cuanticas, fisica nuclear y de particulas, y fisica estadistica. El paquete agrupa 76 calculos repartidos en 11 temas, cada uno con su formula, sus pasos intermedios y sus unidades, y devuelve una explicacion en lenguaje llano en lugar de un numero cuando falta un dato de entrada o este queda fuera de rango.

No es un modelo de lenguaje generativo con pesos en safetensors: la model card describe un motor compilado (etiquetado como Rust) con cuatro vias de uso: aplicacion de escritorio para Windows y Linux, linea de comandos, version de navegador y paquete de Python 3.10+. Todo el calculo se ejecuta en local, sin conexion, y el autor promete ausencia de alucinacion al no componer texto libre sino resolver formulas acotadas. El repositorio ocupa 0,1 GB y la licencia es Apache 2.0.

Su relevancia practica esta en el nicho docente: frente a un asistente conversacional general, ofrece respuestas deterministas y reproducibles para ejercicios de fisica cuantica, con el mismo resultado declarado en Windows y Linux bajo Python 3.10 a 3.14. La etiqueta `inference: false` de la model card indica que no esta pensado para servirse como un modelo clasico de Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | motor de calculo compilado (etiquetado Rust) con 76 calculos en 11 temas; no es un transformer |
| Parametros totales | no disponible (el recuento de parametros no esta verificado en el Hub; no se infiere del tamano del repo) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (no hay pesos cuantizables documentados) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible; se distribuye como binarios de escritorio y CLI (ZIP para Windows, tar.gz para Linux) y como paquete de Python, no como safetensors ni GGUF |

## Arquitectura y entrenamiento

La model card no describe una red neuronal ni un proceso de entrenamiento con tokens, RLHF o DPO. Describe un motor de calculo unico que implementa 76 formulas de fisica cuantica agrupadas en 11 temas, entre ellas el factor de Lorentz, la formula de Rydberg para transiciones en atomos hidrogenoides, el efecto fotoelectrico, circuitos de dos qubits con probabilidades y entrelazamiento, la transmision a traves de una barrera rectangular, los coeficientes de Clebsch-Gordan, la formula semiempirica de masa (energia de ligadura del modelo de gota liquida) y la dosis absorbida y equivalente.

Cada calculo expone formula, pasos intermedios y unidades, y valida las entradas: si falta un valor o esta fuera de rango devuelve una explicacion en lugar de un numero. La aplicacion de escritorio genera escenas y graficas a partir del resultado calculado. En Windows y Linux (x86-64) `pip` instala el mismo motor compilado; en macOS y ARM instala una version en Python puro que, segun el autor, da las mismas respuestas.

## Capacidades

- Resolucion de calculos de relatividad especial, mecanica cuantica, computacion cuantica, fisica nuclear y de particulas y fisica estadistica.
- Salida paso a paso con formula, sustitucion, unidades y resultado final.
- Gestion explicita de entradas ausentes o fuera de rango mediante mensajes explicativos en lugar de valores inventados.
- Modo sin conexion: todo el calculo ocurre en el equipo del usuario.
- Cuatro interfaces: aplicacion de escritorio (Windows y Linux), CLI `quantum-physics`, version de navegador y libreria de Python 3.10+.
- Escenas y graficas en la aplicacion de escritorio derivadas del resultado calculado (factor de Lorentz, efecto fotoelectrico, barrera de potencial, circuito de dos qubits, entre otras).
- No dispone de generacion de texto libre, tool calling, capacidades de agente, vision ni audio.
- Soporte multilingue limitado al ingles.

## Casos de uso

- Docencia universitaria de mecanica cuantica: el motor resuelve ejercicios de pozo infinito, tunel cuantico y atomo de hidrogeno mostrando los pasos, lo que permite proyectar la resolucion completa en clase sin depender de conexion.
- Correccion de boletines de problemas: integrado via `pip install quantum-physics-ai999x`, un script de Python puede comprobar cientos de ejercicios comparando el resultado del motor con la respuesta del alumno y detectar entradas fuera de rango.
- Autoevaluacion de estudiantes: la aplicacion de escritorio muestra la escena y las graficas asociadas al calculo, de modo que el alumno compara su resultado con la representacion grafica del sistema fisico.
- Laboratorio de fisica nuclear: la formula semiempirica de masa y los calculos de dosis absorbida y equivalente sirven para estimar energia de ligadura y dosis en practicas, con unidades explicitas en cada paso.
- Introduccion a la computacion cuantica: el calculo de circuitos de dos qubits con probabilidades y entrelazamiento permite ilustrar estados de Bell y puertas basicas sin instalar un simulador completo.
- Entornos aislados o sin internet: al ejecutarse en local, es util en aulas con red restringida, equipos de laboratorio sin acceso exterior o instalaciones donde no se permite enviar datos a servicios en la nube.
- Pipeline reproducible de calculo en CI: al ser determinista y multiplataforma (Windows y Linux, Python 3.10 a 3.14), puede fijarse como dependencia en pruebas de regresion de material didactico o de scripts de calculo fisico.

## Benchmarks y rendimiento

El autor declara en el model-index un unico resultado, marcado como no verificado (`verified: false`):

| Tarea | Dataset | Metrica | Valor |
|---|---|---|---|
| Question answering de fisica cuantica | Golden answers (383 preguntas documentadas, Windows + Linux, Python 3.10-3.14) | Accuracy | 1,0 ("identico en todas las plataformas") |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM: no aplica; no hay pesos de red neuronal que cargar en GPU. El repo ocupa 0,1 GB.
- GPU recomendadas: ninguna; el calculo es de CPU.
- Cabe en cualquier equipo de consumo: Windows o Linux x86-64 para los binarios compilados, y macOS o ARM mediante la version en Python puro.
- Opciones de despliegue: aplicacion de escritorio (ZIP para Windows, tar.gz para Linux), CLI `quantum-physics`, version de navegador en la pagina del modelo y paquete de Python 3.10+ (`pip install quantum-physics-ai999x`). No se documenta despliegue con vLLM, llama.cpp, Ollama ni TGI; la model card indica `inference: false`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se han publicado datos comparativos con otros modelos en la informacion disponible. Como referencia de categoria, el motor se posiciona frente a asistentes conversacionales de fisica y a librerias de calculo simbolico, pero no hay metricas del autor para establecer una comparacion cuantitativa.

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| quantum-physics-ai999x | motor de calculo compilado (76 calculos, 11 temas) | no disponible | no disponible | Apache 2.0 | Hub de Hugging Face, sitio del autor, GitHub, PyPI |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera explicaciones abiertas ni mantiene conversaciones; solo resuelve los 76 calculos documentados en 11 temas.
- Cobertura acotada: cualquier pregunta fuera de esos calculos queda sin respuesta.
- Unico idioma soportado: ingles.
- La metrica de accuracy 1,0 procede de un conjunto de 383 preguntas definido por el propio autor y esta marcada como no verificada; no es comparable con benchmarks independientes.
- La etiqueta de cero alucinacion es una afirmacion del autor y se refiere a que el motor devuelve mensajes explicativos cuando una entrada falta o esta fuera de rango, no a una garantia formal.
- El recuento de parametros del Hub no esta verificado y no debe usarse para inferir tamano de pesos ni requisitos de VRAM.
- `inference: false`: no se ofrece inferencia gestionada en el Hub.
- En macOS y ARM el paquete de Python instala una implementacion en Python puro distinta de la compilada; el autor afirma que las respuestas coinciden, pero no se aportan mediciones de rendimiento.
- Licencia Apache 2.0: permite uso comercial con atribucion y sin garantia; conviene revisar el archivo LICENSE del repositorio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AI999X/quantum-physics-ai999x
- Pagina del modelo en el sitio del autor: https://www.ai999x.com/models/quantum-physics-ai999x/
- Capacidades del modelo: https://www.ai999x.com/models/quantum-physics-ai999x/#capabilities
- Descarga de escritorio para Windows: https://github.com/AI999X/ai999x-desktop/releases/download/v1.6.8/ai999x-quantum-physics-1.6.8-windows-x86_64.zip
- Descarga de escritorio para Linux: https://github.com/AI999X/ai999x-desktop/releases/download/v1.6.8/ai999x-quantum-physics-1.6.8-linux-x86_64.tar.gz
- CLI para Windows: https://github.com/AI999X/ai999x-desktop/releases/download/v1.6.8/ai999x-cli-1.6.8-windows-x86_64.zip
- CLI para Linux: https://github.com/AI999X/ai999x-desktop/releases/download/v1.6.8/ai999x-cli-1.6.8-linux-x86_64.tar.gz
- Repositorio de escritorio: https://github.com/AI999X/ai999x-desktop
- Video de demostracion: https://www.ai999x.com/?ax_shot=quantum-physics-ai999x/clip.mp4
- Paquete de Python: `pip install quantum-physics-ai999x`
