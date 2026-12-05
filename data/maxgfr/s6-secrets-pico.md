# maxgfr/s6-secrets-pico

## Resumen

s6-secrets-pico es un modelo de clasificación de texto de tipo "system one" desarrollado por maxgfr, pensado para responder en un único pase forward a cuatro preguntas tipadas sobre un texto corto generado: si expone un secreto utilizable, qué servicio lo emitió, de qué tipo es el valor y en qué línea aparece. Se distribuye como GGUF ternario de unos 250 KB y 445.345 parámetros, lo que lo sitúa en la categoría de modelos minúsculos orientados a decisión embebida, no a generación de lenguaje.

El modelo se publica como resultado de un pre-registro científico más que como herramienta operativa: superó la puerta fijada antes del entrenamiento sobre un banco sintético propio (secret_bench, 1.996 textos en cuatro tipos de fichero no vistos en entrenamiento), pero el propio autor advierte que, medido después de la publicación sobre 719 ficheros reales sin secretos, marca como positivos el 59,8% de los ficheros con umbral p ≥ 0,9. Es relevante ahora por su enfoque metodológico (pre-registro, calibración reportada, despliegue en Rust y WASM) y como caso de estudio sobre la brecha entre bancos sintéticos y texto real.

La arquitectura no se detalla en la información disponible más allá de su naturaleza ternaria y de decisión; el contexto de entrenamiento corresponde a fragmentos de hasta 7 líneas y 300 caracteres, y el idioma declarado es inglés.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Modelo de decisión ternario (system one); detalles de capas no disponibles |
| Parámetros totales | 445.345 (193.793 según safetensors) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible; entrenado con fragmentos de hasta 7 líneas y 300 caracteres |
| Tipos de cuantización | Ternaria (GGUF ternario) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo es un clasificador ternario de decisión que responde cuatro preguntas tipadas en un único pase forward: exposición de secreto (binaria), servicio emisor (15 opciones), tipo de valor (secreto, clave de test, clave publicable, placeholder, no credencial) y línea que lo expone. La información disponible no detalla el número de capas, el mecanismo de atención ni la composición interna de la red; solo se indica que opera a "full depth" y que sus pesos son ternarios.

Se entrenó sobre los conjuntos sintéticos maxgfr/skycmd-secrets y maxgfr/skycmd-text, generados por el propio autor, y se evaluó en secret_bench con tipos de fichero nunca vistos en entrenamiento (docker-compose, toml, go, ini). El proceso siguió un pre-registro público con una puerta de publicación fijada antes del entrenamiento (secret > 0,977 y service > 0,787 en ternario a full depth), que el modelo superó. No se menciona RLHF, DPO ni ajuste por preferencias; la innovación destacable es el propio protocolo de pre-registro y la publicación de resultados negativos, incluida la medición posterior sobre texto real.

## Capacidades

- Clasificación binaria de exposición de secretos en textos cortos (hasta 7 líneas y 300 caracteres).
- Identificación del servicio emisor entre 15 opciones.
- Clasificación del tipo de valor en cinco categorías (secreto, clave de test, clave publicable, placeholder, no credencial).
- Localización de la línea que expone el secreto (rendimiento débil: 0,6859).
- Respuesta a las cuatro preguntas en un único pase forward.
- Ejecución nativa en Rust y en WASM (Node), con paridad numérica de 1,2e-6 entre ambas.
- No soporta tool calling, agentes, razonamiento multi-paso, visión ni audio.
- Capacidad multilingüe limitada al inglés.

## Casos de uso

- Investigación sobre calibración de clasificadores minúsculos: sirve como caso de estudio reproducible para analizar cómo se degrada la calibración (ECE de 0,0009 en test sintético frente a una mediana de P(secreto) de 0,00009 y percentil 90 de 0,93 en texto real limpio) al cambiar de dominio.
- Evaluación de protocolos de pre-registro en machine learning: el modelo y su documentación permiten replicar un flujo de puerta fijada antes del entrenamiento y publicación de resultados negativos.
- Despliegue embebido de demostración en navegador: su formato GGUF ternario y su implementación WASM permiten ejecutar la inferencia íntegramente en el cliente, sin envío de datos, como en el Space del autor.
- Pruebas de latencia en entornos de bajos recursos: con 786-789 µs por decisión en nativo sobre Apple M5 y 1.420-1.427 µs en WASM, es útil para medir el coste de decisión en pipelines de clasificación masiva.
- Generación de datos sintéticos y análisis de sesgo de generador: al estar entrenado y evaluado con el mismo generador, sirve para estudiar cómo los bancos sintéticos sobreestiman el rendimiento frente a texto real.
- Docencia sobre limitaciones de los clasificadores de secretos: el contraste con un escáner de reglas (0,9990 frente a 0,977 en la pregunta de secreto en el banco sintético, pero 59,8% de falsos positivos a nivel de fichero en texto real) es un material didáctico concreto sobre validación externa.

## Benchmarks y rendimiento

Resultados en secret_bench (1.996 textos sintéticos, 7.984 preguntas, tipos de fichero no vistos en entrenamiento), GGUF ternario a full depth, frente a un escáner de reglas estilo gitleaks:

| Pregunta | s6-secrets-pico | Escáner de reglas |
|---|---:|---:|
| secret: ¿expone un secreto utilizable? | 0,9990 | 0,977 (precisión 0,966, recall 0,989) |
| service: ¿qué servicio lo emitió? (15 opciones) | 0,9795 | 0,787 |
| kind: tipo de valor (5 categorías) | 0,9990 | no se pregunta |
| line: ¿qué línea lo expone? | 0,6859 | no se pregunta |

Datos adicionales reportados: validación en tipos de fichero vistos 0,998 agrupada sobre las cuatro preguntas; ECE en test de 0,0009 (secret), 0,0154 (service), 0,0010 (kind) y 0,3051 (line). En texto real (719 ficheros sin secretos, 22.433 fragmentos), el 10,6% de los fragmentos y el 59,8% de los ficheros se marcan con p ≥ 0,9; con p ≥ 0,999, el 5,9% de los fragmentos y el 49,4% de los ficheros.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 MB para los pesos (unos 250 KB en GGUF ternario); el consumo real lo domina el runtime.
- GPU recomendadas: no requiere GPU; está diseñado para CPU, Rust nativo y WASM.
- Cabe en cualquier GPU de consumo y en entornos sin GPU, incluidos navegadores.
- Opciones de despliegue: runtime propio en Rust (github.com/maxgfr/skycmd), WASM bajo Node y Space de Hugging Face ejecutado en el navegador; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia medida por el autor en Apple M5 con un entrenamiento en GPU en paralelo: mediana de 786-789 µs por decisión en nativo sobre las 7.984 preguntas del banco y 1.420-1.427 µs en WASM bajo Node sobre las primeras 200; una máquina ociosa puede ser más rápida.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| s6-secrets-pico | 445.345 | fragmentos de hasta 7 líneas / 300 caracteres | Clasificación ternaria de secretos, 4 preguntas | Apache 2.0 | Hugging Face, Rust, WASM |
| s6-secrets-verify-pico (mismo autor) | No disponible | No disponible | Verificación de candidatos en contexto; F1 de línea 0,8561 en CredData | No disponible | Hugging Face |
| Escáner de reglas estilo gitleaks | No aplica | No aplica | Reglas deterministas | Variable | Amplia |

No se dispone de datos de otros modelos comparables de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- No es un escáner: el autor indica explícitamente que no debe usarse sobre ficheros reales.
- Sobre 719 ficheros reales sin secretos marca el 59,8% a p ≥ 0,9 y el 49,4% a p ≥ 0,999; todos esos avisos son falsos positivos.
- Las probabilidades no están calibradas fuera del generador: mediana de P(secreto) de 0,00009 y percentil 90 de 0,93 en fragmentos limpios.
- El recall sobre secretos reales no se midió (el corpus de validación real no contiene secretos).
- La evaluación real procede de dos proyectos y un árbol de dependencias, por lo que su representatividad es limitada.
- La localización de línea es débil (0,6859) y su ECE es alto (0,3051).
- Solo inglés; no cubre otros idiomas.
- Licencia Apache 2.0 permite uso comercial, pero las advertencias del autor desaconsejan cualquier uso en producción como detector.
- Riesgo de alucinación no aplica en sentido generativo, pero sí de clasificación errónea sistemática fuera de dominio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/maxgfr/s6-secrets-pico
- Demo: https://huggingface.co/spaces/maxgfr/s6-secrets-pico
- Código (Rust): https://github.com/maxgfr/skycmd
- Página de resultados: https://maxgfr.github.io/skycmd/results/#s6-secrets-pico-passed-published-at-full-depth
- Informe técnico: https://maxgfr.github.io/skycmd/paper/
- Pre-registro: https://github.com/maxgfr/skycmd/blob/main/docs/s6-secrets-prereg.md
- Medición en texto real: https://github.com/maxgfr/secretgate/pull/19
- Dataset de secretos: https://huggingface.co/datasets/maxgfr/skycmd-secrets
- Dataset de texto: https://huggingface.co/datasets/maxgfr/skycmd-text
- Space general de skycmd: https://huggingface.co/spaces/maxgfr/skycmd
- Modelo relacionado: https://huggingface.co/maxgfr/s6-secrets-verify-pico
