# larql/gpt2-medium

## Resumen

`larql/gpt2-medium` es un contenedor VINDEX3 publicado por larql que empaqueta los pesos originales en precisión F32 de GPT-2 medium (355M parametros) de OpenAI, sin modificarlos, junto con la estructura del modelo como un grafo ejecutable e inspeccionable para el runtime LARQL. No es un modelo nuevo ni un ajuste fino: es una recodificacion del checkpoint `openai-community/gpt2-medium` para permitir su ejecucion, inspeccion y captura de intervenciones mediante LQL en CPU, y de forma experimental en GPU de Apple Silicon con lanzamiento de pesos a 16 bits.

El modelo subyacente es un transformer decoder-only de la familia GPT-2, con 355 millones de parametros y licencia MIT, pensado para generacion de texto autoregresiva. Su relevancia aqui es practica: la ficha documenta la disponibilidad del contenedor VINDEX3 para quienes trabajan con LARQL sobre modelos base pequenos, no un avance de calidad de modelado.

La model card indica que es un modelo base sin plantilla de chat, que requiere LARQL v0.7.0 o superior y que la ruta Metal introduce redondeo a 16 bits con un error maximo de log-probabilidad de 4.0e-1 en 300 tokens, manteniendo el token top-1 en todas las posiciones. La fecha de creacion del repositorio es el 24 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (GPT-2 medium), contenedor VINDEX3 para LARQL |
| Parametros totales | 355M |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | Pesos F32 sin modificar; redondeo a 16 bits en la ruta `metal-lowered-f16` |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | Contenedor VINDEX3 (grafo ejecutable e inspeccionable + pesos F32); libreria `larql` |

## Arquitectura y entrenamiento

El contenedor encapsula GPT-2 medium, un transformer decoder-only de 355M parametros con atencion causal y embeddings posicionales aprendidos. La capa adicional es el propio formato VINDEX3: expone la estructura del modelo como un grafo ejecutable e inspeccionable que LARQL puede recorrer para ejecutar el modelo, capturar activaciones o aplicar intervenciones mediante LQL.

Los pesos codificados provienen de `openai-community/gpt2-medium` en el commit `6dcaa7a952f72f9298047fd5137cd6e4f05f41da`, y la model card afirma que son los originales F32 sin modificar. No se documenta en la informacion disponible ningun procedimiento de entrenamiento adicional, ajuste fino, RLHF, DPO ni datos de entrenamiento especificos; los verificables y digests se remiten a `PROVENANCE.md` del repositorio.

## Capacidades

- Generacion de texto autoregresiva (modelo base, sin plantilla de chat).
- Ejecucion local en CPU mediante `larql run` o `larql vindex3 exec`.
- Captura e intervenciones LQL sobre las activaciones del modelo.
- Inspeccion de la estructura interna del modelo a traves del grafo VINDEX3.
- Ejecucion experimental en GPU de Apple Silicon con `--backend metal-lowered-f16` (desde LARQL v0.7.0) y `larql run --metal` (desde LARQL v0.8.0), con redondeo de pesos a 16 bits.
- No se documentan capacidades de tool calling, function calling, agentes, vision, audio ni modo de razonamiento en la informacion disponible.
- Capacidades multilingues: no disponibles en la model card.

## Casos de uso

- Ejecucion local de GPT-2 medium sin GPU: el contenedor permite lanzar el modelo en CPU con `larql run hf://larql/gpt2-medium "The capital of France is"`, adecuado para entornos sin acelerador.
- Inspeccion de pesos y estructura para investigacion: el formato VINDEX3 expone la arquitectura como grafo, lo que facilita analisis de capas, cabezas y representaciones sin reimplementar el loader de GPT-2.
- Intervenciones de interpretabilidad: la captura y aplicacion de intervenciones LQL permite modificar activaciones intermedias para estudiar el efecto en la prediccion siguiente.
- Pruebas y validacion de pipelines LARQL: sirve como modelo de referencia pequeno para verificar el funcionamiento de versiones del runtime (v0.7.0 y posteriores) antes de escalar a modelos mayores.
- Prototipado de completado de texto en entornos de desarrollo: al ser un modelo base de 355M, puede usarse para pruebas internas de completado de frases con baja huella de memoria.
- Comparacion numerica entre ejecucion CPU exacta y ejecucion Metal con redondeo a f16: el contenedor documenta la discrepancia (error maximo de log-probabilidad 4.0e-1 sobre 300 tokens) como referencia para medir el impacto del redondeo en otras cargas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: el repositorio ocupa 1.4 GB y los pesos se almacenan en F32 (355M parametros, aproximadamente 1.4 GB de pesos); la ruta CPU no requiere VRAM.
- GPU recomendadas: no disponible para este contenedor. La unica ruta GPU documentada es Apple Silicon (Metal) con `metal-lowered-f16` o `larql run --metal`.
- GPU de consumo: no se documenta soporte para GPU NVIDIA o AMD en la modelo card; en Apple Silicon funciona con redondeo a 16 bits.
- Opciones de despliegue: runtime LARQL (v0.7.0 o superior), via `larql run` o `larql vindex3 exec`. No se mencionan vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponibles. Se conoce unicamente que sobre 300 tokens el error maximo de log-probabilidad en la ruta Metal f16 es 4.0e-1, con coincidencia del token top-1 en todas las posiciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| larql/gpt2-medium | 355M | no disponible | no disponible | MIT | Contenedor VINDEX3 en Hugging Face, requiere LARQL >= v0.7.0 |
| openai-community/gpt2-medium | 355M | no disponible | no disponible | MIT | Pesos safetensors/PyTorch en Hugging Face, ecosistema transformers |
| Otros formatos de empaquetado de GPT-2 medium (GGUF, Ollama, etc.) | 355M | no disponible | no disponible | MIT | No disponible en la informacion proporcionada |

La diferencia principal frente al checkpoint original no es de calidad ni de arquitectura, sino de formato: el contenedor VINDEX3 anade ejecucion e inspeccion en LARQL con el coste de depender de un runtime especifico.

## Limitaciones y advertencias

- Es un modelo base: no tiene plantilla de chat, por lo que no debe usarse como asistente conversacional sin adaptacion.
- Riesgo de alucinacion propio de GPT-2 medium: un modelo de 355M sin instruccion ni alineamiento puede producir texto plausible pero incorrecto.
- Sesgos conocidos: no se detallan en la informacion proporcionada; el modelo hereda los sesgos del checkpoint original de OpenAI.
- La ruta Metal/f16 introduce error numerico: redondeo a 16 bits con error maximo de log-probabilidad de 4.0e-1 en 300 tokens; la model card recomienda CPU cuando importan probabilidades exactas.
- LARQL v0.7.0 rechaza `--metal` para este modelo; se necesita v0.8.0 o posterior para `larql run --metal`.
- Requiere LARQL v0.7.0 o superior: no es directamente usable con `transformers` salvo que se use el checkpoint base.
- Licencia MIT: permite uso comercial, pero se trata de un reempaquetado de pesos de OpenAI y conviene revisar los terminos del modelo base.
- Idiomas, longitud de contexto y rendimiento real no estan documentados en la informacion disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/larql/gpt2-medium
- Modelo base: https://huggingface.co/openai-community/gpt2-medium
- Formato VINDEX3: https://vindex3.org
- Runtime LARQL: https://github.com/chrishayuk/larql
- Verificacion y digests: PROVENANCE.md del repositorio `larql/gpt2-medium`
