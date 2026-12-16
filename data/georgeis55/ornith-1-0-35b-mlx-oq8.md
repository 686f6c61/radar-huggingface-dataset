# georgeis55/Ornith-1.0-35B-MLX-oQ8

## Resumen

Ornith-1.0-35B-MLX-oQ8 es una compilación cuantizada en formato MLX del modelo base Ornith-1.0-35B, publicada por el usuario georgeis55. Se trata de una conversión específica para Apple Silicon que aplica cuantización mixta de precisión mediante la herramienta oQ (oMLX v0.4.4), con 8 bits y tamaño de grupo 64, y se distribuye en safetensors compatibles con la librería MLX.

El modelo base pertenece a la familia arquitectónica `qwen3_5_moe`, lo que indica una arquitectura de mezcla de expertos (MoE) derivada de la línea Qwen3.5. Esta variante cuantizada está pensada para ejecutar inferencia de texto y conversación en equipos con chips de Apple (serie M), reduciendo el peso del repositorio hasta 37,7 GB frente al modelo original en precisión completa.

Su relevancia radica en que permite desplegar un modelo MoE de gran tamaño en hardware de consumo de Apple sin necesidad de GPUs dedicadas, manteniendo una cuantización de 8 bits que busca un equilibrio entre calidad y huella de memoria. La licencia MIT facilita su uso comercial y su integración en flujos de trabajo de desarrollo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (tipo `qwen3_5_moe`) |
| Parametros totales | 35B (según el nombre del modelo; no verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8 bits, grupo de 64 (cuantización mixta oQ) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | MLX safetensors |

## Arquitectura y entrenamiento

El modelo base Ornith-1.0-35B emplea una arquitectura de mezcla de expertos (MoE) identificada en los metadatos como `qwen3_5_moe`, lo que sugiere una variante de la familia Qwen3.5 con enrutamiento disperso de expertos. No se dispone de información sobre el número de parámetros activos por token, el número de expertos, la dimensión de las capas ni la ventana de contexto nativa del modelo base.

Tampoco se han publicado en la información disponible datos sobre el proceso de entrenamiento: número de tokens, composición del dataset, uso de RLHF, DPO u otras técnicas de alineación. La única información técnica concreta de esta ficha corresponde a la cuantización: se aplicó oQ (oMLX v0.4.4) con precisión mixta de 8 bits y tamaño de grupo 64, generando pesos en formato MLX safetensors optimizados para Apple Silicon.

## Capacidades

- Generación de texto y conversación multi-turno (pipeline `text-generation`, etiqueta `conversational`).
- Razonamiento y respuesta a instrucciones, heredadas del modelo base Ornith-1.0-35B.
- Capacidad multilingüe: no disponible en la información proporcionada.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades de visión o audio: no disponibles.
- Modo de razonamiento extendido (thinking): no disponible.

## Casos de uso

- Asistente conversacional local en Mac con Apple Silicon: el modelo puede ejecutarse mediante oMLX en equipos con chips M-series, ofreciendo respuestas de texto sin depender de servicios en la nube y con la licencia MIT habilitando uso comercial.
- Prototipado de aplicaciones de texto en desarrollo: gracias a su formato MLX safetensors y a la integración con la librería MLX, se puede cargar directamente en scripts de Python para experimentar con prompts y evaluar calidad antes de migrar a producción.
- Investigación sobre cuantización MoE: al ser una build oQ8 de un modelo MoE de 35B, resulta útil para estudiar el impacto de la cuantización de 8 bits con grupo 64 en la calidad de salida frente al modelo original.
- Evaluación comparativa de modelos en hardware de consumo: permite medir latencia y throughput de un MoE de 35B en Apple Silicon sin GPU dedicada, sirviendo como referencia para decidir arquitecturas de despliegue.
- Generación de contenido textual en entornos con requisitos de privacidad: al ejecutarse localmente, el modelo es adecuado para procesar texto sensible sin enviar datos a terceros.
- Integración en pipelines de generación de texto con MLX: la build puede incorporarse a flujos que ya usan la librería MLX en macOS, aprovechando la aceleración nativa de Apple Silicon.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/unified memory estimada: el repositorio ocupa 37,7 GB, por lo que se requiere al menos esa cantidad de memoria unificada disponible para cargar los pesos en 8 bits; se recomienda margen adicional para el contexto y el runtime.
- GPU recomendadas: chips de Apple Silicon (serie M) con memoria unificada suficiente; no está diseñado para GPUs NVIDIA/AMD.
- Cabe en consumer GPU: no aplica en el sentido tradicional; está orientado a equipos Mac con memoria unificada de 48 GB o superior para cargar el modelo completo con holgura.
- Opciones de despliegue: oMLX (herramienta de referencia indicada por el autor), librería MLX de Apple; no se mencionan vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ornith-1.0-35B-MLX-oQ8 | 35B (MoE) | no disponible | MLX safetensors (8 bits) | MIT | Hugging Face (georgeis55) |
| ornith-ai/Ornith-1.0-35B | 35B (MoE) | no disponible | no disponible | no disponible | Hugging Face (modelo base) |
| Alternativas MoE de tamano similar | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información suficiente para comparar con alternativas concretas de la misma categoría.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible; al no haber información sobre el entrenamiento del modelo base, no se pueden documentar sesgos específicos.
- Riesgo de alucinación: no cuantificado en la información disponible; como todo modelo generativo de texto, existe riesgo de generar contenido incorrecto.
- Limitaciones de contexto o idioma: la longitud de contexto y los idiomas soportados no están documentados en la ficha.
- Restricciones de licencia: la licencia MIT permite uso comercial, modificación y redistribución con atribución; conviene verificar la licencia del modelo base ornith-ai/Ornith-1.0-35B, que no se indica en la información proporcionada.
- Caveats para producción: la cuantización de 8 bits con grupo 64 puede introducir degradación de calidad respecto al modelo original en precisión completa; el modelo está restringido a Apple Silicon y a la librería MLX, lo que limita su portabilidad a otros entornos.
- El recuento de parámetros (35B) proviene del nombre del modelo y no está verificado; no debe inferirse el tamaño de los pesos ni la VRAM a partir de él.
- El repositorio tiene pocas descargas (10) y likes (1), por lo que no cuenta con validación comunitaria extensa.

## Enlaces

- Hugging Face: https://huggingface.co/georgeis55/Ornith-1.0-35B-MLX-oQ8
- Modelo base: https://huggingface.co/ornith-ai/Ornith-1.0-35B
- Herramienta oQ / oMLX: https://github.com/jundot/omlx
