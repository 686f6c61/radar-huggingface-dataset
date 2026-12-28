# FyrbyAdditive/LFM3-1.7B-MTP-head-edge

## Resumen

LFM3-1.7B-MTP-head-edge es una cabeza de predicción multi-token (MTP) experimental para LFM3-1.7B, publicado por el usuario FyrbyAdditive sobre los pesos GGUF de LiquidAI. No es un modelo completo, sino un adaptador ligero de 79 millones de parámetros (frente a los 1.700 millones del modelo base) que predice los tres tokens siguientes al que el modelo acaba de elegir, permitiendo decodificación especulativa en motores que decodifican de forma voraz. El texto resultante es idéntico token a token al del modelo base; solo cambia el número de pasadas necesarias.

El componente está diseñado específicamente para inferencia en el borde, en concreto sobre Raspberry Pi 5 sin GPU. La arquitectura de la cabeza es un bloque convolucional del propio modelo, con una parte feed-forward de un tercio de ancho, que lee el estado final del modelo, los streams de dos de sus capas, el último token generado y el token que se repetiría en una conversación. La versión 2.3 reporta una mejora de velocidad del 52,4 % y 52,6 % sobre dos placas Pi 5 (8 GB y 16 GB) frente a la ejecución sin cabeza, con una tasa de acierto del primer token especulado del 65,0 % en prompts de held-out.

Su relevancia es limitada pero técnica: para desarrolladores e investigadores interesados en decodificación especulativa de bajo coste en hardware ARM sin aceleración, ofrece una alternativa compacta a los drafters publicados por Liquid AI (LFM3-1.7B-DSpark y LFM3-1.7B-DFlash2), que pesan entre 4 y 5 veces más. Está en estado experimental y solo lo ejecuta un motor: llm.asm-pi5.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cabeza MTP convolucional (bloque del modelo base, feed-forward a 1/3 de ancho) para decodificación especulativa |
| Parametros totales | 79 millones (cabeza MTP); modelo base LFM3-1.7B con 1.700 millones |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Matrices de la cabeza redondeadas a 4 bits en las mediciones de evaluación; formato GGUF heredado del modelo base |
| Idiomas soportados | en, sv, de, fr, es, pl, ru, zh, ja, ko, ar, hi, tr |
| Licencia | LFM Open License v1.0 (other) |
| Formato de pesos | GGUF (adaptador sobre LiquidAI/LFM3-1.7B-GGUF) |

## Arquitectura y entrenamiento

La cabeza MTP es un único bloque de la misma familia convolucional que el modelo LFM3-1.7B en el que se injerta, con la parte feed-forward a un tercio de ancho. Read cuatro fuentes de información en cada paso: el estado final del modelo base, las corrientes intermedias tras dos de sus capas, el último token elegido y el token que la conversación repetiría a continuación. La predicción se hace en dos fases: una tabla estrecha puntúa 32.768 tokens candidatos y solo los 64 mejor puntuados se consultan contra la capa de salida del modelo base.

La versión 2.3 corresponde a la misma cabeza de la versión 2.2 reentrenada con el doble de filas, con idénticos tensores, layout de ficheros y `tokens.txt`. No hay datos publicados sobre el número de tokens de entrenamiento ni la composición del dataset, aunque la evaluación se hizo sobre textos no vistos durante el entrenamiento y sobre estados propios de llama.cpp. Se incluyen vectores de prueba (`vectors/`) con posiciones grabadas y un script de referencia en NumPy, cuyo código completo no se ha publicado.

## Capacidades

- Generación de texto asistida por decodificación especulativa sobre LFM3-1.7B, manteniendo exactitud token a token respecto a la decodificación voraz del modelo base.
- Predicción multi-token de hasta tres posiciones futuras por pasada.
- Aprovechamiento de repeticiones conversacionales como pista adicional para los guesses.
- Funcionamiento en hardware de borde sin GPU (Raspberry Pi 5 con 8 GB o 16 GB de RAM).
- Integración con un único motor: llm.asm-pi5 (rama `main`, imagen `MODEL=lfm3-mtp`).
- Selección en dos etapas (tabla de 32.768 candidatos y shortlist de 64 tokens) para reducir el coste de cada guess.
- Compatibilidad de formatos con llama.cpp implícita por GGUF, aunque el autor indica que la cabeza solo se ha probado en su propio motor.
- No ofrece por sí misma capacidades de razonamiento, visión, audio ni tool calling; esas vienen heredadas del modelo base cuando se ejecuta con la cabeza.

## Casos de uso

- Inferencia en Raspberry Pi 5 sin GPU: el uso principal del componente es acelerar el motor llm.asm-pi5 sobre placas de 8 GB o 16 GB, donde se han medido incrementos del 52,4 % y 52,6 % frente a no usar cabeza.
- Sistemas empotrados con presupuesto de cómputo muy ajustado: la cabeza ocupa 79 M de parámetros frente a los 339 M de DFlash2 o el tamaño mayor de DSpark, lo que permite cargarla en placas con RAM limitada.
- Evaluación de técnicas de decodificación especulativa: investigadores que quieran medir el impacto de cabezas MTP de bajo coste sobre un modelo convolucional concreto pueden reproducir las cifras con los vectores incluidos en `vectors/`.
- Aplicaciones conversacionales de baja latencia en las que las repeticiones de contexto son frecuentes: la cabeza usa explícitamente el token que la conversación repetiría como entrada, lo que resulta útil en diálogos multi-turno.
- Prototipado de asistentes locales multilingües en ARM: cubre 13 idiomas (en, sv, de, fr, es, pl, ru, zh, ja, ko, ar, hi, tr), y las mediciones del autor muestran ganancias entre el 31 % y el 70 % según el idioma y la tarea.
- Benchmarking reproducible en hardware barato: el autor publica logs de las dos placas Pi 5 con las fechas y los builds exactos, lo que permite servir de referencia para comparar motores.
- Investigación en decodificación voraz exacta: al garantizar salida idéntica token a token a la del modelo base, sirve para validar implementaciones de decodificación especulativa sin alterar la distribución de salida.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks académicos (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Las métricas publicadas son de velocidad y tasa de acierto:

| Metrica | Valor |
|---|---|
| Velocidad en Pi 5 con 8 GB (vs sin cabeza) | +52,4 % |
| Velocidad en Pi 5 con 16 GB (vs sin cabeza) | +52,6 % |
| Velocidad version 2.2 en Pi 5 8 GB | +47,4 % |
| Velocidad version 2.2 en Pi 5 16 GB | +48,3 % |
| Acierto del primer guess en held-out | 65,0 % (vs 63,2 % de 2.2) |
| Estimación en held-out para esta version | +40,8 % (vs +38,0 % de 2.2) |
| Rango de ganancia por idioma | +31 % (peor idioma) a +70 % (aritmética) |
| Líneas del test set más lentas que 2.2 | 3 de 11 (ruso -5,5 % a -6,1 %; respuesta concisa ~-1 %; plan largo ~-1,5 %) |

## Requisitos de hardware

- VRAM o RAM estimada: la cabeza pesa 79 M de parámetros; con cuantización a 4 bits ocupa aproximadamente decenas de MB en memoria. El repositorio ocupa 1,5 GB en disco, dominado por el modelo base GGUF.
- GPU: no se ha medido sobre GPU; el único motor disponible es llm.asm-pi5, orientado a ARM sin GPU.
- Cabe en consumer GPU: no está documentado; el componente está pensado para Raspberry Pi 5 con 8 GB o 16 GB de RAM, donde sí cabe.
- Opciones de despliegue: únicamente llm.asm-pi5 (imagen `MODEL=lfm3-mtp`). Los drafters de Liquid AI (DSpark y DFlash2) sí corren en llama.cpp, pero esta cabeza no.
- Throughput medido: en Pi 5 con 16 GB, la línea "cache question, 64 tokens" pasa de 16,55 tok/s (sin cabeza) a 23,05 tok/s (versión 2.2) y 23,98 tok/s (versión 2.3). El resto de líneas del test set no se detallan en la información disponible.
- Latencia: no se reporta de forma independiente; las cifras son de tokens por segundo en decodificación voraz.
- Configuración recomendada: Raspberry Pi 5 con 8 GB o 16 GB, imagen de bench de llm.asm-pi5, setting del apartado "Which guesses a pass takes".

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Motor | Disponibilidad |
|---|---|---|---|---|---|---|
| LFM3-1.7B-MTP-head-edge (2.3) | Cabeza MTP sobre LFM3-1.7B | 79 M | No disponible | LFM v1.0 | llm.asm-pi5 | Hugging Face (127 descargas) |
| LiquidAI/LFM3-1.7B-DSpark | Drafter independiente de Liquid AI | No disponible | No disponible | No disponible | llama.cpp | Hugging Face oficial |
| LiquidAI/LFM3-1.7B-DFlash2 | Drafter independiente de Liquid AI | 339 M | No disponible | No disponible | llama.cpp | Hugging Face oficial |

Comparativa cualitativa: la cabeza MTP es aproximadamente 4,3 veces más pequeña que DFlash2, pero está limitada a un único motor. Los drafters de Liquid AI no fueron medidos en los mismos sets el DSpark; DFlash2 sí lo fue en los sets del autor. El autor recomienda explícitamente a quien quiera acelerar LFM3 en producción usar primero los drafters del fabricante porque funcionan en llama.cpp.

## Limitaciones y advertencias

- Estado experimental a fecha de 25 de diciembre de 2026; puede cambiar sin aviso y no se garantiza estabilidad de API ni de ficheros.
- Solo lo ejecuta llm.asm-pi5; llama.cpp y otros motores (vLLM, TGI, Ollama) no lo soportan en la información disponible.
- La licencia LFM Open License v1.0 impone obligaciones adicionales respecto a licencias permisivas; hay que leer `LICENSE` y `NOTICE` antes de cualquier uso comercial o redistribución.
- Al ser un adaptador, hereda los sesgos y tasas de alucinación del modelo base LFM3-1.7B subyacente.
- La ganancia de velocidad varía fuertemente por idioma y tarea: entre +31 % y +70 % según la estimación del autor. Tres de las once líneas del test set resultaron más lentas que la versión 2.2.
- Las mediciones de velocidad se han hecho en Raspberry Pi 5 exclusivamente; no hay datos publicados sobre GPU, x86 ni otros SoC.
- Las estimaciones de velocidad sobre texto distinto al test set proceden de un modelo de coste ajustado a lecturas de la versión 2.2, no de mediciones directas.
- Los vectores de prueba están incluidos, pero el código de referencia completo no se ha publicado.
- La cabeza no aporta capacidades nuevas al modelo base: solo acelera la decodificación. Cualquier funcionalidad (tool calling, agentes, multilingüismo) depende de LFM3-1.7B.
- La ventana de contexto no está documentada en esta ficha; debe consultarse la del modelo base.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/FyrbyAdditive/LFM3-1.7B-MTP-head-edge
- Modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B-GGUF
- Motor de inferencia llm.asm-pi5: https://github.com/FyrbyAdditive/llm.asm-pi5
- Drafter oficial DSpark: https://huggingface.co/LiquidAI/LFM3-1.7B-DSpark
- Drafter oficial DFlash2: https://huggingface.co/LiquidAI/LFM3-1.7B-DFlash2
