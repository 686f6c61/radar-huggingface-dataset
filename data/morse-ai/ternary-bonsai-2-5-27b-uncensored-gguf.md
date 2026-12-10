# Morse-AI/Ternary-Bonsai-2.5-27B-Uncensored-GGUF

## Resumen

Ternary-Bonsai-2.5-27B-Uncensored-GGUF es una cuantizacion ternaria (formato PTQ1_0) publicada por Morse-AI a partir del modelo base prism-ml/Ternary-Bonsai-2.5-27B-GGUF. Se distribuye en formato GGUF para su uso con llama.cpp y derivados (Ollama, LM Studio, etc.), e incorpora una variante "uncensored" o "abliterated" que elimina total o parcialmente los mecanismos de rechazo del modelo original, orientandose a tareas de red-teaming y experimentacion local.

El modelo pertenece a la familia Qwen3.5 segun los tags del repositorio, con un tamano nominal de 27B parametros, aunque el dato real disponible en safetensors indica 1.419.264 parametros, discrepancia que probablemente responde a un artefacto de la publicacion (pesos ternarios empaquetados o metadatos incompletos). El repo ocupa 6,0 GB, coherente con una cuantizacion ternaria de un modelo de ese tamano.

La relevancia actual radica en la combinacion de cuantizacion extrema (ternaria, ~1,58 bits por peso) con capacidades declaradas de razonamiento, tool calling, function calling y uso agentico, lo que permite desplegar un modelo de escala 27B en hardware de consumo. La licencia es Apache 2.0, pero el acceso esta restringido (gated) en Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5, segun tags) |
| Parametros totales | 27B nominales (1.419.264 en safetensors, dato inconsistente) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Ternaria PTQ1_0 (GGUF); otras cuantizaciones no disponibles |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna mas alla de la pertenencia declarada a la familia Qwen3.5, lo que sugiere un transformer decoder-only con atencion por grupos (GQA) y posible mezcla de expertos, aunque esto ultimo no se confirma en los metadatos. La cuantizacion ternaria PTQ1_0 implica pesos de tres niveles (-1, 0, +1) con factores de escala, reduciendo drasticamente el tamano frente a FP16.

No se especifican el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO. La variante "uncensored/abliterated" indica que se ha aplicado una tecnica de ablacion de direcciones de rechazo sobre los pesos del modelo base, aunque el procedimiento concreto no se documenta en la informacion proporcionada.

## Capacidades

- Generacion de texto conversacional multi-turno.
- Razonamiento explicito (tag "reasoning" en el repositorio; se asume uso de etiquetas think sin confirmacion).
- Tool calling y function calling.
- Flujos agenticos y razonamiento multi-paso.
- Generacion de codigo (inferido de la familia Qwen3.5, no confirmado explicitamente).
- Modo "uncensored": respuestas sin filtros de rechazo, orientado a red-teaming.
- Capacidades multilingues: no disponibles.

## Casos de uso

- Red-teaming y evaluacion de seguridad: el modelo permite generar respuestas sin filtros para auditar la robustez de sistemas de moderacion y estudiar sesgos. Es adecuado por su naturaleza abliterated.
- Desarrollo de agentes locales: con soporte de tool calling y function calling, puede orquestar llamadas a APIs y herramientas en entornos de escritorio con GPU de consumo.
- Asistente conversacional offline: la cuantizacion ternaria en 6 GB permite ejecutarlo en portatiles con GPU modesta, manteniendo un tamano nominal de 27B.
- Generacion de codigo en pipelines locales: integrable en editores y CI/CD mediante llama.cpp, sin dependencia de la nube.
- Experimentacion en investigacion de cuantizacion: sirve como caso de estudio de degradacion de calidad en regimen ternario frente a FP16.
- Prototipado de razonamiento multi-paso: util para validar flujos agenticos antes de migrar a infraestructura mayor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 6-7 GB para los pesos ternarios GGUF, mas overhead de contexto KV cache (variable segun longitud de contexto).
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4090 para mayor contexto y throughput; A100/H100 para despliegues multi-usuario.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas, dependiendo de la longitud de contexto.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, llama-cpp-python; vLLM y TGI no soportan de forma estandar cuantizacion ternaria PTQ1_0.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Acceso |
|---|---|---|---|---|---|
| Ternary-Bonsai-2.5-27B-Uncensored | 27B nominales | no disponible | Ternaria PTQ1_0 | Apache 2.0 | Gated |
| Qwen3.5 base (referencia) | 27B nominales | no disponible | FP16/BF16 | segun familia | no disponible |
| Modelos GGUF Q4_K_M de 27B | 27B | variable | 4 bits | variable | abierto |

No se dispone de datos de rendimiento comparativo en la informacion proporcionada.

## Limitaciones y advertencias

- La discrepancia entre 27B nominales y 1.419.264 parametros en safetensors sugiere metadatos poco fiables; verificar antes de produccion.
- La cuantizacion ternaria degrada la calidad frente a FP16/BF16, especialmente en tareas de razonamiento y codigo.
- La variante uncensored elimina filtros de seguridad: riesgo elevado de contenido danino, sesgos y alucinaciones sin salvaguardas.
- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face, lo que puede limitar la reproducibilidad.
- Idiomas y longitud de contexto no documentados; no asumir soporte multilingue amplio.
- Licencia Apache 2.0 permite uso comercial, pero la ausencia de model card detallada traslada al usuario la responsabilidad de evaluacion.
- No apto para produccion sin validacion exhaustiva de calidad y seguridad.

## Enlaces

- Hugging Face: https://huggingface.co/Morse-AI/Ternary-Bonsai-2.5-27B-Uncensored-GGUF
- Modelo base: https://huggingface.co/prism-ml/Ternary-Bonsai-2.5-27B-GGUF
- llama.cpp: https://github.com/ggerganov/llama.cpp
- Ollama: https://ollama.com
