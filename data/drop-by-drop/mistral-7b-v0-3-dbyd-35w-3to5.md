# Drop-by-Drop/Mistral-7B-v0.3-DbyD-35W-3to5

## Resumen

Mistral-7B-v0.3-DbyD-35W-3to5 es una version cuantizada del modelo Mistral-7B-v0.3 (Mistral AI) mediante el metodo Drop-by-Drop (DbyD) desarrollado por el autor Drop-by-Drop. Se trata de un checkpoint de precision variable que puede ejecutarse a 3, 4 o 5 bits por peso sin re-cuantizar: las precisiones inferiores son prefijos de las superiores, de modo que un unico archivo permite cambiar de bitwidth en tiempo de ejecucion con `set_bits()`.

El modelo resuelve el problema de tener que mantener checkpoints cuantizados separados para cada nivel de precision. La cuantizacion se basa en 5 codebooks aditivos de 8 bits con grupos de 8 pesos, rotacion Block-Hadamard (bloque 256, signos aleatorios) y calibracion por capas sobre WikiText-2 train (1024 secuencias de 4096 tokens), sin fine-tuning extremo a extremo. El checkpoint ocupa 4,9 GB en el Hub y los pesos completos reportados en metadatos son 4.635.693.056 parametros.

Es relevante porque permite desplegar un LLM de 7B en un unico artefacto y ajustar el compromiso memoria/calidad segun la VRAM disponible, con perdidas de perplejidad acotadas (WikiText-2: 4,95 en FP16 frente a 4,98 a 5 bits, 5,13 a 4 bits y 5,61 a 3 bits). Acompana al articulo "Multi-Bitwidth Quantization for LLMs Using Additive Codebooks", aceptado en ICLR 2027 (arXiv:2606.12876).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Mistral-7B-v0.3) con cuantizacion aditiva DbyD por codebooks |
| Parametros totales | 4.635.693.056 (metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4096 tokens (contexto de evaluacion reportado) |
| Tipos de cuantizacion | 3, 4 y 5 bits por peso (any-precision, un unico checkpoint); 5 codebooks aditivos, codigos de 8 bits, grupos de 8 pesos |
| Idiomas soportados | no disponible (heredados de Mistral-7B-v0.3) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers; carga mediante `hf.dbyd_hf.load_dbyd`) |

## Arquitectura y entrenamiento

El modelo parte de Mistral-7B-v0.3, un transformer decoder-only de 7B parametros con atencion de ventana deslizante y contexto de 4096 tokens. Sobre esos pesos se aplica la cuantizacion Drop-by-Drop: 5 codebooks aditivos con codigos de 8 bits y grupos de 8 pesos, mas una rotacion Block-Hadamard (bloque de 256, signos aleatorios) que reduce valores atipicos antes de cuantizar. La calibracion es por capas sobre WikiText-2 train (1024 secuencias de 4096 tokens) y no hay fine-tuning extremo a extremo tras la cuantizacion.

La innovacion principal es la estructura de prefijos: el nivel de 3 bits es un prefijo del de 4 bits, y este del de 5 bits, de modo que un unico conjunto de pesos codifica las tres precisiones. En tiempo de ejecucion se selecciona el bitwidth con `set_bits()` sin recargar el modelo, lo que permite cambiar de precision segun la memoria disponible o el requisito de calidad. El metodo se describe en el articulo arXiv:2606.12876 (ICLR 2027).

## Capacidades

- Generacion de texto autoregresiva en ingles y otros idiomas heredados del modelo base (no se detalla la lista).
- Razonamiento, codigo y matematicas: capacidades heredadas de Mistral-7B-v0.3; no se publican evaluaciones especificas en la informacion disponible.
- Cambio dinamico de precision (3/4/5 bits) sin re-cuantizar ni recargar pesos.
- Carga y ejecucion mediante la libreria `transformers` y el modulo `hf.dbyd_hf` del repositorio DropByDrop.
- Compatibilidad declarada con text-generation-inference y endpoints compatibles (tags del Hub).
- No se documenta soporte de tool calling, modo thinking, vision, audio ni agentes multi-paso en la informacion proporcionada.

## Casos de uso

- Despliegue con VRAM ajustada: cargar el checkpoint a 3 bits (3,01 bits/peso medidos) para servidores con poca memoria y subir a 4 o 5 bits en el mismo proceso cuando haya margen, sin descargar ni recargar el modelo.
- Servicio de generacion de texto en produccion: usar `text-generation-inference` con el checkpoint a 4 bits como compromiso entre calidad (WikiText-2 5,13) y huella de memoria.
- Experimentacion academica en cuantizacion: reproducir los resultados de perplejidad del articulo (WikiText-2 y C4 a 4096 de contexto) con un unico artefacto y comparar bitwidths.
- Prototipado en GPU consumer: ejecutar el modelo a 3 bits en tarjetas de gama alta con 8-12 GB de VRAM para pruebas de generacion de texto.
- Investigacion sobre precision adaptativa: estudiar el impacto de cambiar de bitwidth en tiempo de ejecucion por capa o por carga de trabajo.
- Evaluacion de calidad frente a cuantizaciones estaticas: comparar DbyD con GPTQ/AWQ a 4 bits usando el mismo modelo base Mistral-7B-v0.3.
- Integracion en pipelines de `transformers`: sustituir una carga estandar de Mistral por `load_dbyd` para obtener control de precision sin cambiar el resto del codigo.

## Benchmarks y rendimiento

Perplejidad del checkpoint (menor es mejor), contexto 4096, segun la model card:

| Precision | Bits/peso medidos | WikiText-2 | C4 |
|---|---|---|---|
| FP16 (base) | 16 | 4,95 | 7,48 |
| 5 bits | 5,01 | 4,98 | 7,54 |
| 4 bits | 4,01 | 5,13 | 7,71 |
| 3 bits | 3,01 | 5,61 | 8,32 |

Los datos proceden de una unica ejecucion; la model card remite al articulo para varianza entre ejecuciones, mas metricas y comparativas con metodos del estado del arte. No se publican resultados de MMLU, HumanEval, GSM8K ni otros benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,8 GB a 3 bits, 3,7 GB a 4 bits y 4,6 GB a 5 bits solo para pesos (calculado a partir de los bits/peso medidos), mas overhead de activaciones y cache KV para contexto de 4096.
- GPU recomendadas: A100, H100 o L40S para servicio en produccion; RTX 4090 (24 GB) para desarrollo y pruebas con margen amplio.
- GPU consumer: cabe en tarjetas de 8-12 GB a 3 o 4 bits; a 5 bits es recomendable 12 GB o mas para contexto largo.
- Opciones de despliegue: `transformers` con el modulo `hf.dbyd_hf` del repositorio GitHub DropByDrop (carga obligatoria para este formato); compatibilidad declarada con text-generation-inference y endpoints compatibles. No se documenta soporte de llama.cpp, Ollama ni vLLM en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precision / formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mistral-7B-v0.3-DbyD-35W-3to5 | 4,64B | 4096 | 3/4/5 bits en un checkpoint (safetensors) | Apache 2.0 | Hugging Face, requiere codigo DbyD |
| Mistral-7B-v0.3 (base) | 7,25B | 32768 | FP16/BF16 (safetensors) | Apache 2.0 | Hugging Face, transformers estandar |
| Cuantizaciones estaticas de Mistral-7B-v0.3 (GPTQ/AWQ a 4 bits) | ~7,25B | 32768 | Un bitwidth fijo por checkpoint | Apache 2.0 | Hugging Face, vLLM/transformers |

La ventaja diferencial de DbyD es un unico artefacto con tres precisiones conmutables; la desventaja es que requiere el codigo de carga especifico del repositorio DropByDrop y la informacion disponible no permite comparar calidad frente a GPTQ/AWQ en los mismos benchmarks.

## Limitaciones y advertencias

- Los resultados de perplejidad proceden de una unica ejecucion; la propia model card remite al articulo para la varianza entre ejecuciones.
- La carga no es estandar de `transformers`: es necesario clonar el repositorio DropByDrop e instalar sus dependencias y usar `hf.dbyd_hf.load_dbyd`; no se documenta integracion con llama.cpp, Ollama o vLLM.
- Riesgo de alucinacion y sesgos heredados de Mistral-7B-v0.3; no se publican evaluaciones de seguridad ni de sesgo en la informacion disponible.
- La lista de idiomas soportados no esta disponible en la ficha; la evaluacion se limita a WikiText-2 y C4 en ingles.
- A 3 bits la perplejidad en WikiText-2 sube de 4,95 a 5,61 (un 13,3 %), por lo que ese nivel debe usarse solo cuando la memoria sea critica.
- El contexto evaluado es 4096 tokens; no se documenta el comportamiento a contextos mayores.
- El checkpoint tiene 4 descargas y 0 likes en el Hub y fue creado en diciembre de 2026; es un artefacto de investigacion con poca validacion comunitaria.
- Licencia Apache 2.0 con los pesos modificados por cuantizacion, igual que el modelo base; no se indican restricciones adicionales para uso comercial.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Drop-by-Drop/Mistral-7B-v0.3-DbyD-35W-3to5
- Modelo base: https://huggingface.co/mistralai/Mistral-7B-v0.3
- Codigo de carga DropByDrop: https://github.com/liza-babaoglu/DropByDrop
- Articulo (arXiv): https://arxiv.org/abs/2606.12876
