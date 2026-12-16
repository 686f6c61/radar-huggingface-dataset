# localhost-pl/Bocian-35B-A3B

## Resumen

Bocian-35B-A3B es un ajuste fino (finetune) del modelo Qwen4-35B-A3B de Qwen, desarrollado por localhost-pl (Bartosz Ferenc, localhost.pl) y orientado al idioma polaco y al uso de herramientas (tool calling) en flujos agénticos. La arquitectura es de tipo Mixture of Experts (MoE), segun la etiqueta `qwen4_moe`, y los pesos se distribuyen en formato NVFP4 (W4A4), que es el formato con el que el modelo fue entrenado.

Su relevancia radica en dos factores: por un lado, es uno de los pocos ajustes finos publicados especificamente para polaco con soporte de tool calling y agentes; por otro, adopta una cuantizacion de 4 bits para pesos y activaciones (NVFP4) pensada para GPUs NVIDIA, lo que reduce de forma significativa los requisitos de memoria frente a BF16. El autor advierte que el modelo requiere cuantizacion de activaciones A4 y que, sin ella, produce texto corrupto.

El repositorio ocupa 44,4 GB y se publica bajo licencia Apache-2.0, con soporte declarado para polaco (pl) e ingles (en).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (etiqueta `qwen4_moe`), derivada de Qwen4-35B-A3B |
| Parametros totales | 35B (segun el nombre del modelo; recuento sin verificar) |
| Parametros activos | A3B, aproximadamente 3B activos (segun el nombre del modelo) |
| Longitud de contexto | 32 768 tokens (probado por el autor) |
| Tipos de cuantizacion | NVFP4 (W4A4), 8-bit, compressed-tensors; variante GGUF para Apple Silicon |
| Idiomas soportados | Polaco (pl), ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (NVFP4); GGUF en repositorio separado |

## Arquitectura y entrenamiento

El modelo parte de Qwen4-35B-A3B, un transformer de tipo Mixture of Experts con aproximadamente 35B parametros totales y unos 3B activos por token (datos derivados del nombre del modelo; el recuento de parametros no esta verificado). El ajuste fino se realizo sobre la version NVFP4 publicada por kenwaylabs (kenwaylabs/Qwen4-35B-A3B-NVFP4), de modo que el entrenamiento se llevo a cabo directamente en precision de 4 bits para pesos y activaciones (W4A4).

El autor indica que los pesos fueron modificados respecto al modelo base y que los datos de entrenamiento no se publican, por lo que no hay informacion disponible sobre el numero de tokens, la composicion del dataset ni el uso de tecnicas de alineacion como RLHF o DPO. Tampoco se documentan innovaciones tecnicas adicionales (decodificacion especulativa, atencion lineal, etc.). La integracion con SGLang incluye un parser de tool calling especifico (`--tool-call-parser qwen4`).

## Capacidades

- Generacion de texto en polaco e ingles.
- Tool calling / function calling, con parser dedicado en SGLang.
- Uso en flujos agénticos y razonamiento multi-paso (etiquetas del modelo: `agent`, `tool-calling`).
- Capacidad de seguir instrucciones en contexto conversacional de hasta 32 768 tokens.
- No se documentan capacidades de vision, audio, modo de razonamiento explicito ni otras modalidades; solo se ha probado texto.

## Casos de uso

- Atencion al cliente en polaco: el modelo puede gestionar conversaciones multi-turno con hasta 32 768 tokens de contexto y llamar a herramientas (consultas a bases de datos, gestion de pedidos) mediante function calling, lo que permite integrarlo en un backend de soporte sin necesidad de reentrenamiento.
- Agentes de automatizacion de tareas: gracias al soporte de tool calling y al parser `qwen4` de SGLang, puede orquestar llamadas a APIs y encadenar pasos en un pipeline agéntico (por ejemplo, consultar un CRM y generar un borrador de respuesta).
- Generacion de codigo asistida en entornos polacos: al estar ajustado al polaco, puede generar documentacion, comentarios y mensajes de error en ese idioma manteniendo la sintaxis del codigo, con integracion en editores mediante un servidor SGLang.
- Procesamiento de documentos administrativos en polaco: extraccion de datos estructurados y resumen de contratos o formularios mediante prompts con esquema JSON y tool calling para validacion.
- Chatbot interno para empresas polacas: despliegue en GPUs NVIDIA con NVFP4 para reducir coste de inferencia, con contexto de 32k suficiente para manuales y politicas internas.
- Evaluacion y prototipado de agentes: el repositorio de GitHub del autor incluye instrucciones y pruebas de agentes, lo que facilita reproducir experimentos de tool calling antes de pasar a produccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor remite a localhost.pl/raport para resultados y metodologia, pero no se incluyen cifras en la model card.

## Requisitos de hardware

- VRAM estimada: no disponible de forma exacta. El repositorio ocupa 44,4 GB en NVFP4, por lo que la inferencia requiere al menos esa cantidad de memoria en GPU, mas margen para cache KV y activaciones (el autor sugiere `--mem-fraction-static 0.8`).
- GPU recomendadas: GPUs NVIDIA con soporte NVFP4 (generacion Blackwell o posterior, segun el formato). No se especifican modelos concretos en la informacion disponible.
- Apple Silicon: el autor publica una variante GGUF (Bocian-35B-A3B-GGUF) para llama.cpp, apta para equipos con memoria unificada.
- Opciones de despliegue: SGLang (probado en 0.5.24.dev) con `--tool-call-parser qwen4`; llama.cpp mediante GGUF en Apple Silicon. No se documenta compatibilidad con vLLM, Ollama ni TGI.
- Latencia y throughput: no disponibles.
- Advertencia critica: el modelo requiere cuantizacion de activaciones A4; ejecutado en BF16 produce texto corrupto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Bocian-35B-A3B | 35B totales / ~3B activos (MoE) | 32 768 | pl, en | Apache-2.0 | NVFP4, GGUF |
| Qwen/Qwen4-35B-A3B (base) | 35B totales / ~3B activos (MoE) | no disponible | no disponible | Apache-2.0 | no disponible |
| kenwaylabs/Qwen4-35B-A3B-NVFP4 | 35B totales / ~3B activos (MoE) | no disponible | no disponible | Apache-2.0 | NVFP4 |

La comparativa se limita al modelo base y a su version NVFP4, ya que no se dispone de datos de otros ajustes finos polacos comparables en la informacion proporcionada. Frente al base, Bocian anade ajuste al polaco y soporte de tool calling; frente a la version NVFP4 de kenwaylabs, anade el ajuste fino y el parser de herramientas.

## Limitaciones y advertencias

- Riesgo de alucinacion: el autor advierte explicitamente de que el modelo puede proporcionar informacion falsa y recomienda verificar respuestas o darle acceso a fuentes.
- Contexto limitado: solo se ha probado texto y contextos de hasta 32 768 tokens; no hay datos sobre comportamiento con ventanas mayores.
- Dependencia de cuantizacion: ejecutar el modelo sin cuantizacion de activaciones A4 (por ejemplo, en BF16) produce texto corrupto, lo que restringe su despliegue a entornos que soporten NVFP4.
- Cobertura idiomatica: solo se declaran polaco e ingles; el rendimiento en otros idiomas no esta documentado.
- Datos de entrenamiento no publicados: no se puede auditar la composicion del dataset ni el posible sesgo introducido en el ajuste fino.
- Licencia Apache-2.0: permite uso comercial, pero el modelo base y el punto de partida NVFP4 tambien son Apache-2.0, por lo que no hay restricciones adicionales conocidas.
- Recuento de parametros sin verificar: el tamano de 35B y los 3B activos provienen del nombre del modelo, no de una verificacion independiente.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/localhost-pl/Bocian-35B-A3B
- Variante GGUF para Apple Silicon: https://huggingface.co/localhost-pl/Bocian-35B-A3B-GGUF
- Informe y metodologia: https://localhost.pl/raport
- Repositorio GitHub con instrucciones y pruebas de agentes: https://github.com/localhost-pl-ai-lab/bocian
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Punto de partida NVFP4: https://huggingface.co/kenwaylabs/Qwen4-35B-A3B-NVFP4
