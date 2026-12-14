# BuilderHelm/Kanso-Satori-1.0-3bit

## Resumen

Kanso Satori 1.0 3-bit DWQ es la variante cuantizada a 3 bits del modelo de limpieza de dictado Kanso Satori 1.0, desarrollado por BuilderHelm AI para el producto ZenVoice. No es un modelo de proposito general: es un ajuste fino especializado que recibe la salida cruda de un sistema de reconocimiento de voz y devuelve el texto con puntuacion y mayusculas restauradas, muletillas y falsos arranques eliminados, y numeros, importes, fechas, horas, correos y URL en su forma escrita. Corre integramente en local mediante MLX sobre Apple Silicon.

El modelo parte de Qwen3-4B-Instruct-2507 como base, sobre el que se aplico un ajuste fino supervisado (fusionado en los pesos bf16 de `Kanso-Satori-1.0-bf16`) y posteriormente una cuantizacion destilada DWQ a 3 bits con grupo de tamano 64. El resultado pesa 1,76 GB frente a los 2,26 GB de la version de 4 bits, con una velocidad de decodificacion de unos 58 tok/s en un Apple M5. La licencia es Apache-2.0.

La relevancia de esta variante es acotada y el propio autor la delimita: solo tiene sentido si se necesita el modelo de 4B por debajo de 2 GB. En dictados cortos queda dentro del ruido respecto a la version de 4 bits, pero en dictados de longitud media empeora claramente, y la alternativa ligera de 1,7B (Lite, 1,05 GB) es mas pequena y mas rapida.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Qwen3-4B-Instruct-2507), cuantizacion MLX DWQ |
| Parametros totales | 4B (heredados de la base; el recuento del repo no esta verificado) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (entrenado con muestras de hasta 512 tokens; entradas de mas de 300 palabras pueden repetirse) |
| Tipos de cuantizacion | 3 bits DWQ, grupo de tamano 64 (existe build de 4 bits del mismo fine-tune) |
| Idiomas soportados | ingles (limpieza de dictado en ingles) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors para MLX (libreria `mlx`); no se publica GGUF |
| Tamano del repo | 1,8 GB (pesos: 1,76 GB) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only derivado de Qwen3-4B-Instruct-2507. El ajuste fino es identico al del build de 4 bits: un adaptador fusionado en los pesos bf16 que convierte el modelo base en un limpiador de dictado con un prompt de sistema fijo. Sobre esos pesos fusionados se aplico DWQ (distilled weight quantization) a 3 bits con grupo de 64, entrenando contra objetivos de logits top-1024 del modelo bf16 renderizados en el formato de entrenamiento, con 1.024 muestras de hasta 512 tokens y tasa de aprendizaje 1e-6.

Una particularidad tecnica relevante: el modelo se entreno con un bloque think vacio al inicio de cada respuesta, y el template incluido (`chat_template.jinja`) termina el prompt de generacion con ese bloque. Con el template estandar de Qwen3-4B-Instruct-2507, los builds de 3 bits se desvian generando tokens de tool call. Es obligatorio usar el template empaquetado y decodificacion greedy.

## Capacidades

- Limpieza de dictado: restauracion de puntuacion y mayusculas sobre transcripciones ASR crudas.
- Eliminacion de muletillas y falsos arranques.
- Restauracion de formas escritas de numeros, importes monetarios, fechas, horas, correos electronicos y URL.
- Adaptacion de mayusculas y tono al contexto de aplicacion indicado en una linea `app:` del prompt de sistema.
- Generacion de texto conversacional basica heredada de la base, aunque no es su funcion prevista.
- No soporta vision, audio ni tool calling de forma fiable (el autor advierte de desviaciones hacia tokens de tool call con templates incorrectos).
- Multilingue: no disponible; el alcance declarado es unicamente dictado en ingles.

## Casos de uso

- Postprocesado de dictado en aplicaciones de notas de voz: el modelo recibe la transcripcion ASR y devuelve texto listo para guardar, con puntuacion y numeros normalizados, ejecutandose en local en un Mac sin enviar audio ni texto a la nube.
- Correo y mensajeria dictados: restaura correos, URL e importes en su forma escrita, lo que evita errores al copiar direcciones o cifras dictadas.
- Integracion en el producto ZenVoice: es el caso de uso nativo; la app segmenta dictados largos en trozos alineados por frases antes de pasarlos al modelo, dado que entradas de mas de 300 palabras pueden repetirse.
- Entrada de datos en formularios por voz: normalizacion de fechas, horas y cantidades monetarias a formato escrito para su insercion directa en campos estructurados.
- Herramientas de accesibilidad en macOS: dictado en local para usuarios con movilidad reducida, con latencia de 0,27 s por dictado y 2,17 GB de memoria pico en un M5.
- Prototipado de pipelines de limpieza de texto sobre MLX: util como componente de referencia para comparar calidad frente a los builds de 4 bits y Lite antes de decidir el despliegue.

## Benchmarks y rendimiento

Decodificacion greedy, Apple M5, MLX 0.32.2.

| Suite | Metrica | v3.2 3-bit DWQ | v3.2 4-bit DWQ | v2.2 Lite (1.7B) |
|---|---|---|---|---|
| eval_v500 (500, cortos) | WER / exact | 4,7% / 64,2% | 4,7% / 67,2% | 5,5% / 65,8% |
| eval_v500 | Punct F1 | 0,838 | 0,859 | 0,863 |
| Datos held-out v2.2 (500) | WER / exact | 9,0% / 37,0% | 8,0% / 40,6% | 8,9% / 37,0% |
| Medios, 50-99 palabras (150) | WER | 15,1% | 10,3% | 11,0% |
| Runtime app ZenVoice (eval_v500) | WER / exact | 4,0% / 65,4% | 3,9% / 64,6% | 4,0% / 65,4% |
| Runtime app ZenVoice | s medios por dictado | 0,27 | 0,32 | 0,23 |
| Runtime app ZenVoice | Memoria pico | 2,17 GB | 2,65 GB | 1,39 GB |
| Pesos | | 1,76 GB | 2,26 GB | 1,05 GB |

## Requisitos de hardware

- VRAM/memoria unificada: unos 2,17 GB de pico en runtime segun el benchmark del autor (Apple M5); los pesos ocupan 1,76 GB.
- Plataforma: exclusivamente Apple Silicon mediante MLX; no hay pesos GGUF ni soporte declarado para CUDA.
- GPU recomendadas: Apple M-series (el benchmark usa un M5); no aplica a A100, H100 ni RTX 4090 por la dependencia de MLX.
- Cabe en cualquier Mac con Apple Silicon con memoria unificada suficiente (8 GB en adelante), dado el consumo de unos 2,2 GB.
- Despliegue: `mlx_lm` (funciones `load` y `generate`), con `make_sampler(temp=0.0)` para decodificacion greedy. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- Rendimiento: aproximadamente 58 tok/s de decodificacion en un M5, frente a 47 tok/s del build de 4 bits; 0,27 s de media por dictado en el runtime de la app.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | WER eval_v500 | Pesos | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Kanso Satori 1.0 3-bit DWQ | 4B | no disponible | 4,7% | 1,76 GB | Apache-2.0 | MLX |
| Kanso Satori 1.0 4-bit DWQ | 4B | no disponible | 4,7% | 2,26 GB | Apache-2.0 | MLX |
| Kanso Satori 1.0 bf16 | 4B | no disponible | no disponible | no disponible | Apache-2.0 | MLX/safetensors |
| Kanso Koi 1.0 (Lite, 1.7B) | 1,7B | no disponible | 5,5% | 1,05 GB | Apache-2.0 | MLX |

## Limitaciones y advertencias

- Solo ingles: no se declara soporte de otros idiomas.
- En datos held-out cae al nivel de v2.2 Lite (WER 9,0%, exact 37,0%) y en dictados medios empeora de forma marcada (WER 15,1% frente a 10,3% del 4 bits y 11,0% de Lite).
- Entradas de mas de 300 palabras en una sola pasada pueden repetirse; requiere segmentacion previa alineada por frases.
- Obligatorio usar el `chat_template.jinja` empaquetado y decodificacion greedy; con el template estandar de Qwen3 los builds de 3 bits generan tokens de tool call.
- Riesgo de alucinacion y de alterar el significado si se usa fuera del dominio de limpieza de dictado; el autor recomienda no usarlo como modelo general.
- Restricciones de licencia: Apache-2.0, sin restricciones de uso comercial declaradas; los datos de entrenamiento provienen solo de fuentes MIT, Apache-2.0, CC-BY-4.0 y CC0.
- Dependencia de plataforma: MLX limita el despliegue a Apple Silicon; no hay artefactos para CUDA ni GGUF.
- El recuento de parametros del repo no esta verificado; no deben inferirse tamanos de pesos o VRAM a partir de el.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/BuilderHelm/Kanso-Satori-1.0-3bit
- Modelo base bf16: https://huggingface.co/BuilderHelm/Kanso-Satori-1.0-bf16
- Build de 4 bits: https://huggingface.co/BuilderHelm/Kanso-Satori-1.0
- Organizacion BuilderHelm: https://huggingface.co/BuilderHelm
- Licencia de la base Qwen3-4B-Instruct-2507: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507/blob/main/LICENSE
- ZenVoice, pagina principal: https://getzenvoice.com
- ZenVoice para Mac, descarga: https://getzenvoice.com/download
