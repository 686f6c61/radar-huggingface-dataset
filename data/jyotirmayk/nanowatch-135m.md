# jyotirmayk/NanoWatch-135M

## Resumen

NanoWatch-135M es un ajuste fino (fine-tune) completo de SmolLM2-135M-Instruct, desarrollado por el usuario jyotirmayk, especializado en generar interfaces de usuario para Apple Watch escritas en OpenUI Lang a partir de peticiones breves en lenguaje natural. El modelo transforma una instrucción corta (por ejemplo, "temporizador de te para 4 minutos") en una pantalla declarativa compuesta por componentes como Stack, Text, Timer, Counter o Checklist, que una app nativa en SwiftUI renderiza mientras el texto se genera en streaming.

La relevancia del modelo reside en su enfoque extremo hacia la inferencia en dispositivo: con 134,5 millones de parámetros y una cuantización Q5_K_M de 112 MB, se ejecuta de forma totalmente offline en un Apple Watch Series 6 de 2020, con 30,5 tokens por segundo, primer renderizado en 1,2 segundos y un pico de memoria de 87,3 MB. Incluye una gramática GBNF para llama.cpp que restringe la salida a pantallas sintácticamente válidas, y su licencia Apache 2.0 permite uso comercial sin restricciones adicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de SmolLM2-135M-Instruct), 30 capas |
| Parametros totales | 134.515.008 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 512 tokens; longitud de salida recomendada de 128 tokens |
| Tipos de cuantizacion | Q4_K_M, Q5_K_M, Q8_0, F16 (GGUF); pesos en precision completa en safetensors |
| Idiomas soportados | Ingles unicamente |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (Transformers/MLX) y GGUF (llama.cpp, recomendado Q5_K_M) |

## Arquitectura y entrenamiento

NanoWatch-135M parte de SmolLM2-135M-Instruct, un transformer decoder-only de 30 capas y 134,5M de parametros, y aplica un fine-tune completo de todos los pesos (106,2M de 134,5M actualizados) durante 3.600 pasos con batch de 8, aproximadamente 20 minutos en un Mac M4 con MLX. El dataset consta de 10.897 ejemplos de entrenamiento, 300 de validacion y 300 de prueba, todos generados por plantillas del propio repositorio sin intervencion de otros modelos de lenguaje; los conjuntos no comparten familias de ejemplos.

La innovacion tecnica principal es la combinacion de un modelo extremadamente pequeno con una gramatica GBNF (`openui.gbnf`) que restringe la decodificacion a pantallas validas segun el esquema de componentes definido en `components.json`. El prompt de sistema recomendado es "Write OpenUI Lang for Apple Watch." con decodificacion greedy (temperatura 0). El modelo escribe 13 componentes: Stack, Row, Text, Timer, Counter, Checklist, Stopwatch, Progress, Metric, IntervalTimer, Toggle, Button y Unsupported.

## Capacidades

- Generacion de codigo declarativo en OpenUI Lang a partir de peticiones breves en ingles.
- Mapeo de intenciones a componentes especificos: temporizadores, contadores, listas de verificacion, cronometros, metricas y progreso.
- Salida restringida sintacticamente mediante gramatica GBNF, garantizando pantallas bien formadas.
- Streaming token a token compatible con renderizado incremental en SwiftUI.
- Inferencia completamente offline en dispositivo, sin dependencia de red.
- Capacidad de marcar como `Unsupported` las peticiones que no puede construir.
- No soporta tool calling generico, agentes multi-paso ni capacidades multimodales.

## Casos de uso

- Entrenamiento en muñeca sin conexion: el modelo convierte ordenes habladas o dictadas en pantallas nativas de Apple Watch sin enviar datos a la nube, gracias a sus 112 MB en Q5 y su pico de memoria de 87,3 MB.
- Temporizadores y cronometros rapidos: peticiones como "temporizador de te para 4 minutos" se traducen en un componente Timer con el valor correcto, con primer renderizado en 1,2 segundos.
- Listas de verificacion en pantalla: "checklist: llaves, cartera, movil" genera un componente Checklist con los elementos indicados, util para rutinas diarias.
- Registro de entrenamiento: "track bicep workout, three sets, 10 repetitions" produce contadores de series y repeticiones en Stack, adecuado para apps de gimnasio sin backend.
- Generacion de interfaces para apps de salud: el modelo puede construir pantallas de Metric y Progress para visualizar pasos, frecuencia cardiaca o progreso de objetivos.
- Prototipado rapido de UI en OpenUI Lang: desarrolladores pueden usar el modelo en un Mac con llama.cpp o Transformers para generar borradores de pantallas antes de codificarlas en SwiftUI.
- Integracion en pipelines de generacion de UI: la gramatica GBNF asegura que toda salida sea parseable, lo que permite encadenar el modelo con renderizadores automaticos sin validacion adicional.

## Benchmarks y rendimiento

Los resultados publicados en la model card miden el exito completo de la pantalla (componentes, valores y disposicion) usando la gramatica en todos los casos. `test` son 300 peticiones generadas por plantillas; `realistic` son 50 peticiones escritas a mano.

| Modelo | Pantalla valida | Exito en test | Exito en realistic |
|---|---|---|---|
| SmolLM2-135M base, Q4 | 23,3% | 0,3% | 0% |
| NanoWatch, precision completa | 100% | 87,0% | 70% |
| NanoWatch, Q8 | 100% | 86,7% | 66% |
| NanoWatch, Q5 | 100% | 86,0% | 66% |
| NanoWatch, Q4 | 100% | 81,0% | 68% |

Rendimiento en Apple Watch Series 6 (build Release, Q5, gramatica activada, media de 5 peticiones): 30,5 tokens/s, primera UI en 1,2 s, UI completa en 2,1 s, pico de memoria de 87,3 MB, carga del modelo en 0,8 s y 5 de 5 pantallas validas.

## Requisitos de hardware

- VRAM/RAM para inferencia: aproximadamente 112 MB en Q5_K_M, 130-160 MB en Q8_0 y 270 MB en F16, mas el overhead del runtime.
- GPU recomendadas: no requiere GPU; el caso de uso principal es CPU/NPU en Apple Watch Series 6 y superiores.
- Cabe en cualquier GPU de consumo (RTX 3060, RTX 4090, etc.) con margen amplio, y tambien en Raspberry Pi o moviles.
- Opciones de despliegue: llama.cpp (recomendado, con `--grammar-file openui.gbnf`), Ollama, Transformers, MLX y text-generation-inference (etiqueta endpoints_compatible).
- Latencia y throughput: 30,5 tokens/s en Apple Watch Series 6 con Q5; en hardware de escritorio el throughput sera muy superior, aunque no se publican cifras concretas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NanoWatch-135M | 134,5M | 512 | Generacion de UI OpenUI para Apple Watch | Apache 2.0 | Hugging Face y GitHub |
| SmolLM2-135M-Instruct | 134,5M | 8.192 (segun documentacion del base) | Chat general en ingles | Apache 2.0 | Hugging Face |
| SmolLM2-360M-Instruct | 360M | 8.192 (segun documentacion del base) | Chat general en ingles | Apache 2.0 | Hugging Face |

Frente al SmolLM2-135M-Instruct original, NanoWatch sacrifica generalidad conversacional y reduce el contexto a 512 tokens a cambio de una tasa de exito del 86% en la generacion de pantallas validas (frente al 0,3% del base en Q4). SmolLM2-360M-Instruct ofrece mas capacidad general pero no esta especializado en OpenUI ni cabe con la misma holgura en un reloj.

## Limitaciones y advertencias

- La gramatica garantiza la forma, no el significado: "Boil eggs, six and a half minutes" produce el temporizador correcto de 6:30 pero ademas uno extra de 6:00.
- La modificacion de pantallas existentes es la habilidad mas debil: 63% en `test` y 40% en `realistic`.
- El manejo de numeros expresados en palabras es debil (80% en `test`); conviene verificar temporizadores antes de confiar en ellos.
- Las peticiones de `test` provienen de las mismas plantillas que el entrenamiento, por lo que inflan los resultados; `realistic` (50 peticiones) es mas representativo pero con alta varianza estadistica.
- Solo soporta ingles; no hay capacidades multilingues.
- Contexto muy limitado (512 tokens), insuficiente para conversaciones largas o entradas extensas.
- Riesgo de alucinacion en valores numericos y en la seleccion de componentes ante peticiones ambiguas.
- Licencia Apache 2.0 sin restricciones comerciales, pero el modelo base impone sus propios terminos (tambien Apache 2.0).

## Enlaces

- Hugging Face: https://huggingface.co/jyotirmayk/NanoWatch-135M
- Repositorio GitHub (codigo, app Watch y renderer): https://github.com/madebyjyotirmay/nanowatch
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM2-135M-Instruct
