# CMSManhattan/Llama3Ternary_10b

## Resumen

Llama3Ternary_10b es un modelo de generacion de texto derivado de meta-llama/Meta-Llama-3-8B, publicado por el usuario CMSManhattan en Hugging Face. El modelo se presenta como una variante ternaria (tambien etiquetada como BitNet y 1.58bit), lo que sugiere una cuantizacion extrema de los pesos a valores ternarios {-1, 0, +1} orientada a reducir el coste computacional y de memoria en inferencia. El repositorio incluye pesos en safetensors y GGUF, y declara 9.640.873.984 parametros totales, un incremento respecto a los aproximadamente 8.030 millones del modelo base Llama 3 8B, lo que sugiere que la conversion ternaria ha anadido parametros o escalas auxiliares.

El modelo esta pensado para generacion de texto conversacional en ingles y se distribuye bajo un regimen de acceso restringido (gated), requiriendo aceptar condiciones en Hugging Face antes de la descarga. La licencia declarada es BSL-1.0 en las etiquetas, aunque la ficha indica tambien llama3, lo que genera ambiguedad sobre las condiciones reales de uso comercial. El autor figura como miembro del NVIDIA Inception Program.

La relevancia de este modelo reside en su caracter experimental: aplica tecnicas de cuantizacion ternaria tipo BitNet a un modelo Llama 3, un area de investigacion activa para reducir el coste de inferencia en hardware convencional. No obstante, la informacion publica disponible es muy limitada y no se han divulgado resultados de benchmarks ni detalles del proceso de entrenamiento o conversion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de Llama 3), con pesos ternarios (BitNet, 1.58 bit) |
| Parametros totales | 9.640.873.984 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (el modelo base Llama 3 8B soporta 8.192 tokens) |
| Tipos de cuantizacion | Ternaria (1.58 bit); pesos distribuidos tambien en GGUF |
| Idiomas soportados | Ingles (en) |
| Licencia | BSL-1.0 en etiquetas; la ficha indica tambien llama3 |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

El modelo parte de la arquitectura transformer decoder-only de Meta-Llama-3-8B, con atencion causal estandar y las innovaciones del modelo base (RoPE, GQA, SwiGLU). Sobre esa base se aplica una cuantizacion ternaria de los pesos, alineada con la familia de metodos BitNet / 1.58 bit, que restringe los pesos a tres valores posibles. Este enfoque busca sustituir multiplicaciones de matrices densas por operaciones de suma y desplazamiento, reduciendo drasticamente el coste energetico y de memoria en inferencia.

No se dispone de informacion publica sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo fases de RLHF, DPO o ajuste fino adicional tras la conversion ternaria. Tampoco se documenta si el proceso implico entrenamiento desde cero en formato ternario o una cuantizacion post-entrenamiento con reentrenamiento parcial de escalas. La diferencia de parametros respecto al modelo base (9.640 millones frente a unos 8.030 millones) sugiere la incorporacion de parametros auxiliares, posiblemente escalas de cuantizacion, aunque no se detalla.

## Capacidades

- Generacion de texto conversacional en ingles, heredada del modelo base Llama 3 8B.
- Razonamiento basico y respuesta a instrucciones, sujeto a la degradacion tipica de la cuantizacion ternaria.
- Generacion de codigo y matematicas a nivel general, sin garantias de precision por la cuantizacion agresiva.
- Soporte de tool calling / function calling: no documentado explicitamente para esta variante.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingues: limitadas al ingles segun la ficha.
- Capacidades especiales (vision, audio, modo thinking): no disponibles.

## Casos de uso

- Experimentacion en investigacion sobre cuantizacion ternaria: el modelo sirve como banco de pruebas para medir la degradacion de calidad frente al Llama 3 8B original en tareas controladas.
- Inferencia en hardware con memoria limitada: al emplear pesos ternarios, el modelo puede desplegarse en entornos donde un modelo de 8B en FP16 no cabria, usando formatos GGUF y motores compatibles con cuantizacion extrema.
- Evaluacion comparativa de tecnicas BitNet: util para investigadores que comparan distintas implementaciones de 1.58 bit sobre una misma arquitectura base.
- Prototipado de asistentes conversacionales en ingles: para demos internas donde la precision no sea critica y prime el bajo coste de inferencia.
- Docencia y formacion: ejemplo practico de cuantizacion ternaria aplicada a un modelo Llama para cursos de eficiencia en IA.
- Pruebas de integracion en pipelines de generacion de texto: validar compatibilidad de pesos ternarios con motores de inferencia y flujos de despliegue.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible con precision; en formato ternario teorico el peso seria de aproximadamente 1.9 GB, pero el repositorio ocupa 54.2 GB, lo que indica que los safetensors almacenan los pesos en mayor precision o incluyen multiples formatos.
- GPU recomendadas: no documentadas por el autor; por tamano, una GPU consumer con 8-24 GB podria manejar las variantes GGUF cuantizadas.
- Compatibilidad con GPU consumer: probable en formatos GGUF comprimidos, aunque no confirmado.
- Opciones de despliegue: llama.cpp y Ollama para GGUF; vLLM y TGI solo si existe soporte para pesos ternarios, no confirmado.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Llama3Ternary_10b | 9.640 M | no disponible | Ternaria (1.58 bit) | BSL-1.0 / llama3 | Gated en HF |
| meta-llama/Meta-Llama-3-8B | 8.030 M | 8.192 | FP16/BF16, INT8, INT4 | Llama 3 | Abierto con aceptacion |
| Microsoft BitNet b1.58 | no disponible | no disponible | Ternaria (1.58 bit) | MIT (referencia) | Repositorio de investigacion |

## Limitaciones y advertencias

- La cuantizacion ternaria degrada la calidad respecto al modelo base; no se han publicado evaluaciones que cuantifiquen esa perdida.
- Riesgo elevado de alucinacion y errores en tareas de razonamiento o matematicas por la precision reducida de los pesos.
- Soporte unicamente en ingles; sin capacidades multilingues documentadas.
- Ambiguedad de licencia: las etiquetas indican BSL-1.0 pero la ficha menciona llama3, lo que puede afectar al uso comercial; conviene verificar las condiciones antes de produccion.
- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face, lo que limita la reproducibilidad y el despliegue automatizado.
- Escasa documentacion tecnica: sin detalles de entrenamiento, benchmarks ni garantias de calidad.
- No recomendado para produccion sin una evaluacion previa exhaustiva frente al modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/CMSManhattan/Llama3Ternary_10b
- Modelo base: https://huggingface.co/meta-llama/Meta-Llama-3-8B
- Paper de referencia BitNet b1.58: https://arxiv.org/abs/2402.17764
