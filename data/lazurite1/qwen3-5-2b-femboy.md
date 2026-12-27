# Lazurite1/Qwen3.5-2B-Femboy

## Resumen
Lazurite1/Qwen3.5-2B-Femboy es un ajuste fino (finetune) mediante LoRA del modelo base Qwen/Qwen3.5-2B, publicado por el usuario Lazurite1 en Hugging Face. Se trata de un adaptador PEFT de 10,2 GB de tamaño de repositorio que también se distribuye en formato GGUF, orientado a generación de texto e image-text-to-text con un sesgo de estilo conversacional especifico.

El modelo ha sido entrenado sobre el conjunto de datos RaspizdAI/femboy-10k, con soporte declarado para ruso (ru) e ingles (en). Segun la propia model card, el entrenamiento se realizo en una unica GPU RTX 5060 en 12 minutos, lo que indica un ajuste muy ligero sobre el modelo base mas que un reentrenamiento profundo.

Su relevancia es limitada y de nicho: se trata de un experimento comunitario de bajo coste computacional que demuestra lo accesible que resulta hoy aplicar LoRA sobre modelos de 2B, pero no aporta mejoras generales de rendimiento frente a su base. La licencia es Apache 2.0 y el modelo se declara explicitamente como "no uncensored", es decir, con los filtros del modelo base preservados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (base Qwen/Qwen3.5-2B) con adaptador LoRA/PEFT |
| Parametros totales | No disponible (la model card no verifica el recuento; el modelo base se denomina Qwen3.5-2B) |
| Parametros activos | No aplica (no es un modelo MoE segun la informacion disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (se distribuye en GGUF y formato PEFT/LoRA) |
| Idiomas soportados | Ruso (ru), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | PEFT/LoRA y GGUF |

## Arquitectura y entrenamiento
El modelo es un ajuste fino por LoRA del base Qwen/Qwen3.5-2B, un transformer de la familia Qwen 3.5 con aproximadamente 2.000 millones de parametros nominales. Al tratarse de un adaptador PEFT, no se reentrenan los pesos completos del base: solo se han actualizado las matrices de bajo rango del LoRA, lo que explica el bajo coste de entrenamiento declarado (una RTX 5060 durante 12 minutos).

El conjunto de datos de entrenamiento es RaspizdAI/femboy-10k, del que no se dispone de composicion detallada ni numero de tokens en la informacion proporcionada. La model card no indica si hubo etapas de RLHF, DPO u otro tipo de alineacion adicional; tampoco se documentan innovaciones tecnicas propias mas alla del uso de LoRA. El pipeline declarado es image-text-to-text, aunque el modelo base Qwen3.5-2B es de texto; no se detalla si el adaptador conserva capacidades multimodales reales.

## Capacidades
- Generacion de texto en ruso e ingles, con estilo conversacional.
- Ajuste de estilo orientado al dataset RaspizdAI/femboy-10k.
- Pipeline declarado image-text-to-text (la model card no detalla hasta que punto se preservan las capacidades de vision del base).
- Compatible con endpoints (tag endpoints_compatible), lo que facilita su despliegue en entornos de inferencia estandar.
- Soporte de tool calling, function calling y agentes: no documentado en la informacion disponible.
- Modo de razonamiento o thinking: no documentado en la informacion disponible.
- Capacidades multilingues: solo ruso e ingles declarados.

## Casos de uso
- Personajes conversacionales de nicho en ruso o ingles: el ajuste LoRA aporta un estilo concreto sobre el base Qwen3.5-2B, adecuado para bots de chat tematicos desplegados en entornos comunitarios.
- Experimentacion con LoRA y despliegue en recursos limitados: el modelo sirve como referencia de como aplicar un adaptador de bajo coste sobre un base de 2B y distribuirlo en PEFT y GGUF.
- Evaluacion de caveats de seguridad en finetunes comunitarios: permite comprobar si el ajuste ligero mantiene los filtros del base (la card lo califica como "not uncensored").
- Prototipado rapido de asistentes conversacionales en local, dado que el modelo cabe en GPU de consumo al provenir de un base de 2B.
- Integracion en pipelines de generacion de texto mediante endpoints compatibles (tag endpoints_compatible) para pruebas A/B frente al base.
- Estudio academico de deriva de estilo tras un finetune de 12 minutos: util para medir cuanto cambio de comportamiento induce un LoRA rapido sobre un base pequeno.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- La model card declara que el entrenamiento se realizo en una RTX 5060 en 12 minutos; la inferencia deberia ser igual o mas ligera, aunque no se publican cifras de VRAM.
- VRAM estimada para inferencia: no disponible de forma oficial. Al tratarse de un adaptador LoRA sobre un base de aproximadamente 2B parametros nominales, es esperable que quepa en GPUs de consumo modernas, pero no se confirma en la informacion proporcionada.
- GPUs recomendadas: no disponibles; el unico dato es la RTX 5060 usada para entrenamiento.
- Cabe en GPU de consumo: presumiblemente si, dado que el base es de aproximadamente 2B y el repo incluye GGUF, pero no hay confirmacion oficial en la informacion disponible.
- Opciones de despliegue: PEFT (libreria declarada), GGUF (formato presente en el repo), y endpoints compatibles. No se detallan flujos con vLLM, llama.cpp, Ollama o TGI en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Lazurite1/Qwen3.5-2B-Femboy | no disponible (base Qwen3.5-2B) | no disponible | Apache 2.0 | Hugging Face, PEFT y GGUF | Finetune LoRA sobre Qwen3.5-2B |
| Qwen/Qwen3.5-2B | no disponible en la informacion (base de 2B) | no disponible | Apache 2.0 (segun modelo base) | Hugging Face | Modelo base, mas generalista |
| Otros finetunes LoRA de Qwen3.5-2B | no disponible | no disponible | depende | Hugging Face | No se dispone de datos concretos |

No se dispone de informacion de benchmarks comparebles para situar este finetune frente a otras variantes o al base.

## Limitaciones y advertencias
- Modelo de nicho: el ajuste responde a un dataset especifico (RaspizdAI/femboy-10k) y su comportamiento fuera de ese dominio no esta documentado.
- Al ser un finetune rapido (12 minutos en una RTX 5060) de un adaptador LoRA de bajo rango, es previsible que el impacto sobre el rendimiento general sea minimo o nulo, pero no se aportan datos que lo confirmen.
- La model card indica "not uncensored", de modo que se asume que mantiene alineacion del base; aun asi, no hay auditoria publica de seguridad.
- Riesgo de alucinacion propio del base Qwen3.5-2B; no se documenta ninguna mitigacion adicional.
- Soporte linguistico limitado a ruso e ingles; otros idiomas no estan garantizados.
- No se documenta longitud de contexto, tool calling, agentes ni modo de razonamiento, por lo que no se recomienda su uso en produccion para tareas que dependan de estas capacidades.
- Licencia Apache 2.0: permite uso comercial sin restricciones adicionales documentadas, salvo las obligaciones habituales de mantener avisos de licencia.
- El tamanio del repositorio (10,2 GB) y la verificacion de parametros no se corresponden de forma evidente con el nombre del base; la propia Hugging Face advierte que el recuento de parametros no esta verificado.

## Enlaces
- Hugging Face: https://huggingface.co/Lazurite1/Qwen3.5-2B-Femboy
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Dataset: https://huggingface.co/datasets/RaspizdAI/femboy-10k
- Paper, blog, repositorio o demo adicionales: no disponible
