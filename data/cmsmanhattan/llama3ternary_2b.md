# CMSManhattan/Llama3Ternary_2b

## Resumen

CMSManhattan/Llama3Ternary_2b es una variante ternaria (1,58 bits por peso) del modelo base meta-llama/Meta-Llama-3-2B, publicada por CMSManhattan en octubre de 2026 y actualizada en diciembre del mismo año. Se enmarca en la familia de tecnicas BitNet, que entrenan o adaptan transformers para sustituir los pesos en coma flotante por valores ternarios (-1, 0, +1), reduciendo drasticamente el coste de almacenamiento e inferencia. El objetivo declarado es ofrecer generacion de texto conversacional en ingles con una huella de memoria muy inferior a la de un Llama 3 de 2.000 millones de parametros en 16 bits.

El modelo se distribuye tanto en safetensors como en GGUF, lo que facilita su uso en pipelines de Hugging Face y su ejecucion en entornos como llama.cpp u Ollama. Su relevancia actual reside en que permite desplegar un modelo de calidad Llama 3 en hardware modesto, incluida CPU, gracias al empacado de pesos ternarios. La informacion disponible es escasa: no se publican detalles de entrenamiento, hiperparametros ni evaluaciones de benchmarks, por lo que la ficha recoge de forma explicita aquello que no esta disponible.

Es importante senalar que el acceso al repositorio esta restringido (gated): es necesario aceptar las condiciones en Hugging Face antes de descargar los pesos, y la licencia heredada del modelo base (Llama 3) impone las restricciones habituales de Meta para uso comercial y redistribucion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Llama (decoder-only), con pesos ternarios segun tecnicas BitNet |
| Parametros totales | No disponible con verificacion; el recuento publicado esta sin verificar, no se infiere tamano de pesos a partir de el |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Ternaria (1,58 bits por peso); formato GGUF disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | Llama 3 (license:other, heredada del modelo base) |
| Formato de pesos | safetensors y GGUF |

## Arquitectura y entrenamiento

La arquitectura deriva de Meta Llama 3 (variante 2B), un transformer decoder-only con atencion causal y embeddings rotatorios, adaptado a una representacion de pesos ternaria (-1, 0, +1) al estilo BitNet 1.58b. Este esquema reduce la memoria de almacenamiento a aproximadamente 1,58 bits por parametro y permite implementar operaciones de multiplicacion como sumas/restas y desplazamientos, lo que acelera la inferencia en CPU y en GPU de gama baja.

No se dispone de informacion sobre el proceso de entrenamiento, la cantidad de tokens utilizados, la composicion del dataset, la posible aplicacion de RLHF o DPO ni la correccion de sesgos. Tampoco se documenta si el modelo realizo entrenamiento completo ternario (BitNet from scratch) o adaptacion post-entrenamiento del modelo base. Todos estos datos se consideran no disponibles.

## Capacidades

- Generacion de texto conversacional en ingles.
- Razonamiento de proposito general y respuesta a preguntas, heredados del modelo base Llama 3 2B.
- Generacion y comprension de codigo basica (propia de Llama 3 2B), aunque sin evaluaciones publicadas.
- Compatible con endpoints de inferencia de Hugging Face (tag endpoints_compatible).
- No se documenta soporte explicito de tool calling, function calling, agentes o razonamiento multi-paso.
- No se documentan capacidades de vision, audio ni modo de pensamiento ("etiquetas think").
- Capacidades multilingues limitadas: solo ingles declarado.

## Casos de uso

- Asistentes conversacionales en dispositivos de borde: el modelo puede ejecutarse en CPU o GPU de gama baja gracias a sus pesos ternarios, manteniendo una conversacion en ingles con coste energetico reducido.
- Pruebas de investigacion sobre cuantizacion ternaria: sirve como punto de partida para experimentar con tecnicas BitNet 1.58b y comparar calidad frente a cuantizaciones de 4 y 8 bits.
- Generacion de texto en entornos con memoria restringida: por ejemplo, microcontroladores con Linux o dispositivos IoT que no pueden alojar un modelo de 2B en FP16.
- Prototipado rapido de aplicaciones en ingles: permite desarrollar y validar prompts o flujos conversacionales sin consumir recursos de un servidor de inferencia grande.
- Educacion y divulgacion: util para demostrar en talleres como funciona la cuantizacion extrema y el impacto en memoria y precision.
- Completado de texto o resumenes basicos en documentos en ingles donde la prioridad es el bajo consumo y no la precision maxima.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precision. Como referencia, un modelo de 2B en 1,58 bits teoricos requeriria unos 0,4 GB solo para pesos, pero el recuento de parametros del repositorio esta sin verificar y no se puede garantizar ese calculo.
- GPU recomendadas: no disponibles desde la informacion proporcionada. Por la naturaleza ternaria, es plausible que funcione en GPU consumer como RTX 3060 o RTX 4090, pero no hay confirmacion en la documentacion.
- Caben en GPU consumer: no confirmado; los pesos ternarios abren esa posibilidad, pero no se documenta.
- Opciones de despliegue: inferencia via Hugging Face (transformers, endpoints compatibles) y GGUF para llama.cpp u Ollama. No se documenta soporte de vLLM ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| CMSManhattan/Llama3Ternary_2b | Sin verificar (base Llama 3 2B) | No disponible | Llama 3 | Gated en Hugging Face |
| meta-llama/Meta-Llama-3-2B | 2B | 8K (segun model card de Meta) | Llama 3 | Gated en Hugging Face |
| BitNet b1.58 2B4T (Microsoft) | 2B | 4K (segun publicacion de Microsoft) | MIT (segun publicacion) | Repositorio Microsoft |

La comparativa se basa en modelos conocidos de la misma categoria (pequenos transformers). No se dispone de evaluaciones comparativas de este modelo concreto frente a Llama 3 2B en FP16 ni frente a BitNet b1.58.

## Limitaciones y advertencias

- Acceso restringido: el repositorio es gated y requiere aceptar condiciones en Hugging Face.
- Licencia Llama 3: el uso comercial esta sujeto a la licencia de Meta, con obligaciones de atribucion y politicas de uso aceptable.
- Solo ingles: no se documenta soporte multilingue.
- No hay benchmarks publicados: no es posible evaluar la perdida de calidad derivada de la cuantizacion ternaria.
- Riesgo de alucinacion: al ser un modelo de 2B, tiende a inventar datos cuando no dispone de informacion, aunque no hay evaluaciones especificas.
- Datos de entrenamiento desconocidos: no se puede evaluar sesgos heredados del corpus de entrenamiento.
- El recuento de parametros publicado esta sin verificar; no se deben derivar conclusiones de VRAM a partir de el.
- La ausencia de documentacion sobre tool calling o agentes implica que no se debe asumir soporte de estas funciones en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/CMSManhattan/Llama3Ternary_2b
- Modelo base: https://huggingface.co/meta-llama/Meta-Llama-3-2B
- BitNet b1.58 (paper de Microsoft): https://arxiv.org/abs/2402.17764
