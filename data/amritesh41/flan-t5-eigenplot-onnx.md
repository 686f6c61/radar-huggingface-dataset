# Amritesh41/flan-t5-eigenplot-onnx

## Resumen

Flan-T5-Small EigenPlot Math Translator (ONNX INT8) es un ajuste fino de `google/flan-t5-small` (80 millones de parametros, arquitectura encoder-decoder) realizado por el usuario Amritesh41. El modelo traduce peticiones en ingles coloquial a ecuaciones matematicas estructuradas en JSON que alimentan el motor de representacion grafica EigenPlot, escrito en C++20/WASM. Cubre cinco gramaticas matematicas: funciones explicitas, curvas explicitas multiples, curvas implicitas, ecuaciones polares, campos de pendientes de EDO y campos vectoriales 2D con integrador RK45.

Su relevancia radica en el despliegue extremadamente ligero: los pesos se distribuyen en formato ONNX cuantizado a INT8 de forma dinamica, con un consumo de unos 160-200 MB de RAM y sin necesidad de PyTorch ni CUDA. Esto permite ejecutar inferencia en CPU sobre contenedores gratuitos de 512 MB como Render Free Tier, con latencias de aproximadamente 550-870 ms por peticion en un solo hilo. El prefijo de prompt obligatorio es `translate to eigenplot:`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer seq2seq encoder-decoder (T5) |
| Parametros totales | 80 millones (heredados de `google/flan-t5-small`) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 95 tokens de entrada (truncado segun el codigo de ejemplo del autor); contexto original de T5-small no indicado en la model card |
| Tipos de cuantizacion | INT8 dinamica (`ORTQuantizer`, AVX2) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`encoder_model_quantized.onnx` 34 MB, `decoder_model_quantized.onnx` 56 MB, `decoder_with_past_model_quantized.onnx` 53 MB), `tokenizer.json` |

## Arquitectura y entrenamiento

El modelo parte de `google/flan-t5-small`, un transformer encoder-decoder de tipo T5 con 80 millones de parametros. El ajuste fino se realizo durante 6 epocas con `lr=3e-4`, `fp16` y `batch_size=32` sobre un dataset sintetico de pares "lenguaje natural ingles → JSON de EigenPlot" que cubren funciones explicitas, curvas algebraicas implicitas, ecuaciones polares, campos de pendientes de EDO y campos vectoriales autonomos 2D. No se menciona el numero de ejemplos del dataset ni la composicion exacta del mismo, ni el uso de RLHF o DPO.

Tras el ajuste fino, los pesos se exportaron a ONNX y se cuantizaron dinamicamente a INT8 con `ORTQuantizer` para inferencia en CPU. Una peculiaridad tecnica del vocabulario SentencePiece de T5 es que los caracteres `{`, `}` y `^` se mapean al token `<unk>`, por lo que el autor documenta un postprocesado obligatorio: envolver la salida en llaves y restaurar las potencias (por ejemplo, `x2` → `x^2`, `y2` → `y^2`). La generacion es autorregresiva por decodificacion greedy (`argmax`) con un maximo de 128 tokens nuevos en el ejemplo publicado.

## Capacidades

- Traduccion de texto en ingles a expresiones matematicas para EigenPlot, con salida en JSON (`{"equations": [...], "summary": "..."}`).
- Generacion de funciones explicitas (`y = f(x)`), como `y = ln(x)` a partir de `build a logarithmic graph`.
- Generacion de curvas explicitas multiples, por ejemplo un oscilador armonico amortiguado junto con sus envolventes.
- Generacion de curvas implicitas (`F(x, y) = 0`), como `x^2 + y^2 = 16` para un circulo de radio 4.
- Generacion de ecuaciones polares (`r = f(theta)`), como `r = 5*cos(5*theta)` para una rosa polar de 5 petalos.
- Generacion de campos de pendientes de EDO de primer orden, como `dy/dx = sin(x) - 0.4*y`.
- Generacion de campos vectoriales 2D para retratos de fase (integrador RK45), como `vec(y, -sin(x) - 0.25*y)`.
- Inferencia CPU-only con `onnxruntime` + `tokenizers` + `numpy`.
- No soporta tool calling, agentes, vision, audio ni modo de razonamiento explicito.

## Casos de uso

- Graficacion educativa en el navegador: un alumno escribe "draw a circle of radius 4" y el modelo devuelve `x^2 + y^2 = 16`, que EigenPlot renderiza via WASM. La ventana de 95 tokens y la latencia subsegundo son suficientes para este flujo interactivo.
- Despliegue en contenedores de tier gratuito: con 160-200 MB de RAM y sin dependencias de PyTorch ni CUDA, el modelo cabe en las 512 MB de Render Free Tier, permitiendo una API publica de graficacion sin coste de GPU.
- Generacion automatica de campos de pendientes para docencia de ecuaciones diferenciales: el modelo traduce "plot a differential equation slope field for dy/dx = sin(x) - 0.4*y" a la expresion correspondiente que el motor C++ integra y dibuja.
- Retratos de fase en fisica: prompts como "plot a damped pendulum phase portrait" generan campos vectoriales 2D para visualizar sistemas dinamicos en cursos o demos de laboratorio.
- Prototipado de asistentes de graficacion en editores o cuadernos: el JSON producido puede usarse como capa intermedia entre lenguaje natural y un motor de plot; el prefijo `translate to eigenplot:` delimita la tarea.
- Plataformas de aprendizaje de matematicas sin GPU: integracion en aplicaciones de repaso o deberes que traducen consignas en ingles a curvas polares o explicitas multiples, con postprocesado para restaurar potencias.
- Pruebas de concepto de cuantizacion INT8 en pipeline ONNX: sirve como ejemplo reproducible de exportacion y cuantizacion dinamica de un T5-small para CPU con AVX2.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Los unicos datos de rendimiento proporcionados son la latencia tipica de aproximadamente 550-870 ms por prompt en CPU de un solo hilo y el uso de memoria en tiempo de ejecucion de aproximadamente 160-200 MB de RAM, ambos medidos por el autor.

## Requisitos de hardware

- VRAM/CPU: inferencia solo en CPU; consumo aproximado de 160-200 MB de RAM con `onnxruntime` y pesos INT8 (34 + 56 + 53 MB en disco, unos 0.1 GB de repo).
- GPU: no requerida ni indicada; el ejemplo usa `CPUExecutionProvider`.
- CPU compatible: se recomienda soporte AVX2, requerido por la cuantizacion dinamica documentada.
- Cabe sobradamente en cualquier maquina consumer y en contenedores de 512 MB como Render Free Tier.
- Opciones de despliegue: `onnxruntime` (unico runtime soportado oficialmente), `tokenizers`, `numpy` y `huggingface_hub`. No hay soporte publicado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia: aproximadamente 550-870 ms por prompt en CPU mono-hilo. Throughput no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Observaciones |
|---|---|---|---|---|---|
| Flan-T5-Small EigenPlot ONNX INT8 | 80 M | 95 tokens de entrada en el ejemplo | ONNX INT8 | Apache 2.0 | Especializado en texto→ecuaciones EigenPlot; solo ingles; CPU-only |
| google/flan-t5-small | 80 M | No indicado en la informacion disponible | safetensors/PyTorch | Apache 2.0 | Modelo base generalista; requiere PyTorch; no genera JSON de EigenPlot sin ajuste |
| google/flan-t5-base | 250 M | No indicado en la informacion disponible | safetensors/PyTorch | Apache 2.0 | Mayor capacidad general pero sin ajuste a la tarea de EigenPlot; mas consumo de memoria |

No hay datos de benchmarks publicados para comparar el rendimiento numerico frente a alternativas.

## Limitaciones y advertencias

- Vocabulario SentencePiece de T5: `{`, `}` y `^` se convierten en `<unk>`, lo que obliga a un postprocesado (envolver en llaves y restaurar potencias) para obtener JSON y ecuaciones validos; sin el, las salidas son incorrectas.
- Idioma: entrenado y etiquetado solo para ingles; no hay soporte documentado de otros idiomas, incluido el castellano.
- Alcance estrecho: el modelo solo produce expresiones para las gramaticas de EigenPlot; no es un generador de texto ni de codigo general.
- Truncado de entrada a 95 tokens en el ejemplo, lo que limita peticiones largas o con mucho detalle.
- Riesgo de alucinacion: al estar ajustado sobre datos sinteticos, puede emitir ecuaciones plausibles pero erroneas o JSON malformado; no se documentan evaluaciones de exactitud.
- Dataset sintetico sin tamanos ni composicion publicados, lo que dificulta evaluar cobertura y sesgos.
- Licencia Apache 2.0 heredada de `google/flan-t5-small`: permisiva para uso comercial, pero el modelo base puede arrastrar sesgos del ingles y de Flan-T5.
- No se ha publicado informacion sobre tool calling, agentes ni modo de razonamiento; no asumir estas capacidades en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/Amritesh41/flan-t5-eigenplot-onnx
- Modelo base: https://huggingface.co/google/flan-t5-small
- Repositorio EigenPlot: https://github.com/CodeVoyager3/EigenPlot
