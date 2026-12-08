# lazymazy733/solvra-onnx

## Resumen

Solvra (web build) es una compilacion en formato ONNX de un ajuste fino (fine-tuning) sobre Qwen2.5-1.5B-Instruct, publicada por el usuario lazymazy733 en Hugging Face. Su proposito declarado es la ejecucion en el navegador mediante Transformers.js, lo que la situa en la categoria de modelos pequenos orientados a inferencia local en cliente (WebGPU/WASM) sin necesidad de backend. El repositorio ocupa 3,5 GB, un tamano coherente con un modelo de aproximadamente 1.500 millones de parametros exportado a ONNX con varias precisiones (incluyendo pesos en fp32 y fp16).

La relevancia de esta publicacion es practica mas que cientifica: demuestra el flujo de trabajo de convertir un modelo de la familia Qwen2.5 a ONNX y desplegarlo en el navegador. Sin embargo, la informacion publica es minima: no hay model card detallada, no se especifican los datos de entrenamiento del ajuste fino, no se documentan benchmarks y la licencia aparece como "no disponible" en los metadatos, aunque el autor indica que el modelo base es Apache-2.0.

Se trata, por tanto, de un artefacto de despliegue mas que de un modelo con documentacion tecnica completa. Cualquier evaluacion rigurosa debe remitirse al modelo base Qwen2.5-1.5B-Instruct y tratar las capacidades especificas del ajuste fino "Solvra" como no verificadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de Qwen2.5), exportada a ONNX |
| Parametros totales | Aproximadamente 1.500 millones (heredados de Qwen2.5-1.5B-Instruct) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (el modelo base Qwen2.5-1.5B-Instruct soporta hasta 32.768 tokens, pero no se confirma para este build) |
| Tipos de cuantizacion | No disponible; el tamano del repo (3,5 GB) sugiere varias precisiones ONNX (fp32/fp16), sin confirmacion oficial |
| Idiomas soportados | No disponible (el modelo base es multilingue, pero no se documenta el alcance tras el ajuste fino) |
| Licencia | No disponible en los metadatos; el autor declara que el modelo base es Apache-2.0 |
| Formato de pesos | ONNX (orientado a Transformers.js) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen2.5-1.5B-Instruct: un transformer decoder-only denso con atencion causal estandar, normalizacion RMSNorm, activacion SwiGLU y embeddings de tokens compartidos con la cabeza de salida. Sobre esa base, el autor ha aplicado un ajuste fino cuyo dataset, numero de tokens, metodo (SFT, DPO u otro) y objetivos no se documentan en la informacion disponible.

El unico detalle tecnico declarado es la exportacion a ONNX para su uso con Transformers.js en el navegador, lo que implica grafo estatico y operadores compatibles con ONNX Runtime Web. No se especifican optimizaciones adicionales como decodificacion especulativa, atencion lineal ni cuantizacion int8/int4. Tampoco se indica si el ajuste fino incluyo RLHF o preferencias. Toda la informacion sobre entrenamiento del modelo base (Qwen2.5) procede de la documentacion publica de Alibaba, no de este repositorio.

## Capacidades

- Generacion de texto conversacional en formato instruct, heredada de Qwen2.5-1.5B-Instruct.
- Razonamiento basico y respuesta a preguntas de conocimiento general, limitado por el tamano de 1,5B parametros.
- Generacion de codigo y matematicas a nivel introductorio, sin garantias de calidad en tareas complejas.
- Soporte de tool calling y function calling: probable por herencia del modelo base, pero no verificado en este build ONNX.
- Capacidades multilingues: no documentadas para este ajuste fino.
- Ejecucion en navegador mediante Transformers.js (WebGPU o WASM), que es la capacidad diferencial del artefacto.
- No se documentan modos especiales como thinking mode, vision ni audio.

## Casos de uso

- Demos interactivas en navegador: el modelo puede cargarse con Transformers.js en una pagina web para ofrecer un chatbot sin backend, adecuado para prototipos y pruebas de concepto.
- Asistentes de texto offline en aplicaciones web progresivas: al ejecutarse en el cliente, permite funciones de resumen o reescritura sin enviar datos a un servidor.
- Educacion y experimentacion: util para que desarrolladores estudien el pipeline completo de exportacion a ONNX y despliegue web con un modelo de 1,5B.
- Procesamiento de texto sensible a la privacidad: tareas ligeras de clasificacion o generacion sobre datos que no deben salir del dispositivo del usuario.
- Generacion de codigo asistida en entornos de desarrollo web: con 1,5B parametros puede autocompletar fragmentos sencillos, siempre con revision humana.
- Filtrado y formateo de contenido en el cliente: normalizacion de textos, extraccion de campos o generacion de respuestas plantilla en aplicaciones de bajo recurso.
- Base para fine-tunes especificos: al estar en ONNX y derivar de Apache-2.0, puede servir como punto de partida para adaptaciones de dominio, sujeto a verificar la licencia final.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible para este build concreto. Como referencia, un modelo denso de 1,5B en fp16 requiere aproximadamente 3 GB de memoria; en int8, alrededor de 1,5-2 GB; en int4, en torno a 1 GB.
- GPU recomendadas: no documentadas por el autor. Para ejecucion en navegador se requiere un navegador con soporte WebGPU (Chrome/Edge recientes) o bien WASM como alternativa mas lenta.
- Cabe en GPU de consumo: previsiblemente si, en tarjetas con 4 GB o mas de VRAM (GTX 1650, RTX 3050, RTX 4060, etc.), aunque no hay confirmacion oficial.
- Opciones de despliegue: Transformers.js (objetivo declarado), ONNX Runtime Web; tambien podria ejecutarse con ONNX Runtime en servidor, aunque no es el proposito documentado. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Solvra (este build) | ~1,5B | No disponible | ONNX | No disponible (base Apache-2.0) | Orientado a navegador con Transformers.js; documentacion minima |
| Qwen2.5-1.5B-Instruct | 1,5B | 32.768 tokens (segun documentacion del modelo base) | safetensors, GGUF | Apache-2.0 | Modelo base oficial, con benchmarks publicados y amplio ecosistema |
| SmolLM2-1.7B-Instruct | 1,7B | 8.192 tokens (segun documentacion del modelo) | safetensors, GGUF, ONNX | Apache-2.0 | Alternativa pequena con builds ONNX oficiales para navegador |
| Llama 3.2 1B Instruct | 1,2B | 128.000 tokens (segun documentacion del modelo) | safetensors, GGUF | Licencia comunitaria Llama | Requiere aceptar la licencia de Meta; no Apache-2.0 |

## Limitaciones y advertencias

- Documentacion practicamente inexistente: no hay model card detallada, ni datos de entrenamiento, ni evaluacion de calidad del ajuste fino.
- Licencia no declarada en los metadatos: el autor advierte de que se debe comprobar la licencia del modelo base antes de publicar; para uso comercial es imprescindible verificar la situacion legal del ajuste fino.
- Riesgo de alucinacion elevado en un modelo de 1,5B, especialmente en tareas de conocimiento factual y razonamiento multi-paso.
- Capacidades multilingues y de tool calling no verificadas tras el ajuste fino; no asumir el comportamiento del modelo base.
- Contexto efectivo desconocido: aunque Qwen2.5 soporta ventanas largas, la exportacion ONNX y el ajuste fino pueden alterar el comportamiento en secuencias largas.
- Rendimiento en navegador dependiente del hardware del cliente y del soporte WebGPU; la alternativa WASM es notablemente mas lenta.
- Sesgos potenciales heredados del corpus de entrenamiento del modelo base, no evaluados en este repositorio.
- No apto para produccion critica sin una evaluacion propia: no hay benchmarks, ni pruebas de robustez, ni garantias de mantenimiento (26 descargas y 1 like indican un proyecto de baja adopcion).

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/lazymazy733/solvra-onnx
- Modelo base Qwen2.5-1.5B-Instruct: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Transformers.js: https://github.com/huggingface/transformers.js
- ONNX Runtime Web: https://onnxruntime.ai/docs/tutorials/web/
