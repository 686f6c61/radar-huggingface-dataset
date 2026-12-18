# garfunkul/vintage-ocr-lightonocr3-0.8b

## Resumen

`garfunkul/vintage-ocr-lightonocr3-0.8b` es un paquete de inferencia para OCR de libros antiguos (pre-1930) construido sobre el modelo base `lightonai/LightOnOCR-3-0.8B` (0,8 mil millones de parametros, licencia Apache-2.0). El autor, garfunkul, publica el verificador original junto con dos cabezas de decodificacion especulativa entrenadas sobre las propias salidas del lector: una cabeza EAGLE-3 (adoptada en produccion) y un borrador por bloques DFlash (medido pero descartado por ser mas lento que la decodificacion plana).

El objetivo es acelerar la transcripcion masiva de paginas escaneadas sin degradar la fidelidad del texto: el paquete incluye la receta de servicio para vLLM 0.35.0 con cuantizacion FP8 de la cache KV, cache SSM en float16, procesamiento multimodal de una imagen por peticion y decodificacion especulativa con `num_speculative_tokens=3`. Segun las mediciones del autor sobre paginas reservadas, la cabeza EAGLE-3 reduce el tiempo por pagina de 0,0420 s a 0,0363 s en una RTX PRO 6000 (factor 1,16), con una tasa de aceptacion del 84-86 % de los tokens propuestos.

Su relevancia practica radica en que documenta un flujo completo de re-OCR a escala de millones de paginas (2,78 M paginas en el pase de matematicas de diciembre de 2026) con numeros de rendimiento, coste por millar de paginas y criterios de control de calidad, algo poco habitual en adaptaciones de modelos OCR pequenos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (base LightOnOCR-3 0.8B) con cabeza de decodificacion especulativa EAGLE-3; el borrador DFlash usa bloques con capas auxiliares 4, 8, 12, 16 y 20 |
| Parametros totales | No disponible para el paquete completo; el modelo base es de 0,8 B (el tamano del repo es de 2,5 GB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 16.384 tokens en la receta de servicio (`--max-model-len 16384`) |
| Tipos de cuantizacion | Cache KV en FP8, cache SSM en float16, `--dtype auto` en pesos; no se detallan otras cuantizaciones de pesos |
| Idiomas soportados | Ingles (en), aleman (de), frances (fr), latin (la) |
| Licencia | Apache-2.0 (modelo base, cabeza EAGLE-3 y borrador DFlash) |
| Formato de pesos | safetensors; cabezas en formato `speculators`; libreria declarada: vLLM |

## Arquitectura y entrenamiento

El verificador es un espejo de `lightonai/LightOnOCR-3-0.8B`, un modelo multimodal de 0,8 B de parametros para transcripcion de imagenes de pagina a Markdown con matematicas en `$…$` y tablas HTML. La receta de servicio usa cache SSM en float16 (`--mamba-ssm-cache-dtype float16`), lo que indica componentes de estado recurrente en el modelo base, y limita el procesamiento multimodal a una imagen por prompt (`--limit-mm-per-prompt '{"image":1}'`).

La cabeza EAGLE-3 se entreno con `vllm-project/speculators` sobre 2.800 volumenes de Internet Archive (8 hojas por volumen a 1.540 px de lado largo, 19.400 paginas en total, libros anteriores a 1930), tomando como objetivos las salidas greedy del propio lector bajo la receta de produccion. Hiperparametros: learning rate 1e-4 y vocabulario del borrador de 32k tokens. El borrador DFlash se inicializo desde `Moonlight556/Qwen3.5-0.8B-DFlash` y se entreno 3 epocas con learning rate 1e-4, bloque de 16 y capas auxiliares en 4, 8, 12, 16 y 20; el autor documenta un desajuste de causalidad corregido mediante `config.native.json` y `e13_native_config.py`. No se detalla el volumen de datos de preentrenamiento del modelo base ni si hubo RLHF o DPO.

## Capacidades

- Transcripcion OCR de imagenes de pagina a Markdown, con matematicas en `$…$` y tablas en HTML.
- Modo transcripcion sin prompt de texto: la unica parte de contenido del mensaje de usuario es la imagen JPEG de la pagina (lado largo de 1.540 px).
- Decodificacion especulativa con cabeza EAGLE-3 (`num_speculative_tokens=3`) y borrador DFlash (`num_speculative_tokens=7`).
- Soporte de plantilla de chat con la opcion `enable_thinking` desactivada en la receta de produccion (etiquetas think del modelo base).
- Multilingue en en, de, fr y la, orientado a libros antiguos.
- Servicio por lotes de alto rendimiento: piscina de 128 hilos, `--max-num-seqs 128`, `temperature 0` y `max_tokens 2500` con detector de bucles (ratio zlib < 0,13).
- No se documentan capacidades de tool calling, agentes, vision general fuera de OCR ni audio.

## Casos de uso

- Digitalizacion masiva de fondos antiguos: el paquete esta disenado para servir paginas desde una piscina de 128 hilos con foco en throughput, no en latencia; en una RTX 5090 la decodificacion plana rinde 0,048-0,054 s por pagina (aproximadamente 67.000 paginas por hora y maquina).
- Re-OCR de corpus matematicos historicos: el modelo emite matematicas en `$…$` y tablas HTML, y se uso como lector principal en un pase de 2,78 M paginas, lo que lo hace adecuado para recuperar formulas de tratados pre-1930.
- Servicio de bajo coste por pagina: el autor estima 0,019-0,023 USD por cada 1.000 paginas en una RTX 5090, util para proyectos de digitalizacion con presupuesto ajustado.
- Enrutado por calidad con revision humana: las celdas dificiles (REVIEW_GOLD, REVIEW2_HARD) presentan una distancia de contenido a la referencia de 6,5-10,6 % frente al 1,8 % en paginas limpias; esas celdas se derivan a un modelo mayor (Chandra 2) y el resto se acepta automaticamente.
- Aceleracion de pipelines existentes de LightOnOCR-3: la cabeza EAGLE-3 se puede acoplar a un servidor vLLM ya desplegado con `--speculative-config` sin cambiar el verificador, con una ganancia medida de 1,16x y solo un 1,1 % de paginas con diferencia superior a 0,10 respecto a la decodificacion plana.
- Procesamiento de libros en aleman, frances y latin: la cobertura de estos cuatro idiomas permite atacar fondos europeos anteriores a 1930 sin modelos adicionales.
- Control de bucles en generacion larga: el detector basado en ratio zlib (< 0,13) y el limite de 2.500 tokens sirven como salvaguarda en produccion para paginas con tablas o formulas repetitivas.

## Benchmarks y rendimiento

Datos medidos por el autor sobre paginas reservadas (segundos por pagina, RTX PRO 6000, receta E9 + E12):

| Decodificador | Slots | RTX PRO 6000 (s/pagina) | Factor vs. plano | Tokens confirmados por paso |
|---|---:|---:|---:|---:|
| Plano, receta E9 (estado fp16, KV FP8) | 256 | 0,0420 | 1,0 | 1 |
| Cabeza EAGLE-3, k=3 | 128 | 0,0363 | 1,16 | 3,5 (84-86 % de tokens del borrador aceptados) |
| Borrador DFlash, 7 borradores | 256 | 0,0535 | 0,79 | 3,3 |

Otras cifras reportadas: en RTX 5090 la decodificacion plana tarda 0,048-0,054 s por pagina (aproximadamente 67.000 paginas por hora, 0,019-0,023 USD por 1.000 paginas). La fidelidad de texto bajo la cabeza EAGLE-3 difiere de la decodificacion plana en mas de 0,10 en el 1,1 % de las paginas, dentro de la banda de ruido por batching. La distancia mediana de contenido a la referencia frontier es del 1,8 % en paginas limpias y del 6,5-10,6 % en celdas dificiles. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el repo ocupa 2,5 GB y la receta usa `--gpu-memory-utilization 0.90`, lo que sugiere que el modelo cabe holgadamente en GPUs de 24 GB o mas.
- GPUs recomendadas segun el autor: RTX 5090 y RTX PRO 6000 con vLLM 0.35.0.
- Cabe en GPU de consumo: si, en RTX 5090 (mediciones directas); no se reportan pruebas en GPUs de gama inferior.
- Opciones de despliegue: vLLM 0.35.0 con `--trust-remote-code`, `--max-num-seqs 128`, `--max-num-batched-tokens 32768`, `--kv-cache-dtype fp8`, `--mamba-ssm-cache-dtype float16`, `--mm-processor-cache-gb 0` y `--speculative-config` para EAGLE-3 o DFlash. No se documentan llama.cpp, Ollama ni TGI.
- Latencia y throughput: 0,0363 s por pagina con EAGLE-3 en RTX PRO 6000 (128 slots); 0,048-0,054 s por pagina en RTX 5090 con decodificacion plana.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento OCR | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `garfunkul/vintage-ocr-lightonocr3-0.8b` | 0,8 B (base) + cabezas | 16.384 | 0,0363 s/pagina (EAGLE-3, RTX PRO 6000); 1,8 % de distancia en paginas limpias | Apache-2.0 | Repo de Hugging Face (el autor indica que el repositorio es privado) |
| `lightonai/LightOnOCR-3-0.8B` | 0,8 B | No disponible | Base del anterior; sin cabeza especulativa | Apache-2.0 | Publico en Hugging Face |
| Chandra 2 | No disponible | No disponible | Se usa como respaldo en celdas dificiles | No disponible | No disponible |
| `Moonlight556/Qwen3.5-0.8B-DFlash` | 0,8 B | No disponible | Usado solo como inicializacion del borrador DFlash | No disponible | Publico en Hugging Face |

## Limitaciones y advertencias

- El paquete no es un modelo nuevo: el verificador es un espejo de LightOnOCR-3 0.8B, por lo que hereda sus sesgos y errores de transcripcion.
- La cabeza EAGLE-3 se entreno con las salidas greedy del propio lector; puede amplificar sus errores sistematicos en lugar de corregirlos.
- El borrador DFlash es mas lento que la decodificacion plana en los tamanos de lote de la flota (0,79x) y el autor lo conserva solo como registro; no debe usarse en produccion.
- La calidad cae en celdas dificiles: 6,5-10,6 % de distancia de contenido frente al 1,8 % en paginas limpias, con derivacion a Chandra 2 en esos casos.
- Cobertura linguistica limitada a en, de, fr y la; no se garantiza el rendimiento en otros idiomas.
- Riesgo de bucles en generaciones largas: la receta exige un detector basado en ratio zlib (< 0,13) y un limite de 2.500 tokens.
- La model card indica que el repositorio es privado, aunque la ficha de Hugging Face es accesible; conviene verificar la disponibilidad real de los pesos antes de integrarlo.
- Requiere `--trust-remote-code` en vLLM, lo que implica ejecutar codigo del repositorio.
- No hay resultados de benchmarks estandar publicados, por lo que la evaluacion comparativa se limita a las metricas internas del autor.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/garfunkul/vintage-ocr-lightonocr3-0.8b
- Modelo base: https://huggingface.co/lightonai/LightOnOCR-3-0.8B
- Borrador usado para inicializar DFlash: https://huggingface.co/Moonlight556/Qwen3.5-0.8B-DFlash
- Entrenador de cabezas especulativas: `vllm-project/speculators` (repositorio de GitHub; URL no proporcionada en la informacion disponible)
- Resultados internos citados en la model card: `writeup/paper/results/ocr_profile/README.md`, secciones E9, E12 y E13 (repositorio de investigacion no publico; URL no disponible)
