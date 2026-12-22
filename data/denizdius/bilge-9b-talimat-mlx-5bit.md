# DenizDius/Bilge-9B-Talimat-MLX-5bit

## Resumen

Bilge-9B-Talimat-MLX-5bit es la version cuantizada a 5 bits en formato MLX del modelo Bilge-9B-Talimat v1.8, un modelo de lenguaje de 9.000 millones de parametros ajustado para instrucciones y conversacion en turco e ingles. Lo publica el usuario DenizDius como fine-tune independiente sobre el modelo base BILGEM-AI/Bilge-9B-base, desarrollado por TUBITAK BILGEM, y no constituye una publicacion oficial de dicho organismo.

La relevancia de esta variante concreta reside en su optimizacion para Apple Silicon: emplea cuantizacion de 5 bits con tamano de grupo 64 (5,5 bits por peso), lo que reduce el repositorio a unos 6,2 GB y permite ejecutar el modelo en Macs con 16 GB de memoria unificada. El autor justifica la eleccion de 5 bits frente a 4 bits con un experimento en el que las variantes de 4 bits degradaban el comportamiento multilingue (respondian en turco a preguntas formuladas en ingles), mientras que la de 5 bits mantenia el comportamiento del modelo en BF16.

El modelo soporta generacion de texto, razonamiento mediante un modo de pensamiento activado con la etiqueta `/think`, y llamadas a herramientas (tool calling). Esta pensado para despliegue local en entornos macOS con `mlx-lm` o LM Studio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3, segun los tags del repositorio) |
| Parametros totales | 9.000 millones (segun el nombre del modelo; recuento no verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MLX 5-bit, tamano de grupo 64 (5,5 bits por peso); el modelo base dispone de variantes BF16, 4-bit, 8-bit y mixta 4/6-bit |
| Idiomas soportados | Turco (tr) e ingles (en) |
| Licencia | Bilge Community License 1.0 (identificador `other`) |
| Formato de pesos | MLX (safetensors), libreria `mlx` |

## Arquitectura y entrenamiento

El modelo deriva de la familia Qwen3, segun los tags del repositorio, y se distribuye como un fine-tune de instrucciones y chat sobre BILGEM-AI/Bilge-9B-base de TUBITAK BILGEM. La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en el ajuste de Bilge-9B-Talimat v1.8.

La innovacion tecnica destacable de esta variante es la cuantizacion MLX de 5 bits con grupo de 64, que el autor selecciona tras medir el comportamiento multilingue de distintas precisiones. En una prueba con 15 preguntas en ingles con modo de pensamiento (decodificacion greedy), el modelo BF16 respondio en turco en 0 de 15 casos; las variantes de 4 bits respondieron en turco en 13 de 15 (grupo 64) y 2 de 15 (grupo 32), la mixta 4/6 bits en 12 de 15, y tanto la de 5 bits como la de 8 bits en 0 de 15. Segun el autor, la identidad del modelo, las llamadas a herramientas (el modo de pensamiento se desactiva cuando se proporcionan herramientas) y las matematicas con modo de pensamiento se comportan igual que en el modelo a precision completa.

## Capacidades

- Generacion de texto conversacional en turco e ingles, con plantilla de chat aplicable mediante `apply_chat_template`.
- Razonamiento en modo de pensamiento, activado anadiendo la etiqueta `/think` al mensaje del usuario.
- Llamadas a herramientas (tool calling); el modo de pensamiento se desactiva automaticamente cuando se pasan herramientas.
- Resolucion de problemas matematicos con el modo de pensamiento activado.
- Mantenimiento de la identidad del modelo y del idioma de respuesta equivalente al modelo en BF16, segun las pruebas del autor.
- Ejecucion local en Apple Silicon mediante `mlx-lm` y LM Studio (motor MLX).

## Casos de uso

- Asistente conversacional local en turco para usuarios de Mac: el modelo se ejecuta integramente en un equipo con 16 GB de memoria unificada gracias a sus 6,2 GB de pesos, sin necesidad de conexion a servicios en la nube ni GPU dedicada.
- Razonamiento paso a paso en tareas de matematicas y analisis: el modo de pensamiento activado con `/think` permite obtener cadenas de razonamiento antes de la respuesta final, util en entornos educativos o de analisis tecnico en turco.
- Agentes con acceso a herramientas: el soporte de tool calling permite integrar el modelo en flujos donde debe invocar funciones externas (consultas a APIs, calculos, recuperacion de datos), con el modo de pensamiento desactivado automaticamente para reducir latencia.
- Prototipado de aplicaciones de chat en macOS: mediante `mlx_lm.chat` o LM Studio se puede validar rapidamente una experiencia conversacional en turco antes de invertir en infraestructura de servidor.
- Procesamiento de documentos y preguntas en turco en estaciones de trabajo individuales: investigadores y desarrolladores turcohablantes pueden analizar textos y formular preguntas sin enviar datos a terceros.
- Evaluacion y ajuste de modelos: al ser un fine-tune independiente con licencia comunitaria, sirve como base para experimentos de cuantizacion o ajuste adicional en el ecosistema MLX.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. El autor solo reporta mediciones propias de comportamiento multilingue y de rendimiento en hardware:

| Prueba | Resultado |
|---|---|
| Preguntas en ingles con `/think` respondidas en turco (15 prompts, greedy) | 0/15 (BF16: 0/15; 4-bit grupo 64: 13/15; 4-bit grupo 32: 2/15; mixta 4/6-bit: 12/15; 8-bit: 0/15) |
| Velocidad en M2 MacBook Air (16 GB) | Aproximadamente 15 tokens/s |
| Memoria pico en M2 MacBook Air (16 GB) | 6,4 GB |

## Requisitos de hardware

- VRAM/memoria unificada estimada: unos 6,2 GB de pesos; el autor indica 6,4 GB de memoria pico en un M2 MacBook Air de 16 GB.
- Hardware recomendado: Macs con Apple Silicon (M1, M2, M3 o M4) y al menos 16 GB de memoria unificada.
- No esta pensado para GPU NVIDIA ni CUDA; el formato MLX es especifico de Apple Silicon.
- Opciones de despliegue: `mlx-lm` (linea de comandos con `mlx_lm.chat` y API de Python `load`/`generate`) y LM Studio con el motor MLX.
- Ajustes recomendados de muestreo: temperatura 0,6, top-p 0,9, penalizacion de repeticion desactivada (1,0); para respuestas largas con modo de pensamiento, `presence_penalty` de 0,5.
- Rendimiento estimado: aproximadamente 15 tokens/s en un M2 MacBook Air de 16 GB, segun el autor.

## Comparativa con modelos similares

| Modelo | Parametros | Cuantizacion/tamano | Idiomas | Licencia | Plataforma |
|---|---|---|---|---|---|
| Bilge-9B-Talimat-MLX-5bit (este) | 9.000 millones | MLX 5-bit, 6,2 GB | tr, en | Bilge Community 1.0 | Apple Silicon (MLX) |
| Bilge-9B-Talimat (base, BF16) | 9.000 millones | BF16, 18 GB | tr, en | Bilge Community 1.0 | Multiplataforma |
| Bilge-9B-Talimat MLX 4-bit (grupo 64) | 9.000 millones | MLX 4-bit, 5,1 GB | tr, en | Bilge Community 1.0 | Apple Silicon (MLX) |
| Bilge-9B-Talimat MLX 8-bit | 9.000 millones | MLX 8-bit, 9,6 GB | tr, en | Bilge Community 1.0 | Apple Silicon (MLX) |

No se dispone de informacion sobre modelos comparables de otros desarrolladores en la documentacion proporcionada.

## Limitaciones y advertencias

- Es un fine-tune independiente de DenizDius sobre BILGEM-AI/Bilge-9B-base; no es una publicacion oficial de TUBITAK BILGEM.
- La licencia Bilge Community License 1.0 es de tipo comunitario y no equivale a una licencia permisiva estandar; deben revisarse los archivos LICENSE, NOTICE y TRADEMARK.md antes de cualquier uso comercial.
- El modelo solo declara soporte para turco e ingles; el rendimiento en otros idiomas no esta documentado.
- Las cuantizaciones de 4 bits del mismo modelo muestran degradacion multilingue (respuestas en turco a preguntas en ingles), por lo que esta variante de 5 bits es la minima recomendada para mantener el comportamiento del modelo BF16.
- El formato MLX limita el despliegue a hardware Apple Silicon; no es directamente utilizable en GPU NVIDIA ni en servidores x86 convencionales.
- No hay datos publicados de benchmarks estandar, longitud de contexto ni evaluaciones de sesgo o alucinacion.
- El recuento de parametros no esta verificado y procede del nombre del modelo.
- El modo de pensamiento se desactiva cuando se proporcionan herramientas, lo que puede reducir la calidad de razonamiento en flujos de tool calling.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/DenizDius/Bilge-9B-Talimat-MLX-5bit
- Modelo base (fine-tune): https://huggingface.co/DenizDius/Bilge-9B-Talimat
- Modelo base original: https://huggingface.co/BILGEM-AI/Bilge-9B-base
- Proyecto MLX: https://github.com/ml-explore/mlx
