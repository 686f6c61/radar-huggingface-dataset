# August0112/Zero-backpropagation-500m-1.0

## Resumen

Zero-backpropagation-500m 1.0 es un modelo de generacion de texto en ingles orientado a conversacion, aritmetica basica y ficcion corta, publicado por el usuario August0112 en Hugging Face. El nombre "500m" es el nombre de la familia y no corresponde a un recuento real de parametros: la model card indica explicitamente que la version 1.0 no contiene 500 millones de parametros independientes, sino 1.532.622 coeficientes y conexiones de registro, con 44.913.738 "slots" de almacenamiento del modelo (incluyendo enrutamiento y metadatos).

Su rasgo diferencial es el enfoque de "zero backpropagation": el autor no documenta el metodo de entrenamiento en detalle, pero el nombre sugiere un esquema de ajuste sin retropropagacion clasica. El modelo se distribuye como una aplicacion ejecutable para Windows x64 (68,7 MB) que incluye los pesos en un archivo NPZ de 51,6 MB, con runtime propio (terminal, ventana de escritorio e interfaz JSON Lines) y soporte opcional de GPU via OpenCL en una AMD Radeon AI PRO R9700.

Es relevante como ejemplo de modelo pequeno, completamente offline y con runtime cerrado, pensado para ejecutarse en un PC Windows sin Python ni claves de API. La limitacion principal es que no es compatible con ecosistemas estandar (Transformers, GGUF, llama.cpp, vLLM), y su rendimiento en tareas de comprension y razonamiento es bajo comparado con modelos del mismo orden de magnitud.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo con "register connections" y enrutamiento; no se especifica si es transformer, MoE o hibrido) |
| Parametros totales | 1.532.622 coeficientes y conexiones de registro; 44.913.738 slots de almacenamiento (incluyendo enrutamiento y metadatos). El nombre "500m" es la familia, no el recuento real |
| Parametros activos | No disponible |
| Longitud de contexto | 8.192 tokens del tokenizador por mensaje (limite de entrada de la aplicacion; la memoria de sesion es local al chat en ejecucion) |
| Tipos de cuantizacion | No disponible (pesos en NPZ propietario; no se documenta cuantizacion) |
| Idiomas soportados | Ingles |
| Licencia | No disponible |
| Formato de pesos | NPZ (51,6 MB), cargable solo con el runtime propio; no compatible con Transformers ni GGUF |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna. Indica que el modelo usa "register connections" y enrutamiento, y que el paquete completo ocupa 44.913.738 slots de almacenamiento, una medida que el autor diferencia explicitamente de un recuento de parametros densos. No se especifica si se trata de un transformer, un modelo MoE, una arquitectura hibril o un esquema SSM, ni se documenta el mecanismo exacto de "zero backpropagation".

Tampoco se publican datos sobre el corpus de entrenamiento (numero de tokens, composicion, procesos de RLHF o DPO). Lo unico que se menciona es que la evaluacion se realizo sobre el modelo subyacente antes de cambiar el nombre publico y la autodescripcion corta, y que los pesos numericos coinciden con la build evaluada. La aplicacion empaquetada reprodujo las 18 respuestas de ejemplo.

## Capacidades

- Generacion de texto en ingles con modo conversacional multi-turno dentro de una sesion.
- Aritmetica basica y completado de series numericas: la model card muestra ejemplos como `(16 - 4) * 9` y frases numericas incompletas.
- Traza de calculo opcional: el comando `:think on` muestra u oculta los pasos de calculo disponibles y `:why` repite la ultima traza (equivalente a un modo de razonamiento visible, aunque no todas las respuestas tienen traza).
- Ficcion corta y continuidad narrativa: cuentos, continuaciones y preguntas sobre detalles previos de la historia.
- Correccion explicita de contexto: el ejemplo de cuatro turnos muestra que el modelo maneja correcciones directas ("Actually my backpack is in the science lab") mejor que referencias indirectas.
- Planificacion sencilla de proyectos: el ejemplo "I want to build a robot for the garden" con seguimientos "Why?" y "Next.".
- Interfaz JSON Lines para integracion programatica: una linea por mensaje, un objeto JSON por respuesta con los campos `content` y `reasoning_content`.
- Ejecucion completamente offline tras la descarga; no requiere Python, cuenta ni clave de API.
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni capacidades multilingues mas alla del ingles.

## Casos de uso

- Chat offline en equipos Windows sin conectividad: el ejecutable incluye el modelo y funciona tras desconectarse de internet, util en entornos aislados o con requisitos de privacidad estrictos donde no se puede enviar texto a la nube.
- Asistente de aritmetica elemental en escritorio: para operaciones como `(16 - 4) * 9` o completar frases numericas, con la opcion `:think on` para inspeccionar los pasos de calculo mediante `:why`.
- Generacion y continuacion de ficcion corta: el modelo mantiene continuidad narrativa dentro de una sesion (por ejemplo, un cuento sobre un buho llamado Cedar y su secuela), adecuado para prototipos de escritura asistida local.
- Correccion de contexto en conversaciones: el ejemplo de cuatro turnos demuestra que puede actualizar un dato explicito ("mi mochila esta en el laboratorio de ciencias") y responder preguntas sobre el estado actual y el original.
- Integracion en scripts y pipelines mediante JSON Lines: el modo `--json` emite un objeto por respuesta en stdout y el estado del runtime en stderr, lo que permite consumirlo desde herramientas que no hablan HTTP.
- Planificacion guiada de proyectos sencillos: preguntas encadenadas ("Why?", "Next.") sobre una idea inicial, util como borrador de plan en un flujo local.
- Evaluacion de tecnicas de entrenamiento sin retropropagacion: investigadores interesados en esquemas alternativos de ajuste pueden usar el modelo y su runtime como referencia reproducible en Windows.

## Benchmarks y rendimiento

Resultados locales publicados en la model card para el modelo subyacente:

| Tarea | Correctas | Precision |
|---|---:|---:|
| ArithMark-3, completado numerico abierto | 723 / 1.000 | 72,3 % |
| SVAMP, pregunta directa | 359 / 1.000 | 35,9 % |
| SVAMP, pregunta y etiquetas de respuesta | 70 / 200 | 35,0 % |
| LAMBADA ingles, ultima palabra | 61 / 200 | 30,5 % |
| Pruebas de estres de aritmetica y razonamiento del proyecto | 160 / 160 | 100 % |

El autor advierte que el 72,3 % solo aplica al formato concreto de ArithMark-3 (pasajes cortados hasta la respuesta ausente) y que no hay puntuacion publicada en GSM8K. En problemas verbales directos (SVAMP) acierta aproximadamente uno de cada tres. Las pruebas de estres del proyecto son internas y no comparables con benchmarks publicos.

## Requisitos de hardware

- VRAM estimada: no disponible; el modelo pesa 51,6 MB en NPZ y el ejecutable completo 68,7 MB, por lo que la huella es minima.
- GPU recomendadas: el modo por defecto comprueba la presencia de una AMD Radeon AI PRO R9700 con OpenCL y puede usar esa GPU para operaciones seleccionadas. Otras GPU no han sido verificadas.
- CPU: funciona en CPU; la aplicacion limita su proceso de Windows a dos procesadores logicos.
- Cabe en cualquier GPU de consumo, aunque solo la R9700 esta verificada para aceleracion.
- Despliegue: exclusivamente mediante el runtime propio (ejecutable Windows x64 con modos terminal, ventana y JSON Lines). No hay soporte para vLLM, llama.cpp, Ollama ni TGI; el NPZ no se puede cargar en runners estandar.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / runtime | Notas |
|---|---|---|---|---|---|
| Zero-backpropagation-500m 1.0 | 1.532.622 coeficientes (44,9 M slots) | 8.192 tokens por mensaje | No disponible | NPZ + runtime propio Windows | Solo ingles, offline, sin ecosistema estandar |
| SmolLM2-135M | 135 M | 8.192 tokens | Apache 2.0 | safetensors, GGUF, Transformers | Ecosistema amplio, multilingue parcial |
| Qwen2.5-0.5B | 494 M | 32.768 tokens | Apache 2.0 (mayoria de variantes) | safetensors, GGUF, Transformers | Multilingue, tool calling, amplio soporte |
| TinyLlama-1.1B | 1.100 M | 2.048 tokens | Apache 2.0 | safetensors, GGUF, Transformers | Ingles, base para fine-tuning |

La comparativa es orientativa: los tres alternativos son modelos densos con pesos abiertos y soporte en llama.cpp, vLLM y Ollama, mientras que este modelo solo se ejecuta con su aplicacion propietaria. No hay datos de benchmarks comparables directamente entre ellos en la informacion disponible.

## Limitaciones y advertencias

- El nombre "500m" no refleja el numero real de parametros; la model card lo aclara explicitamente.
- El limite de 8.192 tokens por mensaje describe cuanto texto acepta la aplicacion, pero el autor advierte que el recuerdo y la comprension pueden fallar con textos mucho mas cortos.
- Rendimiento bajo en comprension: 30,5 % en LAMBADA y alrededor del 35 % en SVAMP.
- Maneja mejor correcciones explicitas que referencias indirectas, segun la propia model card.
- Solo ingles; no se documentan capacidades multilingues.
- Licencia no disponible: no se puede confirmar el uso comercial ni la redistribucion.
- El ejecutable de Windows es unsigned; el autor recomienda verificar el SHA-256 publicado antes de abrirlo.
- Los pesos en NPZ son especificos de la aplicacion y no se pueden cargar en Transformers ni en runners GGUF, lo que impide integrarlo en infraestructura estandar.
- La memoria de sesion es local al proceso y se pierde al salir o al ejecutar `:new`; no hay persistencia documentada.
- Solo se ha verificado aceleracion GPU en una AMD Radeon AI PRO R9700; en otras GPU el comportamiento no esta garantizado.
- No se documenta el metodo de entrenamiento ni el corpus, lo que dificulta evaluar sesgos y riesgos de alucinacion de forma sistematica.
- La fecha de creacion del repositorio (2026-12-18) y el hecho de tener 0 descargas y 0 likes indican que es un lanzamiento sin validacion externa de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/August0112/Zero-backpropagation-500m-1.0
- Descarga Windows x64 (ZIP): https://huggingface.co/August0112/Zero-backpropagation-500m-1.0/resolve/main/Zero-backpropagation-500m-1.0-Windows-x64.zip?download=true
- Pesos NPZ independientes: https://huggingface.co/August0112/Zero-backpropagation-500m-1.0/resolve/main/Zero-backpropagation-500m-1.0.npz?download=true
- Ejemplos (18 turnos): https://huggingface.co/August0112/Zero-backpropagation-500m-1.0/blob/main/EXAMPLES.md
- Hashes SHA-256: https://huggingface.co/August0112/Zero-backpropagation-500m-1.0/blob/main/SHA256SUMS.txt
- Dataset ArithMark-3: https://huggingface.co/datasets/AxiomicLabs/Arithmark-3.0
